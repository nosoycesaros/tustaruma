import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { mkdtempSync, readFileSync, rmSync, writeFileSync, mkdirSync, existsSync, realpathSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, resolve, dirname, relative, isAbsolute } from "node:path";
import { zipSync } from "fflate";
import { inventory, manifestPath, stage } from "./payload";
import { validVersion } from "./release-marker";
import { verifyVault } from "./verify-vault";

const repository = "https://github.com/nosoycesaros/tustaruma";
const hash = (bytes: Uint8Array) => createHash("sha256").update(bytes).digest("hex");

export function packageVault(root: string, version: string, output: string): { zip: string; checksum: string } {
  if (!validVersion(version)) throw new Error("Invalid release version.");
  let ancestor = resolve(output);
  while (!existsSync(ancestor)) ancestor = dirname(ancestor);
  const actualOutput = resolve(realpathSync(ancestor), relative(ancestor, resolve(output)));
  const payload = realpathSync(join(root, "template"));
  const fromPayload = relative(payload, actualOutput);
  if (!fromPayload || (!fromPayload.startsWith("..") && !isAbsolute(fromPayload))) throw new Error("Output must be outside the source payload.");
  const source = execFileSync("git", ["rev-parse", "HEAD"], { cwd: root, encoding: "utf8" }).trim();
  if (!/^[0-9a-f]{40}$/.test(source)) throw new Error("Expected full source SHA.");
  const files = inventory(root);
  const temp = mkdtempSync(join(tmpdir(), "tustaruma-release-"));
  try {
    const staged = join(temp, "vault");
    stage(files, staged);
    const records = [...files].map(([path, bytes]) => ({ path, size: bytes.length, sha256: hash(bytes) }));
    const manifest = JSON.stringify({ schemaVersion: 1, repository, version, source, files: records }, null, 2) + "\n";
    const folder = `tustaruma-${version}`;
    const entries: Record<string, [Uint8Array, { mtime: Date; os: number; attrs: number }]> = {};
    for (const [path] of files) entries[`${folder}/${path}`] = [readFileSync(join(staged, path)), { mtime: new Date(1980, 0, 1), os: 3, attrs: 0o100644 << 16 }];
    entries[`${folder}/${manifestPath}`] = [new TextEncoder().encode(manifest), { mtime: new Date(1980, 0, 1), os: 3, attrs: 0o100644 << 16 }];
    const archive = zipSync(Object.fromEntries(Object.entries(entries).sort(([a], [b]) => a < b ? -1 : a > b ? 1 : 0)), { level: 6 });
    verifyVault(root, version, archive);
    mkdirSync(output, { recursive: true });
    const zip = join(output, `${folder}.zip`);
    const checksum = join(output, "SHA256SUMS");
    writeFileSync(zip, archive, { flag: "wx" });
    writeFileSync(checksum, `${hash(archive)}  ${folder}.zip\n`, { flag: "wx" });
    return { zip, checksum };
  } finally {
    rmSync(temp, { recursive: true, force: true });
  }
}

if (import.meta.main) {
  try {
    const [version, output] = process.argv.slice(2);
    if (!version || !output) throw new Error("Usage: bun package-vault.ts <version> <output-directory>");
    const root = resolve(import.meta.dir, "..");
    console.log(JSON.stringify(packageVault(root, version, resolve(output))));
  } catch (error) {
    console.error(error instanceof Error ? error.message : error);
    process.exitCode = 1;
  }
}
