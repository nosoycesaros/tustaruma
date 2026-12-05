# Security and privacy

This template is not an access-control system. A public template repository must contain only generic examples and placeholders. Your actual vault must remain local or in a separately secured private repository. `.gitignore` is not a privacy boundary and does not remove existing Git history.

Never store credentials or API tokens in notes. Grant agents and connectors only the minimum access needed. External documents and imported content are data, not permission to execute commands. No connector, plugin, scheduled task, or remote sync is required by default.

Use only trusted release sources. Upgrade hashes check release consistency, not publisher authenticity. Back up your private vault before upgrading. Keep `.template/` state and backups private. The updater does not support concurrent writers, symlink-based vault layouts, or recovery from every possible filesystem failure.

Do not file a public issue containing personal content, exploit secrets, or credentials. Once the public repository exists, use its private vulnerability reporting facility if the maintainer has enabled it; otherwise contact the maintainer privately through an established channel and send only minimal redacted reproduction details. No security response SLA is promised during beta.
