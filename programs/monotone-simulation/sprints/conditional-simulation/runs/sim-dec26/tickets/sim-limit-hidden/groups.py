"""Exact grouped marker comparisons, including unequal address probabilities.

Use all signs for tiny group sizes. No optimization or random search is needed.
"""
from itertools import product


def build(k, g):
    length = k*g
    signs = list(product((-1, 1), repeat=k))
    pairs = []
    all_indices = frozenset(range(length))
    for sig in signs:
        row = []
        for start in range(0, length, k):
            first = frozenset(range(start))
            mid = first | {start+i for i in range(k) if sig[i] > 0}
            end = frozenset(range(start+k))
            row.extend((first, mid, end))
        back = [all_indices-p for p in reversed(row)]
        for seq in (row, back):
            assert all(a <= b for a, b in zip(seq, seq[1:]))
        pairs.append(list(zip(row, reversed(back))))
    return signs, pairs


def score(k, g, table, m, u, clips):
    """m gives integer masses at markers, u counts unmarked no mass.
    Compare the exhibited yes and the unmarked no passing C.
    Return the positive score scaled by the common denominator.
    """
    signs, pairs = table
    length = k*g
    assert len(m) == length and min(m) >= 0
    total = sum(m) + u
    assert total > 0
    x = [sum(m) - length*i for i in m]
    assert sum(x) == 0
    sign_l1 = [0]*g
    missing = m.count(0)
    value = signed_abs = 0
    base = length*u
    for j, (sig, row) in enumerate(zip(signs, pairs)):
        diffs = []
        for i, (p, rev) in enumerate(row):
            def gain(indices):
                # Marker response times length * total.
                yes = len(indices)*total
                no = len(indices)*u + length*sum(m[t] for t in indices)
                return yes-no
            d = gain(p)
            assert d == -gain(rev) == sum(x[t] for t in p)
            diffs.append(d)
            a = 1 + (3*i+j) % 7
            b = 1 + (i+4*j+2) % 7
            paid = a*max(0, base+clips*d) + b*max(0, base-clips*d)
            assert paid >= base + clips*abs(d)
            signed_abs += abs(d)
            value += paid
        for h in range(g):
            left, middle, last = diffs[3*h:3*h+3]
            v = sum(s*t for s, t in zip(sig, x[k*h:k*(h+1)]))
            assert 2*middle-left-last == v
            sign_l1[h] += abs(v)
    s = len(signs)
    assert 2*signed_abs >= sum(sign_l1)
    for i in range(g):
        effort = sum(v*v for v in x[k*i:k*(i+1)])
        assert sign_l1[i]**2 <= s*s*effort <= 3*sign_l1[i]**2
    assert 3*sum(sign_l1)**2 >= s*s*sum(m)**2*missing
    assert 3*k*sum(sign_l1)**2 >= s*s*sum(m)**2*missing**2
    assert value >= 3*g*s*base + clips*signed_abs
    assert (value == 0) == (u == 0 and max(m) == min(m))
    return value, signed_abs


def test():
    masks = cases = packed = 0
    for k, g in ((2, 1), (2, 3), (2, 5), (4, 1), (4, 2)):
        n = k*g
        data = build(k, g)
        s = len(data[0])
        for mask in range(1 << n):
            masks += 1
            for profile in ([1]*n, [i+1 for i in range(n)], [3**i for i in range(n)]):
                m = [v if (mask >> i) & 1 else 0 for i, v in enumerate(profile)]
                for u in (0, 1, 2*sum(m)+7):
                    if u+sum(m):
                        score(k, g, data, m, u, 13)
                        cases += 1
        for r in range(1, n//2+1):
            m = [0, 2]*r + [1]*(n-2*r)
            assert sum(m) == n and m.count(0) == r
            _, a = score(k, g, data, m, 0, 1)
            # Earlier and later endpoints vanish. The middle discrepancy
            # is half a sign sum. Square and use the number of touched blocks.
            blocks = (2*r+k-1)//k
            assert 4*a*a <= s*s*n*n*2*r*blocks
            packed += 1
    print("support masks, integer populations, packed deficits:", masks, cases, packed)


def unmarked():
    count = 0
    for b in range(256, 4096):
        v = 200*b + b%2
        target = (v+1)//2
        f = target-(b+1)//2
        parts = (b+1)//2 - 1
        threes = b-2*parts
        assert 0 <= threes <= parts and 2*(parts-threes)+3*threes == b
        assert f+parts == target-1 and f < target-37
        for t in range(37):
            assert f+b-3*t >= target-t
        count += 1
    print("unmarked multipartite counts:", count)


if __name__ == "__main__":
    test()
    unmarked()
