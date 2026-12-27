#!/usr/bin/env python3
"""Repository checks for hitechcloud-gemini (standard library, plus jsonschema when installed).

1. gemini-extension.json, .antigravity-plugin/plugin.json and mcp_config.json parse and agree on
   name, version and MCP URL; VERSION matches.
2. .antigravity-plugin/plugin.json validates against the official Antigravity JSON Schema
   (https://antigravity.google/schemas/v1/plugin.json) when --schema is given.
3. Every commands/**/*.toml has exactly `description` and `prompt` and uses {{args}}.
4. rules/AGENTS.md (Antigravity always-on rule) is identical to GEMINI.md (Gemini CLI context).
5. The logo is a square PNG of at least 128 px.
"""

from __future__ import annotations

import json
import struct
import sys
import tomllib
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MCP_URL = "https://mcp.hitechcloud.vn/mcp"
SCHEMA_URL = "https://antigravity.google/schemas/v1/plugin.json"
errors: list[str] = []


def load(rel: str) -> dict:
    try:
        return json.loads((ROOT / rel).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as err:
        errors.append(f"{rel}: {err}")
        return {}


def main() -> int:
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    ext = load("gemini-extension.json")
    plugin = load(".antigravity-plugin/plugin.json")
    mcp = load("mcp_config.json")

    if ext.get("name") != "hitechcloud" or plugin.get("name") != "hitechcloud":
        errors.append("extension and plugin name must both be 'hitechcloud'")
    for label, value in (("gemini-extension.json", ext.get("version")), ("plugin.json", plugin.get("version"))):
        if value != version:
            errors.append(f"{label} version {value!r} != VERSION {version!r}")
    gem_server = ext.get("mcpServers", {}).get("hitechcloud", {})
    if gem_server.get("url") != MCP_URL or gem_server.get("type") != "http":
        errors.append("gemini-extension.json: mcpServers.hitechcloud must be {type: http, url: MCP_URL}")
    if "httpUrl" in gem_server or "headers" in gem_server:
        errors.append("gemini-extension.json: use url+type (httpUrl is deprecated) and no static headers")
    agy_server = mcp.get("mcpServers", {}).get("hitechcloud", {})
    if agy_server.get("serverUrl") != MCP_URL:
        errors.append("mcp_config.json: mcpServers.hitechcloud.serverUrl must be the customer MCP URL")
    for key in ("displayName", "description", "version", "logo", "suggestedPrompts", "author"):
        if key not in plugin:
            errors.append(f"plugin.json: '{key}' is required for the Antigravity Marketplace")

    if "--schema" in sys.argv:
        try:
            import jsonschema  # type: ignore[import-untyped]

            request = urllib.request.Request(SCHEMA_URL, headers={"User-Agent": "hitechcloud-ci"})
            with urllib.request.urlopen(request, timeout=30) as response:  # noqa: S310
                schema = json.load(response)
            jsonschema.Draft202012Validator(schema).validate(plugin)
            print(f"plugin.json validates against {SCHEMA_URL}")
        except ImportError:
            errors.append("--schema needs the jsonschema package")
        except Exception as err:  # noqa: BLE001
            errors.append(f"plugin.json schema validation failed: {err}")

    commands = sorted((ROOT / "commands").rglob("*.toml"))
    if not commands:
        errors.append("no commands found")
    for path in commands:
        try:
            data = tomllib.loads(path.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError as err:
            errors.append(f"{path.relative_to(ROOT)}: {err}")
            continue
        if set(data) != {"description", "prompt"} or "{{args}}" not in data.get("prompt", ""):
            errors.append(f"{path.relative_to(ROOT)}: needs exactly description + prompt with {{{{args}}}}")

    if (ROOT / "rules" / "AGENTS.md").read_bytes() != (ROOT / "GEMINI.md").read_bytes():
        errors.append("rules/AGENTS.md must be identical to GEMINI.md (cp GEMINI.md rules/AGENTS.md)")

    logo = ROOT / plugin.get("logo", "assets/logo.png")
    head = logo.read_bytes()[:24] if logo.is_file() else b""
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        errors.append(f"{logo.relative_to(ROOT)} is not a PNG")
    else:
        width, height = struct.unpack(">II", head[16:24])
        if width != height or width < 128:
            errors.append(f"logo must be square and >= 128 px (is {width}x{height})")

    for err in errors:
        print(f"ERROR: {err}", file=sys.stderr)
    if not errors:
        print("All repository checks passed.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
