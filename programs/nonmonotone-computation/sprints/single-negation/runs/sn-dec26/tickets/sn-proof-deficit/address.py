"""Projection counts for a small instance of address.md.
Each half has p=6 positions. Each field consists of g=2 one-bit indices.
"""
from itertools import product

P, G, J, M = 6, 2, 2, 32
D = 1 + 2 * G
HALF = (1 << P)-1
CORE = (1 << (2*P))-1
BLOCKS = (1 << (2*G*J))-1


def private(field):
    return sum(1 << (2*i + 1 - ((field >> i) & 1)) for i in range(G))


def forced():
    # Keep only the core and the four two-position blocks. We add the
    # two fixed omissions separately. All other positions are covered.
    yes, no = [], []
    for z in range(1 << (2*P)):
        if z.bit_count() != P:
            continue
        if (z & HALF).bit_count() % 2:
            yes.append(z | (private(z) << (2*P)))
        else:
            no.append((CORE ^ z) | (private(z >> P) << (2*P+G*J)))
    return yes, no


def check():
    size = (M - 2*P - 2) // 2
    assert size >= G*J+1 and D == (M-1).bit_length()
    yes, no = forced()
    big = small = crossing = 0
    for c in range(CORE + 1):
        if c.bit_count() >= P // 2:
            # Every enlargement of this core mask by private labels
            # preserves the same lower bound on the number of patterns.
            assert len({z & c for z in yes} | {(CORE ^ z) & c for z in no}) >= 1 << (P//2)
            big += 1
            continue
        for b in range(BLOCKS + 1):
            mask = c | (b << (2*P))
            left, right = {z & mask for z in yes}, {z & mask for z in no}
            ql, qr = (sum(((b >> (J*i)) & 3) == 3 for i in range(k, k+G))
                      for k in (0, G))
            assert len(left) >= J**ql and len(right) >= J**qr
            missing = min((mask ^ (x | y)).bit_count()
                          for x, y in product(left, right) if not (x & y))
            assert missing == ql + qr
            crossing += max(0, D-2-missing) > 0
            small += 1
    # Fixed choices in both fields. On all private labels the two
    # small lists use at most the two middle traces taken together.
    filler = size - G*J - 1
    used = private(0).bit_count() + filler
    assert 2*size-2*used == D+1
    print("middle words", len(yes)+len(no), "large core masks", big,
          "small core and block masks", small, "positive residual", crossing)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    check()
