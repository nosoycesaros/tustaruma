# Bootstrap procedure walkthrough

These are documentation walkthroughs, not host or archive-runtime tests.

| Input | Expected procedure |
|---|---|
| Published `v0.1.0-beta.1`, `v0.1.0-beta.2` only | Select beta.2; latest-release shortcut is not used. |
| Explicit `v0.2.0`, unavailable | Explain and offer choices; do not silently select beta.2. |
| `main` contains newer work than the selected release | Identify the release and recorded commit, not `main`. |
| No published release | Offer source copying. |
| Browser can see assets but terminal cannot download | Offer the exact asset link for one user-uploaded ZIP. |
| One valid ZIP, no `SHA256SUMS` | Verify its internal metadata and continue; report authenticity limits. |
| Missing or malformed manifest, incorrect digest or extra file | Stop before creating a vault. |
| Traversal, absolute path, duplicate or symlink ZIP member | Reject before extraction. |
| Nonempty destination, including hidden files | Stop without merging or overwriting. |
| Approved empty destination named differently than wrapper | Copy wrapper contents directly, with no second instruction rename. |
| Vault copied, no permission to save personal details | Ask separately for each proposed personalization batch. |
| Vault copied, host cannot change context | Ask user to open a new private-vault session; no onboarding in source. |
| Blank vault creation approved | Do not infer onboarding completion consent. |
