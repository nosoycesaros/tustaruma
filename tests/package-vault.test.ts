import { expect, test } from "bun:test";
import { execFileSync } from "node:child_process";
import { cpSync, mkdtempSync, mkdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join, resolve } from "node:path";
import { unzipSync, strFromU8 } from "fflate";
import { packageVault } from "../scripts/package-vault";
import { createHash } from "node:crypto";

test("archive includes mapped hidden payload and reproducible self-excluding manifest", () => {
  const root = mkdtempSync(join(tmpdir(), "archive-test-"));
  const git = (...args: string[]) => execFileSync("git", args, { cwd: root, encoding: "utf8", stdio: ["ignore", "pipe", "pipe"] }).trim();
  const put = (p: string, value: string) => { const path = join(root, "template", p); mkdirSync(dirname(path), { recursive: true }); writeFileSync(path, value); };
  try {
    git("init", "-q");
    git("config", "user.email", "test@example.invalid");
    git("config", "user.name", "Test");
    cpSync(resolve(import.meta.dir, "../template"), join(root, "template"), { recursive: true });
    cpSync(resolve(import.meta.dir, "../LICENSE"), join(root, "LICENSE"));
    put(".hidden/file", "hidden");
    git("add", "-f", "template", "LICENSE");
    git("commit", "-qm", "seed");
    const first = packageVault(root, "v0.1.0-beta.1", join(root, "out1"));
    const second = packageVault(root, "v0.1.0-beta.1", join(root, "out2"));
    const zip = readFileSync(first.zip);
    expect(zip.equals(readFileSync(second.zip))).toBe(true);
    const entries = unzipSync(zip);
    const wrapper = "tustaruma-v0.1.0-beta.1/";
    expect(strFromU8(entries[wrapper + ".hidden/file"])).toBe("hidden");
    expect(strFromU8(entries[wrapper + "AGENTS.md"])).toBe(readFileSync(join(root, "template/AGENTS.md.template"), "utf8"));
    expect(Object.keys(entries).every(p => p.startsWith(wrapper) && !p.includes("template/"))).toBe(true);
    const manifest = JSON.parse(strFromU8(entries[wrapper + ".tustaruma-release.json"]));
    expect(manifest.version).toBe("v0.1.0-beta.1");
    expect(manifest.source).toBe(git("rev-parse", "HEAD"));
    expect(manifest.files.some((f: { path: string }) => f.path === ".tustaruma-release.json")).toBe(false);
    expect(manifest.files.find((f: { path: string }) => f.path === ".hidden/file").size).toBe(6);
    expect(manifest.files.map((f: { path: string }) => f.path)).toContain("workstations/communications/AGENTS.md");
    for (const record of manifest.files) {
      const bytes = entries[wrapper + record.path];
      expect(bytes.length).toBe(record.size);
      expect(createHash("sha256").update(bytes).digest("hex")).toBe(record.sha256);
    }
    expect(readFileSync(first.checksum, "utf8")).toBe(`${createHash("sha256").update(zip).digest("hex")}  tustaruma-v0.1.0-beta.1.zip\n`);
  } finally {
    rmSync(root, { recursive: true, force: true });
  }
});
