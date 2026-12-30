"""Fixed regression on the published four-label sparse mask, with integer scores."""
from collections import Counter
from hashlib import sha256
from itertools import permutations, product
from pathlib import Path
import sys

SOURCE = (Path(__file__).resolve().parents[5] / "cancellation-boundary" / "runs"
          / "cancellation-boundary-dec29" / "tickets" / "sparse-count")
for name, digest in [
    ("prices.py", "ebad009efd216583b0b28a8ad2de80c724503cc3457a3dd519b5926aa53f1532"),
    ("mask.py", "35147fb1aaffce8dcc6dded5bf1c61f84983d5a948dadaaa8601b2d7347769ac"),
]:
    if sha256((SOURCE / name).read_bytes()).hexdigest() != digest:
        raise SystemExit("Check the source against sparse-count at 3fd99ebb1")
sys.path.insert(0, str(SOURCE))
import prices


def check():
    plan = prices.placements(4)
    base = prices.primary(*plan)
    orders = list(product(permutations(range(2)), repeat=2))
    tests = [prices.probes(plan, order) for order in orders]
    (_, reader), = [(u, v) for u, v, edge in plan[1] if edge == (0, 1)]
    # Every probe rewards each of the six spare flags strictly.
    assert all(c["y", i] == 6 for c, _ in tests for i in range(12, 18))
    hist = [Counter() for _ in tests]
    for x in product((0, 1), repeat=4):
        for states in product(prices.STATES, repeat=6):
            a = prices.record(x, plan[1], states)
            deficit = 18 - prices.dot(base, a)
            assert deficit >= 0
            for table, (c, h) in zip(hist, tests, strict=True):
                loss = h - prices.dot(c, a)
                assert loss >= deficit
                table[deficit, loss, x[0], x[1], a["z", reader]] += 1

    for table in hist:
        assert table.total() == 250000
        # Loss at multiplier 5 is loss at 6 minus deficit.
        assert sum(v for (d, l, *_), v in table.items() if l == 0) == 6
        assert sum(v for (d, l, *_), v in table.items() if d == l > 0) == 2
        assert table[1, 1, 1, 1, 0] > 0
        for bonus in (-7, -1, 0, 1, 2, 3, 17, 100):
            legal = max(bonus, 2)
            soft = max(legal, 1 + bonus)
            for d, l, x, y, z in table:
                score = bonus*x + 2*y - l
                assert score <= (soft if d else legal)
                if score == soft and d:
                    assert bonus >= 1 and x == y == 1
                if score == soft and not d:
                    assert bonus <= 1 and x == 0 and y == 1 and l == 0
            assert table[0, 0, 0, 1, 0] and table[0, 0, 1, 0, 0]
        for scale in (0, 1, 2, 17, 100):
            # The single combined field has unbounded excess.
            for d, l, x, y, z in table:
                assert scale*(x + y - z) - l <= (2*scale - 1 if d else scale)
    print("4 orders x 250000 records, 6 true + 2 false ties at 5 for each")
    print("Fixed penalty 6, 8 single-field tests and 5 combined-field tests per order passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    check()
