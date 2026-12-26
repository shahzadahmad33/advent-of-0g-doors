"""Advent of 0G - Door III (The Library).

One multi-turn 0GM-2.0 call: a short chat log plus one long notes
document of our own, over 65,536 input tokens, so the whole book
is saved to memory. API key comes from the OG_API_KEY GitHub
Actions secret only; it is never printed or stored in code.
"""
import json
import os
import sys
import urllib.error
import urllib.request

API_KEY = os.environ["OG_API_KEY"]
URL = "https://router-api.0g.ai/v1/chat/completions"
MODEL = "0gm-2.0"

TOPICS = [
    "checking the morning task list before touching anything",
    "writing a short report that separates facts from guesses",
    "preferring free routes and refusing paid extras",
    "remembering which doors are already stamped",
    "keeping secrets out of code, logs, and screenshots",
    "verifying a result on screen instead of assuming it",
    "asking one clear question when a choice is truly open",
    "finishing one small task completely before starting another",
    "noting dates and times in Asia/Karachi for Shahzad",
    "summarising in Roman Urdu when the work is done",
]


def long_document():
    parts = [
        "MY NOTES: BUILDING A DAILY AGENT THAT REMEMBERS\n"
        "A long diary of notes about building Jan, a personal agent "
        "that completes daily free tasks for Shahzad and reports back "
        "in Roman Urdu. These notes are my own document for Door III "
        "of the Advent of 0G calendar, The Library, 26 December 2026.\n"
    ]
    for i in range(1, 851):
        topic = TOPICS[i % len(TOPICS)]
        parts.append(
            f"Entry {i}: Today the agent practised {topic}. "
            f"Lesson {i} from the library shelf: memory is only useful "
            f"when it is accurate, so entry {i} records what was seen, "
            f"what was done, and what remains, in that order. "
            f"The lantern keeper Noor reminded the agent in note {i} "
            f"that a whole book is kept or not kept at all, and that "
            f"small honest steps, repeated daily, build a memory "
            f"worth trusting by the end of the year.\n"
        )
    parts.append(
        "End of my notes. The agent should remember: free only, "
        "verify before claiming, never expose secrets, and report "
        "clearly to Shahzad."
    )
    return "".join(parts)


def main():
    document = long_document()
    messages = [
        {
            "role": "system",
            "content": (
                "You are Noor the Lantern Keeper, a warm storyteller "
                "who remembers everything Shahzad tells you."
            ),
        },
        {
            "role": "user",
            "content": (
                "Assalam o alaikum Noor, I am Shahzad. I am building "
                "a personal agent that completes daily free tasks "
                "and reports in Roman Urdu."
            ),
        },
        {
            "role": "assistant",
            "content": (
                "Wa alaikum assalam Shahzad. I will remember your "
                "daily agent and how it should report to you."
            ),
        },
        {
            "role": "user",
            "content": (
                "My agent must stay free only: no top-ups, no wallet "
                "signing, and secrets never appear in code or logs."
            ),
        },
        {
            "role": "assistant",
            "content": (
                "Understood: free only, careful with secrets, and "
                "every result verified before it is claimed."
            ),
        },
        {
            "role": "user",
            "content": (
                "Here is my long notes document. Please save this "
                "whole book to memory, then confirm in two short "
                "sentences what you saved.\n\n" + document
            ),
        },
    ]
    total_chars = sum(len(m["content"]) for m in messages)
    print(f"model={MODEL}")
    print(f"messages={len(messages)} total_chars={total_chars}")
    print(f"estimated_input_tokens~{total_chars // 4}")
    payload = json.dumps(
        {"model": MODEL, "messages": messages, "max_tokens": 200}
    ).encode()
    req = urllib.request.Request(
        URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
            "X-0G-Campaign": "advent-2026",
            "X-0G-Source-Id": "advent-of-0g",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=600) as resp:
            data = json.loads(resp.read())
    except urllib.error.HTTPError as exc:
        print(f"HTTP {exc.code}: {exc.read().decode(errors='replace')[:2000]}")
        sys.exit(1)
    print("usage:", json.dumps(data.get("usage", {})))
    reply = data["choices"][0]["message"]["content"]
    print("reply_excerpt:", reply[:500])
    print("DOOR III SAVE DONE")


if __name__ == "__main__":
    main()
