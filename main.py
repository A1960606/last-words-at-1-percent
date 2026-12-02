import os

LINE = (
    "1%. Tell my 214 unread notifications I died as I lived \u2014 ignoring them. "
    "Delete my screenshots, water my crops in that farm game, and tell my 6:30 "
    "alarm it finally won. I regret noth\u2014"
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
