import { expect, test } from "bun:test";
import { execFileSync } from "node:child_process";
import { cpSync, mkdtempSync, readFileSync, rmSync, writeFileSync, unlinkSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
import { strToU8, unzipSync, zipSync } from "fflate";
import { packageVault } from "../scripts/package-vault";
import { inspectZip, verifyVault } from "../scripts/verify-vault";

test("independently rejects altered inventories, bytes and unsafe members", () => {
  const root = mkdtempSync(join(tmpdir(), "verify-test-"));
  const git = (...args: string[]) => execFileSync("git", args, { cwd: root, encoding: "utf8", stdio: ["ignore", "pipe", "pipe"] });
  try {
    cpSync(resolve(import.meta.dir, "../template"), join(root, "template"), { recursive: true });
    cpSync(resolve(import.meta.dir, "../LICENSE"), join(root, "LICENSE"));
    git("init", "-q");
    git("config", "user.email", "test@example.invalid");
    git("config", "user.name", "Test");
    git("add", "-f", "template", "LICENSE");
    git("commit", "-qm", "seed");
    const version = "v0.1.0-beta.1", folder = `tustaruma-${version}`;
    const archive = readFileSync(packageVault(root, version, join(root, "out")).zip);
    expect(() => verifyVault(root, version, archive)).not.toThrow();
    const files = unzipSync(archive);
    delete files[`${folder}/AGENTS.md`];
    expect(() => verifyVault(root, version, zipSync(files))).toThrow();
    files[`${folder}/AGENTS.md`] = strToU8("altered");
    expect(() => verifyVault(root, version, zipSync(files))).toThrow();
    files[`${folder}/extra`] = strToU8("extra");
    expect(() => verifyVault(root, version, zipSync(files))).toThrow();
    expect(() => inspectZip(zipSync({ "../escape": strToU8("x") }), folder)).toThrow();
    expect(() => inspectZip(zipSync({ "other/file": strToU8("x") }), folder)).toThrow();
    const symlink = zipSync({ [`${folder}/link`]: [strToU8("target"), { os: 3, attrs: 0o120777 << 16 }] });
    expect(() => inspectZip(symlink, folder)).toThrow();
    const duplicate = Buffer.from(zipSync({ [`${folder}/aaa`]: strToU8("1"), [`${folder}/bbb`]: strToU8("2") }));
    const from = Buffer.from(`${folder}/bbb`), to = Buffer.from(`${folder}/aaa`);
    for (let at = duplicate.indexOf(from); at !== -1; at = duplicate.indexOf(from, at + to.length)) to.copy(duplicate, at);
    expect(() => inspectZip(duplicate, folder)).toThrow("duplicate");
    writeFileSync(join(root, "template/AGENTS.md.template"), "dirty");
    expect(() => verifyVault(root, version, archive)).toThrow();
    writeFileSync(join(root, "template/AGENTS.md.template"), "missing routing");
    git("add", "template/AGENTS.md.template");
    git("commit", "-qm", "break routing");
    expect(() => packageVault(root, version, join(root, "out2"))).toThrow("routing");
    cpSync(resolve(import.meta.dir, "../template/AGENTS.md.template"), join(root, "template/AGENTS.md.template"));
    unlinkSync(join(root, "template/resources/personal-rules.md"));
    git("add", "-A");
    git("commit", "-qm", "omit bundled dependency");
    expect(() => packageVault(root, version, join(root, "out3"))).toThrow("Missing required bundled file");
  } finally {
    rmSync(root, { recursive: true, force: true });
  }
});
