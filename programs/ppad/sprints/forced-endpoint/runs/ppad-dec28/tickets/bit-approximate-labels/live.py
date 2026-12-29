"""Synthetic controls for sparse output support and arbitrary pinning."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product


def anti_marginals():
    tests = 0
    for q in (1, 2, 3):
        # Assignments to the 3q address bits are packed into a bit set.
        n = 3*q
        full = (1 << (1 << n))-1
        bits = [sum(1 << x for x in range(1 << n) if (x >> j) & 1)
                for j in range(n)]
        par = [bits[3*i] ^ bits[3*i+1] ^ bits[3*i+2] for i in range(q)]
        # With tau fixed an old X literal is a constant.
        literals = [0, full, *bits, *(full ^ v for v in bits)]
        for f in product(literals, repeat=q):
            for tau in (0, full):
                satisfying = full
                for a, y in zip(par, f):
                    satisfying &= a ^ tau ^ y
                size = satisfying.bit_count()
                assert size == 2**(n-q)
                assert all(2*(satisfying & v).bit_count() == size for v in bits)
                tests += 1
    # With two bits, disagreement with the first literal forces the second.
    assert {b for a, b in product(range(2), repeat=2) if (a ^ b) != a} == {1}
    print("affine systems with unbiased singletons", tests)


def mark(supports, threshold):
    gone = set()
    while True:
        load = Counter()
        for field in supports:
            free = field-gone
            s = len(free)
            for i in free:
                load[i] += Fraction(1, s*(s+1))
        eligible = [i for i in load if load[i] >= threshold]
        if not eligible:
            break
        gone.add(min(eligible))
    assert len(gone)*threshold <= len(supports)
    return gone


def sparse():
    # Every row takes the indicated subset of seven old bits, then a
    # fixed XOR shift. Different fields can attain the very same name.
    n = 7
    indices = set(range(n))
    sets = [set(range(2+j)) for j in range(4)]
    fields = [(s, j) for j, s in enumerate(sets) for _ in range(3)]
    fields += [(set(range(k)), (1 << n) + 2**k)
               for k in range(1, 5) for _ in range(3)]
    live = {0, 1, 3, 7, 128+2, 128+4, 128+8, 128+16}

    def address(field, x):
        places, offset = field
        return offset ^ sum(x[i] << i for i in places)

    for x in product((0, 1), repeat=n):
        assert max(Counter(address(f, x) for f in fields).values()) <= 3
    tests = 0
    for threshold in (1, 3, 50):
        gone = mark([s for s, _ in fields], threshold)
        if threshold == 1:
            assert {0, 1, 2, 3} <= gone  # shortened fields are charged anew
        active = sorted(indices-gone)
        pats = []
        by_name = Counter()
        for field in fields:
            places = sorted(field[0]-gone)
            for bits in product((0, 1), repeat=len(places)):
                pat = dict(zip(places, bits))
                name = address(field, defaultdict(int, pat))
                if name in live:
                    pats.append(pat)
                    by_name[len(pat), name] += 1
        for (s, _), amount in by_name.items():
            assert amount <= 3*(1+threshold*s*s*(s+1))
        exact = 0
        for choices in product((None, 0, 1), repeat=len(active)):
            pin = dict(zip(active, choices))
            exact += sum(1+len(p) for p in pats
                         if all(pin[i] in (None, b) for i, b in p.items()))
            tests += 1
        predicted = sum((1+len(p))*Fraction(2, 3)**len(p) for p in pats)
        assert Fraction(exact, 3**len(active)) == predicted
    print("partial assignments for rare active names", tests)


def decoder():
    # Eight mask controls. Use four unit columns and their complements.
    # This small example tolerates any three fixed bits.
    columns = (1, 2, 4, 8, 14, 13, 11, 7)
    seen = Counter()
    for word in product((0, 1), repeat=8):
        out = 0
        for flag, v in zip(word, columns):
            if flag:
                out ^= v
        for size in range(4):
            for indices in combinations(range(8), size):
                seen[indices, tuple(word[i] for i in indices)] |= 1 << out
    assert all(outputs == 65535 for outputs in seen.values())
    print("partly fixed masks retaining all sixteen outputs", len(seen))


if __name__ == "__main__":
    anti_marginals()
    sparse()
    decoder()
