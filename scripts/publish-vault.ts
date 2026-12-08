import { createHash } from "node:crypto";
import { validVersion } from "./release-marker";

type Asset = { id: number; name: string };
type Release = { id: number; tag_name: string; name: string; body: string; draft: boolean; prerelease: boolean; assets: Asset[] };
export interface PublicationAPI {
  tag(version: string): Promise<string | null>;
  createTag(version: string, sha: string): Promise<void>;
  release(version: string): Promise<Release | null>;
  createDraft(version: string, sha: string, body: string, prerelease: boolean): Promise<Release>;
  upload(release: Release, name: string, bytes: Uint8Array): Promise<void>;
  download(asset: Asset): Promise<Uint8Array>;
  publish(release: Release): Promise<void>;
}
const hash = (b: Uint8Array) => createHash("sha256").update(b).digest("hex");
export function releaseNotes(notes: string, version: string, sha: string): string {
  return `${notes.trimEnd()}\n\n---\n\nSource commit: \`${sha}\`\n\nDownload \`tustaruma-${version}.zip\`; extract its single \`tustaruma-${version}/\` folder, or upload the ZIP to your assistant. The optional SHA256SUMS checks the ZIP.\n`;
}

export async function publishVault(api: PublicationAPI, version: string, sha: string, notes: string, zip: Uint8Array, sums: Uint8Array): Promise<void> {
  if (!validVersion(version) || !/^[0-9a-f]{40}$/.test(sha) || !notes.trim()) throw new Error("Invalid release identity.");
  const assets = new Map([[`tustaruma-${version}.zip`, zip], ["SHA256SUMS", sums]]);
  if (new TextDecoder().decode(sums) !== `${hash(zip)}  tustaruma-${version}.zip\n`) throw new Error("Local checksum mismatch.");
  const body = releaseNotes(notes, version, sha), prerelease = version.includes("-");
  const tag = await api.tag(version);
  if (tag && tag !== sha) throw new Error("Conflicting release tag.");
  let release = await api.release(version);
  if (release && (!tag || release.tag_name !== version || release.name !== version || release.body !== body || release.prerelease !== prerelease)) throw new Error("Conflicting release identity.");
  if (!tag) await api.createTag(version, sha);
  if (!release) release = await api.createDraft(version, sha, body, prerelease);
  const seen = new Set<string>();
  for (const asset of release.assets) {
    const expected = assets.get(asset.name);
    if (!expected || seen.has(asset.name) || hash(await api.download(asset)) !== hash(expected)) throw new Error("Conflicting release asset: " + asset.name);
    seen.add(asset.name);
  }
  if (!release.draft) {
    if (seen.size !== assets.size) throw new Error("Published release is incomplete; refusing mutation.");
    return;
  }
  for (const [name, bytes] of assets) if (!seen.has(name)) await api.upload(release, name, bytes);
  const refreshed = await api.release(version);
  if (!refreshed || !refreshed.draft || refreshed.tag_name !== version || refreshed.name !== version || refreshed.body !== body || refreshed.prerelease !== prerelease || refreshed.assets.length !== assets.size) throw new Error("Draft changed during upload.");
  const verified = new Set<string>();
  for (const asset of refreshed.assets) {
    const expected = assets.get(asset.name);
    if (!expected || verified.has(asset.name) || hash(await api.download(asset)) !== hash(expected)) throw new Error("Uploaded asset verification failed: " + asset.name);
    verified.add(asset.name);
  }
  if (await api.tag(version) !== sha) throw new Error("Release tag changed before publication.");
  await api.publish(refreshed);
}
