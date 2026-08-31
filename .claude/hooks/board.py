"""Write one line to board/events.jsonl for every event the reel board draws.

PreToolUse on Agent gives the LAUNCH. PostToolUse on Agent gives the RETURN.
PostToolUse on TodoWrite and the edit tools give the board and the file changes.
Never blocks, never fails a tool.
"""
import json
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "board", "events.jsonl")

OWNER = {
    "designer": "design",
    "copywriter": "words",
    "builder": "build",
    "auditor": "audit",
}


def emit(kind, **fields):
    row = {"t": round(time.time(), 3), "kind": kind}
    row.update(fields)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(row, ensure_ascii=False) + "\n")


def main():
    payload = json.load(sys.stdin)
    event = payload.get("hook_event_name") or ""
    tool = payload.get("tool_name") or ""
    inp = payload.get("tool_input") or {}

    if tool == "Agent":
        who = inp.get("subagent_type") or ""
        if who in OWNER and event == "PreToolUse":
            emit("spawn", who=who, lane=OWNER[who])
        return

    if event != "PostToolUse":
        return

    if tool == "TodoWrite":
        todos = inp.get("todos") or []
        if isinstance(todos, str):
            try:
                todos = json.loads(todos)
            except Exception:
                todos = []
        items = []
        for t in todos:
            text = t.get("content") if isinstance(t, dict) else str(t)
            if not text:
                continue
            who = next((v for k, v in OWNER.items() if "(%s)" % k in text), "")
            items.append({"text": text.split(" (")[0], "who": who})
        emit("board", items=items)

    elif tool in ("Edit", "Write", "MultiEdit"):
        emit("edit", file=os.path.basename(inp.get("file_path") or ""))

    elif tool == "Read":
        name = os.path.basename(inp.get("file_path") or "")
        if name:
            emit("read", file=name)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
