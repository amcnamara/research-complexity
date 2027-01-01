"""Check the mixed controller as full block matrices over the integers."""
from itertools import combinations


def subsets(mask):
    k = mask
    while True:
        yield k
        if not k:
            return
        k = (k-1) & mask


def char(s, b):
    return -1 if (s & b).bit_count() % 2 else 1


def controller(n=6, level=2):
    # Payload rows are e_0,e_1. Their quadric has off-diagonal entries one.
    N = 1 << n
    all_bits = N-1
    terms = {s: j+1 for j, s in enumerate(
        s for s in range(N) if s.bit_count() == level)}
    assert len(set(terms.values())) == len(terms)
    # Store twice the perturbation as a pair (diagonal,off-diagonal).
    # The off-diagonal coefficient of block (b,b') multiplies the quadric.
    gram = {}
    for b in range(N):
        for c in range(N):
            both = {s: char(s, b)+char(s, c) for s in terms}
            gram[b, c] = (int(b != c)*sum(both.values()),
                          sum(terms[s]*x for s, x in both.items()))
    assert all(gram[b, c] == gram[c, b] for b, c in gram)
    assert all(gram[b, b][0] == 0 for b in range(N))
    scale = 1 + max(sum(abs(a)+abs(d) for c in range(N)
                        for a, d in [gram[b, c]]) for b in range(N))
    # Adding scale times the identity is strictly diagonally dominant.
    assert scale > 0
    cases = blocks = 0
    for free in range(N):
        if free.bit_count() < 3:
            continue
        wanted = {s: t for s, t in terms.items() if (s & free) == s}
        assert len(wanted) >= 2
        for j, k in combinations(wanted.values(), 2):
            assert k-j != 0  # every two selected equations have full rank
        remaining = all_bits ^ free
        for row in subsets(remaining):
            for pins in subsets(remaining ^ row):
                cases += 1
                for left in subsets(row):
                    for right in subsets(row):
                        words = [(e, gram[pins|left|e, pins|right|e])
                                 for e in subsets(free)]
                        for s, t in wanted.items():
                            factor = 2*len(words)
                            observed = [sum(char(s, e)*z[i] for e, z in words)
                                        for i in (0, 1)]
                            assert observed == [factor*int(left != right), factor*t]
                            blocks += 1
    print(f"{N} labels, {len(terms)} terms, identity scale {scale}, "
          f"{cases} pinned splits, {blocks} block coefficients")


if __name__ == "__main__":
    controller()
