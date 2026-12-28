"""Finite replays for the replacement rule. All coordinates start at one."""

from itertools import product
from types import SimpleNamespace

A, B, C = COLORS = (1, 2, 3)
# dx, dy, ignored color. Rows increase in the forward time direction.
STEPS = ((1, 0, A), (0, 1, B), (1, 1, C), (1, -1, C), (2, 1, B), (1, 2, A))
PALETTE = {r: tuple(c for c in COLORS if c != r) for r in COLORS}
RECORDS = tuple(product(range(1, 7), (-1, 0, 1)))


def color(record):
    return (record[0]+1)//2


def signal(record, step):
    """Outgoing signal. record holds the digit and the first carry."""
    d, a = record
    r = STEPS[step][2]
    u = color(record)
    if step < 3:
        return PALETTE[r][(d-1) % 2] if u == r else u ^ r
    if u != r:
        return u
    return None if a == -1 else PALETTE[r][a]


def allowed(record, sources, first_row):
    d, a = record
    if (d, a) not in RECORDS:
        return False
    u = color(record)
    for k, (_, _, r) in enumerate(STEPS):
        pred = sources[k]
        if pred is not None:
            if pred not in RECORDS:
                return False
            value = signal(pred, k)
        elif k < 2:
            value = C
        elif k == 2:
            value = B if first_row else A
        else:
            value = None
        if k < 3:
            if value != (PALETTE[r][(d-1) % 2] if u == r else u):
                return False
        elif u == r:
            if value != signal(record, k):
                return False
        elif value == u:
            return False
    return True


def dyadic(i, j):
    common = (i | j) & -(i | j)
    return ((i//common) % 2) + 2*((j//common) % 2)


def fill(w):
    # Column order includes the (1,-1) dependency from an earlier column.
    records = {}
    for i, j in product(range(1, w+1), repeat=2):
        sources = []
        for x, y, _ in STEPS:
            a, b = i-x, j-y
            if 1 <= a <= w and 1 <= b <= w:
                sources.append(records[a, b])
            else:
                sources.append(None)
        choices = [r for r in RECORDS if allowed(r, sources, j == 1)]
        assert len(choices) == 1 and color(choices[0]) == dyadic(i, j)
        records[i, j] = choices[0]
    return [(records[i, j][0], 2, 1, records[i, j][1],
             records[i+1, j][1] if i < w else 0)
            for j in range(1, w+1) for i in range(1, w+1)]


def local(read):
    """Graph callback. read follows directed port codes 4,5,7,8 from one cell."""
    here, right = read(()), read((4,))
    d, p, q, a, b = here.digit
    if (p, q, b) != (2, 1, 0 if right.x else right.digit[3]):
        raise ValueError
    sources = []
    for x, y, _ in STEPS:
        path, pos = (), here
        for step in (8 if y > 0 else 7,)*abs(y) + (5,)*x:
            path += (step,)
            nxt = read(path)
            if (step == 8 and pos.y) or (step == 7 and nxt.y) or (step == 5 and pos.x):
                sources.append(None)
                break
            pos = nxt
        else:
            sources.append((pos.digit[0], pos.digit[3]))
    if not allowed((d, a), sources, here.y):
        raise ValueError


def mutations(w):
    # Test all 192 possible tuples as single replacements at every site.
    # Evaluate each center, including those reading an unused precursor code.
    base = fill(w)
    sites = [SimpleNamespace(digit=d, x=k % w == 0, y=k//w == 0)
             for k, d in enumerate(base)]

    def at(k):
        def read(path):
            y, x = divmod(k, w)
            for step in path:
                if step in (4, 5):
                    x = (x+(1 if step == 4 else -1)) % w
                else:
                    y = (y+(1 if step == 7 else -1)) % w
            return sites[y*w+x]
        try:
            local(read)
        except ValueError:
            return False
        return True

    checked = 0
    for k, site in enumerate(sites):
        for d, (p, q), a, b in product(range(1, 7), ((2, 1), (1, 3)),
                                       range(-1, 3), range(-1, 3)):
            site.digit = d, p, q, a, b
            assert all([at(i) for i in range(w*w)]) == (site.digit == base[k])
            checked += 1
        site.digit = base[k]
    return checked


def quotient(w, height, twist):
    """(i+w,j) ~ (i,j) and (i,j+height) ~ (i+twist,j)."""
    for x, y, r in STEPS:
        step = []
        for k in range(w*height):
            j, i = divmod(k, w)
            turns, row = divmod(j+y, height)
            step.append(row*w + (i+x+turns*twist) % w)
        seen = set()
        for k in range(w*height):
            if k in seen:
                continue
            cycle = []
            while k not in seen:
                seen.add(k)
                cycle.append(k)
                k = step[k]
            yield r, cycle


def cyclic(cols, cycles):
    for r, cycle in cycles:
        active = [cols[k] for k in cycle if cols[k] != r]
        if any(a == b for a, b in zip(active, active[1:] + active[:1])):
            return False
    return True


def quotients(bound):
    # Cyclic deletion is necessary on every lifted line, even if it has
    # length one. Enumerating colors suffices to refute a record filling.
    shapes = words = 0
    for w in range(1, bound+1):
        for height in range(1, bound//w+1):
            for twist in range(w):
                cycles = list(quotient(w, height, twist))
                shapes += 1
                for z in product(COLORS, repeat=w*height):
                    words += 1
                    assert not cyclic(z, cycles)
    return shapes, words


if __name__ == "__main__":
    assert fill(1) == [(6, 2, 1, -1, 0)]
    two = fill(2)
    d, p, q, a, b = two[0]
    assert p*d - q*two[2][0] != b-a  # The old vertical equation fails.
    sides = [*range(1, 34), 63, 64, 65, 127, 128, 129]
    for side in sides:
        fill(side)
    print("sides and cells", len(sides), sum(w*w for w in sides))
    print("single-site substitutions", sum(mutations(w) for w in range(1, 5)))
    # On a three by three torus h,v and the forward diagonal alone fail.
    latin = tuple(1+(i+j) % 3 for j in range(3) for i in range(3))
    lines = list(quotient(3, 3, 0))
    assert cyclic(latin, lines[:9]) and not cyclic(latin, lines)
    print("rejected uncut quotients and colorings", *quotients(9))
