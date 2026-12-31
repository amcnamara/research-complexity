"""Finite payment audit, with independent word, box and anchor endpoints.

Toy d=m=t=r=2, k=1. All prices are multiplied by 12 to clear
denominators. This checks identities before scaling by lambda.
"""
from itertools import combinations, product

I, MASKS, NODES = range(2), range(4), range(3)
P, ANCHOR = (3, 2), (0, 1)
UNIT, J, KAPPA = 12, 512, 11
M0 = 3 * 2 * KAPPA
M12 = ((4, 4, 4), (2, 4, 6))
L = ((6, -6), (-3, 6), (0, 0))
K = (1, -2, 1)


def bit(a, i):
    return (a >> i) & 1


def read(a, x, y, u, q):
    z = (a & x).bit_count() - u
    return z*z if q == 2 else z*(z+1)//2 - z*bit(y, q)


def price(h, j, g):
    # Each cumulative step adds three times the preceding price.
    age = 3*(h-g) + j
    return tuple(UNIT * 3**(age-q) if age >= q else 0 for q in range(3))


def coefficients(h, a, j):
    """Uses no word or endpoint. Each key names one physical position."""
    dev = a != P[h]
    w = {}
    for g in range(h+1):
        mask = a if g == h else P[g]
        alpha = price(h, j, g)
        c = (alpha[0]+alpha[1])//2 + alpha[2]
        for i in I:
            w["box", g, i, bit(mask, i)] = (2 if dev else 4)*M0*c
        known = g < h or not dev
        if known:
            w["square", g] = alpha[2]
            w["anchor", g, 0] = 2*J*alpha[2]
            for q in I:
                w["direct", g, q] = alpha[q]
        if bit(mask, ANCHOR[g]):
            for v in NODES:
                s = sum(alpha[q]*M12[q][v] for q in I)//UNIT
                w["slot", g, v, 1] = s if known else s//2
                if not known:
                    w["slot", g, v, -1] = s//2
        else:
            w["anchor", g, 1] = J*(alpha[0]+alpha[1])
    if dev:
        debit = KAPPA*c
        for q in I:
            w["base", h, q] = alpha[q]
        for i in I:
            p = bit(a, i)
            for v in I:
                w["data", i, p, v, bit(a, v)] = c
            w["dot", i, p] = c
            w["reg", i, p, h] = 2*c
            for q in I:
                w["payload", i, p, q] = alpha[q]//2
            for g in range(h):
                earlier = price(h, j, g)
                cost = M0*(earlier[0]+earlier[1]+2*earlier[2])
                for mark in I:
                    w["prefix", g, i, mark] = cost - mark*2*debit
            w["equal", h, i, p] = 2*M0*c - debit
            w["early", h, i, p] = 2*M0*c
            w["refund", h, i, p] = debit
        w["late", h] = 2*M0*c*(a ^ P[h]).bit_count() - 2*debit
    assert min(w.values()) >= 0
    return {name: z for name, z in w.items() if z}


def column(x, y, u, box, b):
    """One list for *all* sampled prices, with no row index as input."""
    first = next(((g, i) for g in I for i in I if bit(box[g] ^ P[g], i)), (2, 0))
    ell = first[0]
    C = box[ell] if ell < 2 else 0
    f = {}
    for g in I:
        path = [read(P[g], x, y, u[g], q) for q in I]
        f["square", g] = read(P[g], x, y, u[g], 2)
        for q in I:
            f["direct", g, q] = b[g]*path[q]
            f["base", g, q] = read(C, x, y, u[g], q)
            f["anchor", g, q] = int(b[g] == q)
        for v in NODES:
            value = sum(L[v][q]*path[q] for q in I) + 7*K[v]*x*y.bit_count()
            for sign in (-1, 1):
                f["slot", g, v, sign] = (1-b[g])*(J + sign*value)
        f["late", g] = int(ell > g)
        for i in I:
            for p in I:
                mismatch = int(bit(box[g], i) != p)
                f["box", g, i, p] = mismatch
                f["prefix", g, i, p] = bit(box[g] ^ P[g], i)*((first == (g, i)) == p)
                f["equal", g, i, p] = mismatch*(ell == g)
                f["early", g, i, p] = mismatch*(ell < g)
                f["refund", g, i, p] = int(ell != g and bit(C, i) == p)
    for i, p in product(I, repeat=2):
        gate = int(bit(C, i) != p)
        s = (2*p-1)*bit(x, i)
        for v, e in product(I, repeat=2):
            f["data", i, p, v, e] = gate*(1+s*e*bit(x, v))
        f["dot", i, p] = gate*(2+s*(C & x).bit_count())
        for g in I:
            f["reg", i, p, g] = gate*(3-s*u[g])
        for q in I:
            f["payload", i, p, q] = gate*(1+s*(1-2*bit(y, q)))
    assert min(f.values()) >= 0
    return f


