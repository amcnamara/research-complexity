"""Finite checks for priority lists on upper-closed positive inputs."""
from collections import Counter
from itertools import combinations, product
from random import Random


def rows():
    edges = list(combinations(range(5), 2))
    stars = [[i for i, edge in enumerate(edges) if u in edge] for u in range(5)]
    for a in product(range(2), repeat=10):
        yield tuple(1 << sum(a[e] << i for i, e in enumerate(star))
                    for star in stars)


TOP = 65535


def test_masks(base):
    # For each sampled edge assignment use one common coherent row.
    # Each site is free with probability 1/2, top and singleton each 1/4.
    # Sum over site choices exactly after conditioning on the row.
    patterns = list(product((0, 1, -1), repeat=5))
    sums = Counter()
    for row in base:
        for terms in patterns:
            ways = 1
            for bit, table in zip(terms, row):
                if bit == 1:
                    ways *= 3 + bool(table & 1)
                elif bit == -1:
                    ways *= 2 + (not (table & 1))
                else:
                    ways *= 4
            sums[terms] += ways
    for terms, ways in sums.items():
        t = sum(bool(b) for b in terms)
        independent = (t+4)//5
        assert ways*8**independent <= len(base)*4**5*7**independent
    # Sampling incompatible rows at adjacent sites would fail.
    assert not any(row[0] == 1 and row[1] == 2 for row in base)
    print('coherent rows, signed masks, inconsistent adjacent pair', len(base),
          len(sums), 1)


def matches(word, term):
    return all(bool(word[i] & (1 << j)) == bit for i, j, bit in term)


def play(word, lists):
    node = 1
    for _ in range(3):
        _, bit = next(r for r in lists[node] if matches(word, r[0]))
        node = 2*node + bit
    return node


def test_priority(base):
    # A finite positive domain, including strict supersets. Record the
    # attainable outputs before choosing any witnesses or fixing any sites.
    rng = Random(3028)
    words = base + [tuple(v | rng.randrange(65536) for v in row)
                    for row in base] + [(TOP,)*5]
    seen = set()
    skipped = erased = 0
    for _ in range(100):
        menu = []
        for i in range(4):
            lists = {}
            for node in range(1, 8):
                rules = []
                for j in range(6):
                    term = [(rng.randrange(5), rng.randrange(16), rng.randrange(2))
                            for _ in range(1+rng.randrange(3))]
                    rules.append((term, rng.randrange(2)))
                lists[node] = rules + [([], rng.randrange(2))]
            menu.append(lists)
        targets = {x: rng.choice([play(x, L) for L in menu]) for x in words}
        live = set(words)
        fixed = set()
        chosen = []
        for L in menu:
            node = 1
            for _ in range(3):
                for term, answer in L[node]:
                    witness = next((x for x in sorted(live) if matches(x, term)), None)
                    if witness is None:
                        skipped += 1
                        continue
                    touched = {i for i, _, _ in term}
                    fixed.update(touched)
                    live = {x for x in live if all(x[i] == witness[i] for i in touched)}
                    assert witness in live
                    node = 2*node + answer
                    break
            chosen.append(node)
            assert all(play(x, L) == node for x in live)
        assert {targets[x] for x in live} <= set(chosen)
        seen.update(chosen)
        erased += len(set(words)-live)
    assert skipped and erased and len(seen) == 8
    print('menus, skipped rules, attained leaves', 100, skipped, len(seen))


if __name__ == '__main__':
    base = list(rows())
    test_masks(base)
    test_priority(base)
