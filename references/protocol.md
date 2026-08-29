# Planner protocol

DeepSeek must emit one object in a single `json` fence, with no surrounding text. The helper adds a random `_turn` value to prevent stale-response confusion.

## Messages

```json
{"_turn":"TOKEN","type":"tool_call","id":"unique-id","tool":"capability-name","arguments":{}}
```

```json
{"_turn":"TOKEN","type":"ask_user","content":"question for the user"}
```

```json
{"_turn":"TOKEN","type":"final","content":"result for the user"}
```

Keys are exact. `id`, `tool`, and `content` must be non-empty strings. A call ID may be used only once in one task. Arguments must be an object with no more than 32 top-level fields.

After the host independently authorizes and attempts one tool request, return a `tool_result` envelope with the same ID, `ok`, and either bounded `content` or `error`. For later user speech, use `{"type":"user_response","answer":"exact message"}`. Never label denied, failed, or unexecuted work as successful.

The runtime capability catalog should reflect the current host environment. It can include tools and discoverable skills, but availability is not authorization. The host may reject, narrow, or request approval for any call.

For one invalid response, send a repair request with a fresh turn token asking DeepSeek to preserve intent and rewrite only the previous response. If repair fails, stop. Never execute content extracted heuristically from invalid output.

