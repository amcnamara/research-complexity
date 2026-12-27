"""Finite checks of compact routing for triangular binary quotients."""
from itertools import product
from math import prod
from random import Random


def system(b, rows):
    piv = sorted(rows)
    free = sorted(set(range(b)) - set(piv))
    for p in piv:
        assert rows[p].bit_length() == p+1
        assert all(rows[p] >> i & 1 == (i == p) for i in piv)

    def parts(u):
        z = sum(((u >> p) & 1) << j for j, p in enumerate(piv))
        for i in piv:
            if u >> i & 1:
                u ^= rows[i]
        r = sum(((u >> i) & 1) << j for j, i in enumerate(free))
        return r, z

    # A starred bit has separate storage. Consecutive unstarred bits
    # have just the two tests needed for a big digit.
    mask = 0
    for v in rows.values():
        mask |= v
    digits = []
    i = 0
    while i < b:
        j = i + 1
        star = bool(mask >> i & 1)
        if not star:
            while j < b and not (mask >> j & 1):
                j += 1
        digits.append((i, j, 'P' if i in piv else 'X' if star else 'O'))
        i = j

    def fields(r, z):
        """Header for a record, with pivot bits for this invocation."""
        ans = []
        for i, j, kind in digits:
            if kind == 'P':
                ans.append((z >> piv.index(i)) & 1)
            elif kind == 'X':
                ans.append((r >> free.index(i)) & 1)
            else:
                mask = (1 << (j-i)) - 1
                v = (r >> free.index(i)) & mask
                ans.append((v == 0, v == mask))
        return ans

    def correct(raw):
        """Triangular change of basis is its own inverse on starred bits."""
        out = raw.copy()
        for h, (i, _, kind) in enumerate(digits):
            if kind == 'P' and raw[h]:
                for s, (x, _, tag) in enumerate(digits[:h]):
                    if tag == 'X' and rows[i] >> x & 1:
                        out[s] ^= 1
        return out

    def step(r, z):
        src = fields(r, z)
        old = correct(src)
        nxt = old.copy()
        for h, (_, _, kind) in enumerate(digits):
            last = old[h][1] if kind == 'O' else old[h]
            if not last:
                break
            nxt[h] = (True, False) if kind == 'O' else 0
        else:
            return None
        if kind != 'O':
            nxt[h] = 1
        target = correct(nxt)

        def matches(pos, stop, zero=False):
            at = fields(pos, 0)
            for l, (_, _, tag) in enumerate(digits[:stop]):
                if tag == 'X' and at[l] != (0 if zero else target[l]):
                    return False
                if tag == 'O' and not at[l][0]:
                    return False
            return True

        if kind == 'O':
            dest = r + 1
            while not matches(dest, h, zero=True):
                dest += 1
            while not matches(dest, h):
                dest += 1
            return h, dest
        for l in reversed(range(h+1)):
            tag = digits[l][2]
            if tag == 'O' and not src[l][0]:
                direction = -1
                break
            if tag == 'X' and src[l] != target[l]:
                direction = 1 if target[l] else -1
                break
        else:
            return h, r
        dest = r
        while not matches(dest, h+1):
            dest += direction
            assert 0 <= dest < 1 << len(free)
        return h, dest

    return digits, parts, step


def run(b, rows, stats, rng):
    digits, parts, step = system(b, rows)
    K = 1 << (b - len(rows))
    counters = [0]*K
    jumps = []
    states = [parts(u) for u in range(1 << b)]
    for u, (r, z) in enumerate(states):
        assert z == counters[r]
        counters[r] += 1
        res = step(r, z)
        if u == (1 << b)-1:
            assert res is None
            continue
        h, dst = res
        assert dst == states[u+1][0]
        i, j, kind = digits[h]
        stride = 1 << i
        width = 1 << (i - sum(p < i for p in rows))
        assert (u+1) % stride == 0
        charge = abs(dst-r)+1
        assert charge <= 2*width
        jumps.append((h, charge))
        stats['steps'] += 1
        stats['back'] += dst < r
        stats['pivot'] += kind == 'P' and dst != r
        stats['long'] += kind == 'O' and j-i > 1 and charge > 2
        stats['still'] += dst == r
    assert set(counters) == {1 << len(rows)}
    for start, stop in [(0, len(jumps))] + [
            sorted(rng.sample(range(len(jumps)+1), 2)) for _ in range(4)]:
        totals = [0]*len(digits)
        for h, charge in jumps[start:stop]:
            totals[h] += charge
        for h, (i, _, _) in enumerate(digits):
            discount = 1 << sum(p < i for p in rows)
            assert totals[h]*discount <= 2*(stop-start) + 2*(1 << i)
        stats['intervals'] += 1
    stats['bases'] += 1


def main():
    rng = Random(27012)
    stats = dict(bases=0, steps=0, back=0, pivot=0, long=0, still=0, intervals=0)
    for b in range(1, 6):
        for mask in range(1 << b):
            piv = [i for i in range(b) if mask >> i & 1]
            choices = [[(1 << i) + v for v in range(1 << i) if not v & mask] for i in piv]
            assert prod(map(len, choices)) > 0
            for values in product(*choices):
                run(b, dict(zip(piv, values)), stats, rng)
    print('exhaustive', stats)
    for _ in range(75):
        b = rng.randint(6, 13)
        mask = rng.randrange(1 << b)
        rows = {i: (1 << i) + (rng.randrange(1 << i) & ~mask)
                for i in range(b) if mask >> i & 1}
        run(b, rows, stats, rng)
    run(13, {0: 1, 1: 2, 9: 516, 12: 4104}, stats, rng)
    assert all(stats.values())
    print('total', stats)


if __name__ == '__main__':
    main()
