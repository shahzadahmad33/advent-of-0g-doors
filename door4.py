import os, json, time, urllib.request

KEY = os.environ["OG_API_KEY"]
URL = "https://router-api.0g.ai/v1/chat/completions"
QUESTIONS = [
    "What was my Christmas wish? Meri Christmas wish kya thi jo tum ne Shahzad ke liye save ki thi, Wishpost-33 wali? Apni saved memory search karke woh wish exact quote karo aur date batao jab save ki thi.",
    "Mera naam kya hai aur main kis sheher aur mulk mein rehta hun, jo tum ne meri saved memory mein likha tha? Saved words exact quote karo aur date batao.",
    "Meri agent Noor, the Lantern Keeper, ki persona kya hai aur woh apne replies kaise sign karti hai, jo tum ne save kiya tha? Saved words exact quote karo aur date batao.",
]

def ask(q):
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
