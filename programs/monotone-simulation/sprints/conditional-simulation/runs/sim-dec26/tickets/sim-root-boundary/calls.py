"""Truth-table replay of the positive two-level table and the guarded calls."""
from itertools import product


def first_drops():
    cases = drops = 0
    for m in range(1, 5):
        def eval_rails(row, x):
            p = sum((t & 1) << i for i, t in enumerate(row))
            q = sum((t >> 1) << i for i, t in enumerate(row))
            def positive(a, b):
                return bool((a & b) or ((a | b) == (1 << m)-1 and a == x))
            return positive(p, q), not positive(full ^ q, full ^ p)
        full = (1 << m)-1
        for hi in product(range(4), repeat=m):
            zero = eval_rails(hi, None)
            possible = set()
            for lo in product(*[[s for s in range(4) if not s & ~t] for t in hi]):
                for x in range(1 << m):
                    about = eval_rails(lo, x)
                    cases += 1
                    if any(a and not b for a, b in zip(about, zero)):
                        possible.add(x)
                        drops += 1
                        assert all(t == (1 if x >> i & 1 else 2)
                                   for i, t in enumerate(hi))
            assert len(possible) <= 1
    print("ordered guarded comparisons and possible drops", cases, drops)


class Family:
    """Parallel positive signals. Bit y of an integer is the run on input y."""
    def __init__(self, m, profile, clauses):
        self.m, self.profile, self.clauses = m, profile, clauses
        self.space = range(1 << m)
        self.top = (1 << (1 << m))-1
        self.x = [sum(1 << y for y in self.space if y >> i & 1) for i in range(m)]

    def admits(self, x):
        return (all((x & mask).bit_count() == count for mask, count in self.profile)
                and all(x & pos or (~x) & neg for pos, neg in self.clauses))

    def table(self, labels, special=None):
        # Counts for the completed blocks are checked at their last coordinate.
        states = {(0, 0, 0): self.top}
        for mask, want in self.profile:
            for i in range(self.m):
                if not mask >> i & 1:
                    continue
                new = {}
                for (count, flags, tag), old in states.items():
                    for b in (0, 1):
                        if special == (i, 1-b) or count+b > want:
                            continue
                        f = flags
                        for j, clause in enumerate(self.clauses):
                            if clause[1-b] >> i & 1:
                                f |= 1 << j
                        value = old & self.x[i] if b else old
                        key = (count+b, f, tag ^ (labels[i] if b else 0))
                        new[key] = new.get(key, 0) | value
                states = new
            states = {(0, f, t): v for (s, f, t), v in states.items() if s == want}
        return {t: v for (_, f, t), v in states.items() if f == (1 << len(self.clauses))-1}

    def run(self, rows, tests):
        upper = [self.top for _ in tests]
        calls = mixed = 0
        second_out = [[0]*len(tests) for _ in range(4)]
        for first in rows:
            buckets = [[self.top]*len(tests) for _ in range(4)]
            for low in rows:
                tags = [a*4+b for a, b in zip(first, low)]
                guard = self.table(tags)
                signs = [[self.table(tags, (i, bit)) for bit in (0, 1)]
                         for i in range(self.m)]
                for tag in range(16):
                    go = guard.get(tag, 0)
                    if not go:
                        continue
                    rails = [(s[0].get(tag, 0), s[1].get(tag, 0)) for s in signs]
                    clash = 0
                    for a, b in rails:
                        clash |= a & b
                    mixed += clash.bit_count()
                    # Verify both signs and presence against independent set expansion.
                    raw = [x for x in self.space if self.admits(x)
                           and label(tags, x) == tag]
                    for y in self.space:
                        words = [x for x in raw if (x & ~y) == 0]
                        assert bool(go >> y & 1) == bool(words)
                        assert all(bool(sig >> y & 1) == any(x >> i & 1 == b for x in words)
                                   for i, pair in enumerate(rails)
                                   for b, sig in enumerate(pair))
                    for j, yes in enumerate(tests):
                        val = clash
                        for x in yes:
                            term = go
                            for i, rail in enumerate(rails):
                                term &= rail[x >> i & 1]
                            val |= term
                        second_out[tag//4][j] |= go & val
                        calls += 1
                for b in range(4):
                    for j in range(len(tests)):
                        buckets[b][j] &= second_out[b][j]
                        second_out[b][j] = 0
            for j in range(len(tests)):
                upper[j] &= buckets[0][j] | buckets[1][j] | buckets[2][j] | buckets[3][j]
        return upper, calls, mixed


def label(row, x):
    t = 0
    for i, entry in enumerate(row):
        if x >> i & 1:
            t ^= entry
    return t


def table_cases():
    m = 6
    # Selected two-coordinate projections and sums.
    rows = [[(1 if i == a else 0) ^ (2 if i == b else 0) ^ (3 if i == c else 0)
             for i in range(m)] for a, b, c in [(0, 1, 6), (2, 3, 6), (4, 5, 6),
                                                 (0, 2, 4), (1, 3, 5)]]
    cases = calls = collisions = changes = 0
    for filters in ([], [(1, 4)], [(1, 4), (8, 32)]):
        model = Family(m, [(7, 1), (56, 2)], filters)
        tests = [[], list(model.space), [7, 13, 49, 52], [11, 19, 35]]
        tests += [[x] for x in model.space if model.admits(x)]
        out, c, q = model.run(rows, tests)
        calls += c
        collisions += q
        for y in model.space:
            bag = [x for x in model.space if model.admits(x) and not x & ~y]
            if 5 < y.bit_count():
                continue
            for yes, got in zip(tests, out):
                assert bool(got >> y & 1) == any(x in yes for x in bag)
                cases += 1
            if bag and not any(len(set(label(row, x) for x in bag)) == len(bag)
                               for row in rows):
                changes += 1
    print("subset comparisons, call bindings, clash inputs, need a second level",
          cases, calls, collisions, changes)
    assert changes and collisions


if __name__ == "__main__":
    first_drops()
    table_cases()
