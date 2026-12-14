import os

LINE = (
    "Sorry I'm late \u2014 my ojek driver cut through his cousin's "
    "wedding, and leaving before the rendang felt illegal."
)


def check_entry(line: str) -> None:
    """Campaign gate: one line, 1-140 characters, or fail before writing."""
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 140, f"entry is {len(line)} chars, gate is 1-140"


def main() -> None:
    check_entry(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
