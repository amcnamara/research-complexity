"""Finite checks for the schedule bound, Boolean gluing, and a complete split tree."""
from itertools import combinations_with_replacement, product
from math import comb


def local():
    # Each child certifies a different product of domains. Enumerate the
    # largest allowed domains on one word and every constraint on that word.
    total = flip = only_and = only_or = 0
    for m in (2, 4, 6, 8):
        entries = [(1,) + a + (0,) for a in product(range(2), repeat=m-1)]
        for l, r in product(entries, repeat=2):
            for j in range(m):
                dom = [((l[i] <= l[i+1]) or (r[i] <= r[i+1])) if i == j else
                       ((l[i] <= l[i+1]) and (r[i] <= r[i+1])) for i in range(m)]

                def fails(c):
                    return any(dom[i] and c[i] > c[i+1] for i in range(m))

                meet = tuple(map(min, l, r))
                join = tuple(map(max, l, r))
                assert not fails(meet[:j+1] + join[j+1:])
                flip += fails(join[:j+1] + meet[j+1:])
                only_and += fails(meet)
                only_or += fails(join)
                total += 1
    assert min(flip, only_and, only_or) > 0
    print("local joins, reversed, AND only, OR only", total, flip, only_and, only_or)


def schedules():
    paths = checks = 0
    for pairs in range(1, 13):
        for q in range(1, min(7, pairs)+1):
            sizes = [(i+1)*pairs//q-i*pairs//q for i in range(q)]
            a = q + 1
            for bins in range(1, 7):
                inc = tuple(combinations_with_replacement(range(bins), a))
                assert len(inc) == comb(bins+a-1, a)
                for path in inc:
                    loss = sum(size for i, size in enumerate(sizes)
                               if path[i] != path[i+1])
                    assert loss <= (bins-1)*((pairs+q-1)//q)
                    paths += 1
                checks += 1
    print("chunk sizes and bin counts, paths", checks, paths)


def tree(pairs, bins, chunks, n=5):
    # Bit sets for words. h(x) = x0 OR (x1 AND x2). A clipped answer
    # at one bin is valid only in that bin.
    words = range(1 << n)
    mask = (1 << len(words))-1
    bits = lambda rule: sum(1 << x for x in words if rule(x))
    yes = bits(lambda x: x & 1 or x & 6 == 6)
    m = 2*pairs
    start = (yes, mask ^ yes)*pairs

    def valid(c, d):
        return (len(c) == m+1 and c[0] == mask and c[-1] == 0 and
                all(c[i] & d[i] & ~c[i+1] == 0 for i in range(m)))

    def label(x):
        return x.bit_count()*bins//(n+1)

    cells = [bits(lambda x: label(x) == j) for j in range(bins)]
    regions = [bits(lambda x: label(x) >= j) for j in range(bins+1)]
    first = [2*(i*pairs//chunks) for i in range(chunks)] + [m-1]
    leaves = removed = 0

    def separate(i, j, b):
        nonlocal leaves
        leaves += 1
        assert i < j
        return (mask,)*(i+1) + (regions[b],)*(j-i) + (0,)*(m-j)

    def split(d, j, children):
        c = None
        for cell, recurse in children:
            e = d[:j]+(d[j] & cell,)+d[j+1:]
            z = recurse(e)
            assert valid(z, e)
            if c is None:
                c = z
            else:
                c = tuple(c[i] & z[i] if i <= j else c[i] | z[i]
                          for i in range(m+1))
        assert valid(c, d)
        return c

    def finish(d, path, remaining):
        nonlocal leaves, removed
        if remaining:
            i, j, k = remaining[0]
            b = path[i]
            return split(d, k, [
                (mask ^ regions[b], lambda _: separate(first[i], k, b)),
                (regions[b+1], lambda _: separate(k, first[j], b+1)),
                (cells[b], lambda e: finish(e, path, remaining[1:]))])
        leaves += 1
        # Only equal-endpoint chunks are retained. Each surviving pair
        # uses a local odd answer and even tests 1 followed eventually by 0.
        keep = {k: path[i] for i in range(chunks) if path[i] == path[i+1]
                for k in range(first[i]//2, first[i+1]//2 + (i+1 == chunks))}
        assert keep
        removed += pairs-len(keep)
        c = [mask]
        for k in range(pairs):
            if k not in keep:
                c.extend([c[-1]]*2)
            elif k < max(keep):
                c.extend([mask, mask])
            else:
                b = keep[k]
                c.extend([regions[b+1] | (cells[b] & yes), 0])
        return tuple(c)

    def branch(d, path):
        i = len(path)
        if i == len(first):
            return finish(d, path, [(j, j+1, k) for j in range(chunks)
                                    if path[j] == path[j+1]
                                    for k in range(first[j]+1, first[j+1])])
        low = path[-1] if i else 0
        children = [(cells[b], lambda e, b=b: branch(e, path+(b,)))
                    for b in range(low, bins)]
        if low:
            children.append((mask ^ regions[low],
                             lambda _: separate(first[i-1], first[i], low)))
        return split(d, first[i], children)

    c = branch(start, ())
    assert valid(c, start)
    assert leaves <= (len(first)+1+2*m)*comb(bins+len(first)-1, len(first))
    score = [next(j for j in range(m) if (c[j+1] >> x) & 1 == 0) for x in words]
    for x in words:
        assert score[x] % 2 == (yes >> x) & 1
        for y in words:
            if x | y == y:
                assert score[x] <= score[y]
    print("pairs, bins, chunks, leaves, total omitted pairs, scores",
          pairs, bins, chunks, leaves, removed, sorted(set(score)))


if __name__ == "__main__":
    local()
    schedules()
    tree(5, 3, 4)
    tree(8, 4, 6)
    tree(6, 6, 6)
