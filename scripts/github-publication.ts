import { readFileSync } from "node:fs";
import { join } from "node:path";
import { publishVault, type PublicationAPI } from "./publish-vault";

type Asset = { id: number; name: string };
type Release = { id: number; tag_name: string; name: string; body: string; draft: boolean; prerelease: boolean; assets: Asset[] };

function github(token: string): PublicationAPI {
  const base = "https://api.github.com/repos/nosoycesaros/tustaruma";
  async function request(path: string, init: RequestInit = {}, accept = "application/vnd.github+json"): Promise<Response> {
    const response = await fetch(base + path, { ...init, headers: { Authorization: `Bearer ${token}`, Accept: accept, "X-GitHub-Api-Version": "2022-11-28", ...init.headers } });
    if (!response.ok && response.status !== 404) throw new Error(`GitHub ${init.method ?? "GET"} ${path}: ${response.status}`);
    return response;
  }
  const json = (body: object): RequestInit => ({ method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
  return {
    async tag(version) {
      const response = await request(`/git/ref/tags/${encodeURIComponent(version)}`);
      if (response.status === 404) return null;
      let object = (await response.json()).object as { type: string; sha: string };
      for (let i = 0; object.type === "tag" && i < 10; i++) {
        const tagged = await request(`/git/tags/${object.sha}`);
        if (tagged.status === 404) throw new Error("Tag object not found.");
        object = (await tagged.json()).object;
      }
      if (object.type !== "commit") throw new Error("Tag does not resolve to a commit.");
      return object.sha;
    },
    async createTag(version, sha) {
      const response = await request("/git/refs", json({ ref: `refs/tags/${version}`, sha }));
      if (response.status === 404) throw new Error("Unable to create tag.");
    },
    async release(version) {
      for (let page = 1; ; page++) {
        const response = await request(`/releases?per_page=100&page=${page}`);
        if (response.status === 404) throw new Error("Cannot list releases.");
        const list = await response.json() as Release[];
        const found = list.filter(r => r.tag_name === version);
        if (found.length > 1) throw new Error("Duplicate release identity.");
        if (found.length) return found[0];
        if (list.length < 100) return null;
      }
    },
    async createDraft(version, sha, body, prerelease) {
      const response = await request("/releases", json({ tag_name: version, target_commitish: sha, name: version, body, draft: true, prerelease }));
      if (response.status === 404) throw new Error("Unable to create draft.");
      return await response.json() as Release;
    },
    async upload(release, name, bytes) {
      const response = await fetch(`https://uploads.github.com/repos/nosoycesaros/tustaruma/releases/${release.id}/assets?name=${encodeURIComponent(name)}`, {
        method: "POST", headers: { Authorization: `Bearer ${token}`, Accept: "application/vnd.github+json", "Content-Type": "application/octet-stream", "X-GitHub-Api-Version": "2022-11-28" }, body: bytes,
      });
      if (!response.ok) throw new Error(`Asset upload failed: ${response.status}`);
    },
    async download(asset) {
      const response = await request(`/releases/assets/${asset.id}`, {}, "application/octet-stream");
      if (response.status === 404) throw new Error("Release asset not found.");
      return new Uint8Array(await response.arrayBuffer());
    },
    async publish(release) {
      const response = await request(`/releases/${release.id}`, { ...json({ draft: false }), method: "PATCH" });
      if (response.status === 404) throw new Error("Draft not found.");
    },
  };
}

if (import.meta.main) {
  try {
    const [version, sha, notesFile, assetDirectory] = process.argv.slice(2);
    if (process.env.GITHUB_EVENT_NAME !== "push" || process.env.GITHUB_REF !== "refs/heads/main" ||
        process.env.GITHUB_REPOSITORY !== "nosoycesaros/tustaruma" || process.env.GITHUB_SHA !== sha ||
        !process.env.GITHUB_TOKEN || !version || !notesFile || !assetDirectory) throw new Error("Untrusted publication event or missing input.");
    await publishVault(github(process.env.GITHUB_TOKEN), version, sha, readFileSync(notesFile, "utf8"),
      readFileSync(join(assetDirectory, `tustaruma-${version}.zip`)), readFileSync(join(assetDirectory, "SHA256SUMS")));
  } catch (error) {
    console.error(error instanceof Error ? error.message : error);
    process.exitCode = 1;
  }
}
