"""Finite arithmetic for the many-square families. No graph or machine search."""
from math import gcd
from itertools import product


def parameters(length, d):
    f = (1-length)**2
    g = gcd(*((1+length*(z**d+2*z-1))**2-f for z in range(2*d+1)))
    assert g % length == 0 and (9*length) % g == 0
    assert length % 3 == 1 or (3*length) % g == 0
    return f, g, 2000*d*4**d


def residues(g):
    return [{w*(w+a) % g for w in range(g)} for a in range(3)]


def widths(c, f, g):
    shapes = residues(g)
    for v in range(2, c+1):
        lower = next((j for j in range(c)
                      if any(j >= (a == 2) and (v+j)*f % g in shapes[a]
                             for a in range(3))), c)

        def clear(u):
            return not any(j >= (a == 2)+(j+2 == u)
                           and ((v-c+j)*f+1) % g in shapes[a]
                           for j in range(u) for a in range(3))

        # Widths >=4 are clear exactly through the first affordable residue.
        stop = next((j for j in range(c)
                     if any(j >= (a == 2) and ((v-c+j)*f+1) % g in shapes[a]
                            for a in range(3))), c)
        upper = max(stop, *(u for u in range(4) if clear(u)))
        yield v, lower, upper


def certificate(c, x, table, high_only=False):
    """Return (t,h) for a detecting construction, or None for no such certificate."""
    total = 2*x-c+1
    assert 2 <= total < c
    for v, lower, upper in table:
        if (0 if high_only else lower)+upper < total:
            continue
        if upper <= total:
            rho = total-upper
        elif upper >= 4:
            rho = 0
        else:
            assert (total, upper) == (2, 3)
            rho = -1
        return v+rho, x-rho
    return None


def thresholds(c, length, d):
    """Finite constants. Explicit enumeration can be large for real compilers."""
    f, g, s0 = parameters(length, d)
    table = list(widths(c, f, g))
    high = max(u for v, l, u in table)
    full = max(l+u for v, l, u in table)
    return high, full, full+s0


def direct(c, x, t, h, f, g, shapes):
    """Minimum compatible positive lower count index measured from the top
    and existence of an upper hit, via unrearranged vertex and vote equations."""
    early = h+t <= x+1
    lower, upper = [], []
    for i, out in enumerate((lower, upper)):
        delta = h-c*i
        for s in range(1, x-delta+1):
            spare = 2*delta+s+1
            if spare < 1:
                continue
            for a in range(3):
                loss = c-1+(a == 2)
                short = delta+s+1+loss-1+(spare == 2)
                if short <= c-1+x and ((t-s)*f+i) % g in shapes[a]:
                    out.append(s)
    return early, max(lower, default=0), bool(upper)


def algebra():
    count = 0
    decisions = set()
    special = set()
    for c in range(5, 18, 2):
        for length, d in product((4*c+1, 4*c+3, 4*c+5, 4*c+7, 1085, 1947), (2, 3)):
            f, g, _ = parameters(length, d)
            shapes = residues(g)
            tab = list(widths(c, f, g))
            high, full, _ = thresholds(c, length, d)
            for x in range(c//2+1, c):
                total = 2*x-c+1
                a = certificate(c, x, tab, high_only=True)
                b = certificate(c, x, tab)
                h_ok, all_ok = set(), set()
                for h in range(c):
                    for t in range(1, x+c-h+1):
                        early, lcount, hit = direct(c, x, t, h, f, g, shapes)
                        count += 1
                        if early:
                            continue
                        rho, u = x-h, total-(x-h)
                        v, low, up = tab[t-rho-2]
                        assert v == t-rho
                        assert lcount == max(0, rho-low)
                        assert hit or u <= up
                        for base in (1, 2, 3, 6):
                            if total >= full+base:
                                assert hit or lcount >= base
                        if not hit and not lcount:
                            all_ok.add((t, h))
                            if h >= x:
                                h_ok.add((t, h))
                        if 2 <= u <= 3:
                            special.add((u, hit))
                assert (a in h_ok) == bool(h_ok) == (total <= high) == (a is not None)
                assert (b in all_ok) == bool(all_ok) == (total <= full) == (b is not None)
                decisions.add((bool(h_ok), bool(all_ok)))
    assert len(decisions) == 3 and len(special) == 4
    assert certificate(11, 6, [(2, 0, 3)]) == (1, 7)
    print("direct vs width comparisons", count, "decision pairs", sorted(decisions))


def accounts():
    clean, orbit, direct_yes = 0, 0, 0
    for c in range(5, 20, 2):
        length = 4*c+1
        for x in range(c//2+1, c):
            for h in range(c):
                for t in range(1, c+x-h+1):
                    if h+t <= x+1:
                        spare = 2*h+t
                        assert h+t+c-2+(spare == 2) <= c-1+x
                        direct_yes += 1
                        continue
                    assert h+t-1+(2*h+t == 2) <= c-1+x
                    for i in range(-2, 4):
                        delta = h-c*i
                        for q in range(4*c):
                            spare = 2*delta+q
                            if spare < 1:
                                continue
                            deficit = delta+q-1+(spare == 2)
                            if q and (t+i-q) % length == 0 and deficit <= c-1+x:
                                assert i in (0, 1) and q == t+i
                                assert not i or t >= 2*(c-h)
                                clean += 1
                            if deficit+c <= c-1+x:
                                # Replace the fixed exceptional cap by c-1 < c.
                                lost = (t+i-q) % length
                                if 1 <= lost < c:
                                    assert i in (0, 1) and q+lost == t+i and q <= t
                                    orbit += 1
    print("feasible clean, missing-cut, direct tuples", clean, orbit, direct_yes)


def intervals():
    assert (2**542+1081) % 1085 == 0
    assert set(range(1036, 1050)).isdisjoint(set.union(*residues(1085)))
    # Check shape obstructions separately on the three factors.
    for r in range(14):
        for a in range(3):
            assert any((r-49) % m not in residues(m)[a] for m in (5, 7, 31))
    print("conditional exclusions", 14*3)


if __name__ == "__main__":
    intervals()
    accounts()
    algebra()
