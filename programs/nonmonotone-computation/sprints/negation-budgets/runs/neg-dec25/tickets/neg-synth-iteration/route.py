"""Finite controls for path.md. No matching or hardness input is used."""
from collections import defaultdict
from itertools import product


def syntax(rules, check_depth=True):
    # Two inputs, one, zero. Two gates with at least one level-2 wire.
    # Build all proof occurrences by recording indices in the child lists.
    depth = [0]*4
    truth = [10, 12, 15, 0]  # bitmaps on the four words
    for op, a, b in rules:
        depth.append(1+max(depth[a], depth[b]))
        truth.append(truth[a] & truth[b] if op == '&' else truth[a] | truth[b])
    gates = {}
    rows = defaultdict(lambda: defaultdict(set))

    def leaf(g, label, need):
        gates[g] = [(label, need, ())]

    def either(g, x, y, label=lambda _, z: z):
        gates[g] = [(label(bit, tag), req, ((bit, q, i),))
                    for bit, q in enumerate((x, y))
                    for i, (tag, req, _) in enumerate(gates[q])]

    def both(g, x, y, label):
        gates[g] = [(label(t, u), a | b, ((0, x, i), (1, y, j)))
                    for i, (t, a, _) in enumerate(gates[x])
                    for j, (u, b, _) in enumerate(gates[y])]

    def reach(g, tag):
        return sum(1 << w for w in range(4)
                   if any(t == tag and need & w == need for t, need, _ in gates[g]))

    def visit(g, idx, context):
        # Only contexts with a 1 somewhere can distinguish rows.
        # Keep the position, parent and the entire proof at the sibling.
        rows[g][idx].add(context)
        for bit, child, i in gates[g][idx][2]:
            siblings = tuple(item for item in gates[g][idx][2] if item[0] != bit)
            visit(child, i, (context, g, bit, siblings))

    leaf('x', 0, 1)
    leaf('y', 1, 2)
    leaf('one', 2, 0)
    either('xy', 'x', 'y')
    either('U0', 'xy', 'one')
    either('bit', 'one', 'one', lambda bit, _: bit)
    both('two', 'bit', 'bit', lambda x, y: 2*x+y)
    both('id', 'two', 'bit', lambda x, y: 2*x+y)
    assert len(truth) == 6 and max(depth) == 2
    assert {tag for tag, _, _ in gates['id']} == set(range(8))
    early = 0
    for level in range(3):
        if level:
            def declare(tag, children):
                if not 4 <= tag < len(truth) or (check_depth and depth[tag] > level):
                    return None
                op, a, b = rules[tag-4]
                permitted = [(a, b)] if op == '&' else [(a, a), (b, b)]
                return tag if children in permitted else None

            prev = 'U'+str(level-1)
            both('pair'+str(level), prev, prev, lambda a, b: (a, b))
            both('act'+str(level), 'id', 'pair'+str(level), declare)
            either('U'+str(level), 'U0', 'act'+str(level))
        for tag, value in enumerate(truth):
            seen = reach('U'+str(level), tag)
            if depth[tag] <= level:
                assert seen == value
            else:
                assert seen & ~value == 0
                early += seen.bit_count()
    if check_depth:
        assert not early
    for i, (tag, _, _) in enumerate(gates['U2']):
        if tag == len(truth)-1:
            visit('U2', i, ())
    peak = 0
    for g, contexts in rows.items():
        signatures = set()
        per_label = {}
        for i, cs in contexts.items():
            sig = frozenset(cs)
            signatures.add(sig)
            tag = gates[g][i][0]
            assert per_label.setdefault(tag, sig) == sig
        # A declared wire or useful pair determines every nonempty row.
        for i, (tag, _, _) in enumerate(gates[g]):
            if tag in per_label:
                assert per_label[tag] == contexts.get(i, set())
        bound = 2*len(rules) if g.startswith('pair') else 2*len(truth)
        assert len(signatures) <= bound
        peak = max(peak, len(signatures))
    return len(gates['U2']), peak, early


def nested():
    checks = 0
    for h, width in product(range(1, 6), range(1, 5)):
        for m in range(2, (1 << h)*width):
            for weight in range(m+1):
                flags = []
                for j in range(h+1):
                    r = width << j
                    active = [1]
                    prefix = []
                    for t in range(h-j):
                        delta = r << (h-j-t-1)
                        flag = any(v and weight >= (2*i+1)*delta
                                   for i, v in enumerate(active))
                        prefix.append(not flag)
                        active = [int(v and b) for v in active for b in [not flag, flag]]
                    assert sum(active) == 1 and active[weight//r]
                    if j:
                        assert flags[:-1] == prefix
                        checks += 1
                    flags = prefix
    return checks


def sizes(L):
    # Evaluate the full rectangular size for the upper envelope V=2M.
    # Omit the two free constants when converting (3) to offset size.
    N = 1 << L
    p = L.bit_length()-1
    K = 1 << p
    D = L//(8*(p+1))
    copies = 6*(K-1)+1
    M = ((K*K*D-1)//copies)*copies
    V = 2*M
    old = None
    bits = []
    for j in range(p+1):
        h = 2*p-j
        B = 1 << h
        leaves = M**(D << j)
        inner = (leaves-1)//(M-1)
        tree = leaves*(2*M*M+1) + inner*(2*M*M+4*V**3+6*V**2+V+2)
        size = N+2+B*tree+2*M*M+4*(B-1)+h+2*B+N-M
        scale = N+B*leaves*M*M
        assert scale <= size <= 128*scale
        if old is not None:
            assert old <= size <= old*old
        if j < 2:
            assert size <= 3*N+2
        bits.append(size.bit_length())
        old = size
    return bits


if __name__ == '__main__':
    count = peak = proofs = 0
    for op, sign, a, b in product('&|', '&|', range(4), range(5)):
        total, nrows, _ = syntax([(op, 0, a), (sign, 4, b)])
        peak = max(peak, nrows)
        proofs += total
        count += 1
    print('circuits, root proofs, peak nonempty rows', count, proofs, peak)
    early = syntax([('&', 1, 1), ('|', 4, 0)], check_depth=False)[2]
    assert early == 2
    print('premature declarations on x OR (y AND y) without depth test', early)
    print('adjacent prefix checks', nested())
    for length in [1024, 1536, 2047, 2048]:
        print(length, 'offset size in bits', sizes(length))
