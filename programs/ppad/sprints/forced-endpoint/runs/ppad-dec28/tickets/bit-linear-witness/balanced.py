"""Finite coset and rank checks for balanced.md. Only the binary field is used."""
from itertools import combinations, product


def directions(n):
    # Unique reduced bases, with the lowest nonzero bit as pivot.
    for dim in range(n+1):
        for pivots in combinations(range(n), dim):
            columns = [i for i in range(n) if i not in pivots]
            options = []
            for p in pivots:
                a = [1 << p]
                for c in columns:
                    if p < c:
                        a += [x | (1 << c) for x in a]
                options.append(a)
            yield from product(*options)


def span(rows):
    space = [0]
    for r in rows:
        space += [v ^ r for v in space]
    return space


def rank(rows):
    piv = {}
    for v in rows:
        while v:
            j = v.bit_length()
            if j not in piv:
                piv[j] = v
                break
            v ^= piv[j]
    return len(piv)


def check(k):
    # A nonempty balanced piece has some hit. Relabel the output to
    # make the permutation identity, then move the hit to the anchor.
    anchor = (1 << (k//2))-1
    mask = (1 << k)-1
    ok = [(v ^ anchor).bit_count() == k//2 for v in range(1 << k)]
    total = sound = extra = high = loss = 0
    for basis in directions(2*k):
        total += 1
        good = []
        for v in span(basis):
            x, y = v & mask, v >> k
            if ok[x] and ok[y]:
                if x != y:
                    break
                good.append(x)
        else:
            sound += 1
            assert 0 in good
            translations = [v >> k for v in basis if v & mask == 0]
            dim_s = len(translations)
            assert len(good) * (1 << dim_s) <= (1 << k)
            assert len(set(g ^ t for g in good for t in span(translations))) == (
                len(good) << dim_s)
            # Take one section and an extension, changing the readout
            # by arbitrary legal output translations on pivot inputs.
            xs = rank(good)
            assert 1 << xs >= len(good)
            extra += int(dim_s > 0)
            high = max(high, len(good) if dim_s else 0)
            for added in (0, translations[0] if translations else 0):
                errors = [1 << i for i in range(k)]
                for v in basis:
                    a, b = v & mask, v >> k
                    if a:
                        i = (a & -a).bit_length()-1
                        errors[i] = b ^ added ^ (1 << i)
                # Nonpivot inputs have zero readout. The basis is reduced.
                dist = rank(errors)
                assert dist <= k-xs+dim_s
                assert len(good)**2 * (1 << dist) <= 1 << (2*k)
                loss += int(0 < dist == k-xs+dim_s)
    print("k, anchored spaces, sound, ambiguous, max hits if ambiguous, tight positive losses:",
          k, total, sound, extra, high, loss)


if __name__ == "__main__":
    check(2)
    check(4)
