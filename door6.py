"""Advent of 0G - Door VI: The Reindeer Stables.

Give the agent one function-calling tool that uses what it remembers:
add_to_gift_list stores gifts per person in an in-memory gift list.
The agent is asked to add a gift, calls the tool, receives the tool
result (including the remembered list), and then gives a final answer.

Model 0gm-2.0 via the OpenAI-compatible 0G router.
API key comes from the OG_API_KEY environment variable (GitHub Actions
secret) and is never printed or committed.
"""
import json
import os
import urllib.error
import urllib.request

API_KEY = os.environ["OG_API_KEY"]
BASE_URL = "https://router-api.0g.ai/v1"
MODEL = "0gm-2.0"

# The agent's memory: gifts remembered per person.
gift_list = {"sister": ["wool socks"]}


def add_to_gift_list(person, gift):
    """Tool implementation: remember a gift for a person."""
    gift_list.setdefault(person, []).append(gift)
    return {
        "added": {"person": person, "gift": gift},
        "gift_list": gift_list,
    }


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "add_to_gift_list",
            "description": (
                "Add a gift to the remembered gift list for a person "
                "and return the full gift list."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "person": {
                        "type": "string",
                        "description": "Who the gift is for, e.g. 'sister'.",
                    },
                    "gift": {
                        "type": "string",
                        "description": "The gift to remember, e.g. 'scarf'.",
                    },
                },
                "required": ["person", "gift"],
            },
        },
    }
]


def chat(messages, tool_choice=None):
    payload = {"model": MODEL, "messages": messages, "tools": TOOLS}
    if tool_choice is not None:
        payload["tool_choice"] = tool_choice
    req = urllib.request.Request(
        BASE_URL + "/chat/completions",
        data=json.dumps(payload).encode(),
        headers={
            "Authorization": "Bearer " + API_KEY,
            "Content-Type": "application/json",
            "X-0G-Source-Id": "advent-of-0g",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            return json.loads(resp.read())
    except urllib.error.HTTPError as e:
        print("HTTP", e.code)
        print(e.read().decode(errors="replace")[:2000])
        raise SystemExit(1)


def main():
    print("Gift list remembered before:", json.dumps(gift_list))
    messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful holiday agent. Use the "
                "add_to_gift_list tool whenever the user asks you to "
                "remember a gift for someone."
            ),
        },
        {
            "role": "user",
            "content": "Add a scarf for my sister to the gift list.",
        },
    ]

    # First call: the agent should call the tool.
    data = chat(
        messages,
        tool_choice={
            "type": "function",
            "function": {"name": "add_to_gift_list"},
        },
    )
    message = data["choices"][0]["message"]
    tool_calls = message.get("tool_calls") or []
    if not tool_calls:
        print("No tool call returned:", json.dumps(message)[:2000])
        raise SystemExit(1)

    messages.append(message)
    for call in tool_calls:
        name = call["function"]["name"]
        args = json.loads(call["function"]["arguments"] or "{}")
        print("Tool call:", name, json.dumps(args))
        if name != "add_to_gift_list":
            raise SystemExit("Unexpected tool: " + name)
        result = add_to_gift_list(args["person"], args["gift"])
        print("Tool result:", json.dumps(result))
        messages.append(
            {
                "role": "tool",
                "tool_call_id": call["id"],
                "content": json.dumps(result),
            }
        )

    # Second call: send the tool result back for the final answer.
    final = chat(messages)
    answer = final["choices"][0]["message"].get("content") or ""
    print("Final answer:", answer)
    print("Gift list remembered after:", json.dumps(gift_list))


if __name__ == "__main__":
    main()
