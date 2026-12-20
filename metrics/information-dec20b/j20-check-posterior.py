"""Entropy identities on finite retained laws. Standard-library only."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb, log2


def entropy(data):
    total = sum(w for _, w in data)

    @lru_cache(None)
    def h(names):
        count = Counter()
        for record, w in data:
            count[tuple(record[i] for i in names)] += w
        return sum(w/total * log2(total/w) for w in count.values() if w)
    return lambda a, b=(): h(tuple(sorted(a+b))) - h(tuple(sorted(b)))


def selected(n, weight):
    # Two finite noisy kernels. Select one J and one M for every input
    # pair at a common probability by thinning their available mass.
    data = []
    for s in product(range(2), repeat=n):
        if sum(s) != weight:
            continue
        for x in product(range(2), repeat=n):
            u = sum(a ^ b for a,b in zip(s, x))
            p = 3**(n-u)
            j = (x[0] ^ s[-1] ^ int(u == 0))
            m = (s[0] ^ x[-1] ^ int(u == n))
            # J predicts parity of the odd membership coordinates with
            # probability 3/4, M predicts a bit of X xor J with probability 3/4.
            for b,c in product(range(2), repeat=2):
                full = (3 if b == sum(s[::2]) % 2 else 1) * (
                    3 if c == b ^ x[0] else 1)
                kept = int((b,c) == (j,m))
                data.append((s+x+(b,c,kept), p*kept))
                data.append((s+x+(b,c,0), p*(full-kept)))
    before = entropy(data)
    h = entropy([(row,w) for row,w in data if row[-1]])
    s, x = tuple(range(n)), tuple(range(n,2*n))
    j, m, a = (2*n,), (2*n+1,), (2*n+2,)

    def tc(h, v, w):
        return sum(h((i,), w) for i in v)-h(v,w)

    assert tc(h, s, j)/16 <= tc(before,s,j)+1+1e-10
    assert abs(before(a)-before(a,s+x)) < 1e-10

    def mixed(w):
        sx = xs = 0
        for i in range(n):
            ctx = w+x[:i]+s[i+1:]
            sx += h((s[i],), ctx+(x[i],))
            xs += h((x[i],), ctx+(s[i],))
        ds = sx-h(s,x+w)
        dx = xs-h(x,s+w)
        assert abs(ds-dx) < 1e-10 and ds >= -1e-10
        ps = sum(h((i,), w+(k,)) for i,k in zip(s,x))-sx
        px = sum(h((k,), w+(i,)) for i,k in zip(s,x))-xs
        assert abs(ps-px-tc(h,s,w)+tc(h,x,w)) < 1e-10
        return xs, sx, ds

    b, c, d = mixed(j)
    e, f, g = mixed(j+m)
    forward = h(m,s+j)-h(m,s+j+x)
    other = h(m,x+j)-h(m,x+j+s)
    assert abs((b-e) - forward - d + g) < 1e-10
    assert abs((c-f) - other - d + g) < 1e-10
    return comb(n,weight)*2**n


def parity(n):
    # Condition on all variables other than the iid fair latent bits.
    data = [(z+(sum(z)%2,),1) for z in product(range(2), repeat=n)]
    h = entropy(data)
    real = hidden = 0
    for i in range(n):
        for future in (False, True):
            ctx = tuple(range(i)) + (tuple(range(i+1,n)) if future else ())
            delta = h((i,),ctx)-h((i,),ctx+(n,))
            if future:
                hidden += delta
            else:
                real += delta
    assert (real, hidden) == (1, n)
    return real, hidden


if __name__ == "__main__":
    print("Selected input pairs", sum(selected(n,l) for n in range(2,7)
                                      for l in range(1,n)))
    print("Actual and latent parity bills", [parity(n) for n in (2,3,5,10)])
