import os

CALL = (
    "BTC bounces to $47,200 in 48 hours: a $42,500 wick that closed "
    "back at $45,400 is forced selling spent, not a floor giving way."
)


def main() -> None:
    assert 1 <= len(CALL) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CALL)


if __name__ == "__main__":
    main()
