"""Literal clock checks on overlapping addresses. Standard library only."""
from itertools import product
from collections import Counter


def xor(bits):
    return sum(bits) % 2


def check_image(n, blocks, predicate, full=False):
    """Signed one-based input names, with repetitions."""
    r = len(blocks)
    d = max(map(len, blocks))
    assert set(abs(i) for block in blocks for i in block) == set(range(1, n+1))
    assert all(len(b) == d for b in blocks)
    D = 1 << d
    b = (r+1+D)//D
    m = (b+r)*D-1
    w = m.bit_length()+3

    def row(i):
        if i <= 0:
            return '0'*(w-2) + ('10' if i == -1 else '00')
        return '1' + format(i, f'0{w-3}b') + '01'

    def read(record):
        i = int(record[1:-2], 2)
        if record[0] == '1':
            assert 1 <= i <= m and record[-2:] == '01'
            return i
        assert i == 0 and record[-1] == '0'
        return -int(record[-2])

    def apply(records, z):
        return sum(((z >> (i-1) & 1) if i > 0 else -i) << k
                   for k, i in enumerate(records))

    S = [0, 2] + [-1]*r + [0]*(m-1-r)
    for j in range(r):
        for a in range(D):
            if predicate([(a >> k) & 1 for k in range(d)]):
                S[(b+j)*D+a] = 2+(j-1) % r
    outputs = []
    words = []
    P = [0]*(m+1)
    for x in product([0, 1], repeat=n):
        good = True
        for j, block in enumerate(blocks):
            bits = [x[abs(i)-1] ^ int(i < 0) for i in block]
            good &= bool(predicate(bits))
            P[2+j] = (b+j)*D + sum(v << k for k, v in enumerate(bits))
        word = ''.join(map(row, S[1:]+P[1:]))
        assert len(word) == 2*m*w
        words.append(word)
        records = [read(word[i:i+w]) for i in range(0, len(word), w)]
        s, p = records[:m], records[m:]
        assert all(i == 0 for k, i in enumerate(p) if k not in range(1, r+1))
        u = apply(s, 0)
        assert u and apply(p, 0) == apply(p, u) == 0
        if full:
            assert m <= 15
            tails = range(1 << m)
        else:
            tails = (t << 1 for t in range(1 << r))
        edges = {z: apply(s, z) for z in tails if apply(p, apply(s, z)) == z}
        assert edges == ({0: u, u: apply(s, u)} if good else {0: u})
        other = (edges.keys() ^ set(edges.values())) - {0}
        assert len(other) == 1 and (other.pop() & 1) == int(good)
        outputs.append(good)
    inputs = list(product([0, 1], repeat=n))
    cols = set(zip(*words))
    cols = {tuple(map(int, c)) for c in cols if len(set(c)) > 1}
    visible = set(zip(*inputs))
    visible |= {tuple(1-b for b in c) for c in visible}
    assert cols <= visible and visible == cols | {tuple(1-b for b in c) for c in cols}
    return m, len(outputs), sum(outputs)


def cut_checks():
    # Nonempty row masks. Project away zero columns, exhaust all bases.
    counts = Counter()
    for n, r in [(1, 1), (2, 3), (3, 3), (4, 3), (5, 2)]:
        for rows in product(range(1, 1 << n), repeat=r):
            d = max(i.bit_count() for i in rows)
            cols = [sum(((a >> i) & 1) << j for j, a in enumerate(rows))
                    for i in range(n)]
            cols = [c for c in cols if c]
            size = len(cols)
            synd = [0]
            for c in cols:
                synd += [s ^ c for s in synd]
            outputs = set(synd)
            count = len(synd)//len(outputs)
            assert set(Counter(synd).values()) == {count}
            counts['rhs'] += 1 << r
            for mask in range(1 << size):
                if (1 << mask.bit_count()) != len(outputs):
                    continue
                L = [a for a in range(1 << size) if a & mask == a]
                if {synd[a] for a in L} != outputs:
                    continue
                R = [a for a in range(1 << size) if a & mask == 0]
                independent = len({synd[b] for b in R})
                assert count <= independent**(d-1)
                for rhs in outputs:
                    # Each row of the matrix indexed by R is a unit vector.
                    support = [(synd[b] ^ rhs) for b in R]
                    assert len(set(support)) == independent
                    assert all(s in outputs for s in support)
                counts['bases'] += 1
            counts['matrices'] += 1
    return dict(counts)


if __name__ == '__main__':
    for args in [
        (4, [(1, 2), (3, 4)], xor, True),
        (3, [(1, 2), (2, 3)], xor, True),
        (2, [(1, 2), (1, -2)], xor, True),
        (4, [(1, 2, 3), (-2, 3, 4), (1, 1, -4)], xor),
        (3, [(1, 2), (-2, 3)], any, True),
        (5, [(1, 2, 3), (-2, 3, 4), (2, 2, -5)], any),
    ]:
        print(args[1], check_image(*args))
    print(cut_checks())
