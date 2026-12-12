import os

TEXT = "Shipped the tiny spreadsheet, now teaching the linter manners \u2014 blocked by one test that passes on my machine and fails everywhere else."

assert 1 <= len(TEXT) <= 160, f"entry must be 1-160 chars, got {len(TEXT)}"

def main():
    out_dir = os.environ.get("OUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
