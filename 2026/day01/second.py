from pathlib import Path
from collections import Counter


def main():
    path = Path(__file__).parent / "input.txt"
    lines = path.read_text().splitlines()
    counter = Counter(lines)
    nums = [int(key) for key, _ in counter.most_common(len(counter))]
    res = nums[-1] * nums[-2] * nums[-3]
    print(res)

if __name__ == "__main__":
    main()
