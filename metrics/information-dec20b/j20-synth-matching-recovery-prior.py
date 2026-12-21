"""Exact checks for projection onto missed edges and prefix replacement."""
from itertools import permutations, product


def projections(m):
    # True triples are diagonal by relabeling. Rival columns are two permutations.
    tests = 0
    for p, q in product(permutations(range(m)), repeat=2):
        touched = [(1 << i) | (1 << p[i]) | (1 << q[i]) for i in range(m)]
        missing = [j for j in touched if j.bit_count() > 1]
        available = sum(1 << i for i in range(m) if touched[i].bit_count() > 1)
        assert all((e & available) == e for e in missing)
        total = 0
        mask = available
        while True:
            kept = mask
            for e in missing:
                if kept & e == e:
                    kept ^= e & -e
            assert not any(kept & e == e for e in touched)
            total += kept.bit_count()
            if mask == 0:
                break
            mask = (mask - 1) & available
        assert 4 * total >= len(missing) * 2**len(missing)
        tests += 1
    return tests


def histories(m, a, length):
    # Bias 1/a. Count every branch on a common probability denominator (2a)^length.
    limit = a*a//16
    tables = [frozenset((i, p[i], q[i]) for i in range(m))
              for p, q in product(permutations(range(m)), repeat=2)]
    edges = list(product(range(m), repeat=3))
    leaves = 0
    success_true = success_ref = 0
    for truth in tables:
        mass = [0, 0]
        counts = dict.fromkeys(edges, 0)

        def visit(step, pos, key, real, ref, late):
            nonlocal leaves, success_true, success_ref
            if step == length:
                leaves += 1
                mass[0] += real
                mass[1] += ref
                assert len(late) <= length//(limit+1)
                guess = tables[key % len(tables)]
                if len(guess & truth) >= 2:
                    success_true += real
                    success_ref += ref
                return
            edge = edges[pos]
            counts[edge] += 1
            passed = counts[edge] > limit
            in_set = int(edge in truth)
            for y in (-1, 1):
                # A positive reply repeats, a negative moves to a new candidate.
                nxt = pos if y == 1 else (pos + 1 + key % 5) % len(edges)
                visit(step+1, nxt, key*2+int(y > 0),
                      real*(a+y*in_set), ref*(a+y*in_set*passed),
                      late | {edge} if passed else late)
            counts[edge] -= 1

        visit(0, 0, 0, 1, 1, set())
        assert mass == [(2*a)**length]*2
    den = len(tables)*(2*a)**length
    assert 0 < success_true < den and 0 < success_ref < den
    assert success_true**2 * (a*a)**(m*limit) <= den * success_ref * (a*a+1)**(m*limit)
    return leaves


if __name__ == "__main__":
    print("permutation pairs", sum(projections(m) for m in range(1, 6)))
    print("adaptive paths", sum(histories(3, a, 10) for a in (4, 6, 8)))
