<p align="center"><img src="images/banner-en.png" alt="HiTechCloud for Gemini and Antigravity"></p>

# HiTechCloud for Gemini and Antigravity: showcase

**English** · [Tiếng Việt](SHOWCASE.vi.md) · [Back to README](../../README.md)

One extension for Google's terminal agents, connected to your HiTechCloud account.

Download: [PowerPoint](hitechcloud-gemini-en.pptx) · [PDF](hitechcloud-gemini-en.pdf)

## Two tools, one install source

| Before | With this project |
| --- | --- |
| Keep separate setups for Gemini CLI and Antigravity | One repository installs in both |
| Type long prompts to check a domain or an invoice | Five slash commands cover the common lookups |
| A trusted server runs tools without asking | The rules keep your approval before each change |

## What you get in the terminal

<img src="images/features-en.png" alt="MCP server; Slash commands; Context file; 52 skills">

## From install to an answer

<img src="images/flow-en.png" alt="Install → Authenticate → Choose scopes → Run a command">

## What is in the repository

| Part | What it does |
| --- | --- |
| gemini-extension.json, GEMINI.md | The Gemini CLI extension and its context |
| .antigravity-plugin/, mcp_config.json | The Antigravity plugin and its server |
| commands/ | Slash commands, converted to skills by Antigravity |
| rules/, skills/ | Safety rules and 52 skills shared by both formats |

## Install in either tool

1. Run the install command for agy or gemini
2. Sign in from /mcp and pick read scopes
3. Try /hitechcloud:services
4. Pin a release with --ref v0.4.2 if you need to

```bash
# Antigravity CLI
agy plugin install \
  https://github.com/hitechcloudvn/hitechcloud-gemini
agy plugin list

# Gemini CLI
gemini extensions install \
  https://github.com/hitechcloudvn/hitechcloud-gemini

#   then inside gemini:  /mcp auth hitechcloud
```

## Good to know

- **Do not trust the server blindly.** Leave trust off so Gemini CLI asks before every tool call
- **Antigravity stores headers as typed.** With a personal token, keep mcp_config.json private (chmod 600)
- **A browser is needed for OAuth.** On servers and in CI use a personal access token

## Deck preview

[<img src="images/deck-en.png" alt="Deck preview">](hitechcloud-gemini-en.pdf)
