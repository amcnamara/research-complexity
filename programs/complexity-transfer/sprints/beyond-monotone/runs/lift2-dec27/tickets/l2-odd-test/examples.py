"""Small exhaustive structural checks. Run with python3 -B examples.py."""
from collections import Counter
from fractions import Fraction
from functools import reduce
from itertools import combinations, product
from operator import xor


def add(xs):
    return reduce(xor, xs, 0)


def par(x):
    return x.bit_count() % 2


def bits(x):
    while x:
        low = x & -x
        yield low.bit_length() - 1
        x -= low


def vector(indices):
    return sum(1 << i for i in indices)


def total(cols, indices):
    return add(cols[i] for i in bits(indices))


def eliminate(xs):
    piv, rel = {}, []
    for i, x in enumerate(xs):
        v = 1 << i
        while x:
            j = x.bit_length()
            if j not in piv:
                piv[j] = x, v
                break
            a, b = piv[j]
            x, v = x ^ a, v ^ b
        else:
            rel.append((i, v))
    return piv, rel


def rank(xs):
    return len(eliminate(xs)[0])


def rows(cols, r):
    return [vector(i for i, a in enumerate(cols) if a >> j & 1) for j in range(r)]


def gram(cols, r):
    return [total(cols, line) for line in rows(cols, r)]


def augment(cols):
    # Pair the extra positions with the corresponding fundamental relations.
    # Orthogonalize these planes directly, using the extra unit when needed.
    size = len(cols)
    r = size // 2
    piv, rel = eliminate(cols)
    assert len(piv) == r and size == 2*r
    bottom = [1 << (2*size)]
    planes = []
    for i, v in rel:
        p = (1 << i) | (1 << (i+size))
        q = v << size
        for a, b in planes:
            if par(b & q):
                q ^= a
        planes.append((p, q))
        if par(q):
            bottom.extend([q, p ^ q])
        else:
            e = bottom.pop()
            bottom.extend([e ^ p, e ^ q, e ^ p ^ q])
    s = size + 1
    assert len(bottom) == s
    out = [a | (vector(i for i, v in enumerate(bottom) if v >> j & 1) << r)
           for j, a in enumerate(cols + cols + [0])]
    out.extend(1 << (r+i) for i in range(s))
    assert rank(out) == r+s and not any(gram(out, r+s))
    return out


def embed(data, dummy, t, theta):
    cols = data + dummy + [t ^ theta] + dummy + [t]
    q, target = len(data)+len(dummy), len(cols)-1
    aug = augment(cols)
    high = vector(range(2*len(cols)+1, len(aug)))
    variables = vector(range(q)) | vector(range(len(cols), len(aug)))
    h = len(data)//2 + high.bit_count()
    assert variables.bit_count() == 2*h+len(dummy)
    f = vector(range(q, target))

    def check(w, z):
        y = w | vector(range(len(data), q))
        x = (w | high) if not z else (variables ^ (y | high))
        assert x.bit_count() == h
        assert rank(aug[i] for i in bits(x | f)) == len(aug)//2
        idx = list(bits(x)) + [target]
        _, rel = eliminate(aug[i] for i in idx)
        (j, occ), = rel
        assert j == h
        witness = vector(idx[i] for i in bits(occ) if i != h)
        assert total(aug, witness) == aug[target]
        return x, variables ^ x, witness
    return check


def flags(pairs):
    f0, f1 = pairs[0]
    for b0, b1 in pairs[1:]:
        f0, f1 = (f0 & b0) | (f1 & b1), (f0 & b1) | (f1 & b0)
    return f0, f1


def address():
    m, k = 2, 3
    n = m*k
    theta = 1 << (3*n)
    data, t = [], 0
    for j in range(n):
        u = 1 << (3*j)
        v, w = 2*u, 4*u
        t |= u
        data.extend([u, u ^ v, v, v ^ w, w, w ^ theta])
    check = embed(data, [2*theta], t, theta)
    words = []
    for addr in product(range(k), repeat=m):
        mask = vector(i*k+a for i, a in enumerate(addr))
        for b in range(1 << n):
            w = vector(6*j+2*p+((b if p == 1 else mask) >> j & 1)
                       for j in range(n) for p in range(3))
            z = par(mask & b)
            x, y, witness = check(w, z)
            for j in range(n):
                assert ((witness >> (6*j+2)) & 3).bit_count() == (mask >> j & 1)
            words.append((addr, b, x, y, witness))
    assert all(par(a[-1] & b[-1]) for a in words for b in words)

    def test(x, choices):
        for orientation in (0, 1):
            if sum(x >> (6*j+orientation) & 1 for j in range(k)) < 2:
                continue
            pairs = []
            for i in range(m):
                pair = [0, 0]
                for a in bits(choices[i]):
                    base = 6*(i*k+a)
                    hit = x >> (base+1-orientation) & 1
                    for v in (0, 1):
                        pair[v] |= hit & (x >> (base+2+(v ^ orientation)) & 1)
                pairs.append(pair)
            return flags(pairs)[orientation]
        raise AssertionError("missing orientation")

    # Grant every address bit, condition on each view of exposed middle bits.
    patterns = 0
    for s, t0 in product(range(1 << k), repeat=2):
        seen = s | (t0 << k)
        count = 0
        signed = Counter()
        for addr, b, x, y, _ in words:
            ok = all((s, t0)[i] >> a & 1 for i, a in enumerate(addr))
            assert test(x, (s, t0)) == int(ok)
            assert test(y, (s, t0)) == 0
            z = sum(b >> (i*k+a) & 1 for i, a in enumerate(addr)) % 2
            signed[addr, b & seen] += (-1)**z
            count += int(ok)
        assert sum(map(abs, signed.values())) == count
        assert Fraction(count, len(words)) == Fraction(s.bit_count()*t0.bit_count(), k*k)
        patterns += 1
    print("address augmented pairs, visibility patterns", len(words), patterns)


