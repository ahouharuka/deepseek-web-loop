# Host adapters

## Codex

This directory is a native Codex skill. Codex discovers `SKILL.md` under its skills directory and can use its own browser, filesystem, command, connector, and skill capabilities. Generate the catalog from the tools and skills visible in the current session; never claim unavailable capabilities.

## Claude Code

Claude Code does not consume Codex `agents/openai.yaml`, and its skill discovery and browser integration depend on its installation and plugins. Port the behavioral instructions from `SKILL.md` into the Claude Code skill/command format supported by that installation, preserve the protocol helper and references, and connect an actual browser automation capability. Do not copy this directory and assume automatic compatibility.

In both hosts, DeepSeek proposes intent only. The host owns tool resolution, approval, execution, result capture, and stopping behavior. The protocol helper is standard-library Python and host-neutral.

