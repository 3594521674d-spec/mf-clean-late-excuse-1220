from pathlib import Path

LINE = "Sorry I'm late: my fiddle-leaf fig dropped one leaf as I was leaving, and I'm sitting with it until it apologizes in writing."


def main():
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
