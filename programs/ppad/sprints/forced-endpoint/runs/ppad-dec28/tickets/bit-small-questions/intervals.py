"""Independent controls on integer intervals and synthetic signed grids."""
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from itertools import product
from random import Random


def project(z, bits):
    return sum(((z >> r) & 1) << i for i, r in enumerate(bits))


def edge(z, bits):
    return project(z, bits), project(z+1, bits)


def retain(a, b, bits):
    """Choose distinct occurrences and check the remaining multiplicities."""
    k = (a ^ b).bit_length()-1
    cut = (b >> k << k) - 1
    result = [cut]
    for start, end in [(a, cut), (cut+1, b)]:
        rank = project(start, bits)
        lim = project(end, bits)
        assert rank <= lim
        for z in range(start, end):
            x, y = edge(z, bits)
            assert y <= x+1
            if rank < lim and (x, y) == (rank, rank+1):
                result.append(z)
                rank += 1
        assert rank == lim
    assert len(set(result)) == len(result) < 2 << len(bits)
    out = set(range(a, b)).difference(result)
    assert Counter(project(z,bits) for z in out) == Counter(project(z+1,bits) for z in out)
    return set(result)


def templates(a, b):
    end = b-1
    split = (a ^ end).bit_length()-1
    for base, digit in [(a,0),(end,1)]:
        yield base, [u for u in range(split) if (base >> u) & 1 == digit]


def measured(a, b, bits):
    """Partition actual steps, counting each edge by direct enumeration."""
    covered = {a,b-1}
    best = defaultdict(int)
    for base, widths in templates(a,b):
        for u in widths:
            start = ((base >> u) ^ 1) << u
            end = start + (1 << u)
            assert covered.isdisjoint(range(start,end))
            covered.update(range(start,end))
            freq = Counter()
            for z in range(start,end-1):
                t = (z ^ (z+1)).bit_length()-1
                freq[t, edge(z,bits)] += 1
            for (t, pair), cnt in freq.items():
                assert cnt == 1 << (u-t-1-sum(t < p < u for p in bits))
                best[pair] = max(best[pair],cnt)
    assert covered == set(range(a,b))
    return {p:c for p,c in best.items() if c >= 2}


def extremes(indices, bits, op):
    groups = defaultdict(list)
    for i in indices:
        groups[bisect_left(bits,i), i in bits].append(i)
    return sorted(map(op,groups.values()))


def hidden(pos, bits):
    return pos - bisect_left(bits,pos)


def predicted(a,b,bits):
    """Compute all projected edge multiplicities above one using extrema."""
    best = defaultdict(int)
    for base, widths in templates(a,b):
        if not widths:
            continue
        us = extremes(widths,bits,max)
        ts = extremes(range(max(widths)),bits,min)
        assert max(len(us),len(ts)) <= 2*len(bits)+1
        for u,t in product(us,ts):
            exp = hidden(u,bits) - hidden(t+1,bits)
            if exp <= 0:
                continue
            for mid in range(1 << sum(t < p < u for p in bits)):
                x = y = 0
                for i,p in enumerate(bits):
                    if p < t:
                        lo,hi = 1,0
                    elif p == t:
                        lo,hi = 0,1
                    elif p < u:
                        lo = hi = mid & 1
                        mid >>= 1
                    else:
                        lo = hi = ((base >> p) & 1) ^ (u == p)
                    x |= lo << i
                    y |= hi << i
                best[x,y] = max(best[x,y],1 << exp)
    return dict(best)


def intervals():
    count = thick = 0
    for width in range(1,6):
        for mask in range(1 << width):
            bits = [i for i in range(width) if (mask >> i) & 1]
            for a in range(1 << width):
                for b in range(a+1, 1 << width):
                    retain(a,b,bits)
                    direct = measured(a,b,bits)
                    compact = predicted(a,b,bits)
                    assert direct == compact, (a,b,bits,direct,compact)
                    count += 1
                    thick += len(direct)
    return count, thick


