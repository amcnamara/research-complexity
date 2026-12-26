"""Small checks of the structural probability and substitution arguments."""

from collections import defaultdict
from itertools import combinations, product
from math import comb
from replay import bit, block


def guard(w):
    # w is a single block of four bits, stored low bit first.
    return bool(w & 3) and bool(w & 12)


def masks():
    choices = [block(code) for code in range(8)]
    peak = [0, 0]
    trials = 0
    for flags in product(range(6), repeat=4):
        def image(w):
            return sum(bit(w | 32, k) << i for i, k in enumerate(flags))

        for flip in (False, True):
            high = low = 0
            for x, y in choices:
                a, b = (image(15 ^ y), image(15 ^ x)) if flip else (image(x), image(y))
                assert a & b == a
                high += guard(a) and b & y == b
                low += not guard(b) and a & x == x
                trials += 1
            assert max(high, low) <= len(choices) // 2
            peak = [max(peak[0], high), max(peak[1], low)]
    print("four-port substitutions", trials, "max event counts per 8", peak)

    # Two levels. Check every high minterm and low maxterm conditioned on
    # every lower and upper endpoint respectively.
    xs, ys = defaultdict(list), defaultdict(list)
    for blocks in product(choices, repeat=4):
        x, y = (sum(pair[j] << (4*i) for i, pair in enumerate(blocks)) for j in (0, 1))
        xs[x].append(y)
        ys[y].append(x)
    minterms, maxterms = [], []
    for i, j in product((0, 1), (2, 3)):
        for a, b in product((5, 6, 9, 10), repeat=2):
            minterms.append((a << (4*i)) | (b << (4*j)))
    for i in (0, 2):
        for a, b in product((3, 12), repeat=2):
            maxterms.append(65535 ^ ((a << (4*i)) | (b << (4*(i+1)))))
    hm = max(sum(v & y == v for y in law) / len(law) for law in xs.values() for v in minterms)
    lm = max(sum(x & u == x for x in law) / len(law) for law in ys.values() for u in maxterms)
    assert hm == lm == .25
    print("two levels", len(xs), len(ys), "conditional tests",
          len(xs)*len(minterms)+len(ys)*len(maxterms), "maxima", hm, lm)


def pins():
    # A touched rail-pair fixes its valid value. Enumerate the enlarged
    # family which imposes no requirements on that pair's value before pins.
    r = 4
    pairs = list(combinations(range(r), 2))
    def encoded(c):
        return tuple(bit(c, i) for i in range(r)) + tuple(bit(c, i)^bit(c, j) for i, j in pairs)
    codes = [encoded(c) for c in range(1 << r)]
    index = {bits: c for c, bits in enumerate(codes)}
    successes = [0, 0]
    largest = [0, 0]
    for p in product(range(3), repeat=len(pairs)+r):
        for dual in (0, 1):
            answers = set()
            changed = {}
            for c, w in enumerate(codes):
                w1 = tuple(z if z < 2 else b ^ dual for b, z in zip(w, p))
                d = index.get(w1)
                if d is None:
                    continue
                successes[dual] += 1
                if dual or d != c:
                    answers.add(d)
                for i in range(r):
                    if bit(c, i) != bit(d, i):
                        assert changed.setdefault((i, bit(d, i)), d) == d
            largest[dual] = max(largest[dual], len(answers))
            assert len(answers) <= (2 if dual else 2*r)
    print("pin prescriptions per mode", 3**len(codes[0]), "valid pairs", successes,
          "max list sizes", largest)


def arrows():
    # All maps on four indices. Self-loops mean missing edges.
    count = overlaps = 0
    for f in product(range(4), repeat=4):
        stack = []
        live = set(range(4))
        while live:
            low = min(live, key=lambda v: sum(f[x] == v for x in live))
            near = {x for x in live if f[x] == low or x == f[low]} - {low}
            assert len(near) <= 2
            stack.append((low, near))
            live.remove(low)
        color = {}
        for v, near in reversed(stack):
            color[v] = min({0,1,2} - {color[x] for x in near})
        for i in range(3):
            origins = {x for x in range(4) if color[x] == i and f[x] != x}
            dest = {f[x] for x in origins}
            assert origins.isdisjoint(dest)
            overlaps += len(dest) < len(origins)
        count += 1
    print("functional graphs", count, "classes with repeated destinations", overlaps)


def pyramid(p, m):
    # Compare the layered circuit and the least triple closure on all sets
    # of legal inputs for these miniature parameters.
    first = 1
    vertex = {}
    for i in range(p):
        for j in range(i+1):
            vertex[i,j] = list(range(first, first+m))
            first += m
    assert first + 1 == m*comb(p+1, 2) + 2
    steps = []
    for j in range(p):
        steps.extend((0,0,v) for v in vertex[p-1,j])
    for i in reversed(range(p-1)):
        for j in range(i+1):
            steps.extend(product(vertex[i+1,j], vertex[i+1,j+1], vertex[i,j]))
    steps.extend((x, y, first) for x, y in product(vertex[0,0], repeat=2))
    assert len(steps) <= 16 and len(steps) == len(set(steps))
    yes = 0
    for assignment in range(1 << len(steps)):
        new = {0}
        selected = [step for i,step in enumerate(steps) if bit(assignment, i)]
        for a,b,c in selected:
            if a in new and b in new:
                new.add(c)
        closure = {0}
        while True:
            nxt = closure | {c for a,b,c in selected if a in closure and b in closure}
            if nxt == closure:
                break
            closure = nxt
        assert new == closure
        yes += first in closure
    print("pyramid", p, m, "legal triples", len(steps), "inputs", 1 << len(steps), "yes", yes)


if __name__ == "__main__":
    masks()
    pins()
    arrows()
    pyramid(2, 2)
    pyramid(4, 1)
