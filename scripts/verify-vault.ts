import { createHash } from "node:crypto";
import { execFileSync } from "node:child_process";
import { mkdtempSync, mkdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join } from "node:path";
import { strFromU8, unzipSync } from "fflate";
import { inventory, manifestPath, safePath } from "./payload";

const skills = ["tustaruma-draft-communication", "tustaruma-meeting-notes-ingest", "tustaruma-onboarding", "tustaruma-scaffold", "tustaruma-workspace", "tustaruma-session-audit", "tustaruma-wiki-refresh"];
const sha256 = (b: Uint8Array) => createHash("sha256").update(b).digest("hex");

// Inspect central and local headers before allowing the decompressor to see data.
export function inspectZip(bytes: Uint8Array, folder: string): string[] {
  const b = Buffer.from(bytes);
  let eocd = -1;
  for (let i = b.length - 22; i >= Math.max(0, b.length - 65557); i--) {
    if (b.readUInt32LE(i) === 0x06054b50 && i + 22 + b.readUInt16LE(i + 20) === b.length) { eocd = i; break; }
  }
  if (eocd < 0 || b.readUInt16LE(eocd + 4) !== 0 || b.readUInt16LE(eocd + 6) !== 0) throw new Error("Invalid ZIP directory.");
  const count = b.readUInt16LE(eocd + 10);
  if (count === 0xffff || count !== b.readUInt16LE(eocd + 8)) throw new Error("Unsupported ZIP directory.");
  let at = b.readUInt32LE(eocd + 16);
  const end = at + b.readUInt32LE(eocd + 12);
  if (end !== eocd) throw new Error("Invalid ZIP directory bounds.");
  const names = new Set<string>();
  const decoder = new TextDecoder("utf-8", { fatal: true });
  for (let n = 0; n < count; n++) {
    if (at + 46 > end || b.readUInt32LE(at) !== 0x02014b50) throw new Error("Invalid ZIP member.");
    const flags = b.readUInt16LE(at + 8), method = b.readUInt16LE(at + 10);
    const len = b.readUInt16LE(at + 28), extra = b.readUInt16LE(at + 30), comment = b.readUInt16LE(at + 32);
    const local = b.readUInt32LE(at + 42), attributes = b.readUInt32LE(at + 38), mode = attributes >>> 16;
    if (at + 46 + len + extra + comment > end || flags & 1 || ![0, 8].includes(method)) throw new Error("Unsupported ZIP member.");
    const nameBytes = b.subarray(at + 46, at + 46 + len);
    const name = decoder.decode(nameBytes);
    if (!safePath(name) || !name.startsWith(folder + "/") || names.has(name)) throw new Error("Unsafe or duplicate ZIP path: " + name);
    if ((attributes & 0x10) || ((mode & 0xf000) !== 0 && (mode & 0xf000) !== 0x8000)) throw new Error("Non-regular ZIP entry: " + name);
    if (local + 30 > at || b.readUInt32LE(local) !== 0x04034b50) throw new Error("Invalid ZIP local header.");
    const localLength = b.readUInt16LE(local + 26), localExtra = b.readUInt16LE(local + 28);
    if (local + 30 + localLength + localExtra + b.readUInt32LE(at + 20) > b.readUInt32LE(eocd + 16) ||
        !b.subarray(local + 30, local + 30 + localLength).equals(nameBytes) ||
        b.readUInt16LE(local + 6) !== flags || b.readUInt16LE(local + 8) !== method) throw new Error("Inconsistent ZIP local header.");
    names.add(name);
    at += 46 + len + extra + comment;
  }
  if (at !== end) throw new Error("Unexpected ZIP directory content.");
  return [...names];
}

