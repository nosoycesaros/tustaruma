import { test, expect } from "bun:test";
import { execFileSync } from "node:child_process";
import { mkdtempSync, writeFileSync, mkdirSync, rmSync, renameSync, unlinkSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { detectMarker, validVersion } from "../scripts/release-marker";

test("validates SemVer without build metadata or numeric leading zeroes", () => {
  for (const v of ["v0.1.0", "v0.1.0-beta.1", "v1.2.3-rc.01a"]) expect(validVersion(v)).toBe(true);
  for (const v of ["1.0.0", "v01.0.0", "v1.0.0-01", "v1.0.0+build", "v1.0"]) expect(validVersion(v)).toBe(false);
});

test("detects only genuinely added markers across a complete push range", () => {
  const dir = mkdtempSync(join(tmpdir(), "marker-test-"));
  const git = (...args: string[]) => execFileSync("git", args, { cwd: dir, encoding: "utf8", stdio: ["ignore", "pipe", "pipe"] }).trim();
  const commit = () => { git("add", "-A"); git("commit", "-qm", "test"); return git("rev-parse", "HEAD"); };
  try {
    git("init", "-q");
    git("config", "user.email", "test@example.invalid");
    git("config", "user.name", "Test");
    mkdirSync(join(dir, "releases"));
    writeFileSync(join(dir, "releases/v0.1.0.md"), "old notes\n");
    let before = commit();
    writeFileSync(join(dir, "template.txt"), "ordinary edit");
    let after = commit();
    expect(detectMarker(dir, before, after)).toBeNull();
    before = after;
    writeFileSync(join(dir, "releases/v0.1.0.md"), "edited old notes\n");
    after = commit();
    expect(detectMarker(dir, before, after)).toBeNull();
    before = after;
    renameSync(join(dir, "releases/v0.1.0.md"), join(dir, "releases/v0.2.0.md"));
    after = commit();
    expect(detectMarker(dir, before, after)).toBeNull();
    before = after;
    unlinkSync(join(dir, "releases/v0.2.0.md"));
    after = commit();
    expect(detectMarker(dir, before, after)).toBeNull();
    before = after;
    writeFileSync(join(dir, "releases/v0.3.0-beta.1.md"), "release notes\n");
    commit();
    writeFileSync(join(dir, "template.txt"), "final state");
    after = commit();
    expect(detectMarker(dir, before, after)).toEqual({ version: "v0.3.0-beta.1", notes: "release notes\n" });
    expect(() => detectMarker(dir, "0".repeat(40), after)).toThrow();
    expect(() => detectMarker(dir, "f".repeat(40), after)).toThrow();
    before = after;
    writeFileSync(join(dir, "releases/invalid.md"), "notes");
    after = commit();
    expect(() => detectMarker(dir, before, after)).toThrow("Invalid release version");
    before = after;
    writeFileSync(join(dir, "releases/v0.4.0.md"), "  \n");
    after = commit();
    expect(() => detectMarker(dir, before, after)).toThrow("empty");
    before = after;
    writeFileSync(join(dir, "releases/v0.5.0.md"), "one");
    writeFileSync(join(dir, "releases/v0.6.0.md"), "two");
    after = commit();
    expect(() => detectMarker(dir, before, after)).toThrow("at most one");
    before = after;
    unlinkSync(join(dir, "releases/v0.5.0.md"));
    writeFileSync(join(dir, "releases/v0.7.0.md"), "entirely rewritten notes");
    after = commit();
    expect(() => detectMarker(dir, before, after)).toThrow("split these changes");
    before = after;
    renameSync(join(dir, "releases/v0.6.0.md"), join(dir, "releases/v0.8.0.md"));
    writeFileSync(join(dir, "releases/v0.9.0.md"), "new release");
    after = commit();
    expect(() => detectMarker(dir, before, after)).toThrow("split these changes");
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});
