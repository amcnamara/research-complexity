"""Supervisor adverse check for the simultaneous query upper bound.

Run from the checkout with python3 -B. Cross-check the CONSTRUCT and CHECK
schedules only if their local bytes still match the two published revisions.
These seven families put both tile ceilings on a common jump while the address
formula remains fixed. The check includes fallback and fully charged padding.
It tests cost accounting. The general budget proof is in slq-check-address,
and the signed composition and attribution to Lee are in slq-address.
"""
from math import comb, lcm
from pathlib import Path
from runpy import run_path
from subprocess import check_output


def pinned(ticket, name, revision, function):
    path = Path(__file__).resolve().parents[1] / "tickets" / ticket / name
    root = Path(check_output(["git", "rev-parse", "--show-toplevel"],
                             cwd=path.parent, text=True).strip())
    frozen = check_output(["git", "show", revision + ":" + path.relative_to(root).as_posix()],
                          cwd=root)
    if path.read_bytes() != frozen:
        raise RuntimeError(f"{ticket}/{name} differs from {revision}")
    return run_path(str(path))[function]


AUTHOR = "52d3832efddadcbab801a26b948cb0cea38712a3"
REVIEW = "abd149c26812e2b05651285c69e6307c2260ebcd"


def path_shape(side):
    bits = (side**4 - 1).bit_length()
    rows = cols = leaves = 1
    while bits >= 65536:
        m = bits // 64
        e = 2 * ((bits - 1).bit_length() + 1)
        length = m + e
        rows *= (1 << m) - 2 * (length + 1)
        cols *= (1 << m) * comb(length, e)
        # Adjacent-term recurrence starts with the all-first-four-products count.
        term = 4**length
        subtotal = term
        for j in range(1, e + 1):
            term, rem = divmod(term * (length + 1 - j), 4*j)
            assert not rem
            subtotal += term
        leaves *= subtotal
        bits //= 2
    g = (side.bit_length()-1) // (bits+1)
    assert g
    return rows*g, cols, leaves, ((1 << (bits+1)) - 1)**g


def test(log_side, schedule, counts):
    anchor = 3 << (log_side-1)
    spec = path_shape(anchor)
    height, width, n, entries = spec
    period = lcm(height, width)
    base = (anchor // period) * period
    x, y = base // height, base // width
    costs = []
    for side in (base - 1, base, base + 1):
        assert path_shape(side) == spec
        assert side.bit_length() == log_side+1
        # Full price for a partial last row tile AND a partial last column tile.
        a, tail = divmod(side, height)
        b, fringe = divmod(side, width)
        price = n * (a + bool(tail)) * (b + bool(fringe))
        paid = min(price, side**2)
        used = paid*entries if price < side**2 else paid
        assert entries <= side and used <= side**3
        assert paid * log_side <= (1 << 20) * side**2
        # Cross-check both immutable implementations.
        author, reviewer = schedule(side), counts(side)
        assert (author[0], author[2], author[4]) == reviewer[1:]
        assert author[3] == (price < side**2)
        assert author[4] == 10000*paid//side**2
        costs.append(price)
    assert costs[0] == costs[1] == n*x*y
    assert costs[2] - costs[1] == n*(x+y+1)
    print(log_side, 'both ceilings jump, fast', price < side**2, flush=True)


if __name__ == '__main__':
    assert __debug__, "Run with assertions enabled"
    schedule = pinned("slq-address", "test_address.py", AUTHOR, "schedule")
    counts = pinned("slq-check-address", "stress.py", REVIEW, "counts")
    for length in (65665, 89341, 131303, 239837, 296207, 533101, 1048583):
        test(length, schedule, counts)
