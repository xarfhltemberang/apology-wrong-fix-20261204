import os
from pathlib import Path

LINE = "Sorry, I confidently fixed the wrong bug: payments still fail, but now they fail in dark mode, with rounded corners and a tiny drumroll."

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
