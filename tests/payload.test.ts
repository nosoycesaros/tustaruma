import { test, expect } from "bun:test";
import { execFileSync } from "node:child_process";
import { mkdtempSync, mkdirSync, writeFileSync, readFileSync, rmSync, symlinkSync, unlinkSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { inventory, safePath, stage } from "../scripts/payload";

test("safe archive paths reject traversal, platform paths and ambiguous separators", () => {
  for (const p of ["", "../x", "/x", "C:/x", "a\\b", "a//b", "a/./b", "a/../b"]) expect(safePath(p)).toBe(false);
  expect(safePath(".agents/skills/SKILL.md")).toBe(true);
});

test("inventory and staging preserve mapped bytes and reject dirty or conflicting payloads", () => {
  const root = mkdtempSync(join(tmpdir(), "payload-test-"));
  const git = (...args: string[]) => execFileSync("git", args, { cwd: root, encoding: "utf8", stdio: ["ignore", "pipe", "pipe"] });
  const put = (p: string, value: string) => { const path = join(root, "template", p); mkdirSync(join(path, ".."), { recursive: true }); writeFileSync(path, value); };
  try {
    git("init", "-q");
    git("config", "user.email", "test@example.invalid");
    git("config", "user.name", "Test");
    put("AGENTS.md.template", "rules");
    put("CLAUDE.md.template", "pointer");
    put("workstations/communications/AGENTS.md.template", "scope");
    put(".hidden/file", "hidden");
    git("add", "template");
    git("commit", "-qm", "seed");
    const files = inventory(root);
    expect([...files.keys()]).toContain(".hidden/file");
    expect(files.has("AGENTS.md.template")).toBe(false);
    const output = join(root, "stage");
    stage(files, output);
    expect(readFileSync(join(output, "AGENTS.md"), "utf8")).toBe("rules");
    expect(readFileSync(join(root, "template/AGENTS.md.template"), "utf8")).toBe("rules");
    expect(() => stage(files, output)).toThrow();
    unlinkSync(join(root, "template/CLAUDE.md.template"));
    expect(() => inventory(root)).toThrow();
    put("CLAUDE.md.template", "pointer");
    put(".tustaruma-release.json", "reserved");
    git("add", "template/.tustaruma-release.json");
    git("commit", "-qm", "reserved metadata");
    expect(() => inventory(root)).toThrow("collision");
    unlinkSync(join(root, "template/.tustaruma-release.json"));
    git("add", "-A");
    git("commit", "-qm", "remove metadata");
    put("AGENTS.md", "collision");
    expect(() => inventory(root)).toThrow("modified or untracked");
    git("add", "template/AGENTS.md");
    git("commit", "-qm", "collision");
    expect(() => inventory(root)).toThrow("collision");
    unlinkSync(join(root, "template/AGENTS.md"));
    git("add", "-A");
    git("commit", "-qm", "remove collision");
    symlinkSync("AGENTS.md.template", join(root, "template/link"));
    git("add", "template/link");
    git("commit", "-qm", "symlink");
    expect(() => inventory(root)).toThrow("Unsupported");
  } finally {
    rmSync(root, { recursive: true, force: true });
  }
});
