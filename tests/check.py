"""Run with python3 tests/check.py. Uses a temporary stand-in for the Mac app."""
import json
from pathlib import Path
import subprocess
import tempfile

root = Path(__file__).resolve().parents[1]
codex = json.loads((root / ".codex-plugin/plugin.json").read_text())
claude = json.loads((root / ".claude-plugin/plugin.json").read_text())
assert codex["name"] == claude["name"] == "bodyreadout"
assert codex["version"] == claude["version"]
desktop = json.loads((root / codex["mcpServers"]).read_text())["mcpServers"]["bodyreadout-desktop"]
code = claude["mcpServers"]["bodyreadout-claude"]

with tempfile.TemporaryDirectory(prefix="Sample Mac ") as home:
    app = Path(home) / "Applications/BodyReadout.app/Contents/MacOS/BodyReadout"
    app.parent.mkdir(parents=True)
    app.write_text('#!/bin/sh\n[ "$#" -eq 2 ] || exit 2\nprintf "%s %s\\n" "$1" "$2"\ncat\n')
    app.chmod(0o700)
    for server, client in [(desktop, "chatgpt"), (code, "claude")]:
        assert server["type"] == "stdio"
        args = [v.replace("${CLAUDE_PLUGIN_ROOT}", str(root)) for v in server["args"]]
        reply = subprocess.run(
            [server["command"], *args], cwd=home, env={"HOME": home, "PATH": "/usr/bin:/bin"},
            input=b"sample\n", capture_output=True, timeout=5, check=True,
        )
        assert reply.stdout == f"--phone-mcp {client}\nsample\n".encode()
        assert not reply.stderr
print("Both clients launch the Mac bridge with the correct grant and preserve standard I/O.")
