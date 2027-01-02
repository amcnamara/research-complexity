"""Integral checks for adaptive covers, payments and signed obstructions."""
from itertools import combinations, product
from math import prod


def blocks(n, degree):
    return [range(j, min(j+degree, n)) for j in range(0, n, degree)]


def check():
    total = telescopes = vanish = 0
    for n in range(1, 10):
        rows = list(product(range(2), repeat=n))[1:]
        # All rows nonempty, target all zeros. For each field coordinate
        # flip, the raw change is a positive integer power of two.
        a = [(-1)**(sum(x)+1) for x in rows]
        assert sum(a) == 1
        for d in range(1, n+1):
            b = blocks(n, d)
            assert (len(b)-1)*d < n <= len(b)*d
            for x in rows:
                dir_ = [sum(x[i] for i in J) for J in b]
                factors = [1+max(j-1, 0) for j in dir_]
                err = [u-v for u, v in zip(factors, dir_)]
                assert prod(err) == 0
                charge = 0
                # Unroll each signed charge into one term per mismatch.
                for j, J in enumerate(b):
                    for i in J:
                        charge += x[i]*prod(err[:j])*prod(factors[j+1:])
                assert charge == prod(factors)
                H = sum(x)
                norm = prod(len(J) for J in b)+1
                assert norm*H-charge+prod(factors)-1 == norm*H-1
                assert norm*H >= charge
                total += 1
            # Test the actual signed measure on the maximal degrees below
            # the degree threshold, including any tagged lower products.
            for S in combinations(range(n), (len(b)-1)*d):
                if not S:
                    continue
                assert sum(w*prod(x[i] for i in S) for w, x in zip(a, rows)) == 0
                vanish += 1
        assert sum(w*prod(x) for w, x in zip(a, rows)) != 0
    # Overlaps and negative directional coefficients with one matching
    # index. The other factors may have large signed errors.
    for vec in product(range(-2, 4), repeat=4):
        f = [1, 2, 3, 1]
        error = [u-v for u, v in zip(f, vec)]
        charge = sum(v*prod(error[:i])*prod(f[i+1:]) for i, v in enumerate(vec))
        assert charge+prod(error) == prod(f)
        if any(u == v for u, v in zip(f, vec)):
            assert charge == prod(f)
        telescopes += 1
    return total, vanish, telescopes


def physical():
    # Low digit calculation for a filler edge. The generic tight center
    # proof supplies the large high part and the inactive coordinates.
    count = 0
    for r in range(4, 10):
        C = r*(r-1)//2
        for t in range(1, 10):
            for v in range(1 << t):
                base = (7 << (t+1)) + 1
                out = base - 1 + v
                assert out % (1 << t) == v
                assert (out ^ (base-1)).bit_count() == v.bit_count()
                loss = 2*(v-1)
                assert (loss < 0) == (v == 0)
                assert (loss == 0) == (v == 1)
                assert (v-1)*2*C == C*loss
                count += 1
    return count


if __name__ == "__main__":
    print("Covered rows, canceled monomials, signed products", check())
    print("Marker digits and loss changes", physical())
