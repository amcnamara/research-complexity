"""Truth-table and wiring checks for the swap controls. No circuit minimization."""
from itertools import combinations, product


def words(n):
    return product((0, 1), repeat=n)


def gate_masks():
    # D(v, x, y) has the marker slice A and the kill bit y.
    cases = changes = 0
    for marker in range(1, 16):
        for high in range(16):
            def payload(v, x, y):
                return (not y) and (((high if v else marker) >> x) & 1)

            different = set()
            for (a, b, u, t, z, y), x in product(words(6), range(4)):
                r = payload(u & t, x, y)
                q = t | z
                p = r & q
                majority = (a & b) | ((a | b) & p)
                edited = (a & p) | (b & (a | r))
                xor = (a ^ b) & p
                safe = payload(u & t, x, y | (a & b))
                assert xor == ((a | b) & q & safe)
                other = safe & (b | (a & q))
                assert other == (r & (1 - (a & b)) & (b | (a & q)))
                assert other == ((a ^ b) & r & (q | b))
                assert (majority ^ edited) == (xor ^ other)
                if xor != other:
                    assert (xor, other, majority, edited) == (0, 1, 0, 1)
                    different.add((a, b, u, t, z, y, x))
                cases += 1
            expected = {(0, 1, u, 0, 0, 0, x)
                        for u in range(2) for x in range(4) if (marker >> x) & 1}
            assert different == expected
            changes += len(different)
    print(f"masked entries {cases}, first-end changes {changes}")


def parity_path():
    # r = (w,y,u,x1,x2,x3,x4). Use the odd address parity class.
    target = (0, 0, 0, 1, 1, 1, 1)
    endpoints = set()
    marker = (1, 1, 0)
    pool = [p for p in words(3) if sum(p) % 2 == 0]
    assert marker in pool and (1, 0, 1) in pool
    address = list(words(12))
    index = {x: i for i, x in enumerate(address)}
    perm = [index[a, c, b, e, d, *r] for a, b, c, d, e, *r in address]
    edits = {index[0, 1, 1, 1, 0, *target], index[0, 1, 1, 0, 1, *target]}
    assert all(sum(address[i]) == 7 for i in edits)
    supports = [set(p for bit, p in zip(mask, pool) if bit)
                for mask in words(len(pool))]

    def low(a, b, c, d, e, r, support):
        if tuple(r) != target:
            return 0
        return int((c, d, e) in support) if a != b else a & (1-c) & e & (1-d)

    def read(support):
        return [r[1] if r[0] else low(a, b, c, d, e, r, support)
                for a, b, c, d, e, *r in address]

    initial = [read(s) for s in supports]
    for i, support in enumerate(supports):
        changed = {j for j, (p, q) in enumerate(zip(initial[0], initial[i])) if p != q}
        assert changed == {index[a, 1-a, *p, *target]
                           for a in range(2) for p in support}
        assert all(sum(address[j]) % 2 == 1 for j in changed)
    fixed = initial[supports.index({marker})]
    low_rows = [j for j, x in enumerate(address) if not x[5]]
    high_rows = [j for j, x in enumerate(address) if x[5]]
    assert {i for i in range(len(fixed)) if fixed[i] != fixed[perm[i]]} == edits
    # Each map takes a new address to the old address feeding it.
    maps = {}
    for k in range(6):
        out = []
        for x in address:
            w, y, u = x[5:8]
            dest = list(x)
            if k == 0:
                dest[6] = y | u
            elif k == 5:
                dest[7] = u | w
            else:
                dest[7] = u & x[7+k]
            out.append(index[tuple(dest)])
        assert all(out[perm[i]] == perm[out[i]] for i in range(len(out)))
        assert all(all(f[out[i]] == f[i] for i in low_rows) for f in initial)
        assert all(address[out[i]][5] for i in high_rows)
        maps[k] = out

    # The unequal-arm test takes the even address class instead.  A
    # transposition of c and d fixes e, a, b and the reserved coordinates.
    swap_cd = [index[a, b, d, c, e, *r] for a, b, c, d, e, *r in address]
    p, q, ell = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    special = {p, q, ell}
    marks = {p, ell}
    unequal_pool = [p for p in words(3) if sum(p) % 2 == 1]
    moves = {index[0, 1, *x, *target] for x in (p, q)}
    switches = {index[0, 1, *x, *target] for x in marks}

    def variant(support, arm):
        first = support ^ marks if arm else support
        values = []
        for a, b, c, d, e, *r in address:
            if a == b:
                values.append(0)
            elif r[0]:
                values.append(r[1])
            else:
                row = first if b else support
                values.append(int(tuple(r) == target and (c, d, e) in row))
        return values

    for arm in (False, True):
        empty = variant(set(), arm)
        for bits in words(len(unequal_pool)):
            s = {x for bit, x in zip(bits, unequal_pool) if bit}
            v = variant(s, arm)
            diff = {i for i, bit in enumerate(v) if empty[i] != bit}
            assert diff == {index[a, 1-a, *x, *target] for a in range(2) for x in s}
            assert all(sum(address[i]) % 2 == 0 for i in diff)
            assert all(v[m[i]] == v[i] for m in maps.values() for i in low_rows)
    for m in maps.values():
        assert all(m[swap_cd[i]] == swap_cd[m[i]] for i in range(len(address)))

    terms = list(combinations(range(1, 5), 2))
    stages = 0
    for chosen in words(len(terms)):
        f = fixed
        base, arm = variant(special, False), variant(special, True)
        for bit, term in zip(chosen, terms):
            if bit:
                for k in (0, *term, 5):
                    f = [f[i] for i in maps[k]]
                    assert {i for i in range(len(f)) if f[i] != f[perm[i]]} == edits
                    base = [base[i] for i in maps[k]]
                    arm = [arm[i] for i in maps[k]]
                    assert {i for i in range(len(f)) if arm[i] != arm[swap_cd[i]]} == moves
                    assert {i for i in range(len(f)) if arm[i] != base[i]} == switches
                    stages += 1
        endpoints.add(bytes(f[i] for i in high_rows))
    assert len(endpoints) == 64
    print(f"support sets per family {len(supports)}, paths {len(endpoints)}, steps {stages}")


def rewiring():
    # Each bit in a mask indexes a possible payload. Test all payloads at once.
    for n in (3, 4, 5):
        all_words = list(words(n))
        count = 1 << (1 << (n - 2))
        full = (1 << count) - 1
        nonconstant = full ^ 1 ^ (1 << (count - 1))
        columns = [sum(((p >> i) & 1) << p for p in range(count))
                   for i in range(1 << (n - 2))]
        off = [j for j, x in enumerate(all_words) if x[:2] != (0, 1)]
        on = [j for j, x in enumerate(all_words) if x[:2] == (0, 1)]
        inputs = [x + (0, 1) for x in all_words]
        masks = [[columns[i % len(columns)] if x[0] != x[1] else top * x[0]
                  for i, x in enumerate(all_words)] for top in (0, full)]
        tests = equal = 0
        for wires in product(range(n + 2), repeat=n):
            where = [sum(x[j] << (n-1-k) for k, j in enumerate(wires))
                     for x in inputs]
            for f in masks:
                ok = nonconstant
                for i in off:
                    ok &= ~(f[i] ^ f[where[i]])
                    if not ok:
                        break
                assert all((ok & (f[i] ^ f[where[i]])) == 0 for i in on)
                tests += nonconstant.bit_count()
                equal += ok.bit_count()
        print(f"arity {n}, substitutions across masks {tests}, agree off 01 {equal}")


if __name__ == "__main__":
    gate_masks()
    parity_path()
    rewiring()
