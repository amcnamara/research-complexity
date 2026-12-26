"""Small finite checks of the symmetrized game in mark.md, not a HC implementation."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import prod


def moving_pairs():
    checks = 0
    for v in range(4, 9):
        for c in range(1, v // 2 + 1):
            outside = [(x, y) for x, y in combinations(range(v), 2) if y >= c]
            for inside in permutations(range(c)):
                for rest in permutations(range(c, v)):
                    move = inside + rest
                    a = sum(move[x] != x for x in range(c))
                    b = sum(move[x] != x for x in range(c, v))
                    touched = sum({move[x], move[y]} != {x, y} for x, y in outside)
                    assert touched >= a*(v-c)
                    assert 2*touched >= b*(v-2)
                    checks += 1
    return checks


def repetitions():
    # Independent draws from a nonuniform distribution on four orbit types.
    w = (1, 2, 3, 4)
    checks = 0
    for k in (2, 4, 6, 8):
        total = 0
        for z in product(range(len(w)), repeat=k):
            if all(z.count(i) >= 2 for i in set(z)):
                assert len(set(z)) <= k//2
                total += prod(w[i] for i in z)
            checks += 1
        # Refine k^k by the actual number of nonsingleton partitions.
        bound = {2: 1, 4: 4, 6: 41, 8: 715}[k]
        assert total <= bound * (max(w)*sum(w))**(k//2)
    return checks


def conditional_game():
    # Each entry misses one of three marks in each of two types.
    # Use one of three cyclic translations of the miss assignments.
    marks = list(product(range(3), repeat=2))
    w = (2, 5)
    gains = {}
    for row in range(3):
        for adversary in marks:
            gains[row, adversary] = F(sum(
                w[z] for z, choice in enumerate(adversary)
                if choice != (z+row) % 3), sum(w))
    # No pure entry works on every challenge. An average can.
    assert all(min(gains[i, a] for a in marks) == 0 for i in range(3))
    assert all(sum(gains[i, a] for i in range(3)) / 3 == F(2, 3) for a in marks)
    count = 0
    for j in range(1, 31):
        for a in range(j+1):
            for b in range(j+1-a):
                mix = (a, b, j-a-b)
                best = min(sum(mix[i]*gains[i, col] for i in range(3))/j
                           for col in marks)
                direct = sum(F(w[z], sum(w))*min(
                    sum(mix[i] for i in range(3) if choice != (z+i) % 3)
                    for choice in range(3)) for z in range(2)) / j
                assert best == direct and best <= F(2, 3)
                count += 1
    return count


def equivariance():
    # Unique relabelling on a rigid graph makes transport single-valued.
    n = 6
    edges = [(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (2, 5)]
    orbit = set()
    for pi in permutations(range(n)):
        key = frozenset(tuple(sorted((pi[x], pi[y]))) for x, y in edges)
        assert key not in orbit
        orbit.add(key)
    return len(orbit)


if __name__ == "__main__":
    print("pair actions, collision words", moving_pairs(), repetitions())
    print("mixtures, transports", conditional_game(), equivariance())
