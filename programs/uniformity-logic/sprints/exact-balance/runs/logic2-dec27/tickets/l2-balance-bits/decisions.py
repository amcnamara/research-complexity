"""Integer masses for the decision-count bound, using no common time samples."""
from itertools import combinations, product


def advance():
    tested = zero = 0
    # Four units of base mass. Take all independently proposed pairs
    # (mass strictly before tick, mass at tick) for each listed name.
    b = 4
    index = [(a, h) for a in range(b+1) for h in range(b+1-a)]
    for q in range(5):
        for pairs in product(index, repeat=q):
            past = [p for p, _ in pairs]
            hit = [h for _, h in pairs]
            for u in range(q+1):
                # Least simultaneous error of the four input bounds.
                delta = max([0, b-sum(hit)] +
                            [abs(p - b*(i < u)) for i, p in enumerate(past)] +
                            [h-past[u] for i, h in enumerate(hit) if i > u])
                assert all(h <= 2*delta for i, h in enumerate(hit) if i != u)
                at = hit[u] if u < q else 0
                assert b <= at + (2*q+1)*delta
                if u < q:
                    for i in range(q):
                        assert abs(past[i]+hit[i]-b*(i <= u)) <= (2*q+3)*delta
                if delta == 0:
                    zero += 1
                    assert u < q and hit[u] == b
                tested += 1
    print("compulsory steps", tested, "zero error", zero)


def cuts():
    extensions = replacements = 0
    for s in range(3, 13):
        for j in range(1, min(6, s-1)):
            for q in range(j+2):
                for chosen in combinations(range(s), q):
                    rank = chosen[-1] if q == j+1 else s+j-q
                    for t in range(chosen[-1] if q == j+1 else s):
                        if t in chosen:
                            continue
                        new = sorted(chosen[:j]+(t,))
                        improved = new[-1] if len(new) == j+1 else s+j-len(new)
                        assert 0 <= improved < rank
                        replacements += int(q == j+1)
                        extensions += int(q <= j)
    print("list extensions", extensions, "earlier last cuts", replacements)


def tiny_branch():
    # An earlier possible time for the second name carries arbitrarily
    # little mass. Charging its one-unit ordering exception controls it.
    b = 1 << 2048
    past = (0, 0)
    hit = (b-1, 1)
    assert sum(hit) == b and hit[1]-past[0] == 1
    assert b-hit[0] == 1
    # At the next tick the second entry has already spent one unit.
    past = hit
    hit = (0, b-1)
    assert max(b-past[0], past[1], b-sum(hit)) == 1
    assert past[1]+hit[1] == b


if __name__ == "__main__":
    advance()
    cuts()
    tiny_branch()
