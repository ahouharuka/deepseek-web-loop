# DeepSeek Web Loop

Use the signed-in DeepSeek website as the planning brain of a local coding agent. Codex (or another compatible host) keeps control of files, terminals, browser automation, approvals, and every real tool call.

The loop is:

```text
user task -> host capability catalog -> DeepSeek JSON request
          -> host executes one tool -> result returns to DeepSeek
          -> repeat until ask_user or final
```

DeepSeek receives the tools and skills that the host actually exposes at runtime. This project does not maintain a smaller, hard-coded command whitelist. A capability being advertised does not grant permission: the host still applies its normal sandbox, approvals, and user-authority rules.

## Requirements

- Codex with local browser control that can use a signed-in DeepSeek session.
- Python 3.9 or later for the strict JSON protocol helper.
- A DeepSeek account. Sign in yourself when the browser asks; the skill never handles credentials.

## Install in Codex

Clone directly into the personal skills directory:

```bash
git clone https://github.com/ahouharuka/deepseek-web-loop.git ~/.codex/skills/deepseek-web-loop
```

Restart or refresh Codex so it discovers the new skill.

## Use

Invoke the skill explicitly and include the actual task:

```text
$deepseek-web-loop inspect this project, run the relevant tests, and fix the failing implementation
```

On the first run, Codex opens or reuses `chat.deepseek.com`. If the page is signed out, sign in manually and tell Codex to continue.

During a run:

1. Codex describes its currently available tools and skills to DeepSeek.
2. DeepSeek returns exactly one validated JSON message.
3. For `tool_call`, Codex resolves the named capability, asks for any required approval, executes it, and sends a bounded result back.
4. For `ask_user`, the automatic loop stops and the question is shown to you. Your next message is sent back into the same DeepSeek chat.
5. For `final`, the result is shown to you. You may still continue the same task with another message.

The skill stops rather than guessing if the page state is ambiguous, the JSON cannot be repaired, the required capability is unavailable, or 20 automatic turns have completed.

## Protocol

DeepSeek can request one of three actions:

```json
{"_turn":"TOKEN","type":"tool_call","id":"unique-id","tool":"capability-name","arguments":{}}
```

```json
{"_turn":"TOKEN","type":"ask_user","content":"question for the user"}
```

```json
{"_turn":"TOKEN","type":"final","content":"result for the user"}
```

`scripts/protocol.py` generates prompts, adds a fresh turn token, rejects stale or malformed responses, and creates the next result prompt. See `references/protocol.md` for the complete contract.

## Claude Code compatibility

The protocol helper and loop design are host-neutral, but this repository is packaged as a Codex skill. Claude Code users must place the behavioral instructions in the skill or command location supported by their installation and connect a browser automation tool that can use the signed-in DeepSeek page. Do not assume that Codex UI metadata in `agents/openai.yaml` is consumed by Claude Code. See `references/host-adapters.md`.

## Security model

DeepSeek proposes actions but never executes them directly. The host remains responsible for:

- resolving tool and skill names;
- deciding whether the user's request authorizes an action;
- applying filesystem, command, network, and secret boundaries;
- showing approvals and recording failures accurately.

Do not publish browser profiles, cookies, chat exports, credentials, or generated capability catalogs containing private environment data.

## Validate

Run the protocol tests:

```bash
python scripts/test_protocol.py
```

For a Codex development checkout, also run the `skill-creator` `quick_validate.py` script against this directory.

## Project layout

```text
SKILL.md                    Codex workflow and stopping rules
agents/openai.yaml          Codex UI metadata
scripts/protocol.py         Strict JSON prompt and response helper
scripts/test_protocol.py    Protocol tests
references/protocol.md      Message contract
references/browser-workflow.md
references/host-adapters.md
```

## License

MIT
