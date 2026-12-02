from pathlib import Path


def main():
    path = Path(__file__).parent / "input.txt"
    lines = path.read_text().splitlines()
    ...


if __name__ == "__main__":
    main()
