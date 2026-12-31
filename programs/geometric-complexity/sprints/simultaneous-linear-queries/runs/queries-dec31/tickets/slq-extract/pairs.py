"""Exact checks for (35) and (36) on one odd and one even side."""

from itertools import permutations, product


def test_pairs(u):
    K = u**4
    binary = list(product(range(2), repeat=u))
    b = tuple(K**3//2 + 17*i**2 + i + 1 for i in range(u))
    assert all(2*K <= y < K**3-2*K for y in b)
    trials = 0
    for perm in permutations(range(u)):
        for signs in product((-1, 1), repeat=u):
            t = tuple((1-s)//2 for s in signs)
            v = [0]*u
            for i in range(u):
                v[perm[i]] = (t[i]-b[i]) % 2
            seen = {}
            for w, x in product(binary, repeat=2):
                digits = []
                for multiplier in (2, 3):
                    a = tuple(q + 4*z + multiplier*r for q, z, r in zip(v, w, x))
                    assert max(a) < K
                    assert seen.setdefault(a, (w, x)) == (w, x)
                    y = [b[i]+signs[i]*a[perm[i]] for i in range(u)]
                    low = tuple(z % 2 for z in y)
                    digits.append(low)
                    for z in y:
                        rest = z//2
                        assert z == z % 2 + 2*sum(
                            ((rest // K**k) % K) * K**k for k in range(3)
                        )
                assert digits[0] == t
                # Apply inverse signs and row permutation to the difference of
                # two arbitrary blocks. Right multiplication on the outputs
                # is independent of this row identity and of the offset.
                recovered = [0]*u
                for block in [range(0, u, 2), range(1, u, 2)]:
                    for i in block:
                        recovered[perm[i]] += signs[i]*(digits[1][i]-digits[0][i])
                assert tuple(recovered) == x
                trials += 1
            assert len(seen) == len(binary)*(2*len(binary)-1)
    print("side", u, "signed permutations, offsets and words", trials)


if __name__ == "__main__":
    for side in (3, 4):
        test_pairs(side)
