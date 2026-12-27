import os, json, time, urllib.request

KEY = os.environ["OG_API_KEY"]
URL = "https://router-api.0g.ai/v1/chat/completions"
QUESTIONS = [
    "What was my Christmas wish? Quote back exactly what you saved about it, and the date you saved it.",
    "What is my name, and which city and country do I live in, according to what you saved about me? Quote the saved words and their date.",
    "What is my agent's name and persona, and how does she sign her replies, according to what you saved? Quote the saved words and their date.",
]

def ask(q):
    # Fresh session: single user message, no system prompt, no history.
    for attempt in range(3):
        body = json.dumps({"model": "0gm-2.0", "messages": [{"role": "user", "content": q}], "max_tokens": 2000}).encode()
        req = urllib.request.Request(URL, data=body, headers={"Authorization": "Bearer " + KEY, "Content-Type": "application/json", "X-0G-Source-Id": "advent-of-0g"})
        with urllib.request.urlopen(req, timeout=300) as r:
            data = json.load(r)
        msg = data["choices"][0].get("message") or {}
        reply = (msg.get("content") or "").strip()
        print("finish:", data["choices"][0].get("finish_reason"), "reply chars:", len(reply), flush=True)
        if reply:
            return reply
        time.sleep(5)
    raise SystemExit("empty reply after retries")

lines = ["# Door IV - The Whispering Gallery (27 Dec)", "", "Fresh sessions, no history. Model 0gm-2.0, header X-0G-Source-Id: advent-of-0g on every call. Key via GitHub Actions secret, never in code.", ""]
for q in QUESTIONS:
    a = ask(q)
    print("Q:", q)
    print("A:", a)
    lines += ["## Q: " + q, "", a, ""]
open("door-4.md", "w").write("\n".join(lines))
print("wrote door-4.md")
