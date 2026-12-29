"""Independent controls for the rank schedule, variable indices and physical selector."""
from collections import Counter
from fractions import Fraction

counts = Counter()


def state_test(columns, mask, a, g, d):
    # Give every possible dependency certificate and the most permissive
    # allowed post-guard. Any actual implementation may suppress false paths.
    live = {(0, 0)}
    span = {0}
    x = 0
    target = columns[-1]
    for step, col in enumerate(columns):
        prev, rho = span, len(span).bit_length() - 1
        take = (mask >> step) & 1
        if take:
            span = prev | {v ^ col for v in prev}
            x += 1
        rank = len(span).bit_length() - 1
        assert rank - rho == int(take and col not in prev)
        pending = {}
        for w, r in live:
            options = [(w, r)]
            if take:
                options.append((w + 1, r + 1))
                if col in prev:
                    options.append((w + 1, r))
            for u, t in options:
                place = (u % (g+1), t % (g+d+2))
                assert pending.setdefault(place, (u, t)) == (u, t)
                counts['candidates'] += 1
        live = set()
        for w, r in pending.values():
            if x < w or mask.bit_count() - x < a - w:
                counts['count_blocks'] += 1
                continue
            assert 0 <= x-w < g and rank <= r+x-w
            if r <= rank+d:
                live.add((w, r))
            else:
                counts['rank_blocks'] += 1
        assert (x, rank) in live
    counts['final_changes'] += target in span and target not in prev
    counts['intervals'] += 1


def schedule():
    for cols in ((3, 5, 6, 0, 5, 9), (0, 7, 7, 0, 7, 7), (1, 2, 4, 8, 16, 63)):
        for mask in range(1 << len(cols)):
            for a in range(len(cols) + 1):
                for g in (2, 3, 4, 6):
                    if a <= mask.bit_count() < a + g:
                        for d in (0, 1, 2):
                            state_test(cols, mask, a, g, d)


def moving(n, s):
    # Bit position r in each word represents one live rank r.
    width = 8*s
    N = ((n + width + 4*s) // (4*s)) * 4*s
    flags = [1 << r for r in range(n+1)]
    all_ranks = (1 << (n+1)) - 1
    group = [0] * (N//s)
    digit = [0] * s
    for r, f in enumerate(flags):
        i, j = divmod(r + width, s)
        group[i] |= f
        digit[j] |= f
    for r in range(n+1):
        assert [i for i, field in enumerate(group) if field >> r & 1] == [(r+width)//s]
        assert [j for j, field in enumerate(digit) if field >> r & 1] == [(r+width)%s]
        counts['rank_choices'] += 1

    before, after = [0]*(n+2), [0]*(n+2)
    for i in range(n+1):
        before[i+1] = before[i] | flags[i]
        after[n-i] = after[n+1-i] | flags[n-i]
    # U varies with rank, with arbitrary entries in the moving band.
    # Compute both polarities, taking the outside zero ranges in two gates.
    spent = 0
    for m in range(1, N+1):
        lo, hi = min(n+1, max(0, m-width)), min(n+1, m+width)
        rails = [before[lo] | after[hi], 0]
        spent += 1
        for r in range(lo, hi):
            rails[(m ^ (3*r)).bit_count() % 2] |= flags[r]
            spent += 1
        direct = sum(flags[r] for r in range(n+1) if r-width < m <= r+width
                     and (m ^ (3*r)).bit_count() % 2)
        assert rails == [all_ranks ^ direct, direct]
    assert spent <= N*(1+2*width)
    counts['absolute_entries'] += N


def selector(p, g):
    # Truth tables on all quotient classes. Positive threshold outputs for
    # multiples of g already supplied. Count a new gate at every operation.
    q = p // g
    H = q.bit_length()
    universe = (1 << (q+1)) - 1
    nodes = [universe]
    gates = inversions = 0
    for level in range(H):
        high = 0
        for i, node in enumerate(nodes):
            pivot = (2*i + 1) << (H-level-1)
            right = node & ((universe << pivot) & universe)
            high |= right
            gates += 1 + bool(i)
        low = universe ^ high
        inversions += 1
        gates += 1
        nodes = [node & flag for node in nodes for flag in (low, high)]
        gates += len(nodes)
    assert inversions == H and gates <= 4*((1 << H)-1)
    prefix = 0
    for index, leaf in enumerate(nodes):
        assert leaf == (1 << index if index <= q else 0)
        prefix |= leaf
        if index <= q:
            assert prefix == (1 << (index+1)) - 1
            for x in {index*g, min(p, index*g + g-1)}:
                assert 0 <= p-index*g <= p
                assert x + (p-index*g) == p + x % g
            counts['quotient_classes'] += 1
    assert prefix == universe
    counts['selectors'] += 1


if __name__ == '__main__':
    schedule()
    for n in (11, 32, 89, 256):
        for s in (2, 3, 4, 5):
            moving(n, s)
    for p in (16, 32, 64, 80, 128, 160):
        for g in range(2, p+1):
            selector(p, g)
    for p in (65536, 65552, 131072, 131088):
        for g in range(16, p.bit_length()):
            selector(p, g)
    for cap in [Fraction(31, 8), 4, 8]:
        for j in (1, 2, 3):
            assert cap - (Fraction(15, 4) + Fraction(j, 32)) > 0
    assert counts['final_changes'] and counts['rank_blocks'] and counts['count_blocks']
    print('Rank and selector controls', dict(sorted(counts.items())))
