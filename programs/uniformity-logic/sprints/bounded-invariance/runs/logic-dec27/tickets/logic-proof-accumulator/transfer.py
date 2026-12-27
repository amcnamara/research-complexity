"""Finite relation and authentication checks with arbitrary chunk order."""
from itertools import combinations, permutations, product


def live(names, i):
    return set(names[:i]) & set(names[i:])


def chunks(names, signs, ends, order):
    """Project satisfying assignments onto the truth bit at every occurrence."""
    n = len(names)
    views = [live(names, t) for t in range(n+1)]
    full = set()
    for a in product((0, 1), repeat=2):
        v = tuple(a[i] for i in names)
        start = 0
        for t in sorted(ends):
            if not any(v[i] ^ signs[i] for i in range(start, t)):
                break
            start = t
        else:
            full.add(v)
    # Enumerate all local truth choices. One row per original boundary
    # holds the flags and the currently live individual values.
    local = []
    for i, k in enumerate(names):
        row = []
        entering = sorted(views[i] | {k})
        for bits in product((0, 1), repeat=len(entering)):
            val = dict(zip(entering, bits))
            for disj, conj in product((0, 1), repeat=2):
                if i == 0 and (disj, conj) != (0, 1):
                    continue
                old = (disj, conj)
                disj |= val[k] ^ signs[i]
                if i+1 in ends:
                    conj &= disj
                    disj = 0
                if i == n-1 and not conj:
                    continue
                row.append((val, old, (disj, conj)))
        local.append(row)

    states = [({}, {}, [-1]*n)]
    alias = both = 0
    for i in order:
        new = []
        for slots, flags, out in states:
            for val, left, right in local[i]:
                if any(k in slots and slots[k] != val[k] for k in val if k in views[i] | views[i+1]):
                    continue
                if flags.get(i, left) != left or flags.get(i+1, right) != right:
                    continue
                both += i in flags and i+1 in flags
                f = flags.copy()
                for t, data in ((i, left), (i+1, right)):
                    if 0 < t < n:
                        if t in f:
                            del f[t]
                        else:
                            f[t] = data
                active = set().union(*(views[t] for t in f))
                alias += len(active) < sum(len(views[t]) for t in f)
                v = {k: slots[k] if k in slots else val[k] for k in active}
                z = out.copy()
                z[i] = val[names[i]]
                new.append((v, f, z))
        states = new
    lifted = {tuple(out) for slots, flags, out in states if not slots and not flags}
    assert lifted == full, (names, signs, order, lifted, full)
    return alias, both


def relations():
    count = alias = both = 0
    for names in product(range(2), repeat=3):
        for signs in product(range(2), repeat=3):
            for a, b in product((0, 1), repeat=2):
                ends = {t for t, e in enumerate((a, b, 1), 1) if e}
                for order in permutations(range(3)):
                    u, v = chunks(names, signs, ends, order)
                    count += 1
                    alias += u
                    both += v
    for order in permutations(range(4)):
        u, v = chunks((0, 1, 1, 0), (1, 0, 0, 1), {2, 4}, order)
        count += 1
        alias += u
        both += v
    assert alias and both
    return count, alias, both


def two_donors():
    # Enumerate every interleaving of two equal length strings.
    count = mixed = 0
    for n in range(2, 6):
        for choice in combinations(range(2*n), n):
            # Donor zero prepends, donor one appends. Final order is 0 then 1.
            first = set(choice)
            rank = [None]*(2*n)
            left, right = n, n-1
            for i in range(2*n):
                if i in first:
                    left -= 1
                    rank[i] = left
                else:
                    right += 1
                    rank[i] = right
            seen = set()
            for t in rank:
                seen.add(t)
                assert sum(u-1 not in seen for u in seen) <= 2
                count += 1
            for i, j in combinations(range(2*n), 2):
                # Duplicating a rank cannot tile the original register ranges.
                bad = rank.copy()
                bad[i] = rank[j]
                assert sorted(bad) != list(range(2*n))
                mixed += 1
    return count, mixed


def release():
    safe = bad_link = bad_fallback = 0
    # Unit pair requires X=a and X=1-b. A sound diagonal proof
    # yields only a=b. A hostile frame can name an off-diagonal pair.
    for a, b, u, v, accepted, linked in product((0, 1), repeat=6):
        true = a == b
        aux_true = (u == v) if accepted else True
        if aux_true and accepted and linked and (a, b) == (u, v):
            assert true
            safe += 1
        if aux_true and accepted and not true:
            bad_link += 1
        if aux_true and not accepted and not true and (a, b) == (u, v):
            bad_fallback += 1
    assert safe and bad_link and bad_fallback
    return safe, bad_link, bad_fallback


if __name__ == "__main__":
    print(*relations(), "relations, shared slots, double attachments")
    print(*two_donors(), "donor cuts and damaged ranks")
    print(*release(), "valid releases, missing binding, unverified fallback cases")
