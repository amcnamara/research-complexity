"""Switch costs in the independent two-position model, and path count estimates."""
from itertools import product
from fractions import Fraction


def prices():
    tested = 0
    # Simultaneous construction with optimum row alphabet on every switch.
    for matched in product((True, False), repeat=6):
        blocks = (all(matched[:2]), matched[2], matched[3], all(matched[4:]))
        s = [1, all(matched[:2]), all(matched[:3]), not all(matched[4:]), 0]
        fails = [i for i in range(4) if blocks[i] and s[i] and not s[i+1]]
        assert fails == ([2] if all(matched) else [])
        tested += 1
    print("simultaneous switch table patterns", tested)
    for m in (2, 3):
        for cut in (2, 3, 4):
            # Disjoint pairs of prefix and suffix tuples.
            rows = [a+b for a, b in zip(product(range(m), repeat=cut),
                                        product(range(m), repeat=6-cut))]
            assert len(rows) == m**min(cut, 6-cut)
            for first, second in product(rows, repeat=2):
                if first == second:
                    continue
                a = next(i for i in range(cut) if first[i] != second[i])
                b = next(i for i in range(cut, 6) if first[i] != second[i])
                # 1 means a disagreement with the selected forbidden word.
                mismatch = {(a, second[a]), (b, first[b])}
                for row, singleton in ((first, b), (second, a)):
                    bits = [(i, row[i]) in mismatch for i in range(6)]
                    assert sum(bits) == 1 and bits[singleton]
                    # Every safe switch sequence has the same value at the cut.
                    blocks = (any(bits[:2]), bits[2], bits[3], any(bits[4:]))
                    safe = []
                    for x in product((0, 1), repeat=3):
                        s = [1, *x, 0]
                        if not any(s[i] and not s[i+1] and not blocks[i] for i in range(4)):
                            safe.append(s[cut-1])
                    assert set(safe) == {int(row == first)}
            print("m", m, "prefix length", cut, "forced row classes", len(rows))


def copies():
    maximum = Fraction(0)
    for m in range(2, 13):
        missing = Fraction(m-1, m)**17
        gap = 1-(1-missing)**2
        assert 2*gap < 1
        maximum = max(maximum, gap)
    print("maximum unmarked probability bound", float(maximum))


if __name__ == "__main__":
    prices()
    copies()