def bilinear():
    c = [0b011, 0b111, 0b101]
    m = len(c)
    assert rank(c) == m
    anchor, filler, theta = [1 << (2*m+j) for j in range(3)]
    data = []
    for i, row in enumerate(c):
        u = 1 << i
        data.extend([u, u ^ (row << m)])
    for i in range(m):
        v = 1 << (m+i)
        data.extend([v, v ^ theta])
    data.extend([anchor, anchor ^ theta, filler, filler])
    t = (1 << m)-1 | anchor
    check = embed(data, [2*theta], t, theta)
    exposed = 0
    samples = []

    def gate(x):
        result = 0
        for o in (0, 1):
            p = []
            for i, row in enumerate(c):
                for j in bits(row):
                    a, b = 2*i, 2*(m+j)
                    p.append(((x >> (a+o) | x >> (b+o)) & 1,
                              (x >> (a+1-o) & x >> (b+1-o)) & 1))
            result |= (x >> (4*m+o) & 1) & flags(p)[o]
        return result

    for a, b in product(range(1 << m), repeat=2):
        ab = a | (b << m)
        w = vector(2*j+(ab >> j & 1) for j in range(2*m+2))
        z = par(total(c, a) & b)
        x, y, wit = check(w, z)
        assert wit >> (4*m) & 3 == 1 << z
        assert gate(x) and not gate(y)
        samples.append((ab, z))
        exposed |= wit
    assert exposed & ((1 << (4*m+2))-1) == (1 << (4*m+2))-1
    # Every affine character has correlation 2^{-m} here.
    for vec in range(1 << (2*m)):
        assert abs(sum((-1)**(z ^ par(vec & ab)) for ab, z in samples)) == 1 << m
    print("bilinear augmented pairs, affine characters", len(samples), 1 << (2*m))


def blocks():
    monos = [j for j in range(32) if j.bit_count() <= 2]
    base = [vector(i for i, m in enumerate(monos) if x & m == m) for x in range(32)]
    assert rank(base) == 16 and not any(gram(base, 16))
    fixed = [1, 2, 3]
    z = list(range(4, 32, 4))
    extra = [i ^ j for i in (1, 2) for j in (4, 8, 16)]
    assert add(base[i] for i in z) == base[0]
    assert rank(base[i] for i in fixed+z+extra) == 16
    counts, loads, expressions = Counter(), Counter(), set()
    maps = 0
    for w in product(range(4, 32), repeat=3):
        if rank(i >> 2 for i in w) != 3:
            continue
        def image(x):
            return (x & 3) ^ total(w, x >> 2)
        word, witness = list(map(image, z+extra)), list(map(image, z))
        assert rank(base[i] for i in fixed+word) == 16
        assert add(base[i] for i in witness) == base[0]
        counts.update(word)
        loads.update(witness)
        expressions.add(tuple(sorted(witness)))
        maps += 1
    assert maps == 168*64 and len(expressions) == 64
    for i in range(4, 32):
        assert counts[i]*28 == maps*13 and loads[i]*28 == maps*7
    print("seed maps, distinct expressions", maps, len(expressions))

    for l in (3, 5, 7):
        theta = 1 << l
        t = theta-1
        data = [1 << i ^ sign for i in range(l) for sign in (0, theta)] + [t ^ theta]
        assert not any(gram(data+[t], l+1))
        true, false, expr = Counter(), Counter(), Counter()
        cases = 0
        for b in range(1 << l):
            if par(b):
                continue
            string = vector(2*i+(b >> i & 1) for i in range(l))
            assert total(data, string) == t
            for choice in range(2*l):
                more = 2*l if choice >= l else 2*choice+1-(b >> choice & 1)
                x = string | (1 << more)
                y = x ^ ((1 << (2*l+1))-1)
                assert rank(data[i] for i in bits(x)) == l+1
                assert rank([t]+[data[i] for i in bits(y)]) == l+1
                for inp, answer in ((x, 1), (y, 0)):
                    assert flags([(inp >> (2*i) & 1, inp >> (2*i+1) & 1)
                                  for i in range(l)])[0] == answer
                true.update(bits(x))
                false.update(bits(y))
                expr.update(bits(string))
                cases += 1
        for j in range(2*l+1):
            deficit = 1-2*Fraction(13*true[j]+15*false[j], 28*cases)
            load = Fraction(7*expr[j], 28*cases*7*l)
            assert deficit == 2*load == (Fraction(1, 28*l) if j < 2*l else 0)
        print("block length, weighted cases", l, cases)


if __name__ == "__main__":
    address()
    bilinear()
    blocks()