def certificate(base, bits, ts, us, exponent, tflags, uflags, free):
    """Evaluate the two selectors, inequality and projected pair as binary gates.
    Comparisons of fixed indices and offsets are made at wiring time.
    This is a predicate on supplied wires, with no search for a witness.
    """
    cost = 0

    def gate(x, y, op):
        nonlocal cost
        cost += 1
        return op(x,y)

    def either(x,y):
        return gate(x,y,int.__or__)

    def both(x,y):
        return gate(x,y,int.__and__)

    def selector(flags):
        pre = [0]
        multiple = 0
        for v in flags:
            multiple = either(multiple, both(pre[-1],v))
            pre.append(either(pre[-1],v))
        suffix = [0]
        for v in reversed(flags):
            suffix.append(either(suffix[-1],v))
        return both(pre[-1], 1-multiple), pre, suffix[::-1]

    yt, pre, st = selector(tflags)
    yu, _, su = selector(uflags)
    accept = 0
    stops = [hidden(t+1,bits) for t in ts]
    for u, flag in zip(us,uflags):
        cap = hidden(u,bits)-exponent
        accept = either(accept, both(flag,pre[bisect_right(stops,cap)]))
    ok = both(both(yt,yu),accept)
    x = y = 0
    for i,p in enumerate(bits):
        lt = st[bisect_right(ts,p)]
        eq = tflags[ts.index(p)] if p in ts else 0
        below = su[bisect_right(us,p)]
        pivot = uflags[us.index(p)] if p in us else 0
        template = gate((base >> p) & 1,pivot,int.__xor__)
        body = either(both(below,free[i]),both(1-below,template))
        x |= both(1-eq,either(lt,body)) << i
        y |= either(eq,both(1-lt,body)) << i
    assert cost <= 28*len(bits)+14
    return ok,(x,y),cost


def controls():
    rng = Random(3880)
    high = tests = accepted = 0
    for width in [4,9,31,197,1025]:
        for _ in range(1000):
            a,b = sorted(rng.sample(range(1 << min(30,width)),2))
            if width > 30:
                a,b = sorted((rng.getrandbits(width),rng.getrandbits(width)))
            bits = sorted(rng.sample(range(width),rng.randint(0,min(width,32))))
            for base,widths in templates(a,b):
                us = extremes(widths,bits,max)
                ts = extremes(range(max(widths,default=0)),bits,min)
                exponent = rng.randint(1,width)
                free = [rng.randrange(2) for _ in bits]
                flags = []
                for choices in (ts,us):
                    active = set(rng.sample(choices,min(len(choices),rng.choice((0,1,1,1,2)))))
                    flags.append([int(v in active) for v in choices])
                ft,fu = flags
                ok,pair,cost = certificate(base,bits,ts,us,exponent,ft,fu,free)
                high = max(high,cost)
                tests += 1
                if sum(ft) != 1 or sum(fu) != 1:
                    assert not ok
                    continue
                t,u = ts[ft.index(1)],us[fu.index(1)]
                assert ok == (sum(i not in bits for i in range(t+1,u)) >= exponent)
                if ok:
                    z = (((base >> u) ^ 1) << u) + (1 << t)-1
                    z += sum(f << p for p,f in zip(bits,free) if t < p < u)
                    assert a <= z < b and pair == edge(z,bits)
                    accepted += 1
    assert accepted > 0
    return tests,accepted,high


def grids():
    rng = Random(9782)
    removed = total = overlap = 0
    for W in (4,5,7,8,9,16,31,33,72):
        xs = [0,1,W-2,W-1,W,W+1,2*W-1,2*W]
        ys = [0,1,W-1,W]
        for _ in range(24):
            xb,yb = [[p for p in range(size.bit_length()) if rng.randrange(2)]
                     for size in (2*W,W)]
            lab = [[rng.randrange(3) for _ in range(1 << len(yb))]
                   for _ in range(1 << len(xb))]

            def read(x,y):
                if y == 0 and x in (W-1,W):
                    return x-W+1
                if x in (0,2*W) or y in (0,W):
                    return 2
                return lab[project(x,xb)][project(y,yb)]

            signed = 0
            for (a,b),(c,d) in product(zip(xs,xs[1:]),zip(ys,ys[1:])):
                rx,ry = retain(a,b,xb),retain(c,d,yb)
                dropped = []
                for x,y in product(range(a,b),range(c,d)):
                    sw,se,ne,nw = read(x,y),read(x+1,y),read(x+1,y+1),read(x,y+1)
                    for word in ((sw,se,ne),(sw,ne,nw)):
                        if len(set(word)) == 3:
                            sign = 1 if (word[1]-word[0])%3 == 1 else -1
                            signed += sign
                            if x not in rx and y not in ry:
                                dropped.append(sign * (1 if x >= W else -1))
                            if x in rx and y in ry:
                                overlap += 1
                assert sum(dropped) == 0
                removed += len(dropped)
            assert signed == 1
            total += 1
    assert removed and overlap
    return total,removed,overlap


if __name__ == '__main__':
    assert __debug__
    print('intervals, repeated edge types',intervals())
    print('selector checks, accepted, peak gates',controls())
    print('boards, deleted full faces, overlap full faces',grids())
