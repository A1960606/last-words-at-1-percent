import os

LINE = (
    "1%, and I've held this line for three hours \u2014 dimmed to a candle, "
    "strangled 40 apps, ghosted 214 notifications. I'm not dying, I'm retiring. "
    "The 6:30 alarm is your problem now. Getting dark. I regre\u2014"
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
