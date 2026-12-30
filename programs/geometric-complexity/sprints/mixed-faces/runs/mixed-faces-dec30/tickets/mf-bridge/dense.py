"""Small exact checks of simultaneous and ambient certificates in dense.md."""
from itertools import combinations, product
from random import Random


def positive(z):
    return max(z, 0)


def audit(p, m, t, full):
    s = tuple(range(p))
    x, y = tuple(range(p, p+m)), tuple(range(p+m, p+2*m))
    bank = x+y
    axes = (x, y)
    private = set(x[:t]+y[:t])
    common = set(bank) - private
    table = list(product(x, y))
    if full:
        table += list(combinations(x,2)) + list(combinations(y,2))
    pairs = list(combinations(s,2))
    keys = [(i,) for i in s+bank] + pairs + list(product(s,bank)) + table
    words = [(bits, [e for e in keys if all(bits[i] for i in e)])
             for bits in product((0,1), repeat=p+2*m)]
    stats = dict(inputs=0, strict=0, all_modes=0, flips=0, excluded=0, probes=0)

    def run(w, want=None, crowd=False):
        stats['inputs'] += 1
        lam = {i:w[i,] for i in bank}
        k = max(abs(w[j,i]) for j in s for i in bank)
        h = sum(abs(w[e]) for e in table)
        err = [sum(map(abs, lam.values()))+h] + [abs(w[e]+2*k) for e in pairs]
        for j in s:
            err.append(abs(w[j,]-k+sum(positive(w[j,i]) for i in bank)) +
                       min(sum(abs(abs(w[j,i])-k) for i in b)
                           + sum(abs(w[j,i]) for i in other)
                           for b, other in (axes, axes[::-1])))
        p0 = k-16*max(err)

        def flag(v):
            return min(h,positive(v))

        def read(v, f):
            a = 2*(2*f-h)
            return positive(v+a)-positive(a)

        anchor = {i:flag(lam[i]) for i in common}
        b0, estimate, margin = [], [], []
        # The scalar replay expands common sums for comparison with enumeration.
        # The graph computes each common sum just once.
        for j in s:
            v = {i:lam[i]+w[j,i] for i in bank}
            base = w[j,] + sum(map(positive, v.values()))
            b0.append(base)
            align = {i:max(min(lam[i],v[i]), min(-lam[i],-v[i]))-h
                     for i in common}
            if full:
                r = min([abs(v[i])-h for i in private] + list(align.values()))
                f = anchor | {i:flag(v[i]) for i in private}
                bonus = sum(read(read(w[a,b], f[b]), f[a]) for a,b in table)
            else:
                r = min([p0]+[max(2*abs(w[j,i])-k,align[i]) for i in common])
                bonus = 0
                for fixed, free in (axes, axes[::-1]):
                    q = {i:flag(2*w[j,i]-k) for i in fixed}

                    def z(i,l):
                        return w[min(i,l),max(i,l)]

                    for i in fixed:
                        tmp = sum(read(z(i,l),anchor[l]) for l in free if l in common)
                        bonus += read(tmp,q[i])
                    for l in free:
                        if l in private:
                            delta = sum(read(z(i,l),q[i]) for i in fixed)
                            bonus += positive(v[l]+delta)-positive(v[l])
            estimate.append(min(base+bonus,base-h+2*positive(r)))
            margin.append(r)
        g = max(estimate)
        d = positive(min([p0]+[max(margin[j]-h,g-b0[j]-h) for j in s]))
        f = None
        wins = []
        modal = [None]*p
        for bits,edges in words:
            score = sum(w[e] for e in edges)
            if f is None or score > f:
                wins = [bits]
                f = score
            elif score == f:
                wins.append(bits)
            if sum(bits[:p]) == 1:
                j = bits.index(1)
                modal[j] = score if modal[j] is None else max(modal[j],score)
        assert all(a <= b for a,b in zip(estimate,modal))
        assert f-d+positive(g-f+d) == f
        if d > 0:
            assert g == f and g-f+d > 0
            stats['strict'] += 1
            stats['all_modes'] += int(min(modal)==f)
            stats['flips'] += int(all(b0[j]<max(b0) for j in s if modal[j]==f))
            stats['excluded'] += int(any(r <= h for r in margin))
        if want is not None:
            assert d > 0 and wins == [want]
            stats['probes'] += 1
        if crowd:
            assert d > 0 and min(modal) == f
            if not full:
                assert len(wins) == p*2**t
        return g,f

    def test(profile, k=1000000):
        w = dict.fromkeys(keys,0)
        for e in pairs:
            w[e] = -2*k
        for j,(b,q) in enumerate(profile):
            w[j,] = k*(1-sum(q))
            for i,c in zip(b,q):
                w[j,i] = k*(2*c-1)
        return w

    rng = Random(42)
    patterns = list(product(axes,product((0,1),repeat=m)))
    profiles = list(product(patterns, repeat=p)) if p==2 else [
        tuple((axes[j%2],tuple(int(i==j%m) for i in range(m))) for j in s)]
    for profile in profiles:
        w = test(profile)
        assert run(w)==(1000000,1000000)
        for rad in (3,1000,100000,2000000):
            run({e:a+rng.randint(-rad,rad) for e,a in w.items()})
        for j,(b,q) in enumerate(profile):
            for yword in product((0,1),repeat=m):
                bankword = q+yword if b==x else yword+q
                bits = tuple(int(l==j) for l in s)+bankword
                u = w.copy()
                for e in table:
                    u[e] = rng.choice((-1,1))
                for i in bank:
                    u[i,] = 4*len(table)*(2*bits[i]-1)
                u[j,] += (10*m+6)*len(table)
                run(u,want=bits)

    # Positive dense interactions, both orientations, no selector separation.
    # First force all modes to tie. Then remove one unit from all high bonuses.
    profile = tuple((axes[j%2],tuple(int(i < t and j%2) for i in range(m))) for j in s)
    w = test(profile)
    for e in table:
        w[e] = 1
    h = len(table)
    for i in bank:
        w[i,] = -4*h
    for j,(b,q) in enumerate(profile):
        free = y if b==x else x
        for l in free:
            if l in private:
                w[j,l] = 8*h if full else 4*h-sum(q)
    # Recenter every mode by its enumerated one-selector score with zero offset.
    for j in s:
        w[j,] = 0
        val = max(sum(w[e] for e in edges) for bits,edges in words
                  if bits[j] and sum(bits[:p])==1)
        w[j,] = 1000000-val
    run(w,crowd=True)
    # A strict reversal. All bits except the private free bits are unchanged.
    # At zero mixed prices odd labels lose by one. At full prices they win.
    w = test(profile)
    for e in table:
        w[e] = 2
    h = 2*len(table)
    for i in bank:
        w[i,] = -4*h
    for j,(b,q) in enumerate(profile):
        free = y if b==x else x
        for l in free:
            if l in private:
                w[j,l] = 8*h
        w[j,] += 4*h*sum(q)-int(j%2)
    count = stats['flips']
    run(w)
    assert stats['flips']==count+1
    print(p,m,t,"ambient" if full else "displayed",stats)


if __name__ == "__main__":
    for parameters in ((2,2,1),(3,3,2)):
        for ambient in (False,True):
            audit(*parameters,ambient)
