"""Run from the checkout root with python3 -B. Uses the pinned scan compiler."""

from collections import Counter
from itertools import combinations, product
from subprocess import check_output


def pinned_scan():
    source = ("405505dbf09fdd1993ba1d7d326b677ab5fa2197:"
              "programs/structural-barriers/sprints/necessary-information/"
              "runs/sb-dec27/tickets/sb-critical-error/checks.py")
    env = {"__name__": "pinned_scan"}
    exec(compile(check_output(["git", "show", source]), source, "exec"), env)
    return env["compile_graph"], env["replay"], env["label"]


def cycle():
    compile_graph, replay, label = pinned_scan()
    orders = ((4, 0, 1, 5, 2, 3, 6, 7), (6, 0, 2, 7, 1, 3, 4, 5))
    a, b = ([set(seq[:3]), set(seq[3:6])] for seq in orders)
    assert [len(left & right) for left in a for right in b] == [1]*4
    # Every equal-leaf collision on these two graphs, all tables symbolically.
    # In each group the first of three one-bit chunks is private.
    n, p, q, trials = 8, 2, 1, 3
    h = 1 << n
    for order in orders:
        errors = replay(n, order, p, q, trials)
        assert errors[4] > 0
        graph, v, limit, labels, sample, _ = compile_graph(n, order, p, q, trials)
        x, i, table = 0, 15, (1 << h)-1
        assert labels[x] == labels[i] == ((0, 0), (0, 0))
        assert (x ^ i) & ~sample == 0
        data = x | i << n | table << (2*n)
        seen = set()
        while v > 1:
            wire, low, high = graph[v]
            assert wire not in seen
            seen.add(wire)
            v = high if data >> wire & 1 else low
        assert set(range(2*n)) <= seen and 2*n+i in seen
        assert len(seen) >= 2*n+h-limit
        assert v == 1 and x != i
    # Check every support for simultaneous agreement off the sample
    # and on parity, then the first-chunk tests at the common error.
    common = []
    for diff in range(1, h):
        if all(diff & ~sum(1 << w for w in seq[:6]) == 0 and
               all(label(diff, seq[k:k+3], q)[1] == 0 for k in (0, 3))
               for seq in orders):
            common.append(diff)
    assert common == [15]
    print("Four-cycle passes both actual programs. Common nonzero parity mask", common)


def multiplication(order, modulus):
    # Polynomial representations over the two-element field.
    def mul(x, y):
        z = 0
        while y:
            if y & 1:
                z ^= x
            x <<= 1
            if x >= order:
                x ^= modulus
            y >>= 1
        return z

    table = [[mul(x, y) for y in range(order)] for x in range(order)]
    all_values = set(range(order))
    assert all(set(row) == all_values for row in table[1:])
    for x, y, z in product(range(order), repeat=3):
        assert table[x][y] == table[y][x]
        assert table[table[x][y]][z] == table[x][table[y][z]]
        assert table[x][y ^ z] == table[x][y] ^ table[x][z]
    return table


K = multiplication(4, 0b111)
L = multiplication(16, 0b10011)


def groups(seed, p, g, *, decouple=False):
    a, b, d = seed
    slope = 0 if decouple else a

    def point(u, j):
        y = K[slope][u] ^ j
        slot = 4*u+y
        value = L[a][L[slot][slot]] ^ L[b][slot] ^ d
        return 16*slot+value

    return tuple(tuple(point(u, j) for u in range(g)) for j in range(p))


def mask(positions):
    return sum(1 << w for w in positions)


def sample(blocks):
    return mask(w for block in blocks for w in block)


def uncoupled():
    # The two graphs agree at slots 4 and 8. If the group slope is
    # frozen at zero, these are together after the first chunk twice.
    _, _, label = pinned_scan()
    a, b = (0, 0, 0), (1, 4 ^ 8, L[4][8])
    before = groups(a, 4, 3), groups(b, 4, 3, decouple=True)
    diff = sample(before[0]) & sample(before[1])
    assert diff == mask((16*4, 16*8))
    assert all(label(diff, block, 1) == label(0, block, 1)
               for blocks in before for block in blocks)
    after = groups(b, 4, 3)
    assert sample(after) == sample(before[1])
    assert sum(label(diff, block, 1)[1] for block in after) == 2
    print("Fixed slope admits a shared trailing pair at slots 4 and 8. Coupled slope separates it")


def design(p, g):
    # Retain each supported difference with no isolated difference in
    # any group. This tests more than even parity, as in Contacts.lean.
    all_samples = []
    owned = set()
    even = 0
    for seed in product(range(4), range(16), range(16)):
        blocks = groups(seed, p, g)
        union = sample(blocks)
        assert union.bit_count() == p*g and union.bit_length() <= 256
        all_samples.append((union, tuple(map(mask, blocks))))
        choices = [[(mask(sub), len(sub) % 2 == 0)
                    for k in range(g+1) if k != 1
                    for sub in combinations(block, k)] for block in blocks]
        for parts in product(*choices):
            diff = sum(bits for bits, _ in parts)
            if diff:
                assert diff not in owned
                owned.add(diff)
                even += all(ok for _, ok in parts)
    assert len(all_samples) == 1024
    assert len(owned) == 1024*((2**g-g)**p-1)
    assert even == 1024*(2**(p*(g-1))-1)
    overlaps = Counter()
    together_once = 0
    for (x, left), (y, right) in combinations(all_samples, 2):
        shared = x & y
        count = shared.bit_count()
        overlaps[count] += 1
        assert count <= 2
        if count == 2:
            common = sum(shared & group == shared for group in left+right)
            assert common <= 1
            together_once += common
    assert overlaps[2] and together_once
    print(p, "groups of", g, "overlaps", sorted(overlaps.items()),
          "shared pairs together once", together_once,
          "nonempty masks with companions", len(owned), "even", even)


def rounding():
    for t in (2, 3, 64, 4095, 4096, 4097, 8191, 8192, 8193, 2**18-1, 2**18):
        r = t.bit_length()-1
        n = 1 << (4*t)
        unit, total = t*t, n*n
        cap = (total+unit-1)//unit
        assert (cap-1)*unit < total <= cap*unit
        # Minimum two-atom weight in units of 1/n².
        assert total-(cap-2)*unit > unit
        assert (cap*unit == total) == (t & (t-1) == 0)
        if r < 12:
            assert (8+2*t)*(1+r) <= 200*t
            continue
        q = r//6
        p, g = (t+q-1)//q, q*q*(1 << q)
        P, G, Q = 1 << r, 1 << (r//2), 1 << (4*t-r-r//2)
        assert P*G*Q == n and P*G <= Q
        assert 2 <= p <= P and q+2 <= g <= G <= P
        assert p*q >= t and 2*p*g <= n
        assert (3*p+20)*(1+r) <= 200*t
        supply = P*Q*Q
        assert supply >= cap and supply*P*G*G == total
        print("t", t, "groups", p, "width", g, "cap rounded", cap*unit > total,
              "unused seeds", supply > cap)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so the assertions execute")
    cycle()
    uncoupled()
    design(3, 3)
    design(2, 4)
    rounding()
