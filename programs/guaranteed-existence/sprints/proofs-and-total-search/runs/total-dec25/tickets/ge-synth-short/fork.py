"""Local truth tables and a new numerator with the original formula generator."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from hashlib import sha256
from itertools import combinations
from math import comb, lcm
from pathlib import Path
import runpy

src = Path(__file__).resolve().parent.parent / "ge-surplus-short" / "prices.py"
assert sha256(src.read_bytes()).hexdigest() == (
    "467469c622c394c1a06fd4788f946be856c44a294d150a926e3c6c2335214fe7")
old = runpy.run_path(str(src))


def repair(root, args, guard=()):
    if root not in args:
        return

    def leaves(v):
        if v in args:
            for child in args[v]:
                yield from leaves(child)
        else:
            yield v

    a, b = args[root]
    yield 1, (*guard, a, -root)
    yield 1, (*guard, -a, b, -root)
    yield -1, (*guard, -a, -b, root)
    yield from repair(a, args, (*guard, -b))
    yield from repair(b, args, (*guard, *(-i for i in leaves(a))))


@cache
def trees(h, first):
    if h == 1:
        return [(first, {})]
    result = []
    for k in range(1, h):
        for a, left in trees(k, first):
            for b, right in trees(h-k, first+2*k-1):
                v = first+2*h-2
                result.append((v, {**left, **right, v: (a, b)}))
    return result


def masks(word):
    assert len(set(map(abs, word))) == len(word)
    return (sum(1 << (v-1) for v in word if v > 0),
            sum(1 << (-v-1) for v in word if v < 0))


def local(max_h):
    total, shapes = 0, 0
    for h in range(2, max_h+1):
        for root, args in trees(h, 1):
            shapes += 1
            leaves = [v for v in range(1, root+1) if v not in args]
            tests = list(combinations(leaves, 2))
            for z, (a, b) in args.items():
                tests.extend([(a, -z), (b, -z), (z, -a, -b)])
            tests = list(map(masks, tests))
            words = [(s, *masks(w)) for s, w in repair(root, args)]
            assert len(words) == 3*(h-1)
            assert all((p | q).bit_count() <= h+1 and
                       any(a & p == a and b & q == b for a, b in tests)
                       for _, p, q in words)
            private = set()
            for u in range(1 << root):
                total += 1
                weight = sum((u >> (i-1)) & 1 for i in leaves)
                y = u >> (root-1)
                assert sum(s for s, p, q in words if u & p == p and not u & q) == (
                    int(weight > 0)-y)
                bad = [j for j, (p, q) in enumerate(tests) if u & p == p and not u & q]
                if len(bad) == 1 and abs(weight-y) == 1:
                    private.add(bad[0])
            assert len(private) == comb(h, 2) + 3*(h-1)
    print("ordered shapes, assignments", shapes, total)


def board_check(n, sparse, pad):
    b = old["Board"](n, sparse, True)
    b.plus = False  # retain the formula but request only the old leaf numerator
    base = list(b.numerator())
    b.plus = True
    for tree in b.hole_trees:
        base.extend(repair(tree.root, tree.args))
    raw = []
    if pad:
        assert sparse
        original, b.clauses = b.clauses, []
        splits = {}
        for clause in original:
            if len(clause) == 2:
                z = b.bit()
                b.clauses.extend([(*clause, z), (*clause, -z)])
                splits[frozenset(clause)] = z
            else:
                b.clauses.append(clause)
        for sign, word in base:
            # Only choose the binary source when the term requires one.
            if any(len(c) == 3 and frozenset(c) <= frozenset(word) for c in original):
                raw.append((sign, word))
            else:
                z = next(z for pat, z in splits.items() if pat <= frozenset(word))
                raw.extend([(sign, (*word, z)), (sign, (*word, -z))])
        assert all(len(set(map(abs, c))) == 3 for c in b.clauses)
        assert (b.inputs, len(b.clauses), b.occurrences()) == (42*n, 69*n, 18)
    else:
        raw = base
    count = (69*n if pad else 38*n) if sparse else 3*n**3+3*n*(2*n-1)
    assert len(raw) == count
    coeff = defaultdict(Q)
    for c, y in b.reciprocal():
        for sign, word in raw:
            key = frozenset(word+y)
            if all(-i not in key for i in key):
                coeff[key] += sign*c
    assert all(coeff.values())
    old["check_entries"](b, coeff)
    assert len(coeff) == (2*count-n*(5 if pad else 3))*2**(n-1)
    cost = sum(map(abs, coeff.values()))
    degree = max(map(len, coeff))
    assert cost == Q(count, n) - Q(4 if pad else 2, n+1)
    assert degree <= (n+7+int(pad) if sparse else 3*n+1)
    assert max(map(abs, coeff.values())) == Q(1, 2*n-1)
    assert lcm(*(v.denominator for v in coeff.values())) == lcm(*range(1, 2*n+1))
    if n <= 4:
        old["square_error"](b, coeff)
    print(n, "triple" if pad else "sparse" if sparse else "dense",
          b.inputs, len(coeff), cost, degree)


if __name__ == "__main__":
    local(6)
    for t in range(3, 7):
        for sparse, pad in [(False, False), (True, False), (True, True)]:
            board_check(t, sparse, pad)
