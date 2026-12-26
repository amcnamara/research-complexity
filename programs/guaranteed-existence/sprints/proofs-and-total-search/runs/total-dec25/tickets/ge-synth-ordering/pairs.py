"""Exact checks for independent directed pairs, without proof search."""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, permutations
from pathlib import Path
import runpy
import sys


def domains(n):
    labels = range(n)
    edges = list(permutations(labels, 2))
    return labels, edges, {e: 1 << i for i, e in enumerate(edges)}


def difference(n):
    """Return 2n times the perturbation from the uniform order moments."""
    labels, _, bit = domains(n)
    masks = Counter()
    for v in labels:
        leaves = [u for u in labels if u != v]
        trees = [([(v, u) for u in leaves], 2)]
        for i, j in permutations(leaves, 2):
            trees.append(([(v, u) for u in leaves if u != j] + [(i, j)], 1))
        for tree, weight in trees:
            for s in range(1 << len(tree)):
                edges_of_tree = [e[::-1] if s >> k & 1 else e for k, e in enumerate(tree)]
                change = weight if s.bit_count() % 2 else -weight
                mask = sum(bit[e] for e in edges_of_tree)
                assert not masks[mask]
                masks[mask] = change
                for (a, b), (c, d) in permutations(edges_of_tree, 2):
                    if b == c:
                        high = mask | bit[a, d]
                        assert not masks[high]
                        masks[high] = change
    return masks


def moments(n):
    labels, edges, bit = domains(n)
    changes = difference(n)

    @lru_cache(None)
    def change(pos, neg):
        if neg == 0:
            return changes[pos]
        e = neg & -neg
        return change(pos, neg ^ e) - change(pos | e, neg ^ e)

    def sources():
        for a, b in combinations(labels, 2):
            both = bit[a, b] | bit[b, a]
            yield both, 0, False
            yield 0, both, False
        for a, b, c in permutations(labels, 3):
            yield bit[a, b] | bit[b, c], bit[a, c], False
        for v in labels:
            yield 0, sum(bit[u, v] for u in labels if u != v), True

    assert change(0, 0) == 0
    count = 0
    for pos, neg, star in sources():
        used = pos | neg
        free = [e for e in bit.values() if not used & e]
        for k in range(n-used.bit_count()+1):
            for new in combinations(free, k):
                plus = pos | sum(new)
                # Only stars survive on genuine orders. At most one extra edge.
                base = 0
                if star:
                    if k == 0:
                        base = 2
                    else:
                        (u, v) = edges[new[0].bit_length()-1]
                        base = 2 if bit[v, u] & neg else 1
                value = base + change(plus, neg)  # scale 2n
                if value:
                    raise AssertionError((n, pos, neg, new, value))
                count += 1
    print("annihilated positive refinements", n, count)
    return True


def generator(path):
    assert sha256(path.read_bytes()).hexdigest() == (
        "20868823505654ec13abc924848e40afefeb5b24712d6b006d676df6133cbe20")
    return runpy.run_path(str(path))["shared"]


def pull_up(n, shared):
    labels, _, bit = domains(n)
    src = []
    for a, b in combinations(labels, 2):
        both = bit[a, b] | bit[b, a]
        src.extend([(both, 0), (0, both)])
    for a, b, c in permutations(labels, 3):
        src.append((bit[a, b] | bit[b, c], bit[a, c]))
    for v in labels:
        src.append((0, sum(bit[u, v] for u in labels if u != v)))

    costs = Counter()
    occurrences = 0

    def print_term(c, word):
        nonlocal occurrences
        pos = sum(bit[e] for e, val in word.items() if val)
        neg = sum(bit[e] for e, val in word.items() if not val)
        assert any(p & pos == p and q & neg == q for p, q in src)
        assert not pos & neg
        costs[pos, neg] += c
        occurrences += 1

    def change(c, word, pair):
        sign = 1 if word.pop(pair) else -1
        other = pair[::-1]
        assert other not in word
        print_term(c*sign, {**word, pair: 1, other: 1})
        print_term(-c*sign, {**word, pair: 0, other: 0})
        word[other] = int(sign < 0)

    count = n
    for c, wins in shared(list(labels)):
        word = {(min(i, j), max(i, j)): int(i < j) for i, j in wins}
        for a, b, d in combinations(labels, 3):
            if {(a, b), (b, d), (d, a)} <= wins:
                break
            if {(b, a), (d, b), (a, d)} <= wins:
                change(c, word, (b, d))
                break
        else:
            raise AssertionError("missing triangle")
        print_term(c, word)
        count += 1
    for v in labels:
        word = {(min(i, v), max(i, v)): int(v < i) for i in labels if i != v}
        for i in labels:
            if v < i:
                change(1, word, (v, i))
        print_term(1, word)
    width = max((p | q).bit_count() for p, q in costs)
    assert occurrences == 2*(count-n) + n*n and width == n+1
    # Uniform mean square of residual, scaled by 2^(2n+2).
    costs[0, 0] -= 1
    residual = sum((c*d) << (2*width-(p | q | r | s).bit_count())
                   for (p, q), c in costs.items() for (r, s), d in costs.items()
                   if not ((p & s) or (q & r)))
    assert residual == 0
    del costs[0, 0]
    assert len(costs) == occurrences and all(abs(c) == 1 for c in costs.values())
    print("lift: n, original, uses, merged support, mass, width",
          n, count, occurrences, sum(c != 0 for c in costs.values()),
          sum(map(abs, costs.values())), width)


if __name__ == "__main__":
    for size in (5, 6):
        assert moments(size)
    base = generator(Path(sys.argv[1]))
    for size in range(3, 11):
        pull_up(size, base)