export function verifyVault(root: string, version: string, archive: Uint8Array): void {
  const expected = inventory(root);
  const folder = `tustaruma-${version}`;
  const names = inspectZip(archive, folder);
  const extracted = unzipSync(archive);
  const requiredNames = [...expected.keys(), manifestPath].map(p => `${folder}/${p}`).sort();
  if (JSON.stringify(names.sort()) !== JSON.stringify(requiredNames) || JSON.stringify(Object.keys(extracted).sort()) !== JSON.stringify(requiredNames)) throw new Error("Archive inventory mismatch.");
  const manifest = JSON.parse(strFromU8(extracted[`${folder}/${manifestPath}`]));
  const source = execFileSync("git", ["rev-parse", "HEAD"], { cwd: root, encoding: "utf8" }).trim();
  if (manifest.schemaVersion !== 1 || manifest.repository !== "https://github.com/nosoycesaros/tustaruma" || manifest.version !== version || manifest.source !== source || !Array.isArray(manifest.files)) throw new Error("Invalid release manifest.");
  const records = [...expected].map(([path, bytes]) => ({ path, size: bytes.length, sha256: sha256(bytes) }));
  if (JSON.stringify(manifest.files) !== JSON.stringify(records)) throw new Error("Manifest inventory mismatch.");
  const temp = mkdtempSync(join(tmpdir(), "tustaruma-verify-"));
  try {
    for (const [path, bytes] of expected) {
      const actual = extracted[`${folder}/${path}`];
      if (!Buffer.from(actual).equals(Buffer.from(bytes))) throw new Error("Payload bytes mismatch: " + path);
      const dest = join(temp, path);
      mkdirSync(dirname(dest), { recursive: true });
      writeFileSync(dest, actual, { flag: "wx" });
      if (!readFileSync(dest).equals(Buffer.from(bytes))) throw new Error("Extracted bytes mismatch: " + path);
    }
    const text = (path: string) => {
      const value = expected.get(path);
      if (!value) throw new Error("Missing required bundled file: " + path);
      return strFromU8(value);
    };
    for (const name of skills) {
      const content = text(`.agents/skills/${name}/SKILL.md`);
      if (!content.startsWith("---\n") || !content.includes(`\nname: ${name}\n`) || !content.includes("\ndescription:")) throw new Error("Invalid skill frontmatter: " + name);
      if (!text(`_setup/plugin/skills/${name}/SKILL.md`).includes(`.agents/skills/${name}/SKILL.md`)) throw new Error("Broken adapter: " + name);
    }
    for (const path of ["resources/personal-rules.md", "resources/me.md", "resources/voice-principles.md", "resources/ways-of-working.md", "resources/setup-state.md", "wiki/SCHEMA.md", "wiki/index.md", "wiki/log.md", "wiki/role/priorities.md", "wiki/role/responsibilities.md", "wiki/systems/systems-of-record.md", "wiki/projects/_template.md", "MEMORY.md", "workstations/communications/MEMORY.md", "workstations/communications/AGENTS.md", "workstations/communications/resources/styles.md", "workstations/communications/resources/templates.md", "_setup/plugin/.claude-plugin/plugin.json", "START-HERE.md", "GUIDE.md"]) text(path);
    const commands: Record<string, string> = { audit: "tustaruma-session-audit", draft: "tustaruma-draft-communication", ingest: "tustaruma-meeting-notes-ingest", "new-project": "tustaruma-scaffold", onboard: "tustaruma-onboarding", refresh: "tustaruma-wiki-refresh" };
    for (const [command, name] of Object.entries(commands)) {
      if (!text(`_setup/plugin/commands/${command}.md`).includes(`.agents/skills/${name}/SKILL.md`)) throw new Error("Broken command adapter: " + command);
    }
    if (!text("AGENTS.md").includes("resources/personal-rules.md") || !text("CLAUDE.md").includes("(AGENTS.md)")) throw new Error("Broken instruction routing.");
    if (!Buffer.from(expected.get("LICENSE") ?? []).equals(readFileSync(join(root, "LICENSE")))) throw new Error("License mismatch.");
  } finally {
    rmSync(temp, { recursive: true, force: true });
  }
}

if (import.meta.main) {
  try {
    const [version, path] = process.argv.slice(2);
    if (!version || !path) throw new Error("Usage: bun verify-vault.ts <version> <archive>");
    verifyVault(join(import.meta.dir, ".."), version, readFileSync(path));
    console.log("Archive verified.");
  } catch (error) {
    console.error(error instanceof Error ? error.message : error);
    process.exitCode = 1;
  }
}
