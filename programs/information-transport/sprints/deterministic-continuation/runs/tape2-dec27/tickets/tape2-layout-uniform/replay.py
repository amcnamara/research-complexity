"""Check one-pass projection records and repairs. No circuit decision is simulated."""
from collections import Counter
from dataclasses import dataclass
from itertools import product
from random import Random

stats = Counter()


def linear(cols, u):
    value = 0
    while u:
        bit = u & -u
        value ^= cols[bit.bit_length() - 1]
        u -= bit
    return value


def mult(a, b, q, modulus):
    result = 0
    while b:
        if b & 1:
            result ^= a
        a <<= 1
        if a & q:
            a ^= modulus
        b >>= 1
    return result


def evaluation(u, x, q, m, modulus, reverse, pad):
    j = q.bit_length() - 1
    coeffs = [(u << pad >> i) % q for i in range(0, m + pad, j)]
    y = 0
    for a in coeffs if reverse else reversed(coeffs):
        y = mult(y, x, q, modulus) ^ a
    return y


def model(q, m, modulus, reverse=False, pad=0):
    return tuple(tuple(evaluation(1 << i, x, q, m, modulus, reverse, pad)
                       for i in range(m)) for x in range(q))


def cell(a, position):
    u, x = divmod(position, len(a))
    return x, linear(a[x], u)


def solve(cols, target):
    """A preimage of target under a binary linear map, if one exists."""
    pivots = {}
    for i, v in enumerate(cols):
        coeff = 1 << i
        while v:
            b = v.bit_length()
            if b not in pivots:
                pivots[b] = v, coeff
                break
            v ^= pivots[b][0]
            coeff ^= pivots[b][1]
    ans = 0
    while target:
        b = target.bit_length()
        if b not in pivots:
            return None
        target ^= pivots[b][0]
        ans ^= pivots[b][1]
    return ans


def hit(cols, target, start, stop):
    """First successful aligned subinterval, with no order requirement within it."""
    while start < stop:
        size = 1 << ((stop - start).bit_length() - 1)
        if start:
            size = min(size, start & -start)
        v = solve(cols[:size.bit_length() - 1], target ^ linear(cols, start))
        if v is not None:
            return start + v
        start += size
    return None


@dataclass
class Record:
    a: tuple
    demand: dict
    raw: dict
    stop: int

    def read(self, i):
        assert 0 <= i < self.stop
        return self.raw[i] if i in self.raw else self.demand[cell(self.a, i)]

    def predict(self, i):
        return self.demand.get(cell(self.a, i), 0)


def intervals(limit, skip):
    start = 0
    for u in sorted(skip):
        if u >= limit:
            break
        if u > start:
            yield start, u
        start = u + 1
    if start < limit:
        yield start, limit


