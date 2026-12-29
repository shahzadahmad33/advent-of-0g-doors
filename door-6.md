# Door VI - The Reindeer Stables

Tool: add_to_gift_list function-calling tool that remembers gifts per person.

- Code: [`door6.py`](door6.py) - model `0gm-2.0` via the OpenAI-compatible 0G router (`https://router-api.0g.ai/v1`), header `X-0G-Source-Id: advent-of-0g` on every call. The API key is read from the `OG_API_KEY` GitHub Actions secret and is never printed or committed.
- The agent is given one function-calling tool, `add_to_gift_list(person, gift)`, backed by an in-memory gift list. Prompt: "Add a scarf for my sister to the gift list." The agent calls the tool, the tool result (including the remembered list) is sent back, and the agent gives a final answer.
- Workflow: [`.github/workflows/door6.yml`](.github/workflows/door6.yml)
- Successful run: https://github.com/shahzadahmad33/advent-of-0g-doors/actions/runs/52423196194

Run output:

```text
Gift list remembered before: {"sister": ["wool socks"]}
Tool call: add_to_gift_list {"person": "sister", "gift": "scarf"}
Tool result: {"added": {"person": "sister", "gift": "scarf"}, "gift_list": {"sister": ["wool socks", "scarf"]}}
Final answer: I've added a scarf for your sister to the gift list. Her list now includes wool socks and a scarf. \ud83e\udde3
Gift list remembered after: {"sister": ["wool socks", "scarf"]}
```
