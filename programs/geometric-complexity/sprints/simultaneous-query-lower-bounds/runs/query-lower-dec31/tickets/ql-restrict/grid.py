"""Paired unions and weighted pivots on the published nested lookup toy, all 60 outputs."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import gcd, prod
from pathlib import Path


def load_control():
    source = (Path(__file__).resolve().parents[5] / "simultaneous-linear-queries" /
              "runs/queries-dec31/tickets/slq-check-address/stress.py")
    code = source.read_bytes()
    # Published at abd149c26812e2b05651285c69e6307c2260ebcd.
    if sha256(code).hexdigest() != "b858d1beef2a55ed483a0e68e86646e3f8ce4835b79c062f551d6145d813c8e9":
        raise ValueError("replay with the pinned stress.py")
    env = {"__name__": "pinned_address"}
    exec(compile(code, str(source), "exec"), env)
    return env["stage"], env["signed"]


def vector(coeff):
    """Factor out a nonzero column scaling. Check every matrix-unit row is proportional."""
    i, j, c = min(coeff)
    out = {k: x for (r, s, k), x in coeff.items() if (r, s) == (i, j)}
    assert len(coeff) == len(out)*len({(r, s) for r, s, _ in coeff})
    for (r, s, k), x in coeff.items():
        assert out[c]*x == coeff[r, s, c]*out[k]
    return out


def primitive(row):
    q = gcd(*row.values()) * (1 if row[min(row)] > 0 else -1)
    return {k: v//q for k, v in row.items()}


def eliminate(base, row):
    while row:
        key = min(row)
        if key not in base:
            base[key] = primitive(row)
            return True
        fixed = base[key]
        a, b = fixed[key], row[key]
        row = {k: t for k in row.keys() | fixed.keys()
               if (t := a*row.get(k, 0) - b*fixed.get(k, 0))}
        if row and a != 1:
            row = primitive(row)
    return False


def signatures():
    stage, signed = load_control()
    first = stage(1, 2, [3, 1, 2], 1)
    second = stage(2, 5, [22, 21, 19, 14, 7, 8, 26, 14, 22, 26], 3)
    assert (len(first), len(second)) == (30, 146)
    cols = Counter()
    # The first bit is one. The other half of the sign cube negates the decoder.
    binary = list(product((0, 1), repeat=4))
    for outer, coeff in first:
        v = vector(coeff)
        middle = [tuple(signed(a[r::2], outer) for r in range(2)) for a in binary]
        for inner, pairs in second:
            w = vector(pairs)
            vec = tuple(sorted(primitive({10*i+j: t*u for i, t in v.items()
                                          for j, u in w.items()}).items()))
            labels = [signed(z, inner) for z in middle]
            # Each final address y is one stored measurement for this path.
            # Keep the zero label as in the charged table. Equal lookups cancel.
            for y in set(labels):
                pat = tuple(int(labels[i] == y)-int(labels[15-i] == y) for i in range(8, 16))
                if any(pat):
                    cols[pat, vec] += 1
    return cols


def weighted(cols, levels):
    base, cost = {}, 0
    for (pat, vec) in sorted(cols, key=lambda item: sum(map(abs, item[0]))):
        amplitudes = [sum(x*y for x, y in zip(pat, level)) for level in levels]
        row = {60*r+c: u*v for r, u in enumerate(amplitudes) if u for c, v in vec}
        if eliminate(base, row):
            cost += sum(map(abs, pat))
            if len(base) == 60*len(levels):
                break
    return len(base), Fraction(cost, 8)


def main():
    cols = signatures()
    mass = sum(n*sum(map(abs, pat)) for (pat, _), n in cols.items())
    print("paths", 30*146, "active somewhere", sum(cols.values()), "s", Fraction(mass, 8))
    signs = [(1,)+x for x in product((-1, 1), repeat=3)]
    levels = {mask: tuple(prod(x[r] for r in range(4) if (mask >> r) & 1) for x in signs)
              for mask in range(1, 16) if mask.bit_count() % 2}
    rank_h, h = weighted(cols, list(levels.values()))
    high = {i: v for i, v in levels.items() if i.bit_count() > 1}
    rank_k, k = weighted(cols, list(high.values()))
    assert rank_h-rank_k == 4*60
    loss, local = -k, 0
    for r in range(4):
        aliases = [v for i, v in high.items() if (i >> r) & 1]
        rk, cost = weighted(cols, aliases)
        ru, price = weighted(cols, [levels[1 << r]] + aliases)
        assert ru-rk == 60
        print("r, alias rank, alias cost", r, rk, cost)
        loss += cost
        local += price
    assert 120 <= local <= h+loss and h <= Fraction(mass, 8)
    print("H, K ranks", rank_h, rank_k, "H cost, local cost, loss", h, local, loss)

    # Free the last bit, taking all four antipodal pairs of frozen words in turn.
    acc, prev, full = [], 0, 0
    for r in range(4):
        level = tuple(int(i == 2*r+1)-int(i == 2*r) for i in range(8))
        new = {key: n for key, n in cols.items() if not any(key[0][:2*r]) and any(key[0][2*r:2*r+2])}
        acc.append(level)
        fresh = weighted(new, [level])[0]
        current = weighted(cols, acc)[0]
        assert fresh <= current-prev <= fresh + full-prev
        assert fresh <= sum(new.values())
        full += sum(new.values())
        prev = current
        print("pair, new labels, fresh rank, cumulative singleton rank", r+1, sum(new.values()), fresh, current)
    assert full == sum(cols.values())


if __name__ == "__main__":
    assert __debug__
    main()
