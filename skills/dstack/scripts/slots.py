"""Host-wide reservations for autonomous workers. Python 3 standard library."""
import argparse
import json
import os
from pathlib import Path
import sqlite3
import uuid


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=Path.home() / ".local/state/dstack/slots.sqlite3")
    cmds = parser.add_subparsers(dest="command", required=True)
    cmds.add_parser("list")
    reserve = cmds.add_parser("reserve")
    reserve.add_argument("project")
    reserve.add_argument("issue", help="Canonical GitHub issue URL")
    reserve.add_argument("branch")
    bind = cmds.add_parser("bind")
    bind.add_argument("reservation")
    bind.add_argument("thread", help="Worker thread link")
    release = cmds.add_parser("release")
    release.add_argument("reservation")
    args = parser.parse_args()
    os.umask(0o077)
    args.db.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(args.db, timeout=15) as db:
        db.row_factory = sqlite3.Row
        db.execute("""CREATE TABLE IF NOT EXISTS slots (
            reservation TEXT PRIMARY KEY, project TEXT NOT NULL, issue TEXT UNIQUE NOT NULL,
            branch TEXT NOT NULL, thread TEXT, created TEXT DEFAULT CURRENT_TIMESTAMP)""")
        db.execute("BEGIN IMMEDIATE")
        if args.command == "reserve":
            # Same issue must compare equal however its URL was typed.
            args.issue = args.issue.strip().rstrip("/").lower()
            if db.execute("SELECT 1 FROM slots WHERE issue=?", (args.issue,)).fetchone():
                raise SystemExit("Issue already reserved")
            capacity = int(os.environ.get("DSTACK_SLOTS", "2"))
            if db.execute("SELECT COUNT(*) FROM slots").fetchone()[0] >= capacity:
                raise SystemExit(f"All {capacity} worker slots are occupied")
            token = uuid.uuid4().hex
            db.execute("INSERT INTO slots(reservation,project,issue,branch) VALUES(?,?,?,?)",
                       (token, args.project, args.issue, args.branch))
            print(token)
        elif args.command == "bind":
            changed = db.execute("UPDATE slots SET thread=? WHERE reservation=? AND (thread IS NULL OR thread=?)",
                                 (args.thread, args.reservation, args.thread)).rowcount
            if not changed:
                raise SystemExit("Unknown reservation or already bound to another worker")
        elif args.command == "release":
            db.execute("DELETE FROM slots WHERE reservation=?", (args.reservation,))
        else:
            print(json.dumps([dict(row) for row in db.execute("SELECT * FROM slots ORDER BY created")], indent=2))


if __name__ == "__main__":
    main()
