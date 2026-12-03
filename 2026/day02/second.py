from pathlib import Path
from typing import Counter


def main():
    path = Path(__file__).parent / "input.txt"
    program = path.read_text().splitlines()[0]
    counter = Counter(program)
    program = counter['r'] * 'r' + counter['v'] * 'v' + counter['b'] * 'b' + counter['g'] * 'g' + counter['y'] * 'y' + counter['o'] * 'o'
    d = { 'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    curr = 'r'
    total = 0
    for ch in program:
        curr_pos = d[curr]
        desired_pos = d[ch]
        dx = desired_pos - curr_pos
        if dx <= 0:
            dx += 6
        total += dx
        curr = ch
    print(total)


if __name__ == "__main__":
    main()