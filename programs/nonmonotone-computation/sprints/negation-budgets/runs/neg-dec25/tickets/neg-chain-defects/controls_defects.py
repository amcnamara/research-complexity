"""Finite structural controls for the hidden-block proof. Python standard library."""

import sys
from itertools import combinations, permutations, product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'neg-chain-bottom'))
from controls import Packed, combine  # noqa: E402


def every(c, vals):
    out = c.one
    for x in vals:
        out = c.both(out, x)
    return out


def some(c, vals):
    out = c.zero
    for x in vals:
        out = c.either(out, x)
    return out


def counts(c, permissions):
    table = [c.one]
    for a, b in permissions:
        table = [c.either(c.both(x, a), c.both(y, b))
                 for x, y in zip(table+[c.zero], [c.zero]+table)]
    return table


def match(c, mat):
    # Rows in order, column sets as bit masks.
    f = [c.one]
    for s in range(1, 1 << len(mat)):
        f.append(some(c, (c.both(f[s ^ (1 << j)], val)
                          for j, val in enumerate(mat[s.bit_count()-1]) if (s >> j) & 1)))
    return f[-1]


def colorings(n, t):
    # A small explicit finite test list. The proof bounds a different,
    # nonuniform covering list. No search for an optimal list.
    return sorted({tuple(chosen.index(i) if i in chosen else 0 for i in range(n))
                   for chosen in combinations(range(n), t)})


def representatives(c, perm, f, t):
    out = [[] for _ in range(t)]
    for i, (_, b) in enumerate(perm):
        ready = every(c, (a for j, (a, _) in enumerate(perm) if j != i and f[i] == f[j]))
        out[f[i]].append((i, c.both(b, ready)))
    return out


def extend(c, mat, left, right, b):
    lcounts, rcounts = counts(c, left), counts(c, right)
    terms = [c.both(x, y) for t, (x, y) in enumerate(zip(lcounts, rcounts))
             if t == 0 or t >= 2*b]
    for t in range(1, min(len(left), len(right), 2*b-1)+1):
        lf = [representatives(c, left, f, t) for f in colorings(len(left), t)]
        rg = [representatives(c, right, g, t) for g in colorings(len(right), t)]
        for rows, cols in product(lf, rg):
            colored = [[some(c, (c.both(mat[x][y], c.both(u, v))
                                 for x, u in X for y, v in Y))
                        for Y in cols] for X in rows]
            terms.append(match(c, colored))
    return some(c, terms)


def direct(c, mat, left, right):
    # Independent truth labels by enumerating actual partial injections.
    out = 0
    for t in range(min(len(left), len(right))+1):
        for rows in combinations(range(len(left)), t):
            for cols in permutations(range(len(right)), t):
                ok = c.one
                for i, j in zip(rows, cols):
                    ok &= mat[i][j]
                for i, (a, b) in enumerate(left):
                    ok &= b if i in rows else a
                for j, (a, b) in enumerate(right):
                    ok &= b if j in cols else a
                out |= ok
    return out


def local():
    # Side four, all four pairs of permissions at each of eight labels.
    n = 4
    c = Packed(4*n)
    groups = list(zip(c.inputs[::2], c.inputs[1::2]))
    for b in (1, 2):
        tested = 0
        for h in range(1 << (n*n)):
            mat = [[0 if (h >> (n*i+j)) & 1 else c.one for j in range(n)] for i in range(n)]
            if any(row.count(0) > b for row in mat + list(zip(*mat))):
                continue
            assert extend(c, mat, groups[:n], groups[n:], b) == direct(c, mat, groups[:n], groups[n:])
            tested += 1
        print('boundary b', b, 'internal matrices', tested, 'joint cases', tested << (4*n))


def nullity(n, edges):
    label = list(range(2*n))
    total = 0
    for i, j in edges:
        u, v = label[i], label[n+j]
        if u == v:
            total += 1
        else:
            label = [v if t == u else t for t in label]
    return total


def at_least(c, signals, k):
    v = [c.one] + [c.zero]*k
    for s in signals:
        v = [c.one] + [c.either(v[j+1], c.both(s, v[j])) for j in range(k)]
    return v[-1]


def marks(c, mat, p, d):
    mark = [some(c, (at_least(c, (c.both(u, v) for u, v in zip(row, other)), d+2)
                     for j, other in enumerate(mat) if i != j))
            for i, row in enumerate(mat)]
    neg = [at_least(c, mark[:i]+mark[i+1:], p) for i in range(len(mat))]
    return mark, neg


def pack(n, samples):
    c = Packed(0)
    c.one = (1 << len(samples))-1
    cols = [sum(1 << i for i, (edges, _, _) in enumerate(samples) if (u, v) in edges)
            for u, v in product(range(n), repeat=2)]
    mat = [cols[i:i+n] for i in range(0, n*n, n)]
    return c, mat


def four_cycles(c, mat):
    n = len(mat)
    out = [[0]*n for _ in range(n)]
    for (i, j), (u, v) in product(combinations(range(n), 2), repeat=2):
        cycle = [(i, u), (i, v), (j, u), (j, v)]
        on = every(c, (mat[a][b] for a, b in cycle))
        for a, b in cycle:
            out[a][b] = c.either(out[a][b], on)
    return out


