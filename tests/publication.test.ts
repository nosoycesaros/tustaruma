import { expect, test } from "bun:test";
import { createHash } from "node:crypto";
import { publishVault, releaseNotes, type PublicationAPI } from "../scripts/publish-vault";

test("draft-first publication retries safely and never overwrites conflicts", async () => {
  const version = "v0.1.0-beta.1", sha = "a".repeat(40), notes = "Beta notes\n";
  const zip = new TextEncoder().encode("archive");
  const sums = new TextEncoder().encode(`${createHash("sha256").update(zip).digest("hex")}  tustaruma-${version}.zip\n`);
  type Release = NonNullable<Awaited<ReturnType<PublicationAPI["release"]>>>;
  const previousVersion = "v0.0.9", previousSha = "b".repeat(40);
  const previousZip = new TextEncoder().encode("earlier archive");
  const previousSums = new TextEncoder().encode(`${createHash("sha256").update(previousZip).digest("hex")}  tustaruma-${previousVersion}.zip\n`);
  const previousRelease: Release = {
    id: 1, tag_name: previousVersion, name: previousVersion,
    body: releaseNotes("Old notes", previousVersion, previousSha), draft: false, prerelease: false,
    assets: [{ id: 1, name: `tustaruma-${previousVersion}.zip` }, { id: 2, name: "SHA256SUMS" }],
  };
  const previousSnapshot = structuredClone(previousRelease);
  const tags = new Map([[previousVersion, previousSha]]);
  const releases = new Map([[previousVersion, previousRelease]]);
  const data = new Map([[1, previousZip.slice()], [2, previousSums.slice()]]);
  const mutations: { operation: string; version: string }[] = [];
  const expectPreviousUntouched = () => {
    expect(mutations.filter(m => m.version === previousVersion)).toEqual([]);
    expect(tags.get(previousVersion)).toBe(previousSha);
    expect(releases.get(previousVersion)).toEqual(previousSnapshot);
    expect(data.get(1)).toEqual(previousZip);
    expect(data.get(2)).toEqual(previousSums);
  };
  let next = 3, uploads = 0, publications = 0, fail = true;
  const api: PublicationAPI = {
    async tag(v) { return tags.get(v) ?? null; },
    async createTag(v, s) { mutations.push({ operation: "createTag", version: v }); tags.set(v, s); },
    async release(v) { return releases.get(v) ?? null; },
    async createDraft(v, s, body, prerelease) {
      mutations.push({ operation: "createDraft", version: v });
      expect(s).toBe(sha); expect(body).toBe(releaseNotes(notes, version, sha)); expect(prerelease).toBe(true);
      const release = { id: 2, tag_name: v, name: v, body, draft: true, prerelease, assets: [] };
      releases.set(v, release);
      return release;
    },
    async upload(r, name, bytes) {
      mutations.push({ operation: "upload", version: r.tag_name });
      if (fail && uploads === 1) { fail = false; throw new Error("transient"); }
      uploads++; const id = next++; data.set(id, bytes); r.assets.push({ id, name });
    },
    async download(asset) { return data.get(asset.id)!; },
    async publish(r) { mutations.push({ operation: "publish", version: r.tag_name }); publications++; r.draft = false; },
  };
  await expect(publishVault(api, version, sha, notes, zip, sums)).rejects.toThrow("transient");
  const release = releases.get(version)!;
  expect(release.draft).toBe(true);
  expect(tags.get(version)).toBe(sha);
  expectPreviousUntouched();
  await publishVault(api, version, sha, notes, zip, sums);
  expect(release.assets.map(a => a.name).sort()).toEqual(["SHA256SUMS", `tustaruma-${version}.zip`].sort());
  expectPreviousUntouched();
  expect(publications).toBe(1);
  const mutationCount = mutations.length;
  await publishVault(api, version, sha, notes, zip, sums);
  expect(mutations).toHaveLength(mutationCount);
  expectPreviousUntouched();
  data.set(release.assets[0].id, new TextEncoder().encode("wrong"));
  await expect(publishVault(api, version, sha, notes, zip, sums)).rejects.toThrow("Conflicting release asset");
  tags.set(version, previousSha);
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
