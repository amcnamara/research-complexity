"""Serialize the bulk and reset rows only. Omit controller and exceptional port.
The symbolic labels below identify old bit positions, not their truth values."""
from collections import Counter
from random import Random


def check(m, extra, rng):
    k = 4
    g = (m-6)//k
    slot = 2  # exceptional departing slot
    ell = (m-1).bit_length()
    b = ell-5
    a = m.bit_length()-1
    bank = (1 << b)*((m+(1 << b)-1) >> b)
    assert 1+k*g <= bank
    bulk = (k-1)*g
    names = 4*m*ell
    bits = names+8*m+2*m*extra
    rows = (bits-bulk*b+2*a-1)//(2*a)
    first = bank+k*(1 << b)
    n = first+rows
    w = (n-1).bit_length()
    assert (1 << (a+1)) <= n

    # Constants are -1,-2 (zero and one). Assemble low digits by position.
    def field(z, low=()):
        return tuple(low) + tuple(-1-(z >> i & 1) for i in range(len(low), w))

    maps = []
    used = Counter()
    # Each row is (output index, first name, second name, four truth bits).
    for direction in (0, 1):
        data = []
        count = names if direction else bits
        p = 0

        def take(size):
            nonlocal p
            q = min(p+size, count)
            chunk = tuple(range(p, q)) + (-1,)*(size-(q-p))
            p = q
            return chunk
        for j in range(k):
            if j == slot:
                continue
            for l in range(g):
                old, new = j, (j+1) % k
                if direction:
                    old, new = new, old
                data.append((1+g*new+l, field(1+g*old+l),
                             field(bank+(old << b), take(b)), 8))
        assert p == bulk*b <= names
        for j in range(rows):
            data.append((first+j, field(0, take(a)), field(1 << a, take(a)), 0))
        assert p == count
        assert len(set(i for i, *_ in data)) == len(data) == bulk+rows
        seen = Counter(pos for i, x, y, tbl in data for pos in x+y if pos >= 0)
        assert seen == Counter(range(count))
        used.update(seen)
        maps.append(data)
    assert used == Counter(range(names))+Counter(range(bits))

    for oldbits in [bytearray(bits), bytearray([1])*bits, bytearray(rng.choices([0, 1], k=bits))]:
        def decode(name):
            assert len(name) == w
            return sum((-1-x if x < 0 else oldbits[x]) << j for j, x in enumerate(name))
        for direction, data in enumerate(maps):
            word = bytearray(rng.choices([0, 1], k=n))
            mask = [rng.randrange(2) for _ in range(k)]
            for j in range(k):
                start = bank+(j << b)
                word[start:start+(1 << b)] = bytearray([mask[j]])*(1 << b)
            for i, x, y, truth in data:
                u, v = decode(x), decode(y)
                assert 0 <= u < v < n
                out = truth >> (word[u]+2*word[v]) & 1
                if i >= first:
                    assert out == 0
                else:
                    j, l = divmod(i-1, g)
                    source = (j+(1 if direction else -1)) % k
                    assert u == 1+g*source+l and (v-bank) >> b == source
                    assert out == (word[u] & mask[source])
    return 2*(bulk+rows)


if __name__ == '__main__':
    rng = Random(2319)
    sizes = (255, 256, 257, 510, 900, 1024, 1025)
    print('packed rows', sum(check(m, extra, rng) for m in sizes for extra in (0, 2)))