def recompute(old, batch, new, excluded, unit):
    """Use old and one raw batch, with no access to a backing input."""
    q = len(new)
    end = old.stop + len(batch)
    omitted = {b*unit + k for b in excluded for k in range(unit)}
    literals = dict(old.raw)
    literals.update(enumerate(batch, old.stop))
    seen = {}
    for i, b in literals.items():
        if i not in omitted:
            seen.setdefault((cell(new, i), b), i)
    for x in range(q):
        skip = {i // q for i in omitted | old.raw.keys() if i % q == x}
        cols = [l*q + r for l, r in zip(old.a[x], new[x])]
        for start, stop in intervals(old.stop // q, skip):
            for y, z in product(range(q), repeat=2):
                if (x, y) not in old.demand:
                    continue
                u = hit(cols, y*q + z, start, stop)
                if u is not None:
                    stats['nonempty_intersections'] += 1
                    seen.setdefault(((x, z), old.demand[x, y]), u*q + x)
    for c, b in seen:
        if (c, 1-b) in seen:
            i, t = seen[c, b], seen[c, 1-b]
            assert i // unit != t // unit
            return None, (i // unit, t // unit)
    raw = {i: old.read(i) if i < old.stop else batch[i-old.stop] for i in omitted}
    return Record(new, {c: b for c, b in seen}, raw, end), None


def add_batch(old, batch):
    """Direct union is the specification of the separately checked affine fold."""
    q = len(old.a)
    demand = dict(old.demand)
    for x in range(q):
        for w in range(q):
            i = w*q + x
            c = cell(old.a, old.stop + i)
            if demand.setdefault(c, batch[i]) != batch[i]:
                return None
    return Record(old.a, demand, old.raw, old.stop + len(batch))


def stream(word, models, limits):
    q = len(models[0])
    trials = iter((a, unit, k) for unit, k in limits for a in models)
    a, unit, limit = next(trials)
    record = Record(a, {}, {}, 0)
    excluded = set()
    toll = 0
    for start in range(0, len(word), q*q):
        batch = word[start:start+q*q]
        new = add_batch(record, batch)
        if new is None:
            stats['repairs'] += 1
        while new is None:
            new, conflict = recompute(record, batch, a, excluded, unit)
            if conflict is None:
                break
            assert excluded.isdisjoint(conflict)
            excluded.update(conflict)
            toll += 1
            if len(excluded) > 2*limit:
                old_unit = unit
                trial = next(trials, None)
                if trial is None:
                    stats['exhaustions'] += 1
                    assert tuple(record.read(i) for i in range(start)) + batch == word[:start+q*q]
                    return None
                a, unit, limit = trial
                stats['switches'] += 1
                stats['unit_changes'] += int(old_unit != unit)
                excluded = set()
        record = new
        assert toll <= sum((k+1)*len(models) for _, k in limits)
        # The following calls to word are a test oracle only.
        assert all(record.read(i) == word[i] for i in range(record.stop))
        assert len(record.raw) <= 2*unit*limit
        direct = {cell(a, i): word[i] for i in range(record.stop) if i not in record.raw}
        assert direct == record.demand
        stats['prefixes'] += 1
    return record


def trial(word, truth, models, limits):
    r = stream(word, models, limits)
    if truth is not None:
        assert r is not None
        q = len(models[0])
        assert len(word) // q**3 > 3*max(unit*k for unit, k in limits)
        assert tuple(map(r.predict, range(len(word)))) == truth
        assert {i for i in r.raw if r.read(i) != r.predict(i)} == {
            i for i, (b, c) in enumerate(zip(word, truth)) if b != c}
        stats['recoveries'] += 1


def length_test():
    for m in range(1, 14):
        b = 1 << (m-1)
        for r in range(b, 2*b):
            base = 1 << (r.bit_length() - 1)
            assert base == b
            for q in (2, 4, 8, 16):
                if q*q > base:
                    continue
                whole, offset = divmod(r - base, q*q)
                w, x = divmod(offset, q)
                assert (whole*q + w)*q + x == r-b
                stats['first_one'] += 1
        assert sum((i & -i).bit_length() for i in range(1, b+1)) < 2*b
        stats['zero_end'] += 1


def main():
    length_test()
    for cols in product(range(4), repeat=3):
        for start, stop, target in product(range(9), range(9), range(4)):
            if start > stop:
                continue
            ans = hit(cols, target, start, stop)
            correct = {i for i in range(start, stop) if linear(cols, i) == target}
            assert (ans in correct) if correct else (ans is None)
            stats['linear_queries'] += 1
    rng = Random(8021)
    for q, m in ((2, 6), (4, 8)):
        size = q << m
        models = [model(q, m, q), model(q, m, q+1, True),
                  model(q, m, q+1, False, 1), model(q, m, q+q-1)]
        limits = [(q, 1), (1, 2)]
        seeds = product(range(2), repeat=q*q) if q == 2 else (
            [rng.randrange(2) for _ in range(q*q)] for _ in range(8))
        for seed in seeds:
            a = models[-1]
            truth = tuple(seed[x*q+y] for x, y in map(lambda i: cell(a, i), range(size)))
            chunk = rng.randrange(size//q)
            for flips in (set(), set(range(q*chunk, q*chunk+q)),
                          {rng.randrange(q), size-q+rng.randrange(q)}):
                word = tuple(b ^ (i in flips) for i, b in enumerate(truth))
                trial(word, truth, models, limits)
        for _ in range(12):
            trial(tuple(rng.randrange(2) for _ in range(size)), None, models, limits)
    # Exhaust arbitrary words on tiny instances, even below unique recovery distance.
    models = [model(2, 2, 2), model(2, 2, 3, True)]
    for bits in product(range(2), repeat=8):
        for k in (0, 1):
            r = stream(bits, models, [(2, k)])
            minimum = min(sum(any(bits[2*u+x] != s[x*2+linear(a[x], u)] for x in range(2))
                              for u in range(4))
                          for a in models for s in product(range(2), repeat=4))
            if minimum <= k:
                assert r is not None
            if r:
                assert minimum <= 2*k
            stats['tiny_cases'] += 1
    assert all(stats[key] > 0 for key in ['unit_changes', 'switches', 'exhaustions'])
    print(dict(sorted(stats.items())))


if __name__ == '__main__':
    main()
