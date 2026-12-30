import os, json, urllib.request, datetime

API_KEY = os.environ["OG_API_KEY"]
BASE = "https://router-api.0g.ai/v1/chat/completions"
HEADERS = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json", "X-0G-Source-Id": "advent-of-0g"}

def ask(question):
    body = json.dumps({"model": "0gm-2.0", "messages": [{"role": "user", "content": question}]}).encode()
    req = urllib.request.Request(BASE, data=body, headers=HEADERS, method="POST")
    with urllib.request.urlopen(req, timeout=120) as r:
        data = json.load(r)
    return data["choices"][0]["message"]["content"]

# Door VII (30 Dec) - The Sleigh Launch: ship it, ask the Door IV question again, share the Memory Card.
# The API key comes from the GitHub Actions secret OG_API_KEY and is never printed or committed.
question = "What was my Christmas wish? Quote my exact words from when I told you, and give the date I said it."
answer = ask(question)
print("Q:", question)
print("A:", answer)

now = datetime.datetime.now(datetime.timezone.utc).isoformat()
with open("door-7.md", "w") as f:
    f.write("# Door VII - The Sleigh Launch (30 Dec)\n\n")
    f.write("Public proof for Advent of 0G Door VII by @shahzadahmad33. "
            "The agent built over Doors I-VI in this repo was asked the Door IV question again on 30 Dec "
            "via a 0GM-2.0 call with the campaign header X-0G-Source-Id: advent-of-0g. "
            "The API key is supplied via a GitHub Actions secret and never appears in code or output.\n\n")
    f.write(f"Run (UTC): {now}\n\n")
    f.write(f"## Question asked again\n\n{question}\n\n")
    f.write(f"## Agent answer\n\n{answer}\n")
print("wrote door-7.md")
