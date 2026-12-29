"""Print one literal surgery diagram. See proof.md for the conventions."""

import argparse
import json
import sys


def orientations(n, word, down):
    """Trace one component from a downward top port (one-based)."""
    if n < 2 or n % 2 or not 1 <= down <= n:
        raise ValueError("invalid width or top port")
    origin = list(range(n))
    for letter in word:
        i = abs(letter)
        if not 1 <= i < n:
            raise ValueError("generator outside the plat")
        origin[i - 1], origin[i] = origin[i], origin[i - 1]
    end = [0] * n
    for j, i in enumerate(origin):
        end[i] = j
    signs = [0] * n
    i = down - 1
    while not signs[i]:
        other = origin[end[i] ^ 1]
        signs[i], signs[other] = 1, -1
        i = other ^ 1
    if 0 in signs or i != down - 1:
        raise ValueError("plat must have one component")
    return signs, [signs[j] for j in origin]


def rows(b, braid, period):
    """Generate rows as (signed index, multiplicity) slots before expansion."""
    def wing(letters, reflected):
        for letter in letters:
            for start in ((1, 2) if reflected else (2, 1)):
                row = []
                for i in range(start, 2 * b, 2):
                    e = (letter == i) - (letter == -i)
                    if reflected:
                        row.append((-i, (4 - 2 * e) * period))
                    else:
                        row.append((i, 4 * period + e))
                yield row

    yield from wing(braid, False)
    for r in range(1, 4 * b):
        count = (4 if r == 2 * b else 2) * period
        yield [(-i, count) for i in range(1 + r % 2, 2 * b, 2)]
    yield from wing(reversed(braid), True)


def caps(n):
    return [[i, i + 1] for i in range(1, n, 2)]


def emit(source, period, stream):
    """Use only the source plat. Write one signed integer per crossing."""
    n, word = source["strands"], source["crossings"]
    down = source.get("start_down", 1)
    if (type(n) is not int or type(down) is not int or type(period) is not int
            or not isinstance(word, list) or any(type(j) is not int for j in word)):
        raise ValueError("expected integers and a literal list of signed indices")
    if period < 2 or period % 2:
        raise ValueError("expected a positive even period")
    if source.get("right_over_positive", True) is not True:
        raise ValueError("negate indices to import the opposite convention")
    if n > 2 * (len(word) + 1):
        raise ValueError("too few letters to connect the cap pairs")
    top, bottom = orientations(n, word, down)
    for key, expected in (("top_caps", caps(n)), ("bottom_caps", caps(n)),
                          ("top_directions", top), ("bottom_directions", bottom)):
        if key in source and source[key] != expected:
            raise ValueError("inconsistent " + key)
    pairs = n // 2
    b = max(4, pairs)
    braid = word + [2 * j for j in range(pairs, b)]
    top, bottom = orientations(2 * b, braid, down)
    header = {
        "strands": 2 * b, "start_down": down,
        "top_caps": caps(2 * b), "bottom_caps": caps(2 * b),
        "top_directions": top, "bottom_directions": bottom,
        "right_over_positive": True, "slope": [1, 15],
    }
    write = stream.write
    write(json.dumps(header)[:-1] + ',"crossings":[')
    for r, row in enumerate(rows(b, braid, period)):
        write(',\n' if r else '\n')
        for j, (letter, count) in enumerate(row):
            if j:
                write(',')
            token = str(letter)
            write(token)
            blocks, tail = divmod(count - 1, 1024)
            for _ in range(blocks):
                write((',' + token) * 1024)
            write((',' + token) * tail)
    write('\n]}\n')


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("period", type=int)
    args = parser.parse_args()
    emit(json.load(sys.stdin), args.period, sys.stdout)
