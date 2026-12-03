"""Print an ERDsmith link that draws a T-SQL script as an ER diagram.

Usage: python erd_link.py [file.sql] [--select NAMES] [--editor]
The script comes from the file, or from stdin when no file is given. The link is plain (?sql=) while it fits,
compressed (?z=: UTF-8, raw DEFLATE, base64url without padding) when it doesn't.
"""

from __future__ import annotations

import argparse
import base64
import sys
import zlib
from urllib.parse import quote

SITE = "https://erdsmith.com"
LONGEST = 8000  # characters: CloudFront refuses a longer address


def packed(sql: str) -> str:
    deflate = zlib.compressobj(9, zlib.DEFLATED, -15)
    data = deflate.compress(sql.encode("utf-8")) + deflate.flush()
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def link(sql: str, select: str | None = None, editor: bool = False) -> str:
    base = f"{SITE}/editor/" if editor else f"{SITE}/sql-to-erd/"
    tail = f"&select={quote(select, safe=',.')}" if select and not editor else ""
    plain = f"{base}?sql={quote(sql, safe='')}{tail}"
    if len(plain) <= LONGEST:
        return plain
    short = f"{base}?z={packed(sql)}{tail}"
    if len(short) <= LONGEST:
        return short
    raise ValueError(f"The script is too long for a link ({len(short)} characters compressed, {LONGEST} at most): leave out columns or tables.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Print an ERDsmith link that draws a T-SQL script as an ER diagram.")
    parser.add_argument("file", nargs="?", help="the .sql file; stdin when left out")
    parser.add_argument("--select", help="tables, columns or foreign keys to highlight, separated by commas")
    parser.add_argument("--editor", action="store_true", help="open the script in the ERDsmith editor instead of a picture")
    args = parser.parse_args()
    if args.file:
        with open(args.file, encoding="utf-8-sig") as f:
            sql = f.read()
    else:
        sql = sys.stdin.read()
    if not sql.strip():
        print("No SQL given.", file=sys.stderr)
        return 1
    try:
        print(link(sql, args.select, args.editor))
    except ValueError as e:
        print(e, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
