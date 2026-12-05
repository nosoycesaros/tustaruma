# Optional upkeep

Tustaruma does not install or run scheduled activity. Start with owner-triggered, local-only reviews. No calendar, email account or task tracker is required.

| When useful | Prompt |
|---|---|
| After a useful conversation | “Read the session-audit skill. Propose what is worth saving; do not write yet.” |
| When you have notes | “Read meeting-notes-ingest. Process these supplied notes; propose updates with named owners and source dates.” |
| When priorities feel unclear | “Review my goals and active project pages. Show a short plan using dated local evidence.” |
| When pages look stale | “Read wiki-refresh. Check these pages and report stale facts, broken links and conflicts. No writes.” |
| Before a backup or share | “Help me review the exact destination and sharing scope. Do not upload or publish anything.” |

A refresh does not silently update dates. Apply only approved proposals based on verified sources; report inaccessible sources and keep last-known dates.

## If you choose scheduling later

Scheduling is optional and outside the template. Verify the selected host's current capabilities rather than relying on product menus or assumptions about wake/sleep behavior, retries, approvals or account access. Explicitly agree on scope, frequency, allowed inputs, output destination, write permissions, failure handling and how to disable it. Prefer read-only reports first. A scheduled run must not gain permissions the owner did not grant.

## Backups and updates

Keep backups in a destination you have reviewed for privacy; test restoration separately. A private git repository is an optional backup mechanism, not a guarantee of confidentiality. `.gitignore` does not protect notes from disclosure.

Follow `../UPGRADE.md` for template updates. Canonical procedures live in `.agents/skills/`; the optional plugin delegates to them and requires vault access. The adapter ZIP is rebuilt from source but not verified in an actual host client. Updating adapter code is not authorization to overwrite private notes or enable integrations.
