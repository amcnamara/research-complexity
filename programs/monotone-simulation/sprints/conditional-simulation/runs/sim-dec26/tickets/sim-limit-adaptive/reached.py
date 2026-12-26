"""Exhaustive tiny decision trees and the binary-weight control."""
from itertools import product, permutations
from math import factorial


def tiny(n=2):
    words = list(range(1 << n))
    pairs = [(x, x | b, b) for x in words for b in (1, 2) if not b & x]
    increasing = [f for f in product((0, 1), repeat=len(words))
                  if all(f[x] <= f[y] for x, y, _ in pairs)]
    continuations = list(product(increasing, repeat=4))
    trees = circuits = tests = 0
    for root, lo, hi in product(increasing, repeat=3):
        # All second tests are allowed here, even if not ordered in the
        # preceding complemented bit. This is a relaxation of the circuit.
        run = [2*root[x]+(hi if root[x] else lo)[x] for x in words]
        assert all(run[x] <= run[y] for x, y, _ in pairs)
        T = 0
        for x, y, b in pairs:
            if run[x] != run[y]:
                T |= b
                assert any(g[x] < g[y] for g in (root, lo, hi))
        patterns = [s for s in words if s & T == s]
        assert all(run[x] == run[x & T] for x in words)
        trees += 1
        for outputs in continuations:
            answer = [outputs[run[x]][x] for x in words]
            B = 0
            for x, y, b in pairs:
                if answer[x] > answer[y]:
                    B |= b
                    assert run[x] < run[y]
            assert B & ~T == 0
            for x in words:
                u = (x & B).bit_count()
                count = 0
                for j in range(B.bit_count()+1):
                    test = any((s & x) == s and outputs[run[s]][(x & ~T) | s]
                               for s in patterns if (s & B).bit_count() == j)
                    assert u != j or test == answer[x]
                    count += int(u > j or (u == j and test))
                    tests += 1
                assert count == u+answer[x]
            circuits += 1
    return trees, circuits, tests


def weight_control():
    cases = 0
    for q in range(1, 11):
        K = 2**q-1
        visited = set()
        last = None
        for w in range(K+1):
            code = 0
            completed = 0
            for j in range(q):
                visited.add((j, code))
                half = 2**(q-j-1)
                test = int(w+completed >= 2**q-half)
                code = 2*code+test
                completed += (1-test)*half
            assert code == w and 1-(w & 1) == completed % 2
            assert last is None or code == last+1
            last = code
            cases += 1
        assert len(visited) == K
    return cases


def integrated():
    # Sum over random orders equals the integral of the pivotal count.
    # For the even-weight output a transcript pair admits a drop exactly
    # when the earlier weight was even.
    tests = 0
    for L in range(1, 8):
        for r in range(1, L+1):
            steps = falls = 0
            for order in permutations(range(L)):
                rank = 0
                for e in order:
                    if e < r:
                        steps += 1
                        falls += rank % 2 == 0
                        rank += 1
            total = bad = 0
            for x in range(1 << L):
                unused = r-(x & ((1 << r)-1)).bit_count()
                if unused:
                    w = x.bit_count()
                    prob = factorial(w)*factorial(L-1-w)
                    total += unused*prob
                    if (r-unused) % 2 == 0:
                        bad += unused*prob
            assert total == steps == r*factorial(L)
            assert bad == falls == ((r+1)//2)*factorial(L)
            tests += 1
    return tests


if __name__ == "__main__":
    print("two-test trees, circuits, cuts", *tiny())
    print("binary-weight cases", weight_control())
    print("integrated jump/fall pairs", integrated())
