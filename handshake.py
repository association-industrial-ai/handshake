"""Preview one task and its workspace agreement without writing or calling a model."""

import argparse
import re
from datetime import date
from pathlib import Path


def read_file(root: Path, name: str) -> str:
    path = (root / name).resolve(strict=True)
    if path.parent != root or not path.is_file():
        raise ValueError(f"{name} must be a regular file inside the workspace")
    value = path.read_text(encoding="utf-8-sig").strip()
    if not value:
        raise ValueError(f"empty {name}")
    return value


def task_history(log: str, task: str) -> list[str]:
    """Parse the flat log format. Reject ambiguous records instead of skipping them."""
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", task):
        raise ValueError("use a task ID such as T-17")
    entries = []
    for block in re.split(r"(?m)(?=^## )", log):
        if not block.startswith("## "):
            continue
        heading, _, body = block.partition("\n")
        fields = [part.strip() for part in heading[3:].split("|")]
        if len(fields) != 4 or not all(fields) or not body.strip():
            raise ValueError(f"incomplete record at {heading!r}")
        key, day, _, _ = fields
        if date.fromisoformat(day).isoformat() != day:
            raise ValueError(f"use YYYY-MM-DD at {heading!r}")
        if key == task:
            entries.append(block.rstrip())
    if not entries:
        raise ValueError(f"no records for {task}")
    return entries


def preview(workspace: Path, task: str) -> str:
    root = workspace.resolve(strict=True)
    agreement = read_file(root, "HANDSHAKE.md")
    entries = task_history(read_file(root, "THREAD.md"), task)
    return "\n\n".join([agreement, f"# {task} · shared history", *entries])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workspace", type=Path)
    parser.add_argument("task")
    args = parser.parse_args()
    try:
        result = preview(args.workspace, args.task)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(result)


if __name__ == "__main__":
    main()
