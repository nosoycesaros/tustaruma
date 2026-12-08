import { execFileSync } from "node:child_process";
import { lstatSync, readFileSync, mkdirSync, writeFileSync } from "node:fs";
import { join, dirname } from "node:path";

const renames: Record<string, string> = {
  "AGENTS.md.template": "AGENTS.md",
  "CLAUDE.md.template": "CLAUDE.md",
  "workstations/communications/AGENTS.md.template": "workstations/communications/AGENTS.md",
};
export const manifestPath = ".tustaruma-release.json";

export function safePath(path: string): boolean {
  return !!path && !path.startsWith("/") && !path.includes("\\") &&
    !/^[A-Za-z]:/.test(path) && path.split("/").every(p => p !== "" && p !== "." && p !== "..");
}

export function inventory(root: string): Map<string, Uint8Array> {
  const git = (...args: string[]) => execFileSync("git", args, { cwd: root, encoding: "utf8" });
  if (git("status", "--porcelain=v1", "--untracked-files=all", "--", "template/").trim()) {
    throw new Error("Payload has modified or untracked files; package a clean checkout.");
  }
  const entries = git("ls-files", "-s", "-z", "--", "template/").split("\0").filter(Boolean);
  const result = new Map<string, Uint8Array>();
  const sources = new Set<string>();
  for (const entry of entries) {
    const match = /^(100644|100755) [0-9a-f]+ 0\ttemplate\/([\s\S]+)$/.exec(entry);
    if (!match) throw new Error("Unsupported tracked payload entry: " + entry);
    const source = match[2];
    if (!safePath(source)) throw new Error("Unsafe payload path: " + source);
    const target = renames[source] ?? source;
    if (target === manifestPath || result.has(target)) throw new Error("Payload output collision: " + target);
    const file = join(root, "template", source);
    if (!lstatSync(file).isFile()) throw new Error("Unsupported payload file: " + source);
    result.set(target, readFileSync(file));
    sources.add(source);
  }
  for (const source of Object.keys(renames)) {
    if (!sources.has(source)) throw new Error("Missing required instruction source: " + source);
  }
  return new Map([...result].sort(([a], [b]) => a < b ? -1 : a > b ? 1 : 0));
}

export function stage(files: Map<string, Uint8Array>, destination: string): void {
  mkdirSync(destination);
  for (const [path, bytes] of files) {
    mkdirSync(dirname(join(destination, path)), { recursive: true });
    writeFileSync(join(destination, path), bytes, { flag: "wx" });
  }
}
