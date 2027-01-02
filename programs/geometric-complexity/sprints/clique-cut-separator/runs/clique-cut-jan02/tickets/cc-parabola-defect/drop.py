"""Exact tests of the paired factors. All rows use unnormalized integer masses."""
from itertools import combinations
from collections import Counter
from height import bits, corners, even, odd, J, t0, pairs

n = 6
tests = [{0, 1, 2}, {1, 2, 3}, {2, 3, 4}, {0, 2, 4}, {0, 1, 4}]
E = list(combinations(range(n), 3))
# Here R_0 is just the mismatch box. Its pure list is as in heights.md.
T = 64
K = 10000
b = len(E)+2*n
spare = 10**13
scale = K*b+spare
levels = list(range(4))
signatures = {e: tuple(len(set(e) & u) for u in tests) for e in E}
assert len(set(signatures.values())) == len(E)


def reading(law):
    a = [[sum((signatures[e][s]-k)**2 for e in law) for k in levels]
         for s in range(len(tests))]
    # Read these from pair sums alone too.
    p = [sum(i in e for e in law) for i in range(n)]
    y = pairs(law)
    for s, u in enumerate(tests):
        m1 = sum(p[i] for i in u)
        m2 = m1+2*sum(y[frozenset(pair)] for pair in combinations(u, 2))
        assert a[s] == [m2-2*k*m1+k*k*len(law) for k in levels]
    return a, [min(part) for part in a], p


def coefficients(law):
    # This particular residual dictionary uses a fixed law per tested price.
    weights = Counter(law)
    a, d, p = reading(law)
    z = [weights[e] for e in E]
    for t in p:
        z.extend((T*max(0, 2*t-len(law)), T*max(0, len(law)-2*t)))
    chosen = d.index(max(d))
    assert max(d) > 0 and max(z) <= K*d[chosen]
    return a, d, p, chosen, z


def channel(state, s, k):
    a, d, p, chosen, z = state
    cap = K*a[s][k]
    rest = K*(a[s][k]-d[s])
    entries = [(rest+c*int(chosen == s), rest) for c in z]
    assert all(0 <= min(u, v) <= max(u, v) <= cap for u, v in entries)
    return entries, cap


def test(law):
    state = coefficients(law)
    a, d, p, chosen, z = state
    drop = sum(d)*scale+T*sum(min(i, len(law)-i) for i in p)
    assert (drop-sum(d)*spare)*10**5 <= drop
    channels = [[channel(state, s, k) for k in levels] for s in range(len(tests))]
    words = [None]+bits(n)
    count = 0
    for x in words:
        old = [int(x is not None and len({x[i] for i in e}) == 1) for e in E]
        for corner in bits(n):
            f = old+[v for i in corner for v in (1-i, i)]
            active = [i for i in range(b) if f[i]]
            target = sum(old[E.index(e)] for e in law)
            # Image of the linear pure block, entirely deleted at a mixed vertex.
            pure = target+T*sum(len(law)-p[i] if bit else p[i] for i, bit in enumerate(corner))
            actual = pure-T*sum(min(i, len(law)-i) for i in p)
            assert actual == sum(z[i] for i in active)
            # The k-independent pair contribution plus the added old factor for
            # the selected class. Check every k separately, hence every tuple.
            for s, block in enumerate(channels):
                for k, (entries, cap) in enumerate(block):
                    base = entries[0][1]
                    value = b*base+sum(entries[i][0]-base for i in active)
                    assert value == K*b*(a[s][k]-d[s])+int(chosen == s)*actual
                    assert cap*b-value == K*b*d[s]-int(chosen == s)*actual
            assert pure + sum(d)*scale-actual == drop
            count += 1
    return count


def near_pure():
    # At mass 1/6 from each pure atom toward any other one, the old box
    # and all chosen count scores still have a common optimizer with the atom.
    huge = 10**60
    hits = 0
    for e in E:
        for t in E:
            if e == t:
                continue
            state = coefficients([e]*5+[t])
            a, d, p, chosen, z = state
            for s, j in enumerate(signatures[e]):
                assert a[s][j] == d[s]
                for k in levels:
                    entries, cap = channel(state, s, k)
                    pure_cap = K*(j-k)**2
                    new_cap = (huge-6)*pure_cap+cap
                    assert new_cap == (huge-1)*pure_cap+K*(signatures[t][s]-k)**2
                    for x, y in entries:
                        assert max(x, y)+(huge-6)*pure_cap <= new_cap
            for i in range(n):
                assert (p[i] >= 3) == (i in e)
            hits += 1
    return hits


if __name__ == "__main__":
    left, right = [[corners[i] for i in parity] for parity in (even, odd)]
    assert reading(left) == reading(right)
    # Both descriptions use the same canonical mixed coefficients computed at left.
    doubled = 2*J+[t0, corners[1]]
    assert reading(doubled) == reading(J+right+[corners[1]])
    print("joint word and box columns, all count choices",
          sum(map(test, (left, doubled, E, corners, [E[0], E[-1]]))))
    print("ordered near-pure checks", near_pure())
