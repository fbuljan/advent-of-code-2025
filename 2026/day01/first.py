from pathlib import Path
from collections import Counter


def main():
    path = Path(__file__).parent / "input.txt"
    lines = path.read_text().splitlines()
    counter = Counter(lines)
    nums = [int(key) for key, _ in counter.most_common(3)]
    res = 1
    for num in nums:
        res *= num
    print(res)

if __name__ == "__main__":
    main()
