"""Finite controls for the ceiling and growing dimension comparisons."""
from itertools import combinations, product
from math import comb


def scores():
    pairs = 0
    for low in range(2):
        for high in range(15, 17):
            for w in range(17):
                for t in range(17):
                    yes, no = max(w-low, 0), max(high-w-t, 0)
                    for err in range(4):
                        if w <= low+err:
                            assert yes <= err
                        if w+t+err >= high:
                            assert no <= err
                        if t <= 4+err:
                            assert yes+no >= 10-err
                        pairs += 1
    return pairs


def prefixes():
    cases = 0
    for n in (2, 4, 8, 16):
        bits = "10"*(n//2)
        z = int(bits, 2)
        assert 3*z < 2*(1 << n) < 3*(z+1)
        assert all((format(x, f"0{n}b") < bits) == (x < z) for x in range(1 << n))
        # Independent draws, coupled by equality at one exceptional word.
        m = 1 << n
        for k in range(1, 16):
            for cutoff in range(1, k+1):
                def tail(a):
                    return sum(comb(k, j)*a**j*(m-a)**(k-j) for j in range(cutoff,k+1))
                assert 0 <= tail(z+1)-tail(z) <= k * m**(k-1)
                cases += 1
    return cases


def rank_signs():
    cases = 0
    for n in (4, 8, 16, 32):
        for b in range(1, min(4, n//2-1)+1):
            assert n-1 > b and n//2 > b
            for row in range(n):
                labels = [(i & row).bit_count() % 2 for i in range(n)]
                for size in range(1, b+1):
                    found = [set() for _ in range(size)]
                    for t in combinations(range(1, n), size):
                        for j, i in enumerate(t):
                            found[j].add(labels[i])
                    assert all(signs == set(labels) for signs in found)
                    cases += size
    return cases


def gates():
    count = 0
    for groups in (2, 4, 8):
        d = groups.bit_length()-1
        assert (1 << d) <= groups < (1 << (d+1))
        # Realize all columns on d inputs inside a rare gate.
        matrix = [tuple((i >> j) & 1 for i in range(groups)) for j in range(d)]
        assert set(zip(*matrix)) == set(product((0, 1), repeat=d))
        for k in range(1, 5):
            # Enumerate k inputs for the independent-columns case at small sizes.
            if k*groups > 16:
                continue
            fail = sum(any(all(word >> (j*groups+i) & 1 for j in range(k))
                           for i in range(groups)) for word in range(1 << (k*groups)))
            assert fail == (1 << (k*groups))-((1 << k)-1)**groups
            count += 1
    return count


if __name__ == "__main__":
    print("score comparisons, prefix tails, signed ranks, coordinate laws",
          scores(), prefixes(), rank_signs(), gates())
