"""Small exact-rational controls for both projections in hiding.md."""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import comb, factorial, perm, prod

N, B, A = 2, 3, 4
Z = range(4)
LIVE = (0, 2)
FIRST = (0b0011, 0b0101, 0b1001, 0b0110)


def bit(mask, x):
    return (mask >> x) & 1


def initial(alpha):
    return tuple(bit(mask, x) for mask, x in zip(FIRST, alpha))


def prefix(gamma, beta, alpha):
    """The second beta masks use first replies from all three tables."""
    first_beta = bit(0b0101, beta[0])
    first_gamma = bit(0b001, gamma[0])
    y = initial(alpha)
    masks = (0b0011 if first_gamma else 0b0101,
             0b1001 if first_beta ^ y[0] else 0b0011,
             0b1110 if y[1] ^ y[3] else 0b0110)
    e = tuple(tuple(x for x in range(A)
                    if bit(mask, x) == bit(mask, b)
                    and (i or bit(0b0101, x) == first_beta))
              for i, (mask, b) in enumerate(zip(masks, beta)))
    return gamma, alpha, e


def check():
    # Here alpha is a permutation in both D and R. Under R this is the
    # uniform choice of the preimage of LIVE and independent bijections.
    reference = Counter(prefix(g, b, a) for g, b, a in
                        product(product(range(B), repeat=N), product(range(A), repeat=B),
                                permutations(Z)))
    assert reference.total() == B**N * A**B * factorial(A)
    for (_, _, cells), q in reference.items():
        assert q == prod(map(len, cells))

    iid = Counter(initial(a) for a in product(Z, repeat=A))
    intact = Counter()
    seen = total = zero = 0
    for g, b in product(permutations(range(B), N), permutations(range(A), B)):
        used = {b[j] for j in g}
        count = Counter()
        for a in permutations(Z):
            if tuple(a[b[j]] for j in g) != LIVE[::-1]:
                continue
            count[initial(a)] += 1
            intact[prefix(g, b, a)] += 1
        assert count.total() == factorial(N-1)*factorial(A-N)
        for y, q in iid.items():
            parts = [{z for z in Z if bit(mask, z) == c} for mask, c in zip(FIRST, y)]
            assert q == prod(map(len, parts))
            # For d=1,2 the square of (d!)^(1/d) is d. Zero means no matching.
            permanent_squared = prod(len(parts[i].intersection(LIVE)) for i in used)
            other = prod(len(part) for i, part in enumerate(parts) if i not in used)
            ratio = Fraction(count[y], count.total()) / Fraction(q, iid.total())
            upper_squared = permanent_squared * Fraction(
                N*other*iid.total(), factorial(N)*factorial(A-N)*q)**2
            assert ratio**2 <= upper_squared
            total += 1
            zero += not ratio
    print("first projection", total, "atoms including", zero, "zero ratios")

    base = Fraction(B**N * A**B, perm(B, N)*perm(A, B))*N*comb(A, N)
    for atom, q in intact.items():
        g, a, cells = atom
        used = {i for i in range(A) if a[i] in LIVE}
        mass = [Fraction(len(used.intersection(cells[j])), len(cells[j])) for j in g]
        ratio = Fraction(q, intact.total()) / Fraction(reference[atom], reference.total())
        assert ratio <= base*prod(mass) <= base*(sum(mass)/N)**N
        seen += 1
    print("second projection", reference.total(), "reference inputs", len(reference),
          "atoms", intact.total(), "intact inputs", seen, "intact atoms")


if __name__ == "__main__":
    check()
