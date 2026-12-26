"""Exact finite checks. Each construction operates only on explicit lists and small controls."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, perm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"ge-unary-ratio"))
from rounding import clean, expand, EMPTY, group
from shares import BITS, cube, words, gate, value, multiply, scaled


def incidences(delay, length):
    rows = [("u", "a0"), ("u",)]
    for i in range(delay+length):
        rows.extend([(f"a{i}", f"c{i}"), (f"b{i}", f"c{i}"),
                     (f"a{i}", f"b{i}", f"a{i+1}") + (("u",) if i < delay else ())])
    return rows


def weights(delay, length, seed):
    w = {"u": 1, "a0": seed}
    for i in range(delay+length):
        a = w[f"a{i}"]
        w.update({f"b{i}": a, f"c{i}": 1-a, f"a{i+1}": int(i >= delay)-2*a})
    return w


def dual(delay, length):
    coeff = [1, -1]
    for i in range(delay+length):
        coeff = [-2*v for v in coeff] + [1, -1, 1]
        coeff[1] -= int(i < delay)
    return coeff


def incidence_check(delay, length):
    rows = incidences(delay, length)
    delta = Q(1, 3*(-2)**delay)
    a, b = [weights(delay, length, seed) for seed in (0, delta)]
    left, right = [], []
    for i, row in enumerate(rows):
        left.append(sum(a[j] for j in row))
        right.append(sum(b[j] for j in row))
        assert left[-1] == 1 and right[-1] == 1+delta*int(i == 0)
    coeff = dual(delay, length)
    col = Counter()
    for row, c in zip(rows, coeff):
        for j in row:
            col[j] += c
    assert {j: w for j, w in col.items() if w} == {f"a{delay+length}": 1}
    assert sum(coeff)*3 == 1-(-2)**length
    assert sum(map(abs, coeff)) <= 6*2**(delay+length)
    rounded = {j: round(delta*v) for j, v in a.items()}
    assert all((delta*v).denominator != 2 for v in a.values())
    late = [i for i, row in enumerate(rows) if i >= 2+3*(delay+1)
            and sum(rounded[j] for j in row)]
    assert late and set(rows[0]).isdisjoint(rows[late[0]])
    return late[0]


def step(prefix, count, v, downward):
    # Bits are indexed from 1 to count-1, with endpoints one and zero.
    pairs = ((v-1, int(downward)), (v, int(not downward)))
    if any((i == 0 and b != 1) or (i == count and b != 0) for i, b in pairs):
        return None
    return frozenset(((prefix, i), b) for i, b in pairs if 0 < i < count)


def signed_steps(prefix, count):
    for v in range(1, count+1):
        for down in (True, False):
            u = step(prefix, count, v, down)
            if u is not None:
                yield v, u, 1 if down else -1


def selector(n, h):
    parts = []
    bad = set()
    for i in range(h):
        part = []
        for v, p, c in signed_steps(("p", i), n):
            if c == -1:
                bad.add(p)
            for k, q, b in signed_steps(("q", v), h-1):
                if c == 1 and b == -1:
                    bad.add(p | q)
                part.append((p | q, c*b))
        parts.append(part)
    for i, j in combinations(range(h), 2):
        for v, w in product(range(1, n+1), repeat=2):
            base = step(("p", i), n, v, True) | step(("p", j), n, w, True)
            if v == w:
                bad.add(base)
            else:
                for k in range(1, h):
                    bad.add(base | step(("q", v), h-1, k, True)
                            | step(("q", w), h-1, k, True))
    terms = {EMPTY: 1}
    for part in parts:
        terms = clean(multiply(terms.items(), part))
    assert expand(terms.items()) == {EMPTY: 1}
    assert all(any(b <= u for b in bad) for u in terms)
    return terms, bad


def marker_cubes(n, h):
    for assignment in permutations(range(1, n+1), h):
        # Choose a single common hole for all selected labels.
        u = EMPTY
        for i, v in enumerate(assignment):
            u |= step(("p", i), n, v, True) | step(("q", v), h-1, 1, True)
        assert any(not b for _, b in u)
        yield u


def prefix_bits(prefix, size, target):
    return {((prefix, i), int(i < target)) for i in range(1, size)}


def signed_law(n, h, selected):
    measures = Counter()
    selected = tuple(selected)
    base = set().union(*(prefix_bits(("p", i), n, v) for i, v in enumerate(selected)))
    for r in range(h):
        for subset in combinations(selected, r):
            for holes in permutations(range(1, h), r):
                injection = dict(zip(subset, holes))
                fixed = set(base)
                for v in range(1, n+1):
                    fixed.update(prefix_bits(("q", v), h-1, injection.get(v, 1)))
                measures[frozenset(fixed)] += Q((-1)**(h-1-r), perm(h-1, r))
    assert sum(measures.values()) == 1
    assert sum(map(abs, measures.values())) <= 2**h-1
    return {x: v for x, v in measures.items() if v}


def selector_test(n, h):
    terms, bad = selector(n, h)
    markers = set(marker_cubes(n, h))
    assert len(markers) == perm(n, h)
    assert all(terms[u] == 1 for u in markers)
    for selected in combinations(range(1, n+1), h):
        law = signed_law(n, h, selected)
        for u in set(terms) | bad:
            touched = {v for ((kind, v), _), _ in u if kind == "q"}
            if set(selected) - touched:
                assert sum(w for x, w in law.items() if u <= x) == 0
    print("selector", n, h, "clauses", len(bad), "merged terms", len(terms),
          "unique negative-literal branches", len(markers))


def pivots():
    # Exact pivot reconstruction on a privately padded cube.
    for length in range(1, 6):
        padded = [cube(range(length+1), (1,)+bits)
                  for bits in product(BITS, repeat=length)]
        for w in (43, -85, 171):
            for offset in range(len(padded)):
                ordered = padded[offset:] + padded[:offset]
                g = group(dict.fromkeys(ordered, w), length+1)
                scale = Q(1, 48)
                actual = clean((u, sign*round(scale*c)) for c, terms in g
                               for u, sign in terms)
                assert actual == dict.fromkeys(padded, round(scale*w))
    print("all private pivots passed")


def assembly(delay, length, m):
    # Omit the new private pads, whose four-to-many sum is one.
    rows = incidences(delay, length)
    jset = sorted(set().union(*rows))
    next_id = len(rows)
    blocks = {}
    def tree(ids):
        nonlocal next_id
        p = ids[0]
        errors = []
        for q in ids[1:]:
            r = next_id
            next_id += 1
            errors.extend(gate(p, q, r, m)[1])
            p = r
        return p, errors
    root, initial = tree(list(range(len(rows))))
    common = list(value(root, m, 0)) + scaled(initial, -1)
    for j in jset:
        z, errors = tree([i for i, row in enumerate(rows) if j in row])
        blocks[j] = list(value(z, m)) + errors
    delta = Q(1, 3*(-2)**delay)
    w = weights(delay, length, 0)
    r = weights(delay, length, delta)
    rounded = clean((u, round(-delta*c*w[j])) for j in jset for u, c in blocks[j])
    # No row is shared between the initial incidence and a late incidence.
    witness = incidence_check(delay, length)
    assert sum(round(-delta*w[j]) for j in rows[witness])
    for seed, wt in ((0, w), (delta, r)):
        proof = common + [item for j in jset for item in scaled(blocks[j], wt[j])]
        assert expand(proof + scaled(value(0, m), -seed)) == {EMPTY: 1}
    sp = expand(rounded.items())
    assert all(expand(multiply([(cube([(0, i) for i in range(m)], word), 1)],
                               [(frozenset((x, 1) for x in key), c) for key, c in sp.items()]))
               for word in words(m, 1))
    # Check actual merging on B-source outputs after positive expansion of S.
    terms, _ = selector(4, 3)
    kept = set()
    for raw in marker_cubes(4, 3):
        assert terms[raw] == 1
        full = raw | next(value(0, m))[0]
        cleaned = clean(multiply([(full, 1)],
                        [(frozenset((x, 1) for x in key), c) for key, c in sp.items()]))
        assert cleaned and kept.isdisjoint(cleaned)
        kept.update(cleaned)
    print("assembly", delay, length, m, "late row", witness,
          "surviving cubes from 24 marked blocks", len(kept))


if __name__ == "__main__":
    for n in (4, 8, 16, 32):
        incidence_check(n, n*n)
    pivots()
    for n in (3, 4, 5, 6):
        selector_test(n, 3)
    assembly(4, 9, 1)
    assembly(4, 9, 2)
    for h in (3, 4, 5):
        m, n = h*h, 2**(h*h)
        d = m+4*h+1
        print("h n d escape support_floor", h, n, d, d+m,
              comb(n, h)//comb(d+m-1, h))
