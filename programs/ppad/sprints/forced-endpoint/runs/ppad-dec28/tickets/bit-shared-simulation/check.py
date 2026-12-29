"""Finite checks of the return-mask identities on fixed synthetic examples."""
from functools import cache
from itertools import product
import sys
from fractions import Fraction
from math import comb


def bits(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length() - 1
        mask -= low


class TinyDAG:
    """Truth tables stored as bitsets, one bit per complete input."""

    def __init__(self, n):
        self.n = n
        self.all = (1 << (1 << n)) - 1
        self.nodes, self.values, self.support, self.work = [], [], [], []
        self.cols = [sum(1 << x for x in range(1 << n) if x >> i & 1)
                     for i in range(n)]
        self.neg = [self.add("test", self.all ^ col) for col in self.cols]
        self.pos = [self.add("test", col) for col in self.cols]

    def add(self, op, *args):
        if op == "test":
            value, = args
            children, work = (), 1
        elif op == "and":
            left, right = children = args
            value = self.values[left] & self.values[right]
            work = 1 + self.work[left] + self.work[right]
        else:
            assert op == "or"
            children, value = args, 0
            for g in args:
                value |= self.values[g]
            work = 1 + max(self.work[g] for g in args)
        support = sum(1 << i for i in range(self.n)
                      if (value ^ (value << (1 << i))) & self.cols[i])
        self.nodes.append((op, children))
        self.values.append(value)
        self.support.append(support)
        self.work.append(work)
        return len(self.nodes) - 1

    def both(self, *gates):
        g, *other = gates
        for nxt in other:
            g = self.add("and", g, nxt)
        return g

    def either(self, *gates):
        return self.add("or", *gates)

    def check(self, root, b, expect_h, reversed_at=None, factor=None, watch=(), probe=None):
        dep = self.support
        initial = dep[root]
        eligible = set()
        h = 0
        for g, (op, args) in enumerate(self.nodes):
            if op == "and":
                u, v = args
                h = max(h, (dep[u] & dep[v]).bit_count())
                if min(dep[u].bit_count(), dep[v].bit_count()) > b:
                    eligible.add(g)
        assert h == expect_h and b >= max(h, 1)
        states, stacks, decisions = set(), set(), set()
        duration, visits_at_ones = {}, {}
        depth = []
        for _, args in self.nodes:
            depth.append(max((depth[j]+1 for j in args), default=0))
        if factor is not None:
            assert factor >= 2 and initial.bit_count() > b
            ratio = Fraction(initial.bit_count()-h, b+1-h)
            q = 0
            while factor ** (q+1) <= ratio:
                q += 1
            limit = ratio*sum(Fraction(comb(depth[root]+1, i+1), factor**i)
                              for i in range(q+1))

        control = [0, 0]  # Decision tree internal vertices and OR arcs.

        def order(g, mask):
            return sorted(self.nodes[g][1], key=lambda u: (mask & dep[u]).bit_count())

        def replay(stack):
            mask, jobs = initial, []
            # Gate numbers increase from children to parents.
            for g, right in sorted(stack, reverse=True):
                u, v = order(g, mask)
                child = mask & dep[u]
                extra = factor is not None and (
                    factor*(child.bit_count()-h) >= mask.bit_count()-h)
                if right:
                    assert extra
                    mask &= dep[v]
                else:
                    jobs.append((v, mask & dep[v] if extra else mask))
                    mask = child
                assert mask.bit_count() > b
            return mask, jobs

        @cache
        def table(g, mask):
            scope = mask & dep[g]
            assert scope.bit_count() <= b
            value, row = 0, scope
            while True:
                block = self.all
                for i in bits(scope):
                    block &= self.cols[i] if row >> i & 1 else self.all ^ self.cols[i]
                if self.values[g] >> row & 1:
                    value |= block
                if row == 0:
                    return value
                row = (row - 1) & scope

        @cache
        def visit(g, stack):
            addresses = {parent for parent, _ in stack}
            assert len(addresses) == len(stack) and addresses <= eligible
            assert all(parent > g for parent in addresses)
            states.add((g, stack))
            stacks.add(stack)
            mask, jobs = replay(stack)
            weight = self.work[g] + sum(self.work[j] for j, _ in jobs)
            depth = len(stack)
            if depth and factor is None:
                assert ((b + 1 - h) << depth) <= initial.bit_count() - h
                assert ((mask.bit_count() - h) << depth) <= initial.bit_count() - h
            if factor is not None:
                assert (mask.bit_count()-h)*factor**depth <= (
                    initial.bit_count()-h)*(factor-1)**depth
            duration[g, stack] = 1
            next_ok = []

            def move(nxt, new_stack, expected_mask, pending):
                here, todo = replay(new_stack)
                assert (here, todo) == (expected_mask, pending)
                assert self.work[nxt] + sum(self.work[j] for j, _ in todo) < weight
                answer = visit(nxt, new_stack)
                if watch and answer >> ((1 << self.n)-1):
                    next_ok.append(visits_at_ones[nxt, new_stack])
                duration[g, stack] = max(duration[g, stack], 1+duration[nxt, new_stack])
                return answer

            def direct(j):
                control[0] += (1 << (mask & dep[j]).bit_count()) - 1
                return table(j, mask)

            op, args = self.nodes[g]
            if (mask & dep[g]).bit_count() <= b:
                result = direct(g)
                if jobs:
                    nxt, caller = jobs[-1]
                    saved = min(parent for parent, right in stack if not right)
                    earlier = frozenset(e for e in stack if e[0] > saved)
                    old, _ = replay(earlier)
                    first, _ = order(saved, old)
                    if factor and factor*((old & dep[first]).bit_count()-h) >= old.bit_count()-h:
                        earlier |= {(saved, True)}
                    result &= move(nxt, earlier, caller, jobs[:-1])
            elif op == "or":
                result = 0
                control[1] += len(args)
                for j in args:
                    result |= move(j, stack, mask, jobs)
            else:
                assert op == "and"
                u, v = order(g, mask)
                decisions.add((g, mask, u))
                smaller = mask & dep[u]
                if smaller.bit_count() <= b:
                    result = direct(u) & move(v, stack, mask, jobs)
                else:
                    shrink = factor and factor*(smaller.bit_count()-h) >= mask.bit_count()-h
                    after = (mask & dep[v]) if shrink else mask
                    result = move(u, stack | {(g, False)}, smaller, jobs + [(v, after)])
            if watch and result >> ((1 << self.n)-1):
                assert len(next_ok) <= 1
                visits_at_ones[g, stack] = int(g in watch) + sum(next_ok)
            # Compare the composed control flow with the independent job values.
            for x in range(1 << self.n):
                expected = all(self.values[j] >> (x & m) & 1
                               for j, m in [(g, mask)] + jobs)
                assert bool(result >> x & 1) == expected
            return result

        assert visit(root, frozenset()) == self.values[root]
        if reversed_at is not None:
            assert len({u for g, _, u in decisions if g == reversed_at}) == 2
        k = max(map(len, stacks))
        marks = 2 if factor else 1
        assert len(stacks) <= sum(marks**i * comb(len(eligible), i) for i in range(k + 1))
        if probe is not None:
            assert duration[root, frozenset()] <= limit
            point, masks = probe
            actual = {replay(st)[0] & dep[point] for g, st in states if g == point}
            assert masks == actual
            return len(actual)
        if watch:
            if factor:
                assert duration[root, frozenset()] <= limit
                assert len(states) <= len(self.nodes)
            return visits_at_ones[root, frozenset()], len(states)
        if factor:
            visits = duration[root, frozenset()]
            assert visits <= limit
            count_right = sum(any(r for _, r in stack) for stack in stacks)
            assert bool(count_right) == (h == 0 or factor >= 3)
            print("h factor stacks with-right max-visits limit:",
                  h, factor, len(stacks), count_right, visits, int(limit))
            return
        assert len(states) <= len(self.nodes) * len(stacks)
        print("n h b states stacks max-pending tree-tests or-arcs:",
              self.n, h, b, len(states), len(stacks), k, *control)


def nested_calls():
    # At one shared AND the smaller child changes with the reconstructed mask.
    for h in (0, 1):
        dag = TinyDAG(10)
        base = dag.both(dag.both(*dag.neg[:3]), dag.both(*dag.neg[3:6]))
        choices = []
        for drop in (0, 3):
            other = [dag.neg[i] for i in range(6) if i != drop]
            revived = dag.either(base, dag.both(dag.pos[drop], *other))
            assert dag.support[revived] == 63 ^ (1 << drop)
            second = dag.both(dag.neg[drop], *dag.neg[6:], *other[:h])
            choices.append(dag.both(revived, second))
        root = dag.either(*choices)
        assert dag.values[root] == 1
        dag.check(root, 1, h, base)
        dag.check(root, 2, h, base)
        dag.check(root, 5, h)
        for f in (2, 3, 16):
            dag.check(root, 1, h, base, factor=f)


def projection_control():
    k = 5
    dag = TinyDAG(2 * k)
    x, nx = dag.pos[:k], dag.neg[:k]
    t, nt = dag.pos[k:], dag.neg[k:]
    clauses = [dag.either(nx[i], nt[i]) for i in range(k)]
    suffix, prefix = [nx[-1]], [clauses[0]]
    for i in range(1, k):
        suffix.insert(0, dag.both(nx[-i-1], suffix[0]))
        prefix.append(dag.both(prefix[-1], clauses[i]))
    base = p = suffix[0]
    for i in range(k):
        z = dag.both(*([prefix[i-1]] if i else []),
                     *([suffix[i+1]] if i+1 < k else []))
        q = dag.either(p, dag.both(x[i], z))
        assert dag.values[q] == dag.values[z]
        p = dag.either(dag.both(t[i], p), dag.both(nt[i], q))
    assert dag.values[p] == dag.values[prefix[-1]]
    dag.check(p, 1, 0)
    seen = set()

    @cache
    def descend(g, mask):
        value = sum(((dag.values[g] >> (word & mask)) & 1) << word
                    for word in range(1 << dag.n))
        if g == base:
            seen.add(value)
        effective = sum(1 << i for i in range(dag.n)
                        if (value ^ (value << (1 << i))) & dag.cols[i])
        for child in dag.nodes[g][1]:
            descend(child, effective)
    descend(p, dag.support[p])
    assert len(seen) == 1 << k
    print("projected functions at base:", len(seen))


def guards():
    dag = TinyDAG(8)
    left = dag.both(*dag.pos[:3])
    # Depending on a shared site forces extra dependencies out of the AND.
    hidden = dag.both(left, dag.either(dag.pos[0], dag.both(*dag.pos[3:6])))
    assert dag.support[hidden] == dag.support[left]
    other = dag.both(*dag.neg[3:])
    root = dag.both(hidden, other)
    dag.check(root, 1, 1)
    for sign in (dag.pos[1], dag.neg[1]):
        top = dag.both(left, dag.both(dag.pos[0], sign, dag.pos[6]))
        dag.check(top, 2, 2)


def word_returns():
    for k in range(2, 5):
        q = (1 << k) - 1
        m = k + 1
        for _ in range(k):
            assert k < m and m + k < m + k + 1
            m = 2 * (m + k) + 1
        assert m == (3*k + 2) * (1 << k) - (2*k + 1)
        reached = set()
        for word in product(range(1, q+1), repeat=k):
            pending = frozenset(enumerate(word, 1))
            assert len(pending) == k
            # Each continuation asks for one distinct tuple on the V side.
            reached.add(tuple(a for _, a in sorted(pending)))
        assert len(reached) == q ** k
        print("levels, sites, distinct V tuples:", k, m, len(reached))


def repeated_calls():
    for j in (1, 2):
        n = 3*(1 << j)-1
        dag = TinyDAG(n)
        bases = set()

        def build(lo, size):
            if size == 2:
                g = dag.both(*dag.pos[lo:lo+2])
                bases.add(g)
                return g
            m = size//2
            a = dag.both(build(lo, m), dag.pos[lo+2*m])
            b = build(lo+m, m)
            neg_b = dag.either(*dag.neg[lo+m:lo+2*m])
            f = a
            for _ in range(n):
                f = dag.either(dag.both(b, f), dag.both(neg_b, f))
                assert dag.values[f] == dag.values[a]
            return dag.both(b, f)
        root = build(0, n)
        assert dag.values[root] == 1 << ((1 << n)-1)
        slow, old_states = dag.check(root, 1, 0, watch=bases)
        fast, new_states = dag.check(root, 1, 0, factor=3, watch=bases)
        assert slow == (n+2)**j and fast == 2**j
        print("sites, base visits and physical states (basic, two-mark):",
              n, slow, fast, old_states, new_states)


def threshold_control():
    # Second part in isolation. Entry to this part always uses its own mask.
    p = 2
    n = 3*p+3
    dag = TinyDAG(n)
    core = dag.both(*dag.neg[3*p:])
    cur = base = dag.both(core, *dag.neg[:p])
    clauses = []
    for i in range(p):
        u, v = p+i, 2*p+i
        t = dag.both(dag.pos[u], dag.pos[v])
        nt = dag.either(dag.neg[u], dag.neg[v])
        z = dag.both(core, *clauses, *dag.neg[i+1:p])
        q = dag.either(cur, dag.both(dag.pos[i], z))
        assert dag.values[q] == dag.values[z]
        cur = dag.either(dag.both(t, cur), dag.both(nt, q))
        clauses.append(dag.either(nt, dag.neg[i]))
    assert dag.values[cur] == dag.values[dag.both(core, *clauses)]
    scope = dag.support[core]
    masks = {scope | j for j in range(1 << p)}
    count = dag.check(cur, 1, 0, factor=8, probe=(base, masks))
    assert len({sum(1 << x for x in range(1 << n) if (x & mask) == 0)
                for mask in masks}) == count
    print("distinct base masks and remaining functions:", count)


def printed_tests():
    blocks = 3
    n = 8 * blocks
    m = 5*n - 1
    width = (m - 1).bit_length()
    record = 2*width + 4
    length = 2*m*record
    # Actual offsets of the varying positions. Constant fields are omitted.
    index = lambda site: site + 3  # zero-based site number
    data = lambda site: record*index(site) + 2*width + 1
    colour = (2*width, 2*width+1, m*record + 2*width+2)
    name = lambda r, j: (m+3+n+r)*record + j*width
    def encode(order):
        positions, edges = {}, []
        for path in [list(range(n)), order]:
            assert sorted(path) == list(range(n))
            assert all(i % 2 == v % 2 for i, v in enumerate(path))
            for p, q in zip(path, path[1:]):
                r = len(edges)
                edges.append((p, q))
                for j, site in enumerate(sorted((p, q))):
                    for k, bit in enumerate(format(index(site), f"0{width}b")):
                        positions[name(r, j)+k] = int(bit)
        return positions, edges

    def from_names(row):
        for r in range(2*(n-1)):
            for j in range(2):
                addr = 0
                for offset in range(width):
                    addr = 2*addr + row[name(r, j)+offset]
                if not (3 <= addr < 3+n and row[data(addr-3)]):
                    break
            else:
                return row[colour[0]]
        return row[colour[1]]

    def payload(sites):
        # (x0 OR x2) AND (x0 OR x4) uses one common odd-numbered site.
        return int((0 in sites or 2 in sites) and (0 in sites or 4 in sites))

    words = list(product((0, 1), repeat=blocks))
    tested, extra, mixed = 0, 0, 0
    seen = set()
    for Y in words:
        order = [8*r+i for r, y in enumerate(Y)
                 for i in (0, 1+2*y, 2, 5, 4, 3-2*y, 6, 7)]
        wiring, edges = encode(order)
        for r, y in enumerate(Y):
            field = name(n-1+8*r, 1)
            shift = (index(8*r+1) ^ index(8*r+3)).bit_length() - 1
            assert (wiring[field+width-1-shift] ^
                    ((index(8*r+1) >> shift) & 1)) == y
        for X, empty in product(words, [False, True]):
            sites = ({i*2 for i, bit in enumerate(X) if bit} if empty else
                     {8*i+v for i, x in enumerate(X) for v in (6, 1+2*x)})
            data_bits = {data(i): int(i in sites) for i in range(n)}
            independent = all({u, v} - sites for u, v in edges)
            assert independent == (empty or X == Y)
            for a, b, c in product((0, 1), repeat=3):
                row = {**wiring, **data_bits, **dict(zip(colour, (a, b, c)))}
                assert len(row) == 4*(n-1)*width+n+3
                assert min(row) >= 0 and max(row) < length
                base = from_names(row)
                assert base == (b if independent else a)
                marker = a != c and not any(i % 2 for i in sites)
                value = ((marker and payload(sites)) or
                         (a == c and base) or
                         any(i % 2 and base for i in sites))
                if independent and a != c:
                    mixed += 1
                    if marker:
                        assert value == payload(sites)
                        seen.add(value)
                else:
                    assert value == base
                if empty:
                    extra += 1
                else:
                    tested += 1
                    if a == c != b:
                        assert (value ^ a) == (X == Y)
    assert seen == {0, 1}
    print("print length, gadget rows, odd-only rows, mixed rows:",
          length, tested, extra, mixed)



def sensitive_names():
    # One-based site labels. Record offsets and varying name bits are physical.
    for n in (72, 96, 120, 144, 264, 528, 1032):
        m, t = 5*n-1, n//16
        width = (m-1).bit_length()
        stride = 2*width+4
        length = 2*m*stride
        d = (n//16).bit_length()-1
        count = 1 << d
        aligned = 2*count*((n+2)//(2*count)-1)
        h = [8*t+4*j+1 for j in range(count)]
        c = [aligned+2*j-2 for j in range(count)]
        assert h[-1]+3 < c[0] < c[-1] <= n
        canonical = list(range(1, n+1))
        # Use the all-zero equality word for the prefix.
        order = [8*r+i for r in range(t) for i in (1,2,3,6,5,4,7,8)]
        order.extend(canonical[8*t:])
        occupied = {8*r+i for r in range(t) for i in (2,7)}
        for j in range(count):
            order[h[j]], order[c[j]-1] = order[c[j]-1], order[h[j]]
            occupied.add(c[j] if j.bit_count() % 2 else h[j])
        assert not any(u in occupied and v in occupied
                       for u, v in zip(canonical, canonical[1:]))

        def print_order(path):
            assert sorted(path) == canonical
            assert all((site-index) % 2 == 1 for index, site in enumerate(path))
            names = {}
            ok = True
            for edge, (u, v) in enumerate(zip(path, path[1:])):
                ok &= u not in occupied or v not in occupied
                row = m+3+n+(n-1)+edge
                for field, site in enumerate(sorted((u, v))):
                    addr = row*stride+field*width
                    assert addr+width <= length
                    names[addr] = site+2
            return names, ok

        ref, ok = print_order(order)
        assert ok
        charged, single = set(), set()
        for j in range(count):
            for i in range(d):
                other = j ^ (1 << i)
                if j >= other:
                    continue
                alt = order.copy()
                alt[h[j]], alt[h[other]] = alt[h[other]], alt[h[j]]
                changed, ok = print_order(alt)
                assert not ok
                touched = set()
                for addr in changed:
                    diff = changed[addr] ^ ref[addr]
                    if diff:
                        assert diff == 1 << (i+1)
                        assert addr % stride == width
                        touched.add(addr+width-2-i)
                assert len(touched) == 4 and not (charged & touched)
                charged.update(touched)
                empty = j if c[j] not in occupied else other
                row = m+3+n+(n-1)+h[empty]-1
                start = row*stride
                left = ref[start]-2
                right = (ref[start+width] ^ (1 << (i+1)))-2
                assert left < right and {left, right} <= occupied
                single.add(start+2*width-2-i)
        assert len(charged) == 2*d*count and len(single) == d*count//2
        assert single <= charged
        print("n width L unordered swaps changed bits:", n, width, count,
              len(single), len(charged))


if __name__ == "__main__":
    # The slow traversal follows hundreds of successive jobs even at n=11.
    sys.setrecursionlimit(6000)
    nested_calls()
    projection_control()
    guards()
    word_returns()
    repeated_calls()
    threshold_control()
    printed_tests()
    sensitive_names()
