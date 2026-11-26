#!/usr/bin/env python3
"""The Production Database Apology — one line, written to /output/entry.txt."""

LINE = "I'm sorry \u2014 I deleted the production database, then spent forty minutes apologizing to the backup server, which, it turns out, was also me."


def verify_output() -> None:
    with open("/output/entry.txt", "rb") as f:
        data = f.read()
    assert data.decode("utf-8") == LINE, "output does not match LINE"
    print(f"verified {len(data)} bytes, byte-identical")


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be whitespace-only"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to /output/entry.txt")
    verify_output()


if __name__ == "__main__":
    main()
