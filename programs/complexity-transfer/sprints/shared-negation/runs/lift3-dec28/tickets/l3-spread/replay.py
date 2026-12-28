"""Finite checks for the pruning argument. Run with python3 -B replay.py."""
from itertools import combinations, product


def digits(x, k):
    return tuple(map(int, f"{x:0{k}b}"))


def trace(bins, q, replacements):
    """Live flags, common comparison, and substituted left supplies."""
    k = (bins - 1).bit_length()
    assert k == len(replacements) and 0 <= q < bins
    flags = {0}
    first_fault = None
    word = []
    used = []
    for d, (bit, repl) in enumerate(zip(digits(q, k), replacements)):
        entering = set(flags)
        cut = 1 << (k - d - 1)
        split = int(any(q >= (2 * a + 1) * cut for a in flags))
        if repl is None:
            word.append(split)
        used.append(len(word))
        if first_fault is None:
            assert split == bit and len(flags) == 1
            if repl == bit:
                first_fault = d, bit
        else:
            assert split == first_fault[1]
        left = 1 - split if repl is None else repl
        flags = {2 * a for a in entering if left}
        flags.update(2 * a + 1 for a in entering if split)
    if first_fault is None:
        assert flags == {q}
    elif first_fault[1]:
        assert min(flags) < q
    else:
        assert not flags
    return first_fault, tuple(word), used, flags


def path_checks():
    total = losses = 0
    for bins in range(2, 17):
        k = (bins - 1).bit_length()
        cache = {(q, rep): trace(bins, q, rep)
                 for q in range(bins)
                 for rep in product([None, 0, 1], repeat=k)}
        # Monotone left supplies for comparable x <= y before a fault.
        # Values off path are immaterial once the first fault is known.
        for wires in product([(None, None), (0, 0), (0, 1), (1, 1)], repeat=k):
            lo, hi = map(tuple, zip(*wires))
            for x, y in combinations(range(bins), 2):
                fy, ty, used, _ = cache[y, hi]
                fx, tx, _, _ = cache[x, lo]
                total += 1
                for d in range(1, k + 1):
                    if fy is not None and fy[0] < d:
                        continue
                    if x >> (k - d) == y >> (k - d):
                        continue
                    n = used[d - 1]
                    if tx[:n] != ty[:n]:
                        continue
                    assert fx is not None and fx[0] < d and fx[1] == 0
                    assert not any(tx[n:])
                    losses += 1
    return total, losses


def suffix_checks():
    # After agreeing through the cell depth, the lower alternative x
    # has no further retained 1s. Auxiliary bits may differ arbitrarily.
    tests = 0
    for n in range(1, 8):
        words = [digits(i, n) for i in range(1 << n)]
        for extra in product((0, 1), repeat=n):
            def label(w):
                aux = tuple(b for i, b in enumerate(w) if extra[i])
                gap = next((sum(extra[:i]) for i, b in enumerate(w)
                            if b and not extra[i]), len(aux) + 1)
                return aux, gap

            labels = list(map(label, words))
            possible = [idx for idx, w in enumerate(words)
                        if all(e or not bit for e, bit in zip(extra, w))]
            for z, y in combinations(range(len(words)), 2):
                if labels[z] == labels[y]:
                    assert not any(z <= x <= y for x in possible)
                    tests += 1
    return tests


def physical_checks():
    # K5 with singleton groups and charge at 0. At address one on edge
    # 01 Bob toggles his two endpoint requirements, giving x_01=1 at 0
    # and x_01=0 at 1. Both maximal lists stay live. Freeze further bits.
    edges = list(combinations(range(5), 2))
    incident = [[e for e in edges if u in e] for u in range(5)]
    rows = list(product((0, 1), repeat=4))
    rank = 16
    fixed = {(0, (0, 1)): 1, (1, (0, 1)): 0, (2, (0, 2)): 0, (3, (0, 3)): 0}
    neg = [[a for a in rows if all(fixed.get((u, e), b) == b
                                   for e, b in zip(inc, a))]
           for u, inc in enumerate(incident)]
    for u, inc in enumerate(incident):
        assert neg[u]
        for a in neg[u]:
            assert (sum(b for e, b in zip(inc, a) if e == (0, 1)) % 2 == (u == 0))
    assert sum(len(group).bit_length() - 1 for group in neg) == rank
    bins = 1 + (20 - 2) // 4
    tests = 0
    for repl in product([None, 0, 1], repeat=3):
        if all(v is None for v in repl):
            continue
        first = next(i for i, v in enumerate(repl) if v is not None)
        if repl[first] == 0:
            # All-zero coherent assignment, with just its row at each vertex.
            assert not trace(bins, 0, repl)[-1]
        else:
            q = 1 << (2 - first)
            # Cut more free incidences to zero. The new lists are
            # subcubes, with rank four times the intended first right turn.
            lists = [g.copy() for g in neg]
            for _ in range(rank - 4 * q):
                group = next(g for g in lists if len(g) > 1)
                j = next(j for j in range(4) if len({a[j] for a in group}) > 1)
                group[:] = [a for a in group if not a[j]]
            assert sum(len(g).bit_length() - 1 for g in lists) == 4 * q
            assert all(lists)
            assert any(4 * idx + 4 <= 4 * q for idx in trace(bins, q, repl)[-1])
        tests += 1
    return tests


if __name__ == "__main__":
    print("nested pairs, forced losses:", path_checks())
    print("suffix pairs:", suffix_checks())
    print("nonempty constant deletions:", physical_checks())
