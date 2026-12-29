"""Check printed.md on synthetic graphs using bit-parallel formulas."""
from dataclasses import dataclass
from itertools import product


@dataclass(frozen=True)
class Wire:
    bits: int
    pins: frozenset = frozenset()
    rows: frozenset = frozenset()

    def combine(self, other, result):
        return Wire(result, self.pins | other.pins, self.rows | other.rows)

    def __and__(self, other):
        return self.combine(other, self.bits & other.bits)

    def __or__(self, other):
        return self.combine(other, self.bits | other.bits)

    def __xor__(self, other):
        return self.combine(other, self.bits ^ other.bits)

    def __invert__(self):
        return Wire(~self.bits, self.pins, self.rows)


def records(succ, pred, data):
    # Positions in this script are zero based. The source is last.
    l = len(succ)
    fbit, rbit = data[:2]
    h, f, r = ~fbit & ~rbit, fbit & ~rbit, ~fbit & rbit
    x, a, y, b, c = (data[j:j+l] for j in range(2, len(data), l))
    zero, one = Wire(0), Wire(-1)
    start, full, source = c[0], c[-1], x[-1]
    failures = [fbit & rbit, h & start, ~r & ~a[-1], r & ~b[-1]]
    failures.extend(right & ~left for left, right in zip(c, c[1:]))
    forward = [h | (f & ~full), (f & full) | (r & start)]
    backward = [(f & start) | (r & full), (h & ~source) | (r & ~full)]
    s, p = [[] for _ in range(5)], [[] for _ in range(5)]
    for i in range(l):
        def lookup(neighbours, array):
            j = neighbours[i]
            chosen = zero if j == i else array[j]
            return Wire(chosen.bits, chosen.pins, frozenset([i]))

        yi = lookup(pred, x)
        xi = lookup(succ, y)
        a0 = a[i-1] if i else zero
        b0 = b[i-1] if i else zero
        cp = c[i-1] if i else one
        cn = c[i+1] if i+1 < l else zero
        failures.extend([
            a[i] ^ ((~r | c[i]) & (a0 | x[i])),
            x[i] & a0,
            b[i] ^ ((r | (f & c[i])) & (b0 | y[i])),
            y[i] & b0,
            h & y[i],
            ~h & (y[i] ^ yi),
            ~h & (x[i] ^ xi),
        ])
        s[0].append(((h | f | (r & start)) & x[i]) | (r & ~start & y[i]))
        s[1].append(((h | f | (r & cn)) & a[i]) | (r & ~start & b[i]))
        s[2].append((h & yi) | ((f | (r & start)) & y[i]))
        s[3].append((((r & start) | (f & full)) & b[i]) |
                    (f & ~full & cp & (b0 | y[i])))
        s[4].append((f & cp) | (r & cn))
        p[0].append((((h & source) | f | r) & x[i]) |
                    (h & ~source & lookup(succ, x)))
        p[1].append((((h & source) | f | (r & full)) & a[i]) |
                    (r & ~full & cp & (a0 | x[i])))
        p[2].append((h & ~source & x[i]) | (((f & start) | r) & y[i]))
        p[3].append((h & ~source & a[i]) | ((r | (f & cn)) & b[i]))
        p[4].append((r & cp) | (f & cn))
    return forward + sum(s, []), backward + sum(p, []), failures


def check_guards():
    rho = [(0, 0, 1, 2), (2, 3, 1, 0)]
    for x, y, a in product(range(2), range(2), range(4)):
        assert (rho[y][rho[x][a]] == a) == (x == y == a == 0)


def canonical(l, edges):
    def word(f, r, i, j=None, t=0):
        x = [i == k for k in range(l)]
        a = [i <= k and (not r or k < t) for k in range(l)]
        y = [j == k for k in range(l)]
        b = [j is not None and j <= k and (r or k < t) for k in range(l)]
        c = [k < t for k in range(l)]
        return sum(int(v) << k for k, v in enumerate([f, r] + x+a+y+b+c))

    hubs = [word(0, 0, i) for i in range(l)]
    succ, pred = {}, {}
    valid = set(hubs)
    for i, j in edges:
        assert i != j
        path = ([hubs[i]] + [word(1, 0, i, j, t) for t in range(l+1)] +
                [word(0, 1, i, j, t) for t in reversed(range(l+1))] + [hubs[j]])
        for left, right in zip(path, path[1:]):
            assert left not in succ and right not in pred
            succ[left], pred[right] = right, left
        valid.update(path)
    assert len(valid) == l + 2*(l+1)*len(edges)
    return hubs, valid, succ, pred


def check(l, edges, exhaustive=False):
    succ = list(range(l))
    pred = list(range(l))
    for i, j in edges:
        assert succ[i] == i and pred[j] == j
        succ[i], pred[j] = j, i
    assert pred[-1] == l-1 and succ[-1] != l-1
    hubs, valid, nxt, prv = canonical(l, edges)
    width = 5*l+2
    if exhaustive:
        # Bit j of column i is bit i of j.
        count = 1 << width
        mask = (1 << count) - 1
        cols = [mask // ((1 << (1 << i)) + 1) << (1 << i) for i in range(width)]
        index = {w: w for w in valid}
    else:
        words = sorted(valid | {w ^ (1 << i) for w in valid for i in range(width)})
        count = len(words)
        mask = (1 << count) - 1
        cols = [sum(((w >> i) & 1) << k for k, w in enumerate(words)) for i in range(width)]
        index = {w: k for k, w in enumerate(words) if w in valid}
    inputs = [Wire(bits, frozenset([i])) for i, bits in enumerate(cols)]
    f, g, failures = records(succ, pred, inputs)
    assert len(f) == len(g) == width and len(failures) == 8*l+3
    assert width + 2*len(failures) == 21*l+8
    assert all(len(w.rows) <= 1 for w in f+g+failures)
    assert max(len(w.pins) for w in f+g) <= 8
    assert max(len(w.pins) for w in failures) <= 6
    passed = mask
    for fail in failures:
        passed &= ~fail.bits
    assert passed == sum(1 << i for i in index.values())

    def read(wires, word):
        return sum(((w.bits >> index[word]) & 1) << i for i, w in enumerate(wires))

    for word in valid:
        v, u = read(f, word), read(g, word)
        if word in nxt:
            assert v == nxt[word] and read(g, v) == word
        else:
            assert v not in valid
        if word in prv:
            assert u == prv[word] and read(f, u) == word
        elif word == hubs[-1]:
            assert u == word and v != word
        else:
            assert u not in valid
    for i, hub in enumerate(hubs):
        assert (hub in nxt) == (succ[i] != i)
        assert (hub in prv) == (pred[i] != i)
        if l % 2 == 0:
            colour_pin = 2 + l + l//2 - 1
            assert ((hub ^ hubs[-1]) >> colour_pin) & 1 == (i < l//2)
    print(f"L={l} data={count} exhaustive={exhaustive} valid={len(valid)} "
          f"width={21*l+8} arity={max(len(w.pins) for w in f+g)}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    check_guards()
    check(2, [(1, 0)], True)
    check(3, [(2, 1)], True)
    check(3, [(2, 0), (0, 1)], True)
    check(8, [(7, 0), (1, 2), (4, 5), (5, 4)])
    check(8, [(7, 4), (5, 6), (0, 1), (1, 0)])
    check(16, [(15, 14), (14, 1), (0, 12), (12, 2), (3, 4), (4, 5), (5, 3)])
