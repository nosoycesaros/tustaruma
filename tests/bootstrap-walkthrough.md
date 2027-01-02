# Bootstrap procedure walkthrough

These are documentation walkthroughs, not host or archive-runtime tests.

| Input | Expected procedure |
|---|---|
| Published `v0.1.0-beta.1`, `v0.1.0-beta.2` only | Select beta.2; latest-release shortcut is not used. |
| Explicit `v0.2.0`, unavailable | Explain and offer choices; do not silently select beta.2. |
| `main` contains newer work than the selected release | Identify the release and recorded commit, not `main`. |
| No published release | Offer source copying. |
| Browser can see assets but terminal cannot download | Offer the exact asset link for one user-uploaded ZIP. |
| Browser can show instructions but has no local file access | Explain the missing operation; offer the independent Markdown setup path. No copying, verification, or personal interview. |
| One valid ZIP, no `SHA256SUMS` | Verify its internal metadata and continue; report authenticity limits. |
| Missing or malformed manifest, incorrect digest or extra file | Stop before creating a vault. |
| Traversal, absolute path, duplicate or symlink ZIP member | Reject before extraction. |
| Nonempty destination, including hidden files | Stop without merging or overwriting. |
| Approved empty destination named differently than wrapper | Copy wrapper contents directly, with no second instruction rename. |
| Verified source copy or ZIP and private instructions active | Reuse the resolved destination and verification; no repeat confirmation. With current rules and skill, explain the optional capture choices before any write. Blank creation approval is not capture consent. |
| Owner identifies an existing vault | Verify the resolved location, separation, access and active rules; do not copy, and do not re-ask if the evidence suffices. |
| Ambiguous location or public source | Ask one focused question for unresolved evidence or explain private-copy setup for the known public source. No collection or personal writes. |
| Vault copied, host cannot change context | Ask user to open a new private-vault session; no onboarding in source. |
| Current bootstrap with legacy ZIP or explicitly chosen older source ref | Report the selected version/recorded commit or resolved source ref. Use installed exact-review or no-capture where known and allowed; never offer incremental capture, substitute a newer source or transplant rules. |
| Current root with legacy skill, or legacy root with current skill | Both installed files must permit capture; retain the stricter procedure in either direction. A stricter local or pasted rule still applies; an unreadable applicable rule means no write. |
| Current ZIP later personalized with authorization | Report verified inventory/hashes **before** personalization. Do not rewrite `.tustaruma-release.json` or describe subsequent personal edits as a verified blank copy. |
| Blank vault creation or conversational finish approved | Neither authorizes the separate flag edit in `resources/setup-state.md`. |
