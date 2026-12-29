"""Finite checks for closed groups of rows in blocks.md and permute.md."""
from itertools import permutations, product


class Block:
    """The top position of a packed state is its distinguished row."""
    def __init__(self, b, exact):
        self.b, self.exact = b, exact
        self.full = (1 << b)-1
        self.half = 1 << (b-1)
        self.d = d = self.half // (2 if exact else 1)
        self.op = "and" if exact else "or"
        if exact:
            # First pattern differs from the target on every auxiliary row.
            self.raw = [2*d-1] + list(range(1, d))
            self.chain = self.raw[:1] + list(range(d, 2*d-2))
        else:
            self.raw = [d] + list(range(1, d))
            self.chain = list(range(d, 2*d-1))
        self.end = self.full if exact else 0
        self.active = {}
        if d == 1:
            self.active[(self.raw[0], self.raw[0])] = self.end
        for i in range(1, d):
            value = self.chain[i] if i+1 < d else self.end
            self.active[tuple(sorted((self.chain[i-1], self.raw[i])))] = value

    def step(self, op, a, c=0):
        if op == "not":
            if self.exact:
                return a ^ self.full
            return self.full if a < self.half else 0
        if op == self.op and tuple(sorted((a, c))) in self.active:
            return self.active[tuple(sorted((a, c)))]
        exact = a & c if op == "and" else a | c
        return self.full if exact >= self.half else 0

    def verify(self):
        # Distinct rows and no collisions between distinct states used by the rule.
        patterns = {tuple(v >> i & 1 for v in self.raw) for i in range(self.b)}
        assert len(patterns) == self.b
        assert ((self.raw[0] ^ (self.half-1)) in (0, self.full))
        names = {a: (i,) for i, a in enumerate(self.raw)}
        for i, a in enumerate(self.chain[1:], 2):
            assert a not in names
            names[a] = tuple(range(i))
        assert not ({0, self.full} & names.keys())
        if self.exact:
            assert all((a ^ self.full) not in names for a in names)
            names.update({a ^ self.full: p for a, p in list(names.items())})
        count = bad = 0
        for a in range(self.full+1):
            v = self.step("not", a)
            assert (v ^ a) & self.half
            if v in names:
                assert self.exact and names[v] == names[a]
            for c, op in product(range(self.full+1), ("and", "or")):
                v = self.step(op, a, c)
                assert self.step(op, c, a) == v
                y = a & c if op == "and" else a | c
                violation = bool((v ^ y) & self.half)
                if violation or v in names:
                    assert op == self.op
                    u, w = names[a], names[c]
                    if self.d == 1:
                        assert u == w == (0,) and violation
                    else:
                        if len(w) > len(u) or (len(w) == len(u) and w == (0,)):
                            u, w = w, u
                        assert len(w) == 1 and u+w == tuple(range(len(u)+1))
                        assert (len(u+w) == self.d) == violation
                        if not violation:
                            assert names[v] == u+w
                count += 1
                bad += violation
        assert bad == (1 if self.d == 1 else 2)
        outside = self.step("or" if self.exact else "and", self.raw[0],
                            0 if self.exact else self.full)
        assert (outside ^ self.raw[0]) == self.half-1
        return count

    def test_permutations(self):
        words = [(0,) + p for p in permutations(range(1, self.d))]
        # Perturb the final two operands independently by NOT in the small case.
        signs = list(product((0, 1), repeat=2)) if self.d <= 4 else [(0, 0)]
        assert self.exact and self.d >= 2
        count = 0
        for model in words:
            raw = [0]*self.d
            for i, j in enumerate(model):
                raw[j] = self.raw[i]
            accepted = []
            for order in words:
                x = raw[order[0]]
                for j in order[1:-1]:
                    x = self.step("and", x, raw[j])
                for neg1, neg2 in signs:
                    a = x ^ (self.full if neg1 else 0)
                    c = raw[order[-1]] ^ (self.full if neg2 else 0)
                    hit = (self.step("and", a, c) ^ (a & c)) & self.half
                    if hit:
                        accepted.append((order, neg1, neg2))
                    count += 1
            assert accepted == [(model, 0, 0)]
        return count


