import { expect, test } from "bun:test";
import { createHash } from "node:crypto";
import { publishVault, releaseNotes, type PublicationAPI } from "../scripts/publish-vault";

test("draft-first publication retries safely and never overwrites conflicts", async () => {
  const version = "v0.1.0-beta.1", sha = "a".repeat(40), notes = "Beta notes\n";
  const zip = new TextEncoder().encode("archive");
  const sums = new TextEncoder().encode(`${createHash("sha256").update(zip).digest("hex")}  tustaruma-${version}.zip\n`);
  let tag: string | null = null;
  let release: any = null;
  const previousRelease = { tag: "v0.0.9", assets: ["old.zip"], body: "old notes" };
  const previousSnapshot = JSON.stringify(previousRelease);
  let next = 1, uploads = 0, publications = 0, fail = true;
  const data = new Map<number, Uint8Array>();
  const api: PublicationAPI = {
    async tag() { return tag; },
    async createTag(v, s) { expect(v).toBe(version); tag = s; },
    async release() { return release; },
    async createDraft(v, s, body, prerelease) {
      expect(s).toBe(sha); expect(body).toBe(releaseNotes(notes, version, sha)); expect(prerelease).toBe(true);
      return release = { id: 1, tag_name: v, name: v, body, draft: true, prerelease, assets: [] };
    },
    async upload(r, name, bytes) {
      if (fail && uploads === 1) { fail = false; throw new Error("transient"); }
      uploads++; const id = next++; data.set(id, bytes); r.assets.push({ id, name });
    },
    async download(asset) { return data.get(asset.id)!; },
    async publish(r) { publications++; r.draft = false; },
  };
  await expect(publishVault(api, version, sha, notes, zip, sums)).rejects.toThrow("transient");
  expect(release.draft).toBe(true);
  expect(tag).toBe(sha);
  await publishVault(api, version, sha, notes, zip, sums);
  expect(release.assets.map((a: any) => a.name).sort()).toEqual(["SHA256SUMS", `tustaruma-${version}.zip`].sort());
  expect(publications).toBe(1);
  await publishVault(api, version, sha, notes, zip, sums);
  expect(publications).toBe(1);
  expect(JSON.stringify(previousRelease)).toBe(previousSnapshot);
  data.set(release.assets[0].id, new TextEncoder().encode("wrong"));
  await expect(publishVault(api, version, sha, notes, zip, sums)).rejects.toThrow("Conflicting release asset");
  tag = "b".repeat(40);
  await expect(publishVault(api, version, sha, notes, zip, sums)).rejects.toThrow("Conflicting release tag");
});

test("stable release classification and published incomplete or mismatched identities fail closed", async () => {
  const version = "v1.0.0", sha = "c".repeat(40), zip = new TextEncoder().encode("zip");
  const sums = new TextEncoder().encode(`${createHash("sha256").update(zip).digest("hex")}  tustaruma-${version}.zip\n`);
  let release: any = null;
  const api: PublicationAPI = {
    async tag() { return sha; },
    async createTag() { throw new Error("existing tag must not be changed"); },
    async release() { return release; },
    async createDraft(v, _sha, body, prerelease) {
      expect(prerelease).toBe(false);
      return release = { id: 1, tag_name: v, name: v, body, draft: true, prerelease, assets: [] };
    },
    async upload(r, name) { r.assets.push({ id: 1, name }); throw new Error("stop after classification"); },
    async download() { return zip; },
    async publish() { throw new Error("must not publish"); },
  };
  await expect(publishVault(api, version, sha, "Notes", zip, sums)).rejects.toThrow("stop after classification");
  release = { id: 2, tag_name: version, name: version, body: releaseNotes("Notes", version, sha), draft: false, prerelease: false, assets: [] };
  await expect(publishVault(api, version, sha, "Notes", zip, sums)).rejects.toThrow("incomplete");
  release.body = "different";
  await expect(publishVault(api, version, sha, "Notes", zip, sums)).rejects.toThrow("identity");
});
