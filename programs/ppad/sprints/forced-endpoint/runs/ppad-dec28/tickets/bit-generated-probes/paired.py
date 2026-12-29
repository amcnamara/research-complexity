"""Check the paired name encoding and fixed-address cover in addresses.md."""
from itertools import product
from math import comb
from prints import BINARY, I, O, T, V, W, Z, BIT, m, n, p


def row(pattern):
    rec = [O]+[Z]*n
    for i, group, a, b in pattern:
        if a == b:
            rec[i] = ((a,), "10" if group else "01")
        else:
            rec[i] = ((a, b), BINARY[group])
    return p.pack(rec)


def cuts(ncols, r):
    items = [(i, g) for g in (0, 1) for i in range(1, ncols+1)]
    width = (len(items)+r-1)//r
    parts = [items[j:j+width] for j in range(0, len(items), width)]
    assert len(parts) <= r and sum(parts, []) == items
    assert all(len({i for i, _ in block}) == len(block) <= width for block in parts)
    return parts


def check():
    keep = set(T.values()) | {v for (_, h, _), v in W.items() if h in BIT}
    options = [None]+list(product((0, 1), V, V))
    bank = {}
    counts = [0]*(n+1)
    for choices in product(options, repeat=n):
        pattern = tuple((i, *x) for i, x in zip(I, choices) if x is not None)
        if not pattern:
            continue
        x = row(pattern)
        assert x not in bank and x not in keep
        assert p.read(x)[0] == O and all(v == Z for v in p.read(x)[m:])
        bank[x] = pattern
        counts[len(pattern)] += 1
    assert all(counts[k] == comb(n, k)*(2*m*m)**k for k in I)
    for x, pattern in bank.items():
        for perm in p.GROUP:
            transported = tuple(sorted((perm[i], g, perm[a], perm[b])
                                       for i, g, a, b in pattern))
            assert bank[p.renamed(x, perm)] == transported
    tests = 0
    for r in range(2, 2*n+1):
        pieces = cuts(n, r)
        for x in p.EXT:
            records = p.read(x)
            request = {(i, g): (records[i+m*g][0]+(0, 0))[:2]
                       for i in I for g in (0, 1)}
            reads = [row([(i, g, *request[i, g]) for i, g in block])
                     for block in pieces]
            assert all(x in bank for x in reads)
            for change in [None]+list(request):
                base = dict(request)
                if change is not None:
                    a, b = base[change]
                    base[change] = (a+1) % m, b
                got = all(all(base[i, g] == (a, b) for i, g, a, b in bank[q])
                          for q in reads)
                assert got == (base == request)
                tests += 1
    for length in [4, 8, 16, 32, 64, 128]:
        for r in range(2, 2*length+3):
            cuts(length-1, r)
    print(f"{len(bank)} paired rows, sizes {counts[1:]}, "
          f"{len(bank)*len(p.GROUP)} renamings, {tests} cover checks")


if __name__ == "__main__":
    check()
