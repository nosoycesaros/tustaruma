# File ownership

The experimental updater uses explicit file ownership, not a guess based on whether a file still matches a blank template. The schema-2 `template-manifest.json` records a hash and one ownership category for every declared seed file.

| Owner | Examples | Initialization | Upgrade |
| --- | --- | --- | --- |
| `template` | `.agents/defaults/`, `.agents/skills/`, `wiki/SCHEMA.md`, wiki `_template.md` files, generic guides, optional plugin source and development tool | Seed | Update only when safe under baseline/local/incoming comparisons; customized files conflict |
| `user` | `resources/`, real wiki seed pages/index/log, `MEMORY.md` files, workstation resources, Obsidian settings | Seed once into an empty vault | Never replace, recreate or delete, even if still equal to the original seed or newly introduced by an upstream release |
| `integration` | Root `AGENTS.md`, `CLAUDE.md`, workstation `AGENTS.md` | Seed | Guarded three-way update; local customization plus a different upstream change requires review |

## Keep customization out of maintained defaults

Root `AGENTS.md` is a small integration entry point. `.agents/defaults/AGENTS.md` carries the maintained rules. Put owner-specific working rules in `resources/personal-rules.md`; identity and voice remain in their corresponding user-owned resources. The updater does not make agent instructions a technical security sandbox.

Page templates and `wiki/SCHEMA.md` are maintained defaults, but your copied project pages, priorities, source registry, indexes and history are personal knowledge. New user-owned seed files in a release are offered only to new initializations, not silently added to existing vaults. To adopt a new personal starting page, review and copy it manually after a private backup.

## Enforced boundaries

- A complete `ownership` mapping is required and validated; missing or invalid categories block the operation.
- Collision and history checks use Unicode-normalized, case-folded identities, while actual filenames and metadata retain their original spellings. Ambiguous aliases and spelling-only changes to known paths require a separate migration; they are not silently accepted as new files.
- Ownership cannot change for a known path through a normal upgrade. A removed path must not be reintroduced under a different owner. Such changes need a separately designed, reviewed migration, not `--keep-local`.
- A manifest hash is evidence of release consistency, not permission to overwrite user-owned content.
- Files outside the manifest are never upgrade payloads. Removed upstream files are retained locally and reported.
- `template` and `integration` are not force-managed: both still preserve local customization through conflict review.
- `.template/` holds private installation state, ownership history and operation backups; it is not public release content.

## Compatibility

Schema 2 introduces enforceable ownership. Earlier experimental schema-1 manifests/state did not have these guarantees and are not automatically adopted. Back up an existing vault, initialize a separate fresh schema-2 vault, and review/migrate your personal content. Never fabricate a baseline or infer ownership from existing hashes. See `UPGRADE.md` for limitations and recovery.

The classification logic is in `tools/release.py`, with tests covering representative paths. Maintainers must review any newly shipped path's ownership before regenerating a manifest.
