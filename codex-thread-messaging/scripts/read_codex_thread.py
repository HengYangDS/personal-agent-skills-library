"""Read identity or a marked final reply through the original Codex app-server.

Only a later final_answer starting with [re:MARKER] qualifies. This reader
does not send messages, resume a thread, invoke a model or print tool output.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import select
import signal
import subprocess
import sys
import time
import uuid
from dataclasses import dataclass


class AppServerError(RuntimeError):
    """A bounded native request failed or its schema is unsupported."""


class AppServer:
    """One caller-owned POSIX stdio connection with an absolute deadline."""

    def __init__(self, deadline: float, request_timeout: float) -> None:
        self.deadline = deadline
        self.request_timeout = request_timeout
        self.next_id = 1
        self.buffer = b""
        self.process: subprocess.Popen[bytes] | None = None
        try:
            if os.name != "posix":
                raise AppServerError("this reader requires POSIX pipe handling")
            self.process = subprocess.Popen(
                ["codex", "app-server"],
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.DEVNULL,
                start_new_session=True,
            )
            assert self.process.stdin is not None and self.process.stdout is not None
            self.stdin = self.process.stdin.fileno()
            self.stdout = self.process.stdout.fileno()
            os.set_blocking(self.stdin, False)
            os.set_blocking(self.stdout, False)
            self.call(
                "initialize", {"clientInfo": {"name": "codex-thread-messaging", "version": "2"}}
            )
            self.send({"method": "initialized"}, self.deadline)
        except BaseException as error:
            self.close()
            if isinstance(error, (OSError, ValueError, AppServerError)):
                raise AppServerError(str(error)) from error
            raise

    @staticmethod
    def remaining(deadline: float) -> float:
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise AppServerError("caller or native request deadline expired")
        return remaining

    def send(self, message: dict, deadline: float) -> None:
        body = (json.dumps(message, ensure_ascii=False) + "\n").encode("utf-8")
        while body:
            if not select.select([], [self.stdin], [], self.remaining(deadline))[1]:
                raise AppServerError("native request write timed out")
            try:
                written = os.write(self.stdin, body)
            except BlockingIOError:
                continue
            if not written:
                raise AppServerError("app-server closed its input")
            body = body[written:]

    def read_line(self, deadline: float) -> bytes:
        while True:
            self.remaining(deadline)
            line, separator, rest = self.buffer.partition(b"\n")
            if separator:
                self.buffer = rest
                return line
            if not select.select([self.stdout], [], [], self.remaining(deadline))[0]:
                raise AppServerError("native request read timed out")
            try:
                chunk = os.read(self.stdout, 65536)
            except BlockingIOError:
                continue
            if not chunk:
                raise AppServerError("app-server closed before responding")
            self.buffer += chunk

    def call(self, method: str, params: dict) -> dict:
        deadline = min(self.deadline, time.monotonic() + self.request_timeout)
        request_id = self.next_id
        self.next_id += 1
        self.send({"id": request_id, "method": method, "params": params}, deadline)
        while True:
            try:
                reply = json.loads(self.read_line(deadline))
            except (ValueError, UnicodeError) as error:
                raise AppServerError("invalid native JSON response") from error
            if not isinstance(reply, dict):
                raise AppServerError("native response is not an object")
            if reply.get("id") != request_id:
                continue
            if "error" in reply:
                raise AppServerError(json.dumps(reply["error"], ensure_ascii=False))
            result = reply.get("result")
            if not isinstance(result, dict):
                raise AppServerError("native result is not an object")
            return result

    def close(self) -> None:
        process = self.process
        if process is None:
            return
        self.process = None
        try:
            if process.stdin is not None:
                process.stdin.close()
            self.signal_owned_group(process, signal.SIGTERM)
            try:
                process.wait(timeout=1)
            except subprocess.TimeoutExpired:
                pass
            # An exited leader can leave descendants in its owned session.
            self.signal_owned_group(process, signal.SIGKILL)
            process.wait()
        finally:
            if process.stdout is not None:
                process.stdout.close()

    @staticmethod
    def signal_owned_group(process: subprocess.Popen[bytes], sig: int) -> None:
        try:
            os.killpg(process.pid, sig)
        except ProcessLookupError:
            pass
        except PermissionError:
            # macOS can return EPERM when the child exits before killpg.
            if process.poll() is None:
                raise

    def __enter__(self) -> AppServer:
        return self

    def __exit__(self, *_: object) -> None:
        self.close()


@dataclass(frozen=True)
class Message:
    turn_id: str
    role: str
    phase: str | None
    text: str


def message(entry: dict) -> Message | None:
    item = entry.get("item")
    turn_id = entry.get("turnId")
    if not isinstance(item, dict) or not isinstance(turn_id, str):
        raise AppServerError("item/turnId schema is unsupported")
    if item.get("type") == "userMessage":
        content = item.get("content")
        if not isinstance(content, list):
            raise AppServerError("user content schema is unsupported")
        text = "".join(
            part["text"]
            for part in content
            if isinstance(part, dict)
            and part.get("type") == "text"
            and isinstance(part.get("text"), str)
        )
        return Message(turn_id, "user", None, text)
    if item.get("type") == "agentMessage":
        if not isinstance(item.get("text"), str):
            raise AppServerError("agent text schema is unsupported")
        return Message(turn_id, "agent", item.get("phase"), item["text"])
    return None


def since_marker(server: AppServer, thread: str, marker: str, pages: int) -> list[Message] | None:
    """Return the latest marked user and later agent messages across turns."""
    newer: list[Message] = []
    cursor = None
    seen_cursors: set[str] = set()
    for _ in range(pages):
        params = {"threadId": thread, "limit": 200, "sortDirection": "desc"}
        if cursor is not None:
            params["cursor"] = cursor
        result = server.call("thread/items/list", params)
        if not isinstance(result.get("data"), list):
            raise AppServerError("item-list data schema is unsupported")
        for entry in result["data"]:
            if not isinstance(entry, dict):
                raise AppServerError("item-list entry is not an object")
            found = message(entry)
            if found is None:
                continue
            if found.role == "user" and f"[msg:{marker}]" in found.text:
                return [found] + [item for item in reversed(newer) if item.role == "agent"]
            newer.append(found)
        cursor = result.get("nextCursor")
        if cursor is None:
            break
        if not isinstance(cursor, str) or cursor in seen_cursors:
            raise AppServerError("invalid or repeated pagination cursor")
        seen_cursors.add(cursor)
    return None


def final_reply(selected: list[Message] | None, marker: str) -> Message | None:
    if selected:
        for item in reversed(selected[1:]):
            if item.phase == "final_answer" and item.text.lstrip().startswith(f"[re:{marker}]"):
                return item
    return None


def finite_number(value: str, *, positive: bool = False) -> float:
    number = float(value)
    if not math.isfinite(number) or number < 0 or (positive and number == 0):
        raise argparse.ArgumentTypeError(
            "expected a finite " + ("positive" if positive else "nonnegative") + " number"
        )
    return number


def page_count(value: str) -> int:
    number = int(value)
    if number <= 0:
        raise argparse.ArgumentTypeError("pages must be positive")
    return number


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("thread")
    parser.add_argument("--meta", action="store_true")
    parser.add_argument("--marker", default="")
    parser.add_argument("--pages", type=page_count, default=30)
    parser.add_argument("--wait", type=finite_number, default=0)
    parser.add_argument("--interval", type=lambda v: finite_number(v, positive=True), default=60)
    parser.add_argument("--timeout", type=lambda v: finite_number(v, positive=True), default=30)
    options = parser.parse_args(argv)
    if options.meta and (options.marker or options.wait):
        parser.error("--meta cannot be combined with --marker or --wait")
    if not options.meta and not re.fullmatch(r"[A-Za-z0-9_.-]+", options.marker):
        parser.error(
            "--marker is required and must contain only letters, digits, dots, underscores or hyphens"
        )
    try:
        if str(uuid.UUID(options.thread)) != options.thread.lower():
            raise ValueError("noncanonical UUID")
    except ValueError:
        print("invalid thread id: expected a canonical UUID", file=sys.stderr)
        return 4
    deadline = time.monotonic() + (options.wait or options.timeout)
    selected = None
    try:
        with AppServer(deadline, options.timeout) as server:
            if options.meta:
                data = server.call(
                    "thread/read", {"threadId": options.thread, "includeTurns": False}
                ).get("thread")
                if not isinstance(data, dict):
                    raise AppServerError("thread/read schema is unsupported")
                if data.get("id") != options.thread.lower():
                    raise AppServerError("thread/read identity does not match the requested thread")
                print(
                    json.dumps(
                        {key: data.get(key) for key in ("id", "name", "preview", "cwd", "source")},
                        ensure_ascii=False,
                    )
                )
                return 0
            while True:
                selected = since_marker(server, options.thread, options.marker, options.pages)
                reply = final_reply(selected, options.marker)
                if reply is not None:
                    print(reply.text)
                    return 0
                remaining = deadline - time.monotonic()
                if not options.wait or remaining <= 0:
                    break
                time.sleep(min(options.interval, remaining))
                if time.monotonic() >= deadline:
                    break
    except (AppServerError, OSError) as error:
        print(f"app-server failure: {error}", file=sys.stderr)
        return 4
    if selected is None:
        print(f"marker not found in the inspected {options.pages}-page window", file=sys.stderr)
        return 3
    print("marked message delivered; no matching final_answer yet", file=sys.stderr)
    return 2


if __name__ == "__main__":
    def exit_on_signal(signum: int, _frame: object) -> None:
        # Let the existing finally blocks finish before another normal signal.
        signal.signal(signal.SIGINT, signal.SIG_IGN)
        signal.signal(signal.SIGTERM, signal.SIG_IGN)
        raise SystemExit(128 + signum)

    signal.signal(signal.SIGINT, exit_on_signal)
    signal.signal(signal.SIGTERM, exit_on_signal)
    sys.exit(main())
