import { expect, test } from "bun:test";
import { readFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";

const template = join(import.meta.dir, "..", "template");
const read = (path: string) => readFileSync(join(template, path), "utf8");

test("the optional drafts seed ships with an empty register", () => {
  const seed = read("drafts/README.md");
  expect(seed.split("\n").filter((line) => line.startsWith("|"))).toEqual([
    "| Draft | Status | Target | Lands in |",
    "| --- | --- | --- | --- |",
  ]);
  for (const state of ["in-review", "landed", "dropped"]) {
    expect(seed).toContain(`\`${state}\``);
  }
});

test("the vault entry points route to the shipped drafts register", () => {
  const register = join(template, "drafts/README.md");
  for (const path of ["AGENTS.md.template", "README.md", "GUIDE.md", "wiki/SCHEMA.md"]) {
    const links = [...read(path).matchAll(/\]\(([^)]+)\)/g)].map(([, target]) =>
      resolve(template, dirname(path), target),
    );
    expect(links).toContain(register);
  }
});
