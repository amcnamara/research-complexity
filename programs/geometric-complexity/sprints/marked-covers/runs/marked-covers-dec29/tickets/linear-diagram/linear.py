"""Print the three-row replacement as a literal based plat. See proof.md."""

import argparse
import json
import sys


def directions(n, word, down):
    """Pull the bottom cap matching back to the top. Ports here are zero-based."""
    origins = list(range(n))
    for letter in word:
        i = abs(letter)
        if not 1 <= i < n:
            raise ValueError("generator outside the plat")
        origins[i - 1], origins[i] = origins[i], origins[i - 1]
    mate = [0] * n
    for i in range(0, n, 2):
        a, b = origins[i:i + 2]
        mate[a], mate[b] = b, a
    top = [0] * n
    port = down - 1
    while not top[port]:
        top[port], top[mate[port]] = 1, -1
        port = mate[port] ^ 1
    if port != down - 1 or 0 in top:
        raise ValueError("the plat must be a knot")
    return top, [top[i] for i in origins]


def caps(n):
    return [[i, i + 1] for i in range(1, n, 2)]


def replace(source, period):
    n, word = source["strands"], source["crossings"]
    down = source.get("start_down", 1)
    if not all(type(v) is int for v in (n, down, period)):
        raise ValueError("expected integer width, starting port and period")
    if n < 2 or n % 2 or not 1 <= down <= n or period < 2 or period % 2:
        raise ValueError("invalid width, starting port or period")
    if not isinstance(word, list) or any(type(i) is not int for i in word):
        raise ValueError("expected a literal list of signed indices")
    if source.get("right_over_positive", True) is not True:
        raise ValueError("negate signed indices to import the opposite convention")
    if n > 2 * (len(word) + 1):
        raise ValueError("too few letters to join the cap pairs")

    top, bottom = directions(n, word, down)
    for key, expected in (("top_caps", caps(n)), ("bottom_caps", caps(n)),
                          ("top_directions", top), ("bottom_directions", bottom)):
        if key in source and source[key] != expected:
            raise ValueError("inconsistent " + key)

    braid = word
    if n == 2:
        n, braid = 4, word + [2]
        top, bottom = directions(n, braid, down)
    x, y = range(2, n, 2), range(1, n - 1, 2)
    agree = sum((a > 0) == (a % 2 == 0) for a in braid)
    delta = 1 if 2 * agree >= len(braid) else -1
    crossings, cuts = [], [0]

    def append(i, exponent=0):
        sign = delta if i % 2 == 0 else -delta
        count = period if not exponent else (1 if exponent == sign else period - 1)
        crossings.extend([sign * i] * count)
        cuts.append(len(crossings))

    for row in (x, y):
        for i in row:
            append(i)
    for a in braid:
        append(abs(a), 1 if a > 0 else -1)
    for i in x:
        append(i)
    return {
        "strands": n, "start_down": down, "right_over_positive": True,
        "top_caps": caps(n), "bottom_caps": caps(n),
        "top_directions": top, "bottom_directions": bottom,
        "slope": [1, 15], "crossings": crossings, "slot_cuts": cuts,
        "source_start": len(x) + len(y), "source_count": len(word),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("period", type=int)
    args = parser.parse_args()
    json.dump(replace(json.load(sys.stdin), args.period), sys.stdout, separators=(",", ":"))
    print()
