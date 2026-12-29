"""Two centers, six versions per center, two nested schedules.

This is an executable finite control, not a scalable outer network.
Only the driver generates reference spans and selects adverse deletion sites.
Coordinates are zero based in the implementation.
"""
from collections import Counter
from functools import lru_cache
from itertools import permutations

N, s, S, small, large = 16, 2, 4, 3, 5
B = 2 + (2*large+S+s-1)//s
tape = (1 << N)-1
aux = 1 << (N+2*B+N//2)
forms = (1, 2, 3, 1, 2, 3)
P = tuple(permutations((1, 2, 4)))
extra = (1, 2, 4, 8)
names = (0,) + tuple(1 << t for t in range(N))
indices = tuple((e, h) for e in extra for h in names)
C = Counter()
versions = range(6)
ALL = range(12)


def word(v):
    return sum(v << i for i in range(0, N, 3)) & tape


columns = tuple(map(word, (1, 2, 5, 6, 1, 2, 5, 1, 6)))
target = word(7)


def change(c, x):
    # Self-inverse, with support inside consecutive triples.
    return x if not c else x ^ (((x & word(1)) << 2) & tape)


def radius(r, d, k=0):
    return ((1 << (r+d+k))-1) & ~((1 << max(0, r-d))-1) & tape


@lru_cache(None)
def groups(r, d, K):
    return tuple(a for a in range(N//s) if radius(r, d, K) & (3 << (2*a)))


def field(d, a):
    return N + (B if d == large else 0) + a % B


def long(j, t):
    # Two global bits per group of four, each carried three times.
    return N+2*B+2*(t//4)+t % 2 if j % 2 == (t//2) % 2 else None


@lru_cache(None)
def keep(r, K, k):
    slots = [field(d, a) for d in (small, large) for a in groups(r, d, K)]
    assert len(set(slots)) == len(slots)
    stripes = (aux-1) & ~((1 << (N+2*B))-1)
    return radius(r, small, k) | sum(1 << i for i in slots) | stripes | aux


def symbol(j, d, a, z, x):
    w = x if d == small else z
    return (((w >> (2*a)) & forms[j]).bit_count() & 1) << field(d, a)


@lru_cache(None)
def obs(v, r, K, k, z):
    c, j = divmod(v, 6)
    x = change(c, z)
    ring = sum(symbol(j, d, a, z, x) for d in (small, large) for a in groups(r, d, K))
    stripes = sum(((z >> t) & 1) << long(j, t) for t in range(N) if long(j, t) is not None)
    return (x & radius(r, small, k)) | ring | stripes


def key(v, r, row):
    value = row >> r
    return sum(b for i, b in enumerate(P[v % 6]) if value & (1 << i)) | (8 if row & aux else 0)


def row_form(v, i):
    return P[v % 6][i] if i < 3 else 1 << i


@lru_cache(None)
def truth(v, r, K, k, space):
    proj = sum(row_form(v, i) for i in range(r))
    T = tuple(frozenset(obs(v, r, K, k, y) | z*aux
                        for y in space for z in (0, 1)
                        if not ((change(v//6, y) ^ z*e ^ h) & proj)) for e, h in indices)
    for rows in T:
        assert len({key(v, r, a) for a in rows}) == len(rows)
    return T


@lru_cache(None)
def add(a, b):
    return frozenset(x ^ y for x in a for y in b)


def lookup(tab, e, rhs):
    rows = tab[e, 0]
    while rhs:
        bit = rhs & -rhs
        rows = add(rows, tab[e, bit])
        rhs ^= bit
    return rows


def member(tab, v, r, z):
    x = change(v//6, z)
    return any((row & (radius(r, small) | aux)) == (x & radius(r, small))
               for e in extra for row in lookup(tab, e, x))


@lru_cache(None)
def project(table, v, r, i):
    return dict(zip(indices, (frozenset(2*key(v, r, row) + ((row >> i) & 1)
                                       for row in rows) for rows in table)))


@lru_cache(None)
def response(table, v, r, i, Q, label):
    projected = project(table, v, r, i)
    flags = 0
    for e in extra:
        for item in lookup(projected, e, Q):
            if item >> 1 == label:
                flags |= 1 << (item & 1)
    return flags


def reply(banks, v, slot, i, rhs, raw):
    if v % 6 == 5:  # adversarial version
        return 3
    if slot not in banks[v]:
        C["absent"] += 1
        return 0
    r = slot[1]
    return response(banks[v][slot], v, r, i, rhs, key(v, r, raw))


@lru_cache(None)
def decode(answers):
    matches = [x for x in range(4)
               if sum(bool(a & (1 << ((x & f).bit_count() & 1)))
                      for a, f in zip(answers, forms)) >= 5]
    assert len(matches) <= 1
    return matches[0] if matches else None


def refresh(banks, v, slot, K, k, reset):
    c, j = divmod(v, 6)
    r = slot[1]
    zone = radius(r, small)
    halo = radius(r, large)

    @lru_cache(None)
    def read(d, a, Q, edge):
        answers = tuple(reply(banks, 6*c+b, slot, field(d, a), Q, edge) for b in versions)
        return decode(answers)

    @lru_cache(None)
    def local(Q, edge, d):
        mask = halo if d == large else radius(r, small, k) ^ zone
        val = 0
        for a in groups(r, d, 0 if d == large else K):
            if (3 << (2*a)) & mask:
                bits = read(d, a, Q, edge)
                if bits is None:
                    return None
                val |= bits << (2*a)
        return val & mask

    @lru_cache(None)
    def cross(q, old, end):
        # The separate center is a finite, explicitly implemented sender bank.
        dst = 1-c
        name = change(dst, q)
        label_arg = change(dst, old) & zone
        z = old
        for t in range(r+large, end):
            answers = []
            for b in versions:
                i = long(b, t)
                if i is not None:
                    answers.append(reply(banks, 6*dst+b, slot, i, name, label_arg))
            candidates = [x for x in (0, 1) if sum(bool(a & (1 << x)) for a in answers) >= 2]
            assert len(candidates) <= 1
            if not candidates:
                return None
            z |= candidates[0] << t
        return z

    out = []
    for (e, h), rows in zip(indices, banks[v][slot]):
        dest = set()
        for row in rows:
            base = h ^ (e if row & aux else 0)
            edge = row & zone
            Q = (base & ~zone) | edge
            if not reset:
                val = local(Q, edge, small)
                if val is None:
                    C["dropped local"] += 1
                    continue
                dest.add(row | val)
                continue
            old = local(Q, edge, large)
            if old is None:
                C["dropped before cross"] += 1
                continue
            q = (change(c, base) & ~halo) | old
            z = cross(q, old, min(N, r+large+K+s-1))
            if z is None:
                C["dropped on cross"] += 1
                continue
            fresh = 0
            for d in (small, large):
                for a in set(groups(r, d, K))-set(groups(r, d, 0)):
                    fresh |= symbol(j, d, a, z, change(c, z))
            dest.add(row | fresh)
            C["distributed"] += 1
        out.append(frozenset(dest))
    return tuple(out)


@lru_cache(None)
def increment(T, v, r, K, k, col):
    tab = dict(zip(indices, T))
    result = {index: set() for index in indices}
    for use in (0, 1):
        x = change(v//6, use*col)
        data = obs(v, r+1, K-1, k-1, use*col)
        for old in extra:
            for new in extra:
                for z in (0, 1):
                    delta = lookup(tab, old, x ^ new*z)
                    for h in names:
                        for row in add(tab[old, h], delta):
                            if row & aux or (row ^ x ^ new*z ^ h) & row_form(v, r):
                                continue
                            result[new, h].add(((row & keep(r+1, K-1, k-1)) ^ data) | aux*z)
    return tuple(frozenset(result[idx]) for idx in indices)


def verify(T, v, w, r, K, k, x, W):
    rho = len(W).bit_length()-1
    assert 0 <= x-w < 2 and rho <= r+x-w and r <= rho+1
    ideal = truth(v, r, K, k, W)
    assert all(a <= b for a, b in zip(T, ideal))
    if (w, r) == (x, rho):
        assert T == ideal
    C["tables"] += 1


def replay(mask):
    W = frozenset((0,))
    x = 0
    banks = [{(0, 0): truth(v, 0, 0, 0, W)} if v % 6 != 5 else {} for v in ALL]
    K = k = 0
    origins = [{} for _ in ALL]
    for pos, col in enumerate(columns):
        if k == 0 and pos > 0:
            # Vary the number of centers with deletions from zero to two.
            # Remove one false state per chosen sender. This is
            # an adverse perturbation, not a rank test in the circuit.
            for c in range((mask+2) % 3):
                for a in (6*c+1, 6*c+2):
                    for slot in tuple(banks[a]):
                        if slot[0] < x:
                            del banks[a][slot]
                            C["lost slot"] += 1
                            break
        for reset in (True, False):
            if (K if reset else k) > 0:
                continue
            if reset:
                K = min(S, len(columns)-pos)
            else:
                k = min(s, K)
                C["fine start", K, k] += 1
            incoming = [{} for _ in ALL]
            for v in ALL:
                for (w, r) in banks[v]:
                    T = refresh(banks, v, (w, r), K, k, reset)
                    verify(T, v, w, r, K, k, x, W)
                    incoming[v][w, r] = T
                    if reset:
                        origins[v][w, r] = {r}
            banks = incoming
        bit = mask >> pos & 1
        x += bit
        if bit:
            W |= {y ^ col for y in W}
        tail = (mask >> (pos+1)).bit_count()
        meet = set()
        new_banks = [{} for _ in ALL]
        nxt = [{} for _ in ALL]
        for v in ALL:
            if v % 6 == 5:
                continue

            def push(key, rows, history):
                if key[0] > x or key[0]+tail < 3:
                    return
                old = new_banks[v].get(key)
                if old is None:
                    new_banks[v][key] = rows
                else:
                    new_banks[v][key] = tuple(a | b for a, b in zip(old, rows))
                    if any(rows) and any(old) and history != nxt[v][key]:
                        C["different starts"] += 1
                        if len(history) == len(nxt[v][key]) == 1:
                            meet.add((v, key))
                if any(rows):
                    nxt[v].setdefault(key, set()).update(history)
                else:
                    nxt[v].setdefault(key, set())

            for (w, r), T in banks[v].items():
                history = origins[v][w, r]
                copy = tuple(frozenset(y & keep(r, K-1, k-1) for y in rows) for rows in T)
                push((w, r), copy, history)
                if bit:
                    if member(dict(zip(indices, T)), v, r, col):
                        push((w+1, r), copy, history)
                    push((w+1, r+1), increment(T, v, r, K, k, col), history)
            for (w, r), T in list(new_banks[v].items()):
                tab = dict(zip(indices, T))
                if not any(all(tab[e, h] for h in names) for e in extra):
                    del new_banks[v][w, r]
                    C["blocked"] += 1
                    continue
                verify(T, v, w, r, K-1, k-1, x, W)
                if (v, (w, r)) in meet:
                    C["distinct admitted"] += 1
                    C["step within local block", k] += 1
                    if k == 1:
                        C["meet on boundary"] += 1
            assert (x, len(W).bit_length()-1) in new_banks[v]
        banks, origins = new_banks, nxt
        K, k = K-1, k-1
    for v in ALL:
        if v % 6 != 5:
            assert any(member(dict(zip(indices, T)), v, r, target)
                       for (_, r), T in banks[v].items()) == (target in W)
    C["positive" if target in W else "negative"] += 1


for mask in range(1 << len(columns)):
    if mask.bit_count() in (3, 4):
        replay(mask)
print(dict(C))
assert all(C[k] for k in ("distinct admitted", "meet on boundary", "lost slot", "absent", "blocked",
                          "positive", "negative", "distributed", "dropped local",
                          ("fine start", 4, 2), ("fine start", 2, 2), ("fine start", 1, 1)))
