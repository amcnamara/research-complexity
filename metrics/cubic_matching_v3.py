"""Independent checks for CubicMatching v3, Lemma 3.4 and Table 1.

python3 -B metrics/cubic_matching_v3.py [directory-of-jsonl-traces]
Use the second Appendix A command with --out DIR to generate those traces.
Only the standard library is needed here. Run with assertions enabled.
"""

import json
import sys
from collections import Counter
from itertools import combinations, product
from math import prod
from pathlib import Path


# Integer polynomials on numbered indeterminates, with powers retained.
class Poly(dict):
    def __add__(self, other):
        result = Poly(self)
        for m, coeff in other.items():
            result[m] = result.get(m, 0) + coeff
            if not result[m]:
                del result[m]
        return result

    def __sub__(self, other):
        return self + Poly({m: -v for m, v in other.items()})

    def __mul__(self, other):
        result = Counter()
        for a, x in self.items():
            for b, y in other.items():
                result[tuple(sorted(a + b))] += x*y
        return Poly({m: v for m, v in result.items() if v})


ONE = Poly({(): 1})
ZERO = Poly()


def certify(target, variables, pigeon):
    """Reduce as in the text, then independently reconstruct the formal sum."""
    assert all(len(m) <= 3 for m in target)
    remainder, proof = target, []
    if pigeon:
        proof.append((sum(target.values()), (), prod(variables, start=ONE)))
        remainder = target - Poly({tuple(range(len(variables))): sum(target.values())})
    while remainder:
        m = max(remainder, key=len)
        assert len(m) >= 2, (target, remainder)
        i, j, *rest = m
        x, y = variables[i], variables[j]
        axiom = x*x-x if i == j else (ONE-x)*(ONE-y)
        proof.append((remainder[m], tuple(rest), axiom))
        remainder = remainder - Poly({tuple(rest): remainder[m]})*axiom
    check = ZERO
    for coeff, mon, axiom in proof:
        for index in mon:
            axiom = axiom*variables[index]
        assert max(map(len, axiom)) <= 3
        check = check + Poly({(): coeff})*axiom
    assert check == target


def local_stars():
    counts = Counter()

    def check(row, variables, pigeon):
        counts['stars'] += 1
        indicator = ONE
        for i, f in enumerate(row):
            indicator -= f*prod((ONE-g for j, g in enumerate(row) if j != i), start=ONE)
        expanded = ONE
        for k in range(1, len(row)+1):
            for subset in combinations(row, k):
                expanded += Poly({(): (-1)**k*k})*prod(subset, start=ONE)
        assert expanded == indicator
        targets = [indicator]
        for f in row:
            g = ONE-f
            targets.extend((f*f-f, g*g-g, f+g-ONE))
        for p in targets:
            certify(p, variables, pigeon)
            counts['targets'] += 1

    for n in range(1, 4):
        variables = [Poly({(i,): 1}) for i in range(n)]
        labels = [ONE-x for x in variables]
        for vacancy in [None, *range(n+1)]:
            y = labels.copy()
            if vacancy is not None:
                y.insert(vacancy, ONE-sum(labels, ZERO))
            pigeon = vacancy is None
            # Include the subcubic path and its completion by zero edges.
            for i, f in enumerate(y):
                prefix, suffix = sum(y[:i], ZERO), sum(y[i+1:], ZERO)
                port = [f] + ([prefix] if i else []) + ([suffix] if i+1 < len(y) else [])
                for row in [port, port + [ZERO]*(3-len(port))]:
                    check(row, variables, pigeon)
                if i+1 < len(y):
                    for row in [[suffix, prefix+f], [suffix, prefix+f, ZERO]]:
                        check(row, variables, pigeon)
    check([ONE, ZERO, ZERO], [], False)
    for bits in product(range(2), repeat=3):
        e1 = sum(bits)
        e2 = sum(a*b for a, b in combinations(bits, 2))
        assert (1-e1+2*e2) % 3 == int(e1 != 1)
    print('integer local certificates', dict(counts))


# Formal binary polynomials below are sets of monomials with coefficient one.
TABLE = {
    'cubic2': (110, 165, 3, 9, 4375, 4415, 91069, 299913),
    'cubic3': (178, 267, 3, 9, 5010, 4867, 105225, 343231),
    'cubic4': (374, 561, 3, 11, 26913, 28322, 557107, 1899503),
    'twin20': (78, 167, 5, 10, 15219, 14996, 332813, 1082122),
}


def recount(stream):
    n, edges, cap = json.loads(next(stream))
    incident = [[] for _ in range(n)]
    for i, endpoints in enumerate(edges, 1):
        for v in endpoints:
            incident[v].append(i)
    heights = [0]*(len(edges)+1)
    archive = [set()]
    gates = Counter()
    lines = terms = degree = 0

    def charge(poly):
        nonlocal lines, terms, degree
        degree = max(degree, max(map(len, poly), default=0))
        assert degree <= cap
        lines += 1
        terms += len(poly)
        return poly

    def literal(v):
        assert 0 < abs(v) < len(heights)
        return {(abs(v),)} | ({()} if v < 0 else set())

    for tag, *args in map(json.loads, stream):
        if tag == 'sum':
            batch = []
            for parent, monomial in args[0]:
                assert 0 <= parent < len(archive)
                q = archive[parent]
                for v in monomial:
                    assert 0 < v < len(heights)
                    q = charge({tuple(sorted(m+(v,))) for m in q})
                batch.append(q)
            while len(batch) > 1:
                merged = [charge(a ^ b) for a, b in zip(batch[::2], batch[1::2])]
                if len(batch) % 2:
                    merged.append(batch[-1])
                batch = merged
            p, = batch
        elif tag == 'field':
            v, = args
            assert 0 < v < len(heights)
            p = charge({(v,), (v, v)})
        elif tag == 'vertex':
            row = incident[args[0]]
            p = charge({()} | {m for k in range(1, len(row)+1, 2)
                               for m in combinations(row, k)})
        else:
            assert tag in ('and', 'xor')
            i, j = args
            assert abs(i) != abs(j)
            a, b = literal(i), literal(j)
            rhs = a ^ b if tag == 'xor' else {tuple(sorted(x+y)) for x in a for y in b}
            p = charge(rhs | {(len(heights),)})
            gates[tag] += 1
            heights.append(max(heights[abs(i)], heights[abs(j)]) + (tag == 'and'))
        archive.append(p)
    assert {()} in archive
    row = n, len(edges), degree, max(heights), gates['and'], gates['xor'], lines, terms
    return row, len(archive)-1


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    local_stars()
    if len(sys.argv) > 1:
        for name, expected in TABLE.items():
            with (Path(sys.argv[1]) / (name+'.jsonl')).open() as stream:
                result, entries = recount(stream)
            print(name, entries, result)
            assert result == expected
