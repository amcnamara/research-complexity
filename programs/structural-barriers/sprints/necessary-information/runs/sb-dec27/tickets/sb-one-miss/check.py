"""Exact controls for OneMiss.lean and proof.md. Run with python3 -B check.py."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial, prod


def law(weights, rate):
    """One independent bit error per position, charged at its row multiplicity."""
    p = [F(1)]
    for weight in weights:
        q = [F(0)]*(len(p)+weight)
        for i, mass in enumerate(p):
            q[i] += (1-rate)*mass
            q[i+weight] += rate*mass
        p = q
    assert sum(p) == 1
    return p


def projection():
    """One core slot at m=2, using its actual base projection.

    Send membership of 16 distinguished letters for each of three blocks.
    The observer sends an h-bit reproduction table including every other
    letter verbatim. This is an error control, not a compression claim.
    """
    m = 2
    d, radius = m**3, m**2
    slot = {i for i in range(1 << d) if i.bit_count() <= radius}
    assert len(slot) == 163 and len(slot)//16 == 10
    special = {}
    for i in range(d):
        a, b, c = (1 << ((i+j) % d) for j in range(3))
        special[a] = special[a | b] = i
        special[a | b | c] = d + i
    assert len(special) == 24 and special.keys() <= slot
    # All remaining rows in the entire word carry one other, protected letter.
    assert 3*2*d <= (1 << d)**8
    inactive = law([2]*d + [1]*d, F(1, 2))
    for i in range(d):
        bit = 1 << i  # project to this coordinate, pivot at the center
        assert sum(bool(w & bit) for w in slot) == 64
        inside = {v for w, v in special.items() if not w & bit}
        outside = Counter(v for w, v in special.items() if w & bit)
        assert set(outside) & inside == {(i-1) % d}
        assert outside[i] == 2 and i not in inside
        unlisted = [c for v, c in outside.items() if v not in inside]
        assert sorted(unlisted) == [1, 1, 1, 2]
        # Active blocks copy listed bits, and for each unlisted bit either
        # copy or guess fairly with equal chances. Inactive blocks guess.
        active = law(unlisted, F(1, 4))
        assert active[0] == F(81, 256) and sum(active[:2]) == F(81, 128)
        probs = [F(3, 4)*sum(active[:b+1]) + F(1, 4)*sum(inactive[:b+1])
                 for b in (0, 1, 10)]
        assert probs[0] < probs[1] < F(2, 3) < probs[2]
    print("8 projections, success for 0, 1, 10 errors:", *probs)


def small_cells():
    """Enumerate all subcells of the six two-letter hits on four disputes."""
    pairs = list(combinations(range(4), 2))
    # The two tables disagree everywhere. On the ordered pair use
    # answer vector (0,1). Each table then incurs exactly one error.
    full, tight = 0, 0
    for code in range(1 << len(pairs)):
        cell = [p for j, p in enumerate(pairs) if code >> j & 1]
        best = max(sum(i not in p for p in cell) for i in range(4))
        assert 2*best >= len(cell)
        if cell and 2*best == len(cell):
            tight += 1
        if set().union(*cell) == set(range(4)):
            full += 1
    assert max(sum(i not in p for p in pairs) for i in range(4)) == 3
    print(f"64 subcells, {full} hit all indices in union, {tight} nonempty tight")
    # All ordered length-four tuples (repetitions allowed), all answer
    # vectors and table pairs on four bits. Check the union-of-errors step.
    checks = 0
    for x in product(range(4), repeat=4):
        outputs = [sum(((t >> i) & 1) << j for j, i in enumerate(x)) for t in range(16)]
        for u, v in combinations(range(16), 2):
            delta = (outputs[u] ^ outputs[v]).bit_count()
            for ans in range(16):
                mistakes = (outputs[u] ^ ans).bit_count(), (outputs[v] ^ ans).bit_count()
                assert delta <= sum(mistakes)
                if max(mistakes) <= 1:
                    assert delta <= 2
                checks += 1
    print(f"{checks} common-answer tests with repetitions")


def all_slots(use_message):
    """Test the complete refinement on the seven cyclic Fano triples."""
    h = 7
    slots = [sorted({j, (j+1) % h, (j+3) % h}) for j in range(h)]
    assert len(set(map(tuple, slots))) == h
    assert Counter(i for s in slots for i in s) == {i: 3 for i in range(h)}
    assert Counter(pair for s in slots for pair in combinations(s, 2)) == {
        pair: 1 for pair in combinations(range(h), 2)}
    words = defaultdict(list)
    for x in permutations(range(h)):
        words[tuple(use_message and i < 3 for i in x)].append(x)
    assert len(words) <= 2**h
    exact = one = flags = kept = union_fail = 0
    sizes = []
    for a, cell in words.items():
        n = len(cell)
        all_words = (1 << n)-1
        chosen = []
        for j, slot in enumerate(slots):
            # The report gives three table bits in increasing position order.
            # Both parties infer the positions from the count in the slot,
            # available from the private message or the reader's own entries.
            low = sum(a[u] for u in slot)
            assert all(low == sum(use_message and x[u] < 3 for u in slot) for x in cell)
            indices = range(3) if low >= 2 else [3+(j+i) % 4 for i in range(3)]
            mask = sum(1 << i for i in indices)
            diff = [i for i in range(h) if not (mask >> i & 1)]
            assert len(diff) == 4
            hits = [0]*h
            for row, x in enumerate(cell):
                for u in slot:
                    hits[x[u]] |= 1 << row
            ok = []
            for v in range(2**h):
                wrong = twice = 0
                for i in diff:
                    if v >> i & 1:
                        twice |= wrong & hits[i]
                        wrong |= hits[i]
                exact += (all_words ^ wrong).bit_count()
                ok.append(all_words ^ twice)
            passes = sum(row.bit_count() for row in ok)
            one += passes
            # Count all ordered pairs per equal-size report class. The
            # conditional second table is uniform over 16 choices.
            joint = 0
            best = (0, 0)
            for v in range(2**h):
                for errors in range(2**h):
                    if errors & mask:
                        continue
                    good = ok[v] & ok[v ^ errors]
                    joint += good.bit_count()
                    if errors.bit_count() >= 4:
                        best = max(best, (good.bit_count(), good))
            assert F(joint, n*128*16) >= F(passes, n*128)**2
            num, raw = best
            flags += num
            if all(raw & hits[i] for i in diff):
                union_fail += 1
            count, i, cleaned = max(((raw & ~hits[i]).bit_count(), i, raw & ~hits[i])
                                    for i in diff)
            assert 2*count >= num and not cleaned & hits[i]
            kept += count
            chosen.append((i, cleaned))
        refined = defaultdict(list)
        for row, x in enumerate(cell):
            g = tuple(j for j, (_, safe) in enumerate(chosen) if safe >> row & 1)
            refined[g].append(x)
        for g, group in refined.items():
            sizes.append(len(group))
            supports = [{x.index(i) for x in group} for i in range(h)]
            assert prod(map(len, supports)) >= len(group)
            for j in g:
                assert supports[chosen[j][0]].isdisjoint(slots[j])
            assert len(g) <= sum(rows.isdisjoint(s) for rows in supports for s in slots)
    n = factorial(h)
    assert len(sizes) <= 4**h and sum(sizes) == n
    assert len(sizes)**n * prod(s**s for s in sizes) >= n**n
    assert 2*kept >= flags
    if not use_message:
        assert union_fail == h
    scale = n*128*h
    print(f"Fano, {len(words)} messages, zero/one {F(exact, scale)} {F(one, scale)}, "
          f"unions meeting all four {union_fail}, flags {flags} -> {kept}, labels {len(sizes)}")


def arithmetic():
    """Check the large example symbolically. z bounds 1/n and 1/sqrt(h)."""
    m, projection_bits = 2**20, 20
    z = F(1, 2**64)
    assert m == 2**projection_bits and m**3 >= 2*m >= 64
    assert sum(F(7, 10)**i/factorial(i) for i in range(5)) > 2
    # ln 2 < 0.7 by the partial sum, ln 2 > 1/2 since e < 4.
    beta = 4*z**4 + 3*z**5 + (1 + F(7, 10)*(4+z*z))/(m-1)
    assert 4*(9*beta+z*z) < F(1, 4096)
    # H_2(1/4096) <= (12+2)/4096 by -(1-x) ln(1-x) <= x.
    batch = 1 - F(14, 4096) - 3*z*z
    assert 2*z <= F(1, 2**31)**2
    pair = F(1, 2) + F(2*projection_bits+1, m) + 6*z + F(1, 2**31) + 4*z*z
    assert batch > F(9965, 10000) and pair < F(50004, 100000)
    print("m=2^20, batch/h > 0.9965 and exact pair/h < 0.50004")


if __name__ == "__main__":
    projection()
    small_cells()
    all_slots(False)
    all_slots(True)
    arithmetic()
