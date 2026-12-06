# Experimental local installation and upgrades

This is a development tool, not a released beta or the planned standalone CLI. It operates on trusted local folders with Python 3.10+ and the standard library. No packages, services, agents, connectors or global configuration are installed. Prefer disposable trial vaults until the broader beta gates pass.

The public repository is a **blank template**, not your personal vault. Keep the source separate from the private vault. Never push personalized content back to the public repository. Read [OWNERSHIP.md](OWNERSHIP.md) first.

## Prepare a development source

From the reviewed blank source checkout, not from an initialized private vault:

```sh
python3 tools/release.py build
python3 tools/release.py check --artifact
```

This rebuilds the optional adapter ZIP, generates the schema-2 ownership/hash manifest, and writes a development snapshot ZIP under `dist/`. It does not publish a release or install the adapter. A downloaded development snapshot already includes its manifest; run `python3 tools/release.py check` to validate its extracted source. It need not contain `dist/`. `check --artifact` additionally requires and byte-validates the generated snapshot ZIP; ordinary `check` validates it whenever present. Do not rebuild a personalized vault as release input.

Hashes check consistency, not publisher authenticity. Review the source before running it. There is no automatic version discovery, release download, signature authentication or executable self-update. Commands work without a network connection. On Windows, use `python` if `python3` is unavailable; native platform verification remains a separate release gate.

## Initialize a new private trial vault

Choose a new or empty destination outside the source:

```sh
python3 tools/template.py init --source . --vault /path/to/private-vault
```

Only manifest-declared seeds are copied, not inherited Git history, remotes or maintainer planning records. `.template/state.json` stores the installed release identity, hashes, ownership and private ownership history. Keep it with private backups; never fabricate it for an existing vault. Follow `START-HERE.md` in the destination for optional onboarding. If using Git for private backup, create a separate private repository with no public-template remote.

## Preview and apply a local upgrade

Back up the whole vault first. Stop editors and agents that may write during the operation. Do not run concurrent upgrades. Use the utility in the incoming reviewed source, not an old installed copy:

```sh
python3 tools/template.py check --source /path/to/incoming-template --vault /path/to/private-vault
python3 tools/template.py apply --source /path/to/incoming-template --vault /path/to/private-vault
```

`check` is read-only. Exit 0 means the plan can proceed; exit 2 means conflicts, invalid metadata, ownership migration, missing baseline or another failure. Calling `apply` is explicit authorization for the reported eligible changes; this experimental script has no extra confirmation prompt. It recomputes and validates the plan before writes. The future CLI's interactive confirmation is not implemented here.

| Situation | Outcome |
| --- | --- |
| Any user-owned file, even unchanged, locally missing, or a new incoming seed | Never write it during upgrade; report seed-only preservation |
| Template/integration changed upstream, local matches baseline | Update the file |
| Template/integration unchanged upstream, local customized | Preserve the customization |
| Template/integration changed differently on both sides | Block the entire apply for conflict review |
| Local already equals the incoming template/integration file | Accept without replacing it |
| New template/integration file collides with local content | Conflict, not overwrite |
| An existing file blocks a required destination directory | Fail preflight before backups or writes |
| Personal file outside the manifest | Leave it alone |
| Upstream removed a file | Report and retain locally, never delete automatically |
| Ownership changes for a known or removed/reintroduced path | Reject; a separate reviewed migration is required |

New user-owned default pages can be adopted manually after review and a private backup. Upgrades do not seed them into existing vaults. Customized maintained procedures and integration entries are still guarded, not force-managed.

## Resolve template/integration conflicts

Compare each named path against the incoming source. There is no force-overwrite option and no automatic insertion of merge markers into live rules.

- To accept upstream, back up your customization, copy the incoming version into the vault, then rerun `check` and `apply`.
- To retain your own or manually merged content, explicitly name every reviewed conflict:

```sh
python3 tools/template.py check --source /path/to/incoming-template --vault /path/to/private-vault --keep-local AGENTS.md
python3 tools/template.py apply --source /path/to/incoming-template --vault /path/to/private-vault --keep-local AGENTS.md
```

Repeat `--keep-local PATH` for multiple paths. Only actual conflicts may be named; unknown names are errors. A successful apply preserves the acknowledged content while recording the incoming release baseline. A future upstream change can require review again. Any unnamed conflict still blocks all changes. Ownership transitions cannot be acknowledged this way.

## Backup and recovery layout

Before mutation, `apply` creates `.template/backups/<operation-id>/` in the private vault:

```text
files/                    Original payloads, using vault-relative paths
  .template/state.json    Previous private state
restore.json              New-file inventory and operation recovery metadata
```

A declared payload named `restore.json` is backed up as `files/restore.json`, so it cannot collide with operation metadata. Backups can contain private content and must stay private.

Handled write errors trigger best-effort rollback of every affected file and the previous state, including cleanup of newly created payload files. If one restoration fails, the remaining restorations are still attempted and recovery failures are reported. This is not a transactional filesystem: power loss, hard termination, disk failure, concurrent writers, or further recovery failures may require the full-vault backup.

### Restore manually

Stop writers. Copy saved files from the printed operation's `files/` directory to their corresponding vault-relative paths, including `files/.template/state.json` to `.template/state.json`. Review the operation's `restore.json` and remove only the newly created paths belonging to that operation if exact rollback is wanted. Reconcile any personal edits made after the operation before restoring. No automatic restore command is shipped. Empty directories may remain after handled rollback; the preservation guarantee concerns file bytes and baseline, not directory timestamps/layout.

## Legacy and compatibility limits

Schema 2 introduces explicit ownership. Older experimental schema-1 state and nonempty vaults with no baseline are not automatically adopted. Do not run `init` there or fabricate metadata. Back up, initialize a separate fresh schema-2 vault, and review/migrate personal content and rules. This includes independently evolved Tustaruma vaults.

Released versions are immutable and downgrades are rejected. The current version is a reserved development target, not a published release. A missing/corrupt baseline blocks upgrades instead of guessing. Symlinks, unsafe paths and ambiguous Unicode/case aliases are rejected. Identity checks do not rename filenames; a different spelling of a known path requires separate reviewed migration. Keep source and vault separate and non-nested; use ordinary local folders and do not modify release files during an operation.
