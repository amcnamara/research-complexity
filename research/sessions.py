# /// script
# requires-python = ">=3.12"
# dependencies = ["websockets==15.0.1"]
# ///
"""Set and verify research thread defaults on the local Codex app server."""

import json
import os
import subprocess
import sys
import time
from pathlib import Path

MODEL = "gpt-6.3-astra"
EFFORT = "max"


class Client:
    def __init__(self, socket):
        self.socket = socket
        self.sequence = 0
        self.call(
            "initialize",
            clientInfo={"name": "research_harness", "version": "1"},
            capabilities={"experimentalApi": True},
        )
        socket.send(json.dumps({"method": "initialized"}))

    def call(self, method, **params):
        self.sequence += 1
        self.socket.send(
            json.dumps(dict(id=self.sequence, method=method, params=params))
        )
        deadline = time.monotonic() + 15
        while True:
            message = json.loads(self.socket.recv(timeout=deadline - time.monotonic()))
            if message.get("id") != self.sequence or "method" in message:
                continue
            if "error" in message:
                raise ValueError(f"{method}: {message['error']['message']}")
            return message["result"]

    def read(self, root, thread_id):
        thread = self.call("thread/read", threadId=thread_id, includeTurns=False)[
            "thread"
        ]
        if thread["id"] != thread_id or Path(thread["cwd"]).resolve() != root:
            raise ValueError("thread belongs to a different checkout or identity")
        return thread


def matches(thread):
    return (thread.get("model"), thread.get("reasoningEffort")) == (MODEL, EFFORT)


def configure(client, root, roster, *, launch):
    """Validate every identity before editing. Never interrupt a running turn."""
    threads = {}
    for role, uid in roster.items():
        if uid == os.environ.get("CODEX_THREAD_ID"):
            raise ValueError(f"{role}: the calling conversation cannot staff itself")
        thread = client.read(root, uid)
        status = thread["status"]["type"]
        if status not in ("idle", "notLoaded"):
            if launch or status != "active" or not matches(thread):
                raise ValueError(f"{role}: thread is {status}, need an idle session")
        threads[role] = thread

    for role, thread in threads.items():
        uid = thread["id"]
        if thread["status"]["type"] == "notLoaded":
            client.call("thread/resume", threadId=uid, excludeTurns=True)
            thread = client.read(root, uid)
            if thread["status"]["type"] != "idle":
                raise ValueError(f"{role}: thread did not resume idle")
        if not matches(thread):
            client.call(
                "thread/settings/update", threadId=uid, model=MODEL, effort=EFFORT
            )
        verified = client.read(root, uid)
        if not matches(verified):
            raise ValueError(f"{role}: cannot verify {MODEL} at {EFFORT} effort")
        if launch and verified["status"]["type"] != "idle":
            raise ValueError(f"{role}: thread no longer idle")


def verify(root, roster, *, launch):
    """Isolate the WebSocket dependency from ordinary offline board commands."""
    result = subprocess.run(
        [
            "uv",
            "run",
            "--script",
            str(Path(__file__).resolve()),
            "launch" if launch else "delivery",
        ],
        cwd=root,
        input=json.dumps(roster),
        capture_output=True,
        text=True,
        timeout=90,
    )
    if result.returncode:
        raise OSError(
            "Research session preflight failed. " + result.stderr.strip()[-500:]
        )


if __name__ == "__main__":
    from websockets.sync.client import unix_connect

    try:
        info = json.loads(
            subprocess.check_output(
                ["codex", "app-server", "daemon", "version"], timeout=10
            )
        )
        if info.get("status") != "running" or not info.get("socketPath"):
            sys.exit("Start the local Codex app server before staffing a run.")
        with unix_connect(
            info["socketPath"], uri="ws://localhost/", close_timeout=2
        ) as ws:
            configure(
                Client(ws),
                Path.cwd().resolve(),
                json.load(sys.stdin),
                launch=sys.argv[1] == "launch",
            )
    except (OSError, KeyError, ValueError, subprocess.SubprocessError) as exc:
        sys.exit(str(exc))
