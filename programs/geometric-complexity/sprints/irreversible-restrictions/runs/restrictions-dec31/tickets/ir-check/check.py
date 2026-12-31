"""Exact positive-ray values and the union of all selected paths, n = 2."""

from dataclasses import dataclass
from fractions import Fraction
from itertools import product


@dataclass(frozen=True)
class Wire:
    # value = base + t*slope for all sufficiently small t > 0
    jet: tuple
    strict: frozenset = frozenset()

    def __add__(self, other):
        a, b = self.jet
        c, d = other.jet
        return Wire((a + c, b + d), self.strict | other.strict)

    def __rmul__(self, scalar):
        a, b = self.jet
        return Wire((scalar * a, scalar * b), self.strict if scalar else frozenset())


ZERO = Wire((0, 0))
SMALL = Fraction(1, 16)


def evaluate(case, q, d, eps=None, fix=None, cap=True):
    x, y, pair = (Wire(jet) for jet in zip(q, d))
    labels = set()

    def compare(label, a, b):
        assert label not in labels
        labels.add(label)
        if fix and label == fix[0]:
            return (a, b)[fix[1]]
        top = max(a.jet, b.jet)
        paths = frozenset().union(*(v.strict for v in (a, b) if v.jet == top))
        if a.jet[0] != b.jet[0]:
            paths |= {label}
        return Wire(top, paths)

    def minimum(label, a, b):
        return -1 * compare(label, -1 * a, -1 * b)

    if eps is not None:
        r = eps * minimum("min", compare("absX", x, -1 * x),
                          compare("absY", y, -1 * y))

    def gate(name, a, b):
        p = compare(name, a, b)
        if eps is None:
            return p
        lower = p + (-1) * r
        left = compare(name + ".l", a, lower)
        right = compare(name + ".r", b, lower)
        z = compare(name + ".z", left, right)
        return minimum(name + ".cap", z, p + r) if cap else z

    if case == "opposite":
        out = gate("p", x, y)
    else:
        p = gate("p", x, ZERO)
        u = gate("u", pair, ZERO)
        h = gate("h", p, p + u)
        out = 2 * p + (-3) * gate("v", h, ZERO)
    return out, labels


def main():
    rays = old_strict = center_errors = slope_errors = 0
    grid = list(product((-1, 0, 1), repeat=3))
    for case in ("opposite", "shared"):
        for q, d in product(grid, repeat=2):
            if 0 not in q[:2] or (0, 0) in zip(q[:2], d[:2]):
                continue
            old, gates = evaluate(case, q, d)
            new, labels = evaluate(case, q, d, SMALL)
            assert len(labels) == 5 * len(gates) + 3
            assert new.jet == old.jet and not new.strict
            rays += 1
            old_strict += bool(old.strict)
            for fix in product(gates, (0, 1)):
                before = evaluate(case, q, d, fix=fix)[0].jet
                after = evaluate(case, q, d, SMALL, fix)[0].jet
                assert before[0] == after[0]
                if before != old.jet:
                    # Test even the sign on this particular ray.
                    assert (before < old.jet) == (after < old.jet)
                    assert after != old.jet
                    if before[0] != old.jet[0]:
                        center_errors += 1
                    else:
                        slope_errors += 1

    for y, slot in [(1, 0), (-1, 1)]:
        q = (0, y, 0)
        fix = ("p", slot)
        d = (1, 0, 0)
        true = evaluate("opposite", q, d)[0].jet
        assert evaluate("opposite", q, d, SMALL, fix)[0].jet[0] != true[0]
        assert evaluate("opposite", q, d, SMALL, fix, cap=False)[0].jet == true
        # A formal tie choice confined to the zero hyperplane can reach p.
        assert "p" in evaluate("opposite", q, (0, 0, 1), SMALL)[0].strict

    q = (0, 1, -1)
    for sign, slot, err in [(-1, 0, -2), (1, 1, 1)]:
        d = (sign, 0, 0)
        true = evaluate("shared", q, d)[0].jet
        for eps in (0, SMALL, 1, 2):
            fixed = evaluate("shared", q, d, eps, ("p", slot))[0].jet
            assert fixed == (true[0], true[1] + err * max(0, 1 - eps))
    print(f"{rays} rays, {old_strict} originally reach a strict gate, 0 after")
    print(f"{center_errors} center errors, {slope_errors} slope-only errors preserved")
    print("Opposite slots, missing cap, radius-zero paths and large scale checked")


if __name__ == "__main__":
    main()
