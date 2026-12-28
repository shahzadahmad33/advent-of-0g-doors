import os, json, urllib.request, urllib.error

API_KEY = os.environ["OG_API_KEY"]
BASE = "https://router-api.0g.ai/v1/chat/completions"

def call(messages, scope):
    payload = {
        "model": "0gm-2.0",
        "messages": messages,
        "memory_scope": scope,
        "memory": {"enabled": True, "retrieve": True},
    }
    req = urllib.request.Request(
        BASE,
        data=json.dumps(payload).encode(),
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
            "X-0G-Source-Id": "advent-of-0g",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            data = json.loads(r.read())
    except urllib.error.HTTPError as e:
        print("HTTP error", e.code, e.read().decode()[:500])
        raise SystemExit(1)
    print(json.dumps(data, indent=2)[:4000])
    return data

# Door V - The Workbench (28 Dec 2026): give a coding agent memory.
# Agent: Claude Code. Save a past-session style coding decision, then
# ask about that earlier decision. Both calls carry the campaign header
# X-0G-Source-Id: advent-of-0g (0gm-memory itself does not send it, so
# this direct 0GM-2.0 call is the header call the door asks for).
# The API key comes only from the OG_API_KEY Actions secret.

print("=== Door V step 1: save coding-agent session decision ===")
call([
    {"role": "system", "content": "You are the memory for my Claude Code coding agent. Remember the decisions from this session with their dates and reasons."},
    {"role": "user", "content": "Session note, 28 Dec 2026: For my workbench project we chose SQLite in WAL mode as the database. We chose it because the agent runs locally for one user, setup must stay zero-config, and WAL lets reads continue while a save is writing. We rejected a hosted Postgres because it adds accounts, network latency and a monthly bill for a single-user local tool. Please remember this decision and the reason."},
    {"role": "assistant", "content": "Saved: on 28 Dec 2026 you chose SQLite in WAL mode for the workbench project because it is local, zero-config and single-user, with WAL allowing concurrent reads during writes; hosted Postgres was rejected for cost and complexity."},
    {"role": "user", "content": "Confirm in one sentence that this coding decision is saved for my coding agent."},
], "advent-of-0g-door5-workbench")

print("=== Door V step 2: ask about the earlier decision ===")
call([
    {"role": "system", "content": "You are the memory for my Claude Code coding agent. Answer from saved session memory and quote the earlier decision with its date."},
    {"role": "user", "content": "Why did we choose this database? Quote my earlier decision and its date."},
], "advent-of-0g-door5-workbench")

print("Door V done")
