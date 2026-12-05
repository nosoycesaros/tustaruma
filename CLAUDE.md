# Optional Claude entry point

Read [AGENTS.md](AGENTS.md) first, including its maintained defaults and user-owned `resources/personal-rules.md`. It contains the common rules for every agent; this file adds no separate permissions.

Use `wiki/index.md` to find relevant pages, and `wiki/SCHEMA.md` before wiki writes. Portable workflows live at `.agents/skills/<name>/SKILL.md`; read them directly if the host does not discover skills. Use the explicit `onboarding_confirmed` flag in `resources/setup-state.md` for onboarding state, not placeholder detection. Incomplete optional profile fields or a false flag do not block unrelated tasks.

The plugin source under `_setup/plugin/` is optional and only delegates to canonical skills. A plugin needs access to the PRIVATE vault and its `.agents/skills/` files; installing it alone does not grant that access. Slash commands depend on the host. Do not claim product menus, connector availability or scheduling behavior without checking current host documentation.

Follow `START-HERE.md` for agent-neutral setup. The adapter ZIP is rebuilt from source but is not verified in an actual client; do not claim host compatibility. No connectors or scheduled tasks are required.