def gap(h, a, j, x, y, u, box, b):
    result = 0
    for g in range(h+1):
        mask = a if g == h else P[g]
        miss = 2*M0*(mask ^ box[g]).bit_count() + J*(bit(mask, ANCHOR[g]) != b[g])
        for q, w in enumerate(price(h, j, g)):
            result += w*(read(mask, x, y, u[g], q) + (1+(q == 2))*miss)
    return result


def all_endpoints():
    rows = {r: coefficients(*r) for r in product(I, MASKS, I)}
    count = 0
    for x, y, u0, u1, a0, a1 in product(MASKS, repeat=6):
        for b in product(I, repeat=2):
            word = x, y, (u0, u1), (a0, a1), b
            f = column(*word)
            for r, w in rows.items():
                total = sum(value*f[key] for key, value in w.items())
                assert total == gap(*r, *word)
                count += 1
    print(count, "independent endpoint and word identities,", len(f), "factor positions")

def payments_at_siblings():
    # The means use all ten component labels. Their common divisor is
    # irrelevant to the determinants. No claims about distance in toy d.
    switches = blocks = minors = direct = 0
    for h in I:
        for V in product(MASKS, repeat=2):
            if V[:h] != P[:h] or not (P[h] & ~V[h]):
                continue
            b = tuple(bit(V[g], ANCHOR[g]) for g in I)
            X = {(x, y): column(x, y, tuple((v & x).bit_count() for v in V), V, b)
                 for x, y in product(MASKS, (0, 1, 2)) if not y or x != 3}
            assert len(X) == 10
            diff = {s: tuple(X[1 << i, 1 << q][s] - X[1 << i, 0][s]
                             - X[0, 1 << q][s] + X[0, 0][s]
                             for q in I for i in I) for s in X[0, 0]}
            keys = [("slot", h, v, 1) for v in NODES]
            rows = []
            for j in I:
                w = coefficients(h, P[h], j)
                mixed = {s for s in w if any(diff[s])}
                if b[h]:
                    assert diff["direct", h, j][2*j:2*j+2] == tuple(
                        bit(V[h], i)-bit(P[h], i) for i in I)
                    direct += 1
                    continue
                assert mixed == set(keys)
                paid = [[w[s]*z for z in diff[s]] for s in keys]
                # Positive Gram determinant checks all three weighted arrays.
                (a, b0, c), (_, e, f), (_, _, g) = [
                    [sum(x*y for x, y in zip(u, v)) for v in paid] for u in paid]
                assert a*(e*g-f*f)-b0*(b0*g-c*f)+c*(b0*f-c*e) > 0
                sums = [w[s]*sum(col[s] for col in X.values()) for s in keys]
                assert min(sums) >= UNIT*len(X)
                rows.append(sums)
                switches += 1
            if not b[h]:
                r, s = rows
                for i, j in combinations(NODES, 2):
                    assert r[i]*s[j] != r[j]*s[i]
                    minors += 1
                blocks += 1
    print(switches, "weighted mixed supports,", blocks, "end blocks,",
          minors, "surviving minors,", direct, "anchor-present witnesses")


def image(bits):
    return {(i,) for i in bits} | set(combinations(sorted(bits), 2))


def unit_probes():
    # Coordinates 0,1 data, 2,3 payloads, 4 through 7 registers.
    count = 0
    for h, a, x, j in product(I, MASKS, MASKS, I):
        if a & x:
            continue
        low = 4+2*h
        old = {i for i in I if bit(x, i)} | {2+j}
        for g in range(h):
            u = (x & P[g]).bit_count()
            old.update(4+2*g+i for i in I if bit(u, i))
        delta = image(old | {low}) - image(old)
        on = {(low,), (2+j, low)}
        off = {tuple(sorted((i, low))) for i in old if i != 2+j}
        assert delta == on | off
        # The other changed parameters have zero objective coefficient.
        assert all(bit(a, i) == 0 if i < 2 else i >= 4 for i in old if i != 2+j)
        for q in range(j+1):
            value = read(a, x, 1 << j, 1, q) - read(a, x, 1 << j, 0, q)
            assert value == (q == j)
        count += 1
    print(count, "unit toggles with all pair coordinates")


if __name__ == "__main__":
    all_endpoints()
    payments_at_siblings()
    unit_probes()
