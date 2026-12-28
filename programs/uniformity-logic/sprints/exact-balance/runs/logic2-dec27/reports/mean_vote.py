"""Exact finite controls for mean_vote.md. No extraction or feasibility test."""
from collections import Counter
from fractions import Fraction as F
from itertools import product


def arcoff(m, end, width, z):
    return (end-z) % m < width


def arcs():
    tested = bad = 0
    for m in range(16, 113):
        widths = range((m+7)//8, m//4+1)
        far = range((m+2)//3, m//2+1)
        assert len(widths)*16 >= m and len(far)*16 >= m
        for t, a, b in product(far, widths, widths):
            # Cut before p=0. Represent a set of residues by a bit mask.
            left = (1 << a)-1
            right = ((1 << b)-1) << t
            assert left & right == 0 and right < (1 << m)
            tested += 1
            bad += bool(((1 << (t+1))-1) & right)
    assert tested == bad
    print("different widths, overlapping controls", tested, bad)


def cover(m, chains):
    start, end, hits = Counter(), Counter(), Counter()
    for x, lengths in chains:
        start[x] += 1
        for length in lengths:
            for a in range(length):
                hits[(x+a) % m] += 1
            x = (x+length) % m
        end[x] += 1
    return start, end, hits


def check(m, p, chains, j):
    st, en, c = cover(m, chains)
    assert c[p] >= 1
    d = len(chains)+j
    cuts = range((m+2)//3, m//2+1)
    widths = range((m+7)//8, m//4+1)
    assert sum(c.values())*16*4 <= m
    def diff(y, a):
        ins = sum(v for z, v in st.items() if arcoff(m, y, a, z))
        outs = sum(v for z, v in en.items() if arcoff(m, y, a, z))
        assert c[y]-c[(y-a) % m] == ins-outs
        return ins, outs

    r = z = nr = 0
    for t in cuts:
        y = (p-t) % m
        i, o = diff(p,t)
        r += j+len(chains)-i+o+c[p]-1
        z += c[y]
        if not c[y]:
            continue
        nr += 1
        # Test the two short arc identities independently at a remote hit.
        for a, b in zip(widths, reversed(widths)):
            ia, _ = diff(p, a)
            ib, _ = diff(y, b)
            assert ia+ib <= len(chains)
        for endpoint in (p, y):
            assert 4*sum(c[(endpoint-a) % m] for a in widths) <= len(widths)
        assert 2*(d-1) >= 1
    r, z = F(r,len(cuts)), F(z,len(cuts))
    assert d-1 == r-z
    assert z/2 <= z*(d-1) <= z*r <= r/4
    return nr, r, z


def chain_tests():
    count = remote = 0
    diverse = set()
    for m in (1024, 1031, 1536):
        for p, t, i, a, b in product((0, m-3), ((m+2)//3, m//2), (0, 1), (1, 6), (1, 5)):
            q = (p-t-i) % m
            for second in ([], [(q,[b,1])], [(q,[b,1]), (q,[1])]):
                for j in (0, 1):
                    nr, r, z = check(m, p, [(p,[a,1])]+second, j)
                    count += 1
                    remote += nr
                    diverse.add((r,z))
    # Mixtures: compute the joint term by conditioning on the same experiment.
    ordered = sorted(diverse)
    failures = 0
    for (r,z), (u,v) in product(ordered, repeat=2):
        avg = (z+v)/2
        mixed = (z*r+v*u)/2
        assert avg/2 <= mixed-(z*z+v*v)/2 <= mixed <= (r+u)/8
        failures += avg*(r+u)/2 != mixed
    assert failures and remote
    print("strip families, hits, distinct moments, false factorizations",
          count, remote, len(diverse), failures)


def bound():
    total = sharp = 0
    for n in range(4, 514, 2):
        for votes in range(1, n//2+1):
            g = n-2*votes
            p, q = g*(g+1), g*g
            assert p == (n-1)*g - 2*(votes-1)*g
            assert g <= 2*q and q <= (n-2)*g
            sharp += g > 0 and p == (n-1)*g
            total += 1
    # Abstract defect moments of one and zero, with no geometric charge.
    # A single possible defect of mass 1/2 has negative mean excess.
    assert F(1,2)-1 < 0
    print("integer totals, sharp positive deficits", total, sharp)


if __name__ == "__main__":
    arcs()
    chain_tests()
    bound()