def padding():
    # K=2 on four bits. The first two bits implement an arbitrary small graph.
    # The other two bits either copy or erase their inputs.
    def base(edges, copy):
        s, p = list(range(4)), list(range(4))
        for a, b in edges:
            s[a], p[b] = b, a
        def records(f):
            return [([0, 1], "".join(str((v >> j) & 1) for v in f)) for j in (1, 0)] + [
                ([j], "01") if copy else ([], "0") for j in (2, 3)]
        return records(s), records(p)

    def print_word(s, p, w):
        assert len(s) == len(p) == 1 << w
        def rec(args, table):
            return (format(len(args), "02b") +
                    "".join(format(i, f"0{w}b") for i in args).ljust(2*w, "0") +
                    table.ljust(4, "0"))
        return "1"*w+"0"+"1"*w+"".join(rec(*x) for x in s+p)

    def edges(word):
        w = word.index("0")
        m = 1 << w
        size = 2*w+6
        records = [word[i:i+size] for i in range(2*w+1, len(word), size)]
        def evaluate(v, side):
            result = 0
            for rec in side:
                arity = int(rec[:2], 2)
                args = [int(rec[j:j+w], 2) for j in range(2, 2+w*arity, w)]
                idx = int("0"+"".join(v[j] for j in args), 2)
                result = 2*result+int(rec[-4+idx])
            return result
        rows = [format(i, f"0{m}b") for i in range(1 << m)]
        s = [evaluate(v, records[:m]) for v in rows]
        p = [evaluate(v, records[m:]) for v in rows]
        assert p[0] == p[s[0]] == 0 and s[0] != 0
        return {(i, j) for i, j in enumerate(s) if p[j] == i}

    cases = [[(0, 1)], [(0, 2)], [(0, 1), (1, 2)], [(0, 1), (2, 3), (3, 2)],
             [(0, 2), (1, 3)], [(0, 1), (2, 3)]]
    count = [0, 0, 0]
    for spec, copy in product(cases, (False, True)):
        s, p = base(spec, copy)
        old = edges(print_word(s, p, 2))
        endpoints = ({i for i, _ in old} ^ {j for _, j in old}) - {0}
        colours = {v >> 3 for v in endpoints}
        kind = 2 if len(colours) == 2 else next(iter(colours))
        initial = None
        for choice in product((0, 1), repeat=4):
            S = s + [([4+a, 6], "0001") for a in choice]
            P = p + [([], "0")]*4
            word = print_word(S, P, 3)
            if initial is None:
                initial = word
            places = {7+(4+j)*12+4 for j in range(4) if choice[j]}
            assert {i for i, (a, b) in enumerate(zip(initial, word)) if a != b} == places
            assert edges(word) == {(v << 4, u << 4) for v, u in old}
            count[kind] += 1
    print("padded graphs, blue/red/mixed", count)

    # Put a permutation tag and the trigger positions in independent low
    # name bits. Read the resulting physical columns in each four-row group.
    group = Block(4, True)
    positions = [9+14*j+i for j in range(4, 16) for i in (4, 5)]
    seen = set()
    tag_count = 0
    for spec, copy in product(cases, (False, True)):
        s, p = base(spec, copy)
        for tail in permutations((1, 2, 3)):
            perm = (0,) + tail
            tag = "".join(format(j, "02b") for j in tail)
            group_rows = []
            for row in range(4):
                chosen = ["0"]*4
                for j, i in enumerate(perm):
                    chosen[i] = str(group.raw[j] >> row & 1)
                bits = ("".join(chosen)+tag).ljust(24, "0")
                S = s + [([8+int(bits[i:i+2], 2), 12], "0001") for i in range(0, 24, 2)]
                P = p + [([], "0")]*12
                word = print_word(S, P, 4)
                assert "".join(word[i] for i in positions) == bits
                recovered = "".join(word[i] for i in positions[4:10])
                assert (0,) + tuple(int(recovered[j:j+2], 2) for j in (0, 2, 4)) == perm
                # Erasure forces every candidate tail to the zero dummy word.
                # Both maps return zero there in the added coordinates.
                assert all(tab[0] == "0" and min(names) >= 4 for names, tab in S[4:])
                assert all(rec == ([], "0") for rec in P[4:])
                group_rows.append(word)
                seen.add(word)
                tag_count += 1
            cols = [sum(int(word[j]) << r for r, word in enumerate(group_rows))
                    for j in range(len(group_rows[0]))]
            assert {j for j, col in enumerate(cols) if col not in (0, 15)} == set(positions[:4])
            assert [cols[positions[i]] for i in perm] == group.raw
            flag = group.step("or", cols[positions[0]], 0)
            assert cols[positions[0]] ^ flag == 7
    assert len(seen) == tag_count
    print("tagged printed words, distinct", tag_count)


if __name__ == "__main__":
    total = sum(Block(b, exact).verify() for b in range(2, 8) for exact in (False, True))
    print("ordered binary operation cases", total)
    print("permutation and sign tests", Block(4, True).test_permutations())
    padding()
