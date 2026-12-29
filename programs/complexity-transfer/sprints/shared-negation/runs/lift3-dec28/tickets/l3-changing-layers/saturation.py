"""Check the exact ledger, fault witnesses and sharing in saturation.md."""
from functools import reduce
from itertools import product
from random import Random
from conversion import replay
from settled import visit_count


def binary(u, k, pins, n, q, eps, counts):
    A = n**7
    return (u + pins-1 + 8*q*A-1 + q+7*n-1+eps + 2*n*n-1
            + 3*k + 4*k-4 + 3
            + sum((9+(j >= 3))*A + A-1 + 4 + 2*t-1
                  for j, t in enumerate(counts, 2)))


def ledger(ell, beta2):
    # No actual large input is allocated. Independent upper envelopes on
    # the local size, prefix prices and NOT count, allowing m <= P+1.
    P = 1 << ell
    n, k, u = P//640, ell-(ell.bit_length()-1)*beta2//2, P**6
    A, q = n**7, n//ell
    pins = P-(16*n+q+k+1)
    c = binary(u, k, pins, n, q, 0, [0]*(k-1))+k+2
    eps = (P**8-c) % 2
    t, extra = divmod((P**8-c-eps)//2, k-1)
    counts = [t+(i < extra) for i in range(k-1)]
    assert q >= 2 and pins > 1 and k+2 <= ell
    assert all(A <= a < A*n*n for a in counts)
    gates = binary(u, k, pins, n, q, eps, counts)
    assert gates + k + 2 == P**8
    rem = gates - sum(2*a-1 for a in counts)
    ordinary = gates + sum((2*a-1)*visit_count(k+2, j+1, j+2)
                           for j, a in enumerate(counts, 2))
    upper = ((2*(ell+1).bit_length()+3)*(rem + (k-1)*(2*A-1))
             + P**4 + replay.price(ell+1, P+1, {}) + 2)
    assert upper < P**8 < ordinary
    return ordinary / P**8, upper / P**8


def draws(n, q, counts):
    k = len(counts)+1
    first = list(product(range(n), repeat=7))
    other = list(product(range(q), *([range(n)]*7)))
    pairs = list(product(range(n), repeat=2))

    def row(j, p, t, f, y):
        bits = [1, 0, y] + [int(s == j) for s in range(1, k+1)]
        for values, widths, index in [(first, [n]*7, p), (pairs, [n]*2, t),
                                       (other, [q]+[n]*7, f)]:
            for a, length in enumerate(widths):
                bits.extend(int(index is not None and values[index][a] == b)
                            for b in range(length))
        return sum(x << i for i, x in enumerate(bits))

    data = []
    for f in range(len(other)):
        data += [row(2, 0, 0, f, 0), row(2, 0, 0, None, 1)]
    for j, v in enumerate(counts, 2):
        b, r = divmod(v, len(first))
        for p in range(len(first)):
            for t in range(b+(p < r)):
                data += [row(j, p, t, 0, 0), row(j, p, None, 0, 1)]
    rng = Random(594)
    width = 16*n+q+k+3
    return data + [rng.getrandbits(width) for _ in range(192)] + [(1 << width)-1]


def physical(data, n, q, counts, eps, shared):
    k, A = len(counts)+1, n**7
    h, m = k+2, 5
    net = replay.Net([(x.bit_count()//10, x) for x in data], h, m)
    raw = iter(range(2, len(net.raw)))
    need, forbid, y = next(raw), next(raw), next(raw)
    enable = [next(raw) for _ in range(k)]
    bank = lambda size: [next(raw) for _ in range(size)]
    main = [bank(n) for _ in range(7)]
    extra = [bank(n), bank(n)]
    other = [bank(q)] + [bank(n) for _ in range(7)]
    assert [net.raw[i] for i in raw] == [0]  # high pad in the replay

    inv = lambda x: net.add("~", x)
    both = lambda *xs: reduce(lambda a, b: net.add("&", a, b), xs)
    either = lambda *xs: reduce(lambda a, b: net.add("|", a, b), xs)

    def prefixes(xs):
        p = [0, xs[0]]
        for x in xs[1:]:
            p.append(either(p[-1], x))
        return p

    mode = both(need, inv(forbid))
    alt = inv(mode)
    choose = lambda test, old: either(both(mode, test), both(alt, old))
    faults = [both(*a) for a in product(*other)]
    common = either(*faults)
    core = both(*(either(*a) for a in other[1:]))
    ref = (either(both(core, other[0][0]), both(core, either(*other[0][1:])))
           if eps else both(core, either(*other[0])))
    tags = [both(*p) for p in product(*extra)]
    B = prefixes(tags)
    old, cuts, refs = need, [], []
    for j in range(1, k+1):
        if j == 1:
            producer = enable[0]
        else:
            b, r = divmod(counts[j-2], A)
            D, C = [], []
            for p, a in enumerate(product(*main), 1):
                early = [] if j == 2 else [cuts[(p+j) % (j-2)]]
                D.append(both(*a, enable[j-1], cuts[-1], *early))
                C.append(both(D[-1], common))
            prefix = prefixes(D)
            if shared:
                region = [both(c, B[b+(p < r)]) for p, c in enumerate(C)]
            else:
                region = [both(c, t) for p, c in enumerate(C)
                          for t in tags[:b+(p < r)]]
                faults.extend(region)
            producer = either(*region)
            refs.append(both(ref, either(both(prefix[A], B[b]),
                                         both(prefix[r], tags[b]))))
        old = inv(choose(producer, either(old, y)))
        cuts.append(old)
    left = either(*(both(s, r) for s, r in zip(cuts[1:], refs)))
    right = both(*(either(s, r) for s, r in zip(cuts[1:], refs)))
    out = choose(either(left, both(y, right)), old)
    desired = binary(k, k, 2, n, q, eps, [A]*(k-1) if shared else counts)
    assert len(net.ops) == desired+k+2
    net.replay()

    def evaluate(fail):
        table = dict(enumerate(net.raw))
        for j, (op, args) in net.ops.items():
            a = table[args[0]]
            val = net.full ^ a if op == "~" else (
                a & table[args[1]] if op == "&" else a | table[args[1]])
            if j in fail:
                # One independent fault per packed input. The negative
                # test pins its term low, the positive one pins it high.
                i = fail[j]
                val = (val & ~(1 << i)) | (2 << i)
            table[j] = val
        return table[out]

    gold = evaluate({})
    for j, x in enumerate(data):
        if x & 3 == 1:
            assert gold >> j & 1 == x >> 2 & 1
    if not shared:
        diff = gold ^ evaluate({z: 2*i for i, z in enumerate(faults)})
        assert diff == (1 << (2*len(faults)))-1
    return gold, net.size


def main():
    n, q, counts = 2, 2, [137, 306, 411]
    data = draws(n, q, counts)
    diff = sum((2*t-2*n**7)*(1+visit_count(6, j+1, j+2))
               for j, t in enumerate(counts, 2))
    for eps in (0, 1):
        old, new = [physical(data, n, q, counts, eps, share) for share in (False, True)]
        assert old[0] == new[0] and old[1]-new[1] == diff
        print("optional gate", eps, "prices", old[1], new[1])
    print(len(data), "inputs per choice,", 2*(q*n**7+sum(counts)), "faults per choice")
    for ell in (128, 256, 512, 1024):
        for beta2 in (1, 2):
            print("ledger", ell, beta2/2, "%.3f %.4g" % ledger(ell, beta2))


if __name__ == "__main__":
    main()
