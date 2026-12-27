"""Controls for a single query that changes its description with the length."""
from itertools import product
from math import isqrt
from pathlib import Path
from random import Random
from runpy import run_path

# The reference is the direct fixed-word simulator in the opening sprint.
direct = run_path(str(Path(__file__).resolve().parents[6] / "heads.py"))["direct"]


def wrapped(word, table, cap, wanted):
    """Simulate the finite-state wrapper. Positions are private to the simulator."""
    tape = "<" + word + ">"
    seen = set()
    state = count = i = j = 0
    while abs(i - j) <= cap and (state, count, i, j) not in seen:
        seen.add((state, count, i, j))
        x, y = tape[i], tape[j]
        if state == 5:
            return False
        if state == 4:
            if x == y == ">":
                return count == wanted + 1
            a = b = 1
        else:
            state, a, b = table[state, x, y]
        a, b = a * (x != ">"), b * (y != ">")
        count = min(count + a, wanted + 2)
        i, j = i + a, j + b
    return False


def fixed_tables():
    keys = list(product(range(4), "<01>", "<01>"))
    # Halt with both heads at the left marker, only one moving, or loop.
    for action in [(4, 0, 0), (4, 1, 0), (4, 0, 1), (5, 0, 0), (0, 0, 0)]:
        yield dict.fromkeys(keys, action)
    yield {(q, x, y): (4 if x == ">" else 0, 1, 0) for q, x, y in keys}
    random = Random(417)
    for _ in range(24):
        yield {key: (random.randrange(6), random.randrange(2), random.randrange(2))
               for key in keys}


def main():
    comparisons = positives = queries = 0
    for table in fixed_tables():
        for cap_at in (lambda k: 0, lambda k: isqrt(k) + 1, lambda k: k + 1):
            exact = set()
            replies = set()
            for size in range(8):
                for bits in product("01", repeat=size):
                    w = "".join(bits)
                    cap = cap_at(size)
                    original = direct(w, table, cap)
                    if original:
                        exact.add(size)
                    for length in range(8):
                        result = wrapped(w, table, cap, length)
                        assert result == (original and size == length)
                        if result and size <= length:
                            replies.add(length)
                        positives += int(result)
                        comparisons += 1
            assert replies == exact
            queries += 8
    print(f"{comparisons} word checks, {positives} positive, {queries} bounded queries")


if __name__ == "__main__":
    main()
