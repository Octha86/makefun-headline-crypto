from pathlib import Path

HEADLINE = (
    "CRYPTO DIES AT 9:03 A.M.; LAST EXCHANGE CALLS IT "
    "'ROUTINE MAINTENANCE' AS HOLDERS BEG FOR ONE MORE CANDLE"
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(HEADLINE, encoding="utf-8")


if __name__ == "__main__":
    main()
