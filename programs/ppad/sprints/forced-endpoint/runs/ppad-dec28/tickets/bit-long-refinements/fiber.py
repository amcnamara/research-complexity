"""One full-size affine reading for all 32 signed odd changes.
Only nonzero boundary sites need to be supplied. Internal failures can
be arbitrary. See width.md for the general connectedness proof."""
from physical import Partition, encode, evaluate, leaf, lifted, old, switches

n, m, K, b, ell = 32769, 19, 16, 32, 5
M = 1 << m
assert m == (8*n-1).bit_length() and K == (n-1).bit_length()
plan = Partition(b, 4, [4, 2, 2])
shifts = []
for half in (list(range(m)), list(reversed(range(m-1)))):
    for i in range(0, len(half), ell):
        shifts.append(min(m-ell, min(half[i:i+ell])))
assert shifts[-1] == shifts[0] == 0 and shifts[1] == ell
G = (512*len(shifts)+1)*M//b
base = ((2*n+1)//b)*b
assert not base & (2*b-1)
chosen = len(shifts)*M//b + base//b


def odd_positions(sites, lo):
    result = set()
    for j in sites:
        group = ((j >> (lo+ell)) << lo) | (j & ((1 << lo)-1))
        result.symmetric_difference_update([group])
    return result


INITIAL = odd_positions(range(2*n+1), 0)


def odd_batches(x, y):
    # First copy. All intervening slab boundaries carry a single one.
    assert INITIAL == {base//b}
    incoming = range(base, base+x)
    assert odd_positions(incoming, shifts[-1]) == {base//b}
    # The straight wire enters and leaves the same group in every
    # intermediate slab of the first copy, whatever its directions.
    # Second copy. Copy the y outgoing ones in the adjacent batch too.
    outgoing = [base+i+offset for i in range(y) for offset in [0, b]]
    first = odd_positions(incoming, shifts[0]) ^ odd_positions(outgoing, shifts[0])
    second = odd_positions(outgoing, shifts[1])
    assert not second
    # All later boundaries and target activities are zero.
    return {len(shifts)*M//b+j for j in first}


def descend(net, active, lo, hi, readings):
    if hi-lo == 1:
        assert chosen == lo
        return active
    mid = (lo+hi)//2
    p = chosen < mid
    readings.append((lo, hi, p))
    # Every off-path subtree has all readings zero. Its unused internal
    # count does not affect any output selected along this path.
    even = net.zero, [net.zero]*ell
    if p:
        left, right = descend(net, active, lo, mid, readings), even
    else:
        left, right = even, descend(net, active, mid, hi, readings)
    assert p == bool(left[0][0])
    return net.join(left, right)


def deletion(D):
    # Use the same modification (19) on the finite interval witness of
    # width <= 14. The guard lives strictly inside slab one of copy one.
    # It cannot change any of the boundary parities.
    p = K**3
    assert p+2 <= M
    pattern = (0,)*4
    assert old.lookup((-1, -1, 1, 1), 2)[0][pattern] == 2
    targets = pattern+tuple(j % 2 for j in range(p))
    # Both values of the final bit can be set without changing selection.
    for flip in (0, 1):
        bits = targets[:-1]+(targets[-1] ^ flip,)
        I = int(all(v == w for v, w in zip(bits, targets)))
        Q = int(bits == targets)
        before = after = 1
        for code in range(K):
            value = 0
            if code in plan.words:
                sign, _, row = plan.words[code]
                value = -sum(c*(-sign*D)**a for a, c in enumerate(row, 1))
            retained = value-I*value
            before *= plan.den-retained-Q*plan.den
            after *= plan.den-retained
        assert before == 0
        assert after == (0 if flip else plan.den**K)


if __name__ == "__main__":
    paths, values, codes = set(), set(), set()
    for x in range(1, b, 2):
        for y in range(0, b+1, 2):
            assert odd_batches(x, y) == {chosen}
            L, R = [lifted([int(i < v) for i in range(b)], v) for v in (x, y)]
            net = old.Circuit()
            path = []
            parity, out = descend(net, leaf(net, L, R), 0, G, path)
            assert parity[0] == 1
            code = encode(net, plan, out)
            assert evaluate(plan, code, list(switches(L, R)), L, R, False) == x-y
            paths.add(tuple(path))
            codes.add(code)
            values.add(x-y)
    assert len(paths) == 1 and codes == set(plan.words) and values == set(range(1-b, b, 2))
    for d in values:
        deletion(d)
    print("G, fixed path length, totals, used codes, settings, guard width",
          G, len(paths.pop()), len(values), len(codes), K, K**3+4)
