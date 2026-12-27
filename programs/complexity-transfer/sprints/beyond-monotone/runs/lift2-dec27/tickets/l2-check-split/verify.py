"""Independent split-host and separator checks. Run without -O."""
from itertools import combinations, product
from random import Random


def enabled(mask):
    while mask:
        x = mask & -mask
        yield x.bit_length() - 1
        mask ^= x


def local():
    # Packed truth tables on all 2^16 input rows. Each combine pays exactly
    # the physical binary operations in a chain reduction of its inputs.
    inputs = [int.from_bytes(bytes(sum(((8*j+b) >> i & 1) << b for b in range(8))
                                   for j in range(8192)), "little") for i in range(16)]
    cost = [0, 0]

    def combine(bits, op):
        y, *rest = bits
        for b in rest:
            y = y & b if op else y | b
            cost[op] += 1
        return y

    sign = {(m, b): combine([inputs[x] for x in range(16) if (m & x).bit_count()%2 == b], 0)
            for m in range(1, 16) for b in range(2)}
    answers = [combine([sign[m, (m & x).bit_count()%2] for m in range(1, 16)], 1)
               for x in range(16)]
    assert cost == [210, 224]
    # Independently enumerate odd subset sums by tracking both parities.
    memo = [{0}]
    table = []
    sizes = {}
    for mask in range(65536):
        if mask:
            x = mask & -mask
            old = memo[mask ^ x]
            word = 16 | (x.bit_length() - 1)
            memo.append(old | {t ^ word for t in old})
        odd = sum(1 << (t-16) for t in memo[-1] if t >= 16)
        table.append(odd)
        sizes[odd.bit_count()] = sizes.get(odd.bit_count(), 0) + 1
    for j, answer in enumerate(answers):
        expected = int.from_bytes(bytes(sum((table[8*i+b] >> j & 1) << b for b in range(8))
                                        for i in range(8192)), "little")
        assert expected == answer
    print("row sizes", sorted(sizes.items()), "OR, AND", cost)
    return table


def graph_test(table):
    # K5. Test existence of a coherent Alice witness against all 2^10 edge
    # assignments. Independently detect inconsistency of the shared Bob bits.
    edges = list(combinations(range(5), 2))
    ports = [[i for i, e in enumerate(edges) if v in e] for v in range(5)]
    patterns = [[0]*16 for _ in range(5)]
    equations = [[sum(1 << (2*e+1+(x >> j & 1)) for j, e in enumerate(row))
                  for x in range(16)] for row in ports]
    for y in range(1024):
        for i, row in enumerate(ports):
            x = sum(((y >> e) & 1) << j for j, e in enumerate(row))
            patterns[i][x] |= 1 << y

    def witness(rows):
        bits = (1 << 1024)-1
        for pat, mask in zip(patterns, rows):
            bits &= sum(pat[x] for x in enabled(mask))
        return bool(bits)

    def inconsistent(rows, charge):
        # Gaussian elimination on the augmented system. Unit 1 is 0 = 1.
        pivots = {}
        for i, row in enumerate(rows):
            for x in enabled(row):
                cur = equations[i][x] | (charge >> i & 1)
                while cur > 1 and cur.bit_length() in pivots:
                    cur ^= pivots[cur.bit_length()]
                if cur == 1:
                    return True
                if cur:
                    pivots[cur.bit_length()] = cur
        return False

    hard = (1, 2, 4, 8, 15)
    gap = sum(1 << x for x in hard)
    assert not any(a ^ b ^ c == 0 for a, b, c in product(hard, repeat=3))
    assert not witness([gap, 1, 1, 1, 1]) and table[gap] & 1
    assert inconsistent([gap, 1, 1, 1, 1], 1)
    # Empty row in an idle component shows why connectedness matters here.
    assert inconsistent([1]*5, 1) and not witness([table[0], 1, 1, 1, 1])

    count = yes = gaps = 0
    rng = Random(321)
    for charge in range(1, 32):
        if charge.bit_count() % 2 == 0:
            continue
        for j in range(480):
            rows = [sum(1 << x for x in rng.sample(range(16), rng.randrange(1, 6)))
                    for _ in range(5)]
            if j < 5:
                rows[j] = 0
            elif j < 10:
                rows = [1]*5
                rows[j-5] = gap
            full = [table[mask] for mask in rows]
            bit = inconsistent(rows, charge)
            assert witness(full) == bit == inconsistent(full, charge)
            assert all(rows) or not bit
            count += 1
            yes += bit
            gaps += bit and not witness(rows)
    print("K5 words, inconsistent, outside both raw closures", count, yes, gaps)


def price_test():
    # Keep the actual alphabet and orders around powers of two.
    q = 1 << 32784
    count = 0
    for delta in (3, 4, 11, 64, 2049):
        L, J = delta+1, 1000*delta
        scale = 10*(4*L+2)*q**3
        for j, offset in product((0, 5, 24), range(-3, 5)):
            v = (1 << ((scale-1).bit_length()+j)) + offset
            n = v//scale
            for m in {0, n//2, min(delta, n-1)*n//2}:
                degree3 = 2*m
                tuples = degree3*q**3 + (L*n-degree3)*q**2
                leaves = 3*degree3*q**3 + 2*(L*n-degree3)*q**2 + n*(q**2+1)
                trees = (L*n+m)*q+n
                N = tuples+n+leaves-2*trees
                R = 4*N-2*(2*leaves-3*trees)
                t = next(t for t in range(5) if (v-N-R-8*t)%5 == 0)
                z = (v-N-R-8*t)//5
                r = R + 6*t + 4*z
                k = r//(J+1)
                assert 0 <= z and 5*r <= 4*v and r%2 == 0
                a = 2*m*q + 128*n*(J+3)
                D = a + delta*k + 6*(k//32) + 40
                assert 100000*a <= v and 10000*D <= 9*v
                H = (16*v-1).bit_length()
                for width, saving in ((1, 14), (4, 16)):
                    blocks = (D+width)//width
                    assert (blocks-1).bit_length()+saving <= H
                count += 1
    print("floor and ceiling cases", count)


def intervals():
    # Every phase and every pair of small owner sizes. The run length
    # varies here to exercise endings, including an incomplete last run.
    tested = 0
    for B in range(4, 17):
        for start, left, right, z in product(range(B), range(1, 14), range(1, 14), range(5)):
            units = [-1]*start + [0]*left + [1]*right
            units += [2+i for i in range(z) for _ in range(4)]
            runs = [units[t:t+B] for t in range(0, len(units), B)]
            for owner in (0, 1):
                paid = sum(run.count(owner) for run in runs if len(set(run)) > 1)
                assert paid <= 2*B
            lost = sum(4 - runs[units.index(2+i)//B].count(2+i) for i in range(z))
            assert lost <= 3*(len(runs)-1)
            tested += 1
    print("run boundary cases", tested)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    graph_test(local())
    price_test()
    intervals()
