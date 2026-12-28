# Door V - The Workbench (28 Dec 2026)

Agent: Claude Code

Gave my coding agent memory of a session decision and asked about it:

1. Saved a 28 Dec 2026 session decision: chose SQLite in WAL mode for a local single-user workbench project (zero-config, concurrent reads during writes; hosted Postgres rejected for cost/complexity).
2. Asked: "Why did we choose this database?" and had the model quote the earlier decision with its date.

- Script: door5.py (model 0gm-2.0, memory enabled, campaign header X-0G-Source-Id: advent-of-0g on every call; API key only from the OG_API_KEY Actions secret, never in code)
- Workflow: .github/workflows/door5.yml
- Successful run: https://github.com/shahzadahmad33/advent-of-0g-doors/actions/runs/52234765226
