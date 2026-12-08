import { expect, test } from "bun:test";
import { readFileSync } from "node:fs";
import { resolve } from "node:path";

test("workflow limits publication to origin main pushes and pins actions", () => {
  const workflow = readFileSync(resolve(import.meta.dir, "../.github/workflows/release-template.yml"), "utf8");
  expect(workflow).toContain("pull_request:");
  expect(workflow).toContain("branches: [main]");
  expect(workflow).not.toContain("pull_request_target");
  expect(workflow).toContain("contents: read");
  expect(workflow).toContain("github.event_name == 'push' && github.ref == 'refs/heads/main' && github.repository == 'nosoycesaros/tustaruma' && needs.validate.outputs.version != ''");
  expect(workflow).toContain("group: vault-release-${{ needs.validate.outputs.version }}");
  expect(workflow).toContain("cancel-in-progress: false");
  expect(workflow.match(/contents: write/g)).toHaveLength(1);
  for (const action of workflow.matchAll(/uses:\s+([^\s]+)/g)) expect(action[1]).toMatch(/@[0-9a-f]{40}$/);
});