def attachments(s, cap):
    n = 2*s
    w, a, b = n-1, s-1, s-2
    full = set(product(range(s), repeat=2))
    holes = [set(), {(a, a)}, {(b, b)}, {(a, b)},
             {(i, i) for i in range(s)}, {(i, (i+1) % s) for i in range(s)}]
    slots = [(w, w), (w, a), (w, b), (a, w), (b, w)]
    cases, types = [], set()
    for h, t, word in product(holes, (1, 2, 3, s), range(1 << len(slots))):
        edges = full - h
        for j in range(s-t):
            edges.update([(j, s+j), (s+j, j)])
        edges.update((j, j) for j in range(n-t, n-1))
        edges.update(e for k, e in enumerate(slots) if (word >> k) & 1)
        excess = nullity(n, edges) - nullity(n, full-h)
        if excess > cap:
            continue
        types.add((len(h), excess))
        # Shift labels independently except for the last row and column.
        # Every cycle after contraction meets one of these two vertices.
        i = len(cases)
        row = [(j+i) % w for j in range(w)] + [w]
        col = [(j+i//w) % w for j in range(w)] + [w]
        cases.append(({(row[x], col[y]) for x, y in edges}, set(row[:s]), set(col[:s])))
    assert {x for _, x in types} == set(range(cap+1))
    return cases


def prepare(n, s, cap, samples):
    c, mat = pack(n, samples)
    cycles = four_cycles(c, mat)
    pos, neg = [], []
    for shore in range(2):
        tab = list(zip(*cycles)) if shore else cycles
        marked, other = marks(c, tab, s, cap)
        truth = [sum(1 << j for j, trial in enumerate(samples) if v in trial[shore+1])
                 for v in range(n)]
        assert marked == truth and other == [c.one ^ x for x in truth]
        pos.extend(marked)
        neg.extend(other)
    base = []
    for i, j in product(range(n), repeat=2):
        internal = pos[i] & pos[n+j]
        assert (mat[i][j] & internal) == (cycles[i][j] & internal)
        base.append((c.one, c.both(mat[i][j], c.either(neg[i], neg[n+j]))))
    return c, mat, pos, neg, base


def step(c, mat, pos, neg, dom):
    # Share the two ways of satisfying each marked endpoint across all
    # clamps there. An inactive (unmarked) group is always external.
    n = len(mat)
    groups = [[i*n+j for j in range(n)] for i in range(n)]
    groups += [[i*n+j for i in range(n)] for j in range(n)]
    perms, omitted, guards = [], [], []

    def merge(a, b):
        return combine(c, a, b, False)

    for v, ids in enumerate(groups):
        pref = [(c.one, c.zero)]
        for i in ids:
            pref.append(merge(pref[-1], dom[i]))
        zero, one = pref[-1]
        perms.append((c.either(neg[v], one), c.both(pos[v], zero)))
        guards.append(c.either(pos[v], one))
        suffix = c.one, c.zero
        others = {}
        for k in reversed(range(n)):
            i = ids[k]
            others[i] = merge(pref[k], suffix)
            suffix = merge(dom[i], suffix)
        omitted.append(others)
    guards.append(extend(c, mat, perms[:n], perms[n:], 1))
    guards.extend(c.either(x, y) for x, y in dom)
    out = list(dom)
    for v, ids in enumerate(groups):
        def force(pair):
            local = perms[:v]+[pair]+perms[v+1:]
            return extend(c, mat, local[:n], local[n:], 1)
        # External usage means the group needs exactly one. At an
        # unmarked vertex the ordinary exactly-one test applies.
        external = c.either(neg[v], c.both(pos[v], force((c.one, c.zero))))
        internal = c.both(pos[v], force((c.zero, c.one)))
        for i in ids:
            z, o = omitted[v][i]
            free0 = c.either(c.both(o, external), c.both(z, internal))
            out[i] = c.both(out[i][0], free0), c.both(out[i][1], c.both(z, external))
    return out, every(c, guards)


def settle(c, mat, pos, neg, dom):
    # Truth-table shortcut only. The circuit proof unrolls 2N rounds
    # and then a guard. Equal whole layers make later rounds redundant.
    for rounds in range(1, 2*len(dom)+2):
        nxt, guard = step(c, mat, pos, neg, dom)
        if nxt == dom:
            return nxt, guard, rounds
        dom = nxt
    raise AssertionError('not stable')


def replay(n, s, cap, samples, masks):
    c, mat, pos, neg, dom = prepare(n, s, cap, samples)
    truth = match(c, mat)
    base, bare, rounds = settle(c, mat, pos, neg, dom)
    out = bare
    for i in masks:
        success = c.zero
        for rhs in range(2):
            changed = base.copy()
            # A single-position parity check with fixed right side
            # is exactly a clamp at that position.
            z, o = base[i]
            changed[i] = (0, o) if rhs else (z, 0)
            _, guard, used = settle(c, mat, pos, neg, changed)
            rounds = max(used, rounds)
            success = c.either(success, guard)
        out = c.both(out, success)
    assert out == truth
    print('replay', n, 'samples', len(samples), 'yes', truth.bit_count(),
          'bare false positives', (truth ^ bare).bit_count(), 'max layers', rounds)
    return bare


def whole():
    for s, cap in [(4, 0), (5, 1)]:
        n = 2*s
        masks = [i for i in range(n*n) if n-1 in divmod(i, n)] if cap else []
        replay(n, s, cap, attachments(s, cap), masks)
    # An imbalanced pair outside the hidden block. Its two components
    # have nullity two apiece. One mask suffices for this particular case.
    n, s = 16, 8
    inside = set(range(s))
    edges = set(product(inside, repeat=2)) - {(0, 0)}
    edges.update(product(range(8, 10), range(8, 11)))
    edges.update(product(range(10, 13), range(11, 13)))
    edges.update((i, i) for i in range(13, 16))
    assert nullity(n, edges) == (s-1)**2-1+4
    assert replay(n, s, 4, [(edges, inside, inside)], [8*n+8]) == 1


if __name__ == '__main__':
    local()
    whole()
