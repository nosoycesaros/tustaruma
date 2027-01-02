# Spec Delta

## ADDED Requirements

### Requirement: Guided and manual setup prerequisites are distinct

The repository README SHALL explain before offering the bootstrap prompt that guided creation and onboarding require a host with appropriate access to the local destination and capabilities for the requested operations. Setup guidance MUST present manual Markdown use independently and MUST NOT claim unverified host compatibility or automatic skill discovery.

#### Scenario: Choose a setup path from the README
- **WHEN** a reader reaches the guided prompt and manual alternative
- **THEN** the guided path explains the required local file access, applicable permissions, and creation or verification capabilities for the route selected
- **AND** the manual path works with a text editor and local Markdown without an agent, account, Obsidian, integration, installer or CLI
- **AND** examples such as Cowork, Claude Code and Codex are conditional on actual host capabilities and permissions, not validated recommendations or discovery guarantees

#### Scenario: A required capability is missing
- **WHEN** a guided host can read the prompt but cannot perform required local operations
- **THEN** the bootstrap explains what it cannot do, offers manual guidance or a suitable next step within available capabilities, and makes no unsupported success claim

## MODIFIED Requirements

### Requirement: Archive-aware bootstrap fallback

The bootstrap guide SHALL support a single published vault ZIP with its internal manifest as an alternative to a repository snapshot. If tools cannot transfer it into the workspace, it MUST offer user download and attachment without requiring companion files or claiming host compatibility. Creation approval MUST remain separate from personal writes.

#### Scenario: Agent can retrieve release assets
- **WHEN** an agent can download and inspect the published vault ZIP
- **THEN** it can verify and create the blank vault without downloading the development repository
- **AND** it recognizes the one named vault folder and its internal manifest
- **AND** it does not attempt to repeat already-applied instruction renames

#### Scenario: Network and filesystem tools are separated
- **WHEN** an assistant can read web content but cannot download release assets into its workspace
- **THEN** it offers the specific public vault ZIP for the user to download and attach as a single file
- **AND** it does not install software or claim that browsing access implies filesystem access

#### Scenario: Archive is supplied by the user
- **WHEN** a user supplies only the release ZIP
- **THEN** the agent checks archive paths and uses the internal manifest to verify payload inventory and hashes before copying into an approved new or empty private destination
- **AND** rejects absolute paths, traversal, duplicate members and symlink entries before extraction
- **AND** distinguishes verification against supplied metadata from independent verification of publisher authenticity
- **AND** does not require the external archive checksum or revalidate the manifest against its own hash

#### Scenario: Verification material is missing or inconsistent
- **WHEN** an archive lacks its internal manifest or fails its inventory or hash checks
- **THEN** the agent stops before creating the vault and explains what is missing or inconsistent
- **AND** does not fabricate a source commit or report successful verification

#### Scenario: External checksum is absent
- **WHEN** the archive and internal manifest pass their checks but no external checksum was supplied
- **THEN** setup continues without requesting another download
- **AND** the agent reports the limits of internal consistency verification

#### Scenario: Blank vault is ready
- **WHEN** archive-based creation succeeds
- **THEN** the agent reports the source commit, destination and checks actually performed
- **AND** if the verified destination is also the active private instruction context, it offers the destination's onboarding flow without repeating private-vault confirmation
- **AND** if it cannot safely adopt that context, it asks the owner to open the destination in a new session and stops before collecting personal context
- **AND** creation approval grants neither onboarding capture consent nor permission to record completion; the destination's maintained rules and canonical workflow govern both

#### Scenario: The bootstrap prompt is newer than the selected payload
- **WHEN** a ZIP or source revision contains older or mixed vault instructions that do not both authorize incremental capture
- **THEN** the bootstrap reports the actual source and follows the destination's compatible, stricter procedure or explains why agent-guided personalization cannot proceed
- **AND** it does not switch sources, transplant newer rules, modify release metadata, or grant incremental capture from the bootstrap prompt alone
- **AND** inventory and manifest verification describe the blank creation, not the current contents of a vault after authorized personalization
