"""Physical gate checks on finite full cubes. Run without -O."""
from itertools import permutations, product


class Net:
    """One topological gate list, charged even for redundant gates.

    Nodes 0 and 1 are constants. Inputs start at 2. Bit x of a wire's
    packed value is its truth value on raw assignment x.
    """
    def __init__(self, n):
        self.n = n
        size = 1 << n
        self.ones = (1 << size) - 1
        self.gates = []
        self.incoming = []
        self.val = [0, self.ones]
        for i in range(n):
            k = 1 << i
            self.val.append((self.ones // ((1 << k) + 1)) << k)
        self.inputs = list(range(2, 2+n))

    def add(self, op, a, b=None):
        u = self.val[a]
        if op == "!":
            assert b is None
            self.incoming.append(a)
            v = self.ones ^ u
        elif op == "&":
            v = u & self.val[b]
        else:
            assert op == "|"
            v = u | self.val[b]
        self.gates.append((op, a, b))
        self.val.append(v)
        return len(self.val)-1

    def maj(self, a, b, c):
        g = self.add
        return g("|", g("&", a, b), g("&", g("|", a, b), c))

    def guard(self, root, bit):
        # Both arms use the same root. This preserves its answer while
        # adding an occupied address coordinate to the original DAG.
        g = self.add
        inv = g("!", bit)
        return g("|", g("&", root, bit), g("&", root, inv)), inv

    def keys(self, root):
        return [tuple(self.val[w] >> x & 1 for w in self.incoming + [root])
                for x in range(1 << self.n)]


def ranking(keys):
    result = {}
    last = rank = 0
    for key in sorted(set(keys)):
        rank += last > key[-1]
        result[key] = rank
        last = key[-1]
    return result


def falls(keys):
    bits = [k[-1] for k in sorted(set(keys))]
    return sum(x > y for x, y in zip(bits, bits[1:]))


def restrictions():
    # Three two-bit blocks. Vote bits are low, auxiliary bits high.
    # Permute the negation order, allow nested and shared probes.
    W = range(4)
    yes, no = (1, 3), (0, 2)
    modes = [(), (0,), (1,), (2,)] + list(permutations(range(6), 3))
    cases = [0, 0, 0]
    overspent = crossing = savings = 0
    for order in modes:
        dag = Net(6)
        x, a, g, b, y, c = dag.inputs
        root = dag.maj(x, g, y)
        probes = [dag.maj(a, b, c) if 0 in order else None, g, a,
                  dag.add("&", g, c) if 3 in order else None, b, c]
        for j in order:
            root, inv = dag.guard(root, probes[j])
        if len(order) > 1:
            root, _ = dag.guard(root, dag.add("|", inv, x))
        keys = dag.keys(root)
        rows = {(i, j, k): keys[i+4*j+16*k] for i, j, k in product(W, repeat=3)}
        assert all(key[-1] == ((i & 1)+(j & 1)+(k & 1) >= 2)
                   for (i, j, k), key in rows.items())
        ranks = ranking(keys)
        assert all(ranks[keys[u]] <= ranks[keys[u | (1 << i)]]
                   for i in range(6) for u in range(64))
        D = falls(keys)
        graph = [rows[0, i, 3] for i in W]
        dg = falls(graph)
        if dg:
            gy = min(yes, key=graph.__getitem__)
            gn = max(no, key=graph.__getitem__)
            xp = 0
            cases[0] += 1
        else:
            gn = gy = 0
            left = [rows[i, 0, 3] for i in W]
            if falls(left):
                xp = min(yes, key=left.__getitem__)
                cases[1] += 1
            else:
                xp = 3
                cases[2] += 1
        left, right = [rows[i, gn, 3] for i in W], [rows[xp, gy, i] for i in W]
        for face in (left, graph, right):
            assert [k[-1] for k in face] == [0, 1, 0, 1]
        dx, dy = falls(left), falls(right)
        assert dx + dg + dy <= D
        fixed = (falls(rows[i, 0, 3] for i in W), dg, falls(rows[0, 3, i] for i in W))
        overspent += sum(fixed) > D
        if order == (0,):
            assert D == 1 and fixed == (1, 1, 1) and (dx, dg, dy) == (0, 1, 0)
        if order == (1,):
            assert min(ranks[graph[i]] for i in yes) > max(ranks[graph[i]] for i in no)
        if dg:
            l = restrict(dag, root, (None, gn, 3))
            old = restrict(dag, root, (0, None, 3))
            r = restrict(dag, root, (xp, gy, None))
            assert (l.keys, old.keys, r.keys) == (left, graph, right)
            fresh = Child(Net(2), 2)  # the G vote wire
            assert [b for _, b in fresh.truth] == [b for _, b in old.truth]
            join = Build((l, fresh, r))
            join.check()
            q = len(dag.incoming)
            assert join.d <= q
            if 1+D-dg <= 1 << (q-1):
                assert join.d < q
                savings += 1
                crossing += 1+D > 1 << (q-1)
            if order == (0,):
                assert (q, join.d) == (1, 0)
    assert all(cases) and overspent and crossing
    print("G drops, only X pivot needed, neither needed", cases)
    print("savings certified, including crossings of the power boundary", savings, crossing)
    print("overspending endpoint choices", overspent)


class Child:
    """Advice consists of the first key of each even and odd suffix."""
    def __init__(self, dag, root):
        self.src, self.root = dag, root
        self.keys = dag.keys(root)
        ranks = ranking(self.keys)
        self.drops = falls(self.keys)
        self.truth = [(ranks[key], key[-1]) for key in self.keys]
        self.q = len(dag.incoming)
        assert self.drops + 1 <= 2**self.q
        self.entries = []
        for j in range(2*self.drops + 2):
            active = [k for k, r in ranks.items() if 2*r+k[-1] >= j]
            first = min(active, default=None)
            assert active == [k for k in ranks if first is not None and k >= first]
            self.entries.append(first)


def restrict(dag, root, pins):
    """Copy every gate in order, including those now fed by constants."""
    sub = Net(2)
    mapping = [0, 1]
    for v in pins:
        mapping.extend(sub.inputs if v is None else (v & 1, v >> 1))
    for op, a, b in dag.gates:
        mapping.append(sub.add(op, mapping[a], None if b is None else mapping[b]))
    return Child(sub, mapping[root])


def ballot(k, mode="free", nested=0):
    # Endpoint-preserving small child circuits, with unequal widths,
    # constrained labels, repeated wires and unattained codes.
    src = Net(k+1)
    vote, *aux = src.inputs
    root = vote
    if mode == "shared":
        root = src.maj(vote, aux[0], aux[1])
    previous = 1
    last = vote
    for a in aux:
        if mode == "chain":
            previous = src.add("&", previous, a)
            a = previous
        elif mode == "masked":
            a = src.add("&", vote, a)
        root, last = src.guard(root, a)
    for _ in range(nested):
        root, last = src.guard(root, last)
    return Child(src, root)


def signed_pair(b):
    return int(b), 1-int(b)


class Build:
    def __init__(self, children):
        self.kids = children
        self.d = sum(c.drops for c in children).bit_length()
        self.w = self.d+2
        self.net = Net(sum(c.src.n for c in children))
        self.start = [sum(c.src.n for c in children[:i]) for i in range(3)]
        self.calls = [0, 0, 0]
        self.junk = 0
        self.g = self.net.add
        self.maj = self.net.maj

    def word(self, n):
        return [signed_pair((n >> i) & 1) for i in range(self.w)]

    def xor(self, a, b):
        g = self.g
        high = g("|", g("&", a[0], b[1]), g("&", a[1], b[0]))
        low = g("|", g("&", a[0], b[0]), g("&", a[1], b[1]))
        return high, low

    def sub(self, t, u):
        # Dual-rail ripple adder for t + complement(u) + 1.
        carry = signed_pair(1)
        out = []
        for a, (lo, hi) in zip(t, u, strict=True):
            b = (hi, lo)
            out.append(self.xor(self.xor(a, b), carry))
            carry = tuple(self.maj(a[j], b[j], carry[j]) for j in range(2))
        return out

    def union(self, wires):
        z = 0
        for x in wires:
            z = self.g("|", z, x)
        return z

    def probe(self, i, addr, odd=False):
        # No raw input complements and no rank wire. Each table uses
        # D_i+1 addresses. Equality is on the signed rank before doubling.
        kid, start = self.kids[i], self.start[i]
        self.calls[i] += 1
        before = len(self.net.gates)
        flags = []
        for r in range(kid.drops+1):
            key = kid.entries[2*r+int(odd)]
            if key is not None:
                z = 1
                for j, pair in enumerate(addr):
                    z = self.g("&", z, pair[1-((r >> j) & 1)])
                flags.append((z, key))
        live = self.union(z for z, _ in flags)
        controls = [self.union(z for z, key in flags if not key[j])
                    for j in range(kid.q+1)]
        mapping = [0, 1] + self.net.inputs[start:start+kid.src.n]
        entering = []
        for op, a, b in kid.src.gates:
            if op == "!":
                value = controls[len(entering)]
                entering.append(mapping[a])
            else:
                value = self.g(op, mapping[a], mapping[b])
            mapping.append(value)
        result = self.g("|", mapping[kid.root], controls[-1])
        for u, v in reversed(list(zip(entering, controls[:-1], strict=True))):
            result = self.maj(u, v, result)
        result = self.g("|", addr[-1][0], self.g("&", live, result))
        bound = (len(kid.src.gates) + 3*kid.q + 3
                 + (kid.drops+1)*(self.w+kid.q+2))
        assert len(self.net.gates)-before <= bound
        return result

    def compare(self, i, target, labels):
        # None asks for a strict comparison. A tuple requests the
        # majority at equality. These choices are fixed at build time.
        if i == 2:
            strict = self.probe(i, self.sub(target, self.word(-1)))
            weak = self.probe(i, target)
            last = self.probe(i, target, True)
            pay = 0 if labels is None else self.maj(*labels, last)
            return self.g("|", strict, self.g("&", weak, pay))
        head = self.word(0)
        pairs = []
        for j in reversed(range(self.d)):
            trial = head.copy()
            trial[j] = signed_pair(1)
            a = self.probe(i, trial)
            b = self.compare(i+1, self.sub(target, trial), None)
            head[j] = (a, b)
            pairs.append((a, b))
            # Observe invalid rails in the test only. The compiled
            # circuit has no check and always builds the continuation.
            self.junk |= self.net.ones ^ (self.net.val[a] ^ self.net.val[b])
        label = self.probe(i, head, True)
        tail_labels = None if labels is None else labels + (label,)
        ans = self.compare(i+1, self.sub(target, head), tail_labels)
        for a, b in reversed(pairs):
            ans = self.maj(a, b, ans)
        return ans

    def build(self):
        total = self.word(0)
        for j in reversed(range(self.d)):
            # trial - 1 is the old prefix with j lower ones.
            trial_minus_one = [signed_pair(1)]*j + total[j:]
            bit = self.compare(0, trial_minus_one, None)
            total[j] = (bit, self.g("!", bit))
        out = self.compare(0, total, ())
        m = self.d+1
        assert self.calls == [m*m, m**3, 3*m**3]
        assert sum(self.calls) <= 5*m**3
        assert len(self.net.incoming) == sum(op == "!" for op, _, _ in self.net.gates) == self.d
        # At most one subtraction and one fold per head call. The last
        # child buys one subtraction and at most six gates per triple.
        bound = self.d
        for count, child in zip(self.calls, self.kids, strict=True):
            bound += count*(len(child.src.gates) + 3*child.q + 3
                            + (child.drops+1)*(self.w+child.q+2) + 20*self.w+6)
        assert len(self.net.gates) <= bound
        return out

    def expected(self, x):
        local = [kid.truth[(x >> j) % (1 << kid.src.n)]
                 for j, kid in zip(self.start, self.kids, strict=True)]
        return sum(pair[0] for pair in local), int(sum(pair[1] for pair in local) >= 2)

    def check(self):
        out = self.build()
        # Truth and all labels/ranks below are read only by the checker.
        for x, key in enumerate(self.net.keys(out)):
            total, answer = self.expected(x)
            expected = tuple(total >> j & 1 for j in reversed(range(self.d))) + (answer,)
            assert key == expected
        return (1 << self.net.n), self.junk.bit_count(), len(self.net.gates)


def signed_tests():
    # All child rank triples and answer triples are attained in these
    # templates. Exercise both comparison modes at each signed threshold.
    count = 0
    for sizes in ((0, 0, 0), (0, 1, 1), (1, 2, 4), (4, 2, 1), (2, 3, 3)):
        kids = tuple(ballot(k, "chain", 2) for k in sizes)
        d = sum(sizes).bit_length()
        for t, eq in product(range(-1, 1 << d), (False, True)):
            b = Build(kids)
            w = b.compare(0, b.word(t), () if eq else None)
            assert not b.net.incoming
            for x in range(1 << b.net.n):
                total, answer = b.expected(x)
                want = t < total or (t == total and eq and answer)
                assert (b.net.val[w] >> x & 1) == want
                count += 1
    print("signed comparisons on raw assignments", count)


def replacements():
    # Every feasible boundary within six positions, including q = 1.
    checks = saves = 0
    for q in range(1, 7):
        for D in range(1 << q):
            for dg in range(D+1):
                for delta in range(dg+1):
                    # Tightest case for the retained X and Y faces.
                    total = (D-dg) + (dg-delta)
                    assert total.bit_length() <= q
                    saves += total.bit_length() <= q-1
                    assert (total.bit_length() <= q-1) == (1+D-delta <= 1 << (q-1))
                    checks += 1
    print("replacement boundaries, sufficient for a saving", checks, saves)


def replay():
    plain = ballot(0)
    noisy = ballot(2, "masked", 5)
    one = ballot(1, nested=8)
    two = ballot(2, "chain")
    three = ballot(2)
    four = ballot(4, "chain")
    seven = ballot(3, nested=3)
    mixed = ballot(2, "shared", 2)
    assert [c.drops for c in (plain, noisy, one, two, three, four, seven)] == [0, 0, 1, 2, 3, 4, 7]
    tuples = [(plain, plain, plain), (plain, noisy, noisy), (plain, plain, one),
              (plain, one, mixed),
              (one, one, one), (noisy, two, one), (two, two, noisy),
              (two, three, one), (two, one, four), (mixed, one, seven),
              (three, two, three), (seven, seven, one), (four, four, four)]
    cases = words = off = largest = 0
    widths = set()
    seen = set()
    for template in tuples:
        for triple in permutations(template):
            if triple in seen:
                continue
            seen.add(triple)
            build = Build(triple)
            size, invalid, gates = build.check()
            words += size
            off += invalid
            cases += 1
            largest = max(largest, gates)
            widths.add(1+sum(c.drops for c in triple))
    assert {1, 2, 3, 4, 5, 7, 8, 9, 16} <= widths and off > 0
    print("run budgets tested", sorted(widths))
    print("compiled DAGs, inputs, inputs with a forcing pair, largest gate count",
          cases, words, off, largest)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    restrictions()
    replacements()
    signed_tests()
    replay()
