"""Exact tests on prescribed contacts. Only local slope and value comparisons."""
from collections import Counter
from itertools import product
from pathlib import Path
from runpy import run_path

SOURCE = Path(__file__).resolve().parents[1] / "tickets"
P = run_path(str(SOURCE / "ac-escape-pruned-rank" / "fixtures.py"))
C = run_path(str(SOURCE / "ac-check-projection" / "stress.py"))
counts = Counter()


def missing_mark():
    # Two independent raw two-bit gaps, zero on different selected walls.
    # A zero substitution matches both values and loses both terminal germs.
    for a, b in ((0, 32), (32, 0)):
        q = [min(a+i, b+i) for i in (-1, 0, 1)]
        assert q == [-1, 0, 1]
        old = [max(0, -v) for v in q]
        assert old == [1, 0, 0]
        wrong = [max(0, -q[1]) for _ in q]
        assert wrong == [0, 0, 0]
        arms = [[max(0, -v-i) for i in (-1, 0, 1)] for v in (a, b)]
        assert arms.count(old) == 1
        counts["two-bit slope losses"] += 1


def grouped(values, actions):
    f, g = values
    keep = [i for i, mode in zip(P["RATIOS"], actions) if mode == "keep"]
    bypass = sum(f if mode == "left" else i*g
                 for i, mode in zip(P["RATIOS"], actions) if mode != "keep")
    return bypass + min(len(keep)*f, sum(keep)*g)


def test_masks():
    for kind in ("ordinary", "zero", "interior", "slack"):
        for center in ((True,) if kind == "slack" else (False, True)):
            for left, right in product(P["modes"](center), repeat=2):
                def sides(h):
                    return (P["side"](P["LEFT"], left, kind, h),
                            P["side"](P["RIGHT"], right, kind, h))

                tests = []
                for label in (P["U"], P["V"]):
                    base = P["contact"](label)
                    for direction in zip(*(P["normal"](x) for x in P["WORDS"])):
                        vals = [sides(tuple((h << 32)+cut*d for h, d in zip(base, direction)))
                                for cut in (-1, 0, 1)]
                        tests.append(vals)
                for actions in product(P["ACTIONS"], repeat=3):
                    counts["projection masks"] += 1

                    def raw(pair):
                        f, g = pair
                        return sum(P["arm"](mode, f, i*g)
                                   for i, mode in zip(P["RATIOS"], actions))

                    ok = 0
                    for h in (0, 11):
                        if raw(tests[h][1]) != 0:
                            continue
                        ok += 1
                        for vals in tests[h:h+11]:
                            assert [raw(q) for q in vals] == [grouped(q, actions) for q in vals]
                            counts["equal three-price terminal tests"] += 1
                    if ok == 2:
                        counts["two contacts"] += 1
                        assert actions == ("keep",)*3
                        # These are slope changes on a different wall.
                        for j in (1, 2, 3):
                            pairs = [sides(P["patch"](143, j, d)) for d in (-1, 0, 1)]
                            assert C["probe"]([raw(q) for q in pairs]) == 48
                            assert C["probe"]([grouped(q, actions) for q in pairs]) == (
                                144 if j == 2 else 0)
                            counts["third-wall changes"] += 1


def review_example():
    # Use the six-bit witness in stress.py. On all 64 assigned contacts,
    # the same two columns suffice for the ambient data of each ratio family.
    J = range(1, 65)
    for label in range(64):
        h = [sum(128**i for i in range(6) if (label ^ x) >> i & 1)
             for x in range(64)]
        start = (label // 4)*4
        h = h[start:start+4]
        rows = []
        for d in (-1, 0, 1):
            a, b, c, e = (4096*x+d for x in h)
            f, g = C["block"](a, b), C["block"](c, e)
            row = [min(f, j*g) for j in J]
            assert sum(row) == min(len(J)*f, sum(J)*g)
            assert all(63*v == (64-j)*row[0]+(j-1)*row[-1]
                       for j, v in zip(J, row))
            rows.append(row)
        assert not any(rows[1])
        assert rows[2] == ([8]*64 if label % 4 < 2 else [8*j for j in J])
        counts["six-bit incidences"] += 1

    # At the reviewer control's unrelated patch, the 64 separate
    # second differences are nonzero. The combined one has none here.
    for j in J:
        old, new = [], []
        for d in (-1, 0, 1):
            h = [2**28*(x.bit_count()-1)**2+(4*j+d)*(x & 1)+4*((x >> 1) & 1)
                 for x in range(8)]
            f, g = C["block"](*h[:2]), C["block"](*h[2:4])
            old.append([min(f, i*g) for i in J])
            new.append(min(len(J)*f, sum(J)*g))
        assert list(map(C["probe"], zip(*old))) == [8*(i == j) for i in J]
        assert C["probe"](new) == 0
        counts["six-bit unrelated probes"] += 1


def exceptional():
    # If collinear rows tie, two fixed distinct coefficients retain
    # a genuine bend. At one non-collinear pair another ratio can be necessary.
    for a, b in product(range(-8, 9), repeat=2):
        for j, l in product(range(1, 10), repeat=2):
            if j == l or (a, b) == (0, 0):
                continue
            assert a != j*b or a != l*b
            counts["collinear pairs"] += 1
    # gap f - 3g is the first word gap, with g strictly positive.
    # Ratios 1 and 2 alone would miss this legitimate crossing.
    for b in (1, 10, 10**64):
        assert [j for j in range(1, 10) if 3*b == j*b] == [3]
        counts["independent exceptions"] += 1


if __name__ == "__main__":
    missing_mark()
    test_masks()
    review_example()
    exceptional()
    for name, total in counts.items():
        print(name, total)
