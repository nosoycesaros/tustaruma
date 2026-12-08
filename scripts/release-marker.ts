import { execFileSync } from "node:child_process";

const semver = /^v(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(?:-((?:0|[1-9]\d*|\d*[A-Za-z-][0-9A-Za-z-]*)(?:\.(?:0|[1-9]\d*|\d*[A-Za-z-][0-9A-Za-z-]*))*))?$/;

export function validVersion(version: string): boolean {
  return semver.test(version);
}

function git(cwd: string, ...args: string[]): string {
  return execFileSync("git", args, { cwd, encoding: "utf8", stdio: ["ignore", "pipe", "pipe"] });
}

export function detectMarker(cwd: string, before: string, after: string): { version: string; notes: string } | null {
  if (!/^[0-9a-f]{40}$/.test(before) || !/^[0-9a-f]{40}$/.test(after) || /^0+$/.test(before) || /^0+$/.test(after)) {
    throw new Error("A complete nonzero before/after commit range is required.");
  }
  try {
    git(cwd, "cat-file", "-e", `${before}^{commit}`);
    git(cwd, "cat-file", "-e", `${after}^{commit}`);
    git(cwd, "merge-base", "--is-ancestor", before, after);
  } catch {
    throw new Error("Release range is unavailable or not fast-forward; fetch complete history and inspect the push.");
  }
  const entries = git(cwd, "diff", "--name-status", "-z", "--find-renames", before, after).split("\0");
  const added: string[] = [];
  let removedMarker = false;
  const marker = (path: string) => /^releases\/[^/]+\.md$/.test(path);
  for (let i = 0; i < entries.length && entries[i];) {
    const status = entries[i++];
    const path = entries[i++];
    if (status.startsWith("R") || status.startsWith("C")) {
      if (status.startsWith("R") && marker(path)) removedMarker = true;
      i++;
    } else if (status === "A" && marker(path)) added.push(path);
    else if (status === "D" && marker(path)) removedMarker = true;
  }
  if (added.length && removedMarker) throw new Error("Cannot add a release marker while removing or renaming an existing marker; split these changes into separate pushes.");
  if (added.length > 1) throw new Error("Add at most one release marker per push.");
  if (!added.length) return null;
  const version = added[0].slice("releases/".length, -".md".length);
  if (!validVersion(version)) throw new Error(`Invalid release version: ${version}`);
  const notes = git(cwd, "show", `${after}:${added[0]}`);
  if (!notes.trim()) throw new Error(`Release notes are empty: ${added[0]}`);
  return { version, notes };
}

if (import.meta.main) {
  try {
    const [before, after] = process.argv.slice(2);
    console.log(JSON.stringify(detectMarker(process.cwd(), before ?? "", after ?? "")));
  } catch (error) {
    console.error(error instanceof Error ? error.message : error);
    process.exitCode = 1;
  }
}
