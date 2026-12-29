"""Short runs at the end of the physical list. Includes excess positions."""
from collections import Counter
from itertools import product
from random import Random

stats = Counter()


def entries(a, targets, h, spare):
    b = a + a[:h] + (0,)*spare
    yield b, b
    for j in targets:
        if j < len(a):
            rest = (a[j],)*h + a[j+1:] + (0,)*spare
        else:
            rest = (b[j],)*(len(b)-j-1)
        shown = b[:j] + (1-b[j],) + rest
        yield shown, b[:j+1] + rest


def transpose(words):
    return [sum(val << j for j, val in enumerate(bits)) for bits in zip(*words)]


def check(m, h, spare, pairs):
    K = m+h+spare
    targets = sorted(pairs)
    payloads = []
    for a in product((0, 1), repeat=m):
        if all(j >= m or len(set((a+a[:h])[j+1:j+h])) == 2 for j in targets):
            payloads.append(a)
    if not payloads:
        stats["empty toy lists"] += 1
        return
    records = [(q, w, u) for q, a in enumerate(payloads)
               for w, u in entries(a, targets, h, spare)]
    lookup = [[set() for _ in range(K)] for _ in payloads]
    decode = [set() for _ in payloads]
    for q, shown, want in records:
        prev = ()
        assert len(shown) == len(want) == K
        for j in range(K):
            if want[j]:
                lookup[q][j].add(prev)
            if not shown[j]:
                prev += (j,)
        decode[q].add(prev)

    def prod(j, out, width, mask):
        z = 0
        for d, row in enumerate(lookup):
            for prefix in row[j]:
                term = mask & (-1 << (d*width))
                for i in prefix:
                    term &= out[i]
                z |= term
        return z

    def recover(out, width, mask):
        z = 0
        for d, flags in enumerate(decode):
            for zeros in flags:
                term = mask
                for i in zeros:
                    term &= out[i]
                z |= term
            assert z == (1 << ((d+1)*width))-1

    # Test producer and cumulative decoder simultaneously at every record,
    # even records unreachable by the specified direct supply.
    width = 1+len(pairs)
    mask = (1 << len(records))-1
    out = [mask ^ bits for bits in transpose(w for _, w, _ in records)]
    for j, expected in enumerate(transpose(u for _, _, u in records)):
        assert prod(j, out, width, mask) == expected
    recover(out, width, mask)
    stats["ordered pairs of descriptions"] += len(records)**2
    stats["suffix descriptions"] += len(payloads)*sum(j >= m for j in pairs)
    stats["last-position descriptions"] += len(payloads)*(K-1 in pairs)

    # Propagate a single actual substitution. Other uses read the original bit.
    mask = (1 << len(payloads))-1
    truth = transpose(a+a[:h]+(0,)*spare for a in payloads)
    for j, c in product(targets, (0, 1)):
        out = [mask ^ t for t in truth[:j]]
        local = out.copy()
        local[pairs[j]] = mask*c
        val = prod(j, local, 1, mask)
        if j >= m:
            stats["flipped suffix digits"] += (truth[j] ^ val).bit_count()
        out.append(mask ^ val)
        for t in range(j+1, K):
            out.append(mask ^ prod(t, out, 1, mask))
        recover(out, 1, mask)
        stats["substitution and payload pairs"] += len(payloads)
    stats["tested lists"] += 1


if __name__ == "__main__":
    rng = Random(16928)
    for m in range(4, 9):
        for h in range(3, min(m, 6)+1):
            for spare in (0, 3):
                k = m+h+spare
                for perm in range(3):
                    a = list(range(k))
                    if perm == 1:
                        rng.shuffle(a)
                    if perm == 2:
                        a = [z for i in range(k//2) for z in (i, k-1-i)]
                    pairs = {max(u, v): min(u, v) for u, v in zip(a[::2], a[1::2])}
                    check(m, h, spare, pairs)
    assert stats["last-position descriptions"] and stats["flipped suffix digits"]
    for name, count in sorted(stats.items()):
        print(name, count)
