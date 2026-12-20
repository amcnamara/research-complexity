"""Independent exact checks of RBM factors and directed-star cancellation."""

from fractions import Fraction as F
from functools import reduce
from operator import xor


def balls(n):
    q = 2**((n+1).bit_length()-1)
    d = q-1
    words = range(2**n)
    color = [reduce(xor, (i for i in range(1, q) if w >> (i-1) & 1), 0)
             for w in words]
    flips = [1 << i for i in range(d)]
    # Mass 2^-255 occurs at n=8. Split the last two entries equally.
    depth = [min(i+1, len(words)-1) for i in words]
    assert sum(F(1, 2**e) for e in depth) == 1
    cases = [tuple(range(3)), (1, q//2, q-1)]
    expanded = tests = 0
    for colors in cases:
        centers = {w for w in words if color[w] in colors}
        assert len(centers)*q == 3*len(words)
        owner = [w if w in centers else w ^ (1 << ((color[w]^colors[0])-1))
                 for w in words]
        for w in words:
            baseline = 0
            source = []
            exact = lifted = F(1)
            for c in centers:
                mismatch = w ^ c
                active_flips = [f for f in flips if f & mismatch]
                gap = (10 - 12*(mismatch >> d).bit_count()
                       - sum(9 if c ^ f in centers else 6 for f in active_flips))
                assert gap != 0
                # Interpolate log2 mass by the affine basis at the center
                # and neighbors even outside the active ball.
                power = (len(active_flips)-1)*depth[c]
                power -= sum(depth[c ^ f] for f in active_flips if owner[c ^ f] == c)
                if gap > 0:
                    baseline += gap
                    if power:
                        source.append((c, power))
                if n <= 6:
                    t = F(1, 32)
                    v = F(2)**power
                    exact *= 1 + t**(-gap)*v
                    lifted *= t**gap + v if gap > 0 else 1 + t**(-gap)*v
                tests += 1
            assert baseline == 12 and source == [(owner[w], -depth[w])]
            if n <= 6:
                assert t**12 * exact == lifted
                expanded += 1
    return tests, expanded


def stars(n):
    # Every orientation works. Use the largest possible root in mask order.
    root = {}
    for leaf in range(1, 2**n):
        if leaf.bit_count() >= 2:
            parent = leaf & (leaf-1)
            root.setdefault(parent, []).append(leaf)
    scale = {}
    for B in sorted(root, reverse=True):
        scale[B] = 1 + sum(scale.get(A, 0) for A in root[B])
    values = [(i*19 % 31)-15 for i in range(2**n)]
    for w in range(2**n):
        base = -sum(scale.get(1 << i, 0) for i in range(n) if (w >> i) & 1)
        perturb = values[0] + sum(values[1 << i] for i in range(n) if (w >> i) & 1)
        for B, leaves in root.items():
            subset = [A for A in leaves if (A ^ B) & w]
            gate = scale[B]*(1-2*(B & ~w).bit_count()) - sum(scale.get(A, 0) for A in subset)
            assert gate != 0 and (gate > 0) == (B & w == B)
            if gate > 0:
                base += gate
                perturb += sum(values[A] for A in subset)
        assert base == 0 and perturb == sum(values[A] for A in range(2**n) if A & w == A)
    return 2**n


if __name__ == "__main__":
    checks = [balls(n) for n in range(3, 9)]
    print("unit rows and exact products", *(sum(c) for c in zip(*checks)))
    print("star outputs", sum(stars(n) for n in range(3, 11)))
