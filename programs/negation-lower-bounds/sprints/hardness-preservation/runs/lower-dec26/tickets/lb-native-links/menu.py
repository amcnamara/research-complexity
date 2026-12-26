"""Two overlapping positive projections into actual HC on 12 vertices."""
from itertools import combinations, permutations


def fixed(pair):
    # selector 0, leaves 1..9, fillers 10,11
    i, j = pair
    return i == 0 or j >= 10 or ((i-1)//3 != (j-1)//3 and (i-1)%3 != (j-1)%3)


def yes(flags):
    return any(all(flags[3*i+p[i]] for i in range(3)) for p in permutations(range(3)))


def hall(flags):
    nbs = [{j for j in range(3) if flags[3*i+j]} for i in range(3)]
    return all(nbs) and all(len(a | b) >= 2 for a, b in combinations(nbs, 2))


def main():
    # The free positions include possible repetitions, pins of both values,
    # and an edge on which the projections both pin zero.
    extra = (0, 1, 4, 8)
    free = ([(0, 1+i) for i in range(9)] + [(1+i, 10) for i in extra]
            + [(1, 5), (1, 2), (0, 11)])
    n = len(free)
    rest = {e for e in combinations(range(12), 2) if e not in free and fixed(e)}
    terms = set()
    for c in combinations(range(12), 6):
        needed = set(combinations(c, 2)) - rest
        if needed <= set(free):
            terms.add(sum(1 << free.index(e) for e in needed))
    plans = []
    for repeated in ((0, 1), (1, 4, 8)):
        blocks = [1 << i for i in range(9)]
        for i in repeated:
            blocks[i] |= 1 << (9+extra.index(i))
        pins = sum(1 << i for i, pos in enumerate(free)
                   if fixed(pos) and not sum(blocks) >> i & 1)
        for data in range(512):
            word = pins | sum(blocks[i] for i in range(9) if data >> i & 1)
            assert any(word & a == a for a in terms) == yes([data >> i & 1 for i in range(9)])
        plans.append((blocks, pins))

    score = []
    covered = external = passing_no = accepted = 0
    for word in range(1 << n):
        truth = any(word & a == a for a in terms)
        weight = len(rest) + word.bit_count()
        accepted += truth
        cut = weight
        fit = exact = False
        for blocks, pins in plans:
            flags = [word & group == group for group in blocks]
            rem = len(rest) + (word & ~sum(blocks)).bit_count()
            rem += sum(min((word & b).bit_count(), b.bit_count()-1) for b in blocks)
            assert rem + sum(flags) == weight
            if pins & word != pins:
                continue
            assert not yes(flags) or truth
            fit |= sum(flags) == 3 and yes(flags)
            exact |= word == pins | sum(b for b, high in zip(blocks, flags) if high)
            if hall(flags):
                # One shift from the tests on one and two rows.
                cut = max(cut, rem+4)
                passing_no += not truth
        if fit:
            assert cut >= weight+1
            covered += 1
            external += not exact
        if not truth:
            assert cut == weight
        assert all(score[word ^ (1 << i)] <= cut for i in range(n) if word >> i & 1)
        score.append(cut)
    print("native words", 1 << n, "yes", accepted, "covered", covered,
          "off both images", external, "passing no incidences", passing_no)
    assert external and passing_no


if __name__ == "__main__":
    main()
