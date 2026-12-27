"""Exact finite checks for the grammar cutoff. Uses no external packages."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product


# A rule (parent, letter, children) emits its letter only on a forget.
# At most one active vertex suffices for all grammar fixtures below.
def check_nice(active, rules, start):
    assert active[start] == ""
    for p, output, children in rules:
        x = active[p]
        ys = [active[i] for i in children]
        if output:
            assert output in ("G", "B") and not x and ys == [output]
        elif not ys:
            assert not x
        elif len(ys) == 2:
            assert ys == [x, x]
        else:
            assert x and ys == [""]


def diagonal(start, rules, cap):
    # Least fixed point inside the square of coordinate counts up to cap.
    reach = defaultdict(set)
    while True:
        changed = False
        for p, out, children in rules:
            g, b = int(out == "G"), int(out == "B")
            new = set()
            for parts in product(*(reach[c] for c in children)):
                x = g + sum(a for a, _ in parts)
                y = b + sum(a for _, a in parts)
                if max(x, y) <= cap:
                    new.add((x, y))
            if new - reach[p]:
                changed = True
                reach[p].update(new)
        if not changed:
            return sorted(2*x for x, y in reach[start] if x == y and x)


def determinant(rows):
    a = [[Fraction(x) for x in row] for row in rows]
    assert all(len(row) == len(a) for row in a)
    ans = Fraction(1)
    for i in range(len(a)):
        j = next((r for r in range(i, len(a)) if a[r][i]), None)
        if j is None:
            return 0
        if i != j:
            a[i], a[j] = a[j], a[i]
            ans = -ans
        ans *= a[i][i]
        for j in range(i+1, len(a)):
            t = a[j][i] / a[i][i]
            a[j] = [x-t*y for x, y in zip(a[j], a[i])]
    assert ans.denominator == 1
    return ans.numerator


def sharp(depth, nice):
    # One mandatory B and any number of G per block.
    if nice:
        live = ["", "", "G", "B"]
        rules = [(0, "G", (2,)), (0, "B", (3,)),
                 (2, "", (0,)), (3, "", (1,)), (1, "", ())]
    else:
        live = ["", ""]
        rules = [(0, "G", (0,)), (0, "B", (1,)), (1, "", ())]
    start = 0
    for _ in range(depth):
        rules.append((len(live), "", (start, start)))
        start = len(live)
        live.append("")
    if nice:
        check_nice(live, rules, start)
    q = len(live)
    assert len(rules) == q+1
    flow = [[int(p == i) - cs.count(i) for p, _, cs in rules] for i in range(q)]
    counts = [[int(letter == c) for _, letter, _ in rules] for c in "GB"]
    # Last unknown is the common number of letters of each kind.
    d = determinant([row+[0] for row in flow] + [row+[-1] for row in counts])
    numerator = determinant(counts + [row for i, row in enumerate(flow) if i != start])
    assert abs(d) == 1 and abs(numerator) == 2**depth
    bound = 2**(q-(3 if nice else 1))
    assert 2*abs(numerator) == bound
    assert diagonal(start, rules, bound) == [bound]
    return bound


def opposed():
    # A choice of 2 extra good or 3 extra bad forgets returns to the start.
    live = [""]
    rules = [(0, "", ())]
    for letter, period in [("G", 2), ("B", 3)]:
        a = 0
        for i in range(period):
            b = len(live)
            live.append(letter)
            c = 0 if i+1 == period else len(live)
            if c:
                live.append("")
            rules.extend([(a, letter, (b,)), (b, "", (c,))])
            a = c
    check_nice(live, rules, 0)
    assert diagonal(0, rules, 30) == [12, 24, 36, 48, 60]


def joined_path():
    # Two branches share a centre, but their leaves using slot 1 are distinct.
    # Directions in this test are from empty leaf toward empty root.
    intro, forget = Counter(), Counter()
    for leaf in ["left", "right"]:
        intro.update(["centre", leaf])
        forget.update([leaf])
    forget.update(["centre"])
    assert intro == {"centre": 2, "left": 1, "right": 1}
    assert forget == {"centre": 1, "left": 1, "right": 1}
    assert 2*intro["centre"] == intro.total() and 2*forget["centre"] != forget.total()


if __name__ == "__main__":
    for nice_terms in (False, True):
        print("coloured nice" if nice_terms else "untyped",
              [sharp(d, nice_terms) for d in range(7)])
    opposed()
    joined_path()
    print("opposite periods and shared centre passed")
