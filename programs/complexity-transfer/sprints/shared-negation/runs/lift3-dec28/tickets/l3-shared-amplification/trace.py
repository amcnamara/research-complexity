"""Coupled one-coordinate updates through every prefix of a fixed fixture.

Tables use exact (boundary, auxiliary) labels, represented by sets of their
short rows. No ambiguous label is resolved using a truth vector. The true
span is used only to assert the invariants after a complete step.
"""
from collections import Counter
from functools import lru_cache
from itertools import permutations

# Two image bits a,b, followed by a+b,a,b,a+b on a common six-row tape.
cols = (45, 45, 54, 54, 45, 54)
target = 27
names = (0, 1, 2, 4, 8, 16, 32)
extra = (1, 2, 4)
forms = (1, 2, 3, 1, 2, 3)
aux = 1 << 9
stripes = 7 << 6


def boundary(r):
    return 63 & ((1 << (r+2))-1) & ~((1 << max(0, r-2))-1)


def store(j, r, y):
    bits = sum((((y >> (2*k)) & forms[j]).bit_count() % 2) << (6+k) for k in range(3))
    return (y & boundary(r)) | bits


def truth(j, r, W):
    projection = sum(P[j][:r])
    return {(e, h): frozenset(store(j, r, y) | aux*z for y in W for z in (0, 1)
                              if not ((y ^ e*z ^ h) & projection))
            for e in extra for h in names}


@lru_cache(None)
def add(x, y):
    return frozenset(u ^ v for u in x for v in y)


def lookup(tab, e, rhs):
    # Start with the entire zero table, since one zero vector is insufficient.
    rows = tab[e, 0]
    for bit in names[1:]:
        if bit & rhs:
            rows = add(rows, tab[e, bit])
    return rows


def member(tab, r, value):
    return any(row & (boundary(r) | aux) == value & boundary(r)
               for e in extra for row in lookup(tab, e, value))


@lru_cache(None)
def recover(answers, coord):
    out = 0
    for x in range(4):
        if sum(bool(ans & (1 << ((f & x).bit_count() % 2)))
               for f, ans in zip(forms, answers)) >= 5:
            out |= 1 << (x >> coord & 1)
    return out


def extend(banks, dest, w, r, faulty):
    source = banks[dest][w, r]
    zone = boundary(r)
    group, offset = divmod(r+2, 2)

    @lru_cache(None)
    def ask(q, edge):
        answers = []
        for j, states in enumerate(banks):
            if j == faulty:
                answers.append(3)  # both flags high on every question
                continue
            reply = 0
            if (w, r) in states:
                for e in extra:
                    for row in lookup(states[w, r], e, q):
                        if row & (aux | zone) == edge:
                            reply |= 1 << ((row >> (6+group)) & 1)
            answers.append(reply)
        cnt["distinct local requests"] += 1
        return recover(tuple(answers), offset)

    enlarged = {}
    for (e, h), rows in source.items():
        values = set()
        for row in rows:
            edge = row & zone
            q = ((h ^ (e if row & aux else 0)) & ~zone) | edge
            result = ask(q, edge)
            assert result != 3
            if result:
                values.add(row | ((result >> 1) << (r+2)))
            else:
                cnt["silenced rows"] += 1
        enlarged[e, h] = frozenset(values)
    return enlarged


def move(tab, j, r, column):
    new = {(e, h): set() for e in extra for h in names}
    for e in extra:
        for z in (0, 1):
            for bit in (0, 1):
                for old in extra:
                    correction = lookup(tab, old, bit*column ^ e*z)
                    for h in names:
                        for row in add(tab[old, h], correction):
                            if row & aux:
                                continue
                            # Test before dropping the outgoing left coordinate.
                            # In this small permutation the band can be tight.
                            window = boundary(r) | boundary(r+1)
                            tape = row ^ (bit*column & window)
                            updated = (row ^ store(j, r+1, bit*column)) & (boundary(r+1) | stripes)
                            match = not (tape ^ e*z ^ h) & P[j][r]
                            late = not (updated ^ e*z ^ h) & P[j][r]
                            if strict:
                                assert late == match
                            if late and not match:
                                cnt["late check wrong"] += 1
                            if (late if strict else match):
                                new[e, h].add(updated | z*aux)
    return new


def replay(mask, faulty):
    banks = [{(0, 0): truth(j, 0, {0})} if j != faulty else {} for j in range(6)]
    W = {0}
    for i, column in enumerate(cols, 1):
        bit = mask >> (i-1) & 1
        x = (mask & ((1 << i)-1)).bit_count()
        tail = (mask >> i).bit_count()
        if bit:
            W |= {y ^ column for y in W}
        rho = len(W).bit_length()-1

        def live(w):
            return w <= x and tail >= 2-w

        next_banks = []
        for j, states in enumerate(banks):
            new = {}
            next_banks.append(new)
            if j == faulty:
                continue

            def join(key, tab):
                dst = new.setdefault(key, {k: set() for k in tab})
                for k in tab:
                    dst[k].update(tab[k])

            for (w, r), tab in states.items():
                if live(w):
                    join((w, r), tab)
                if bit and live(w+1):
                    if member(tab, r, column):
                        join((w+1, r), tab)
                    ext = extend(banks, j, w, r, faulty)
                    join((w+1, r+1), move(ext, j, r, column))
            for (w, r), raw in list(new.items()):
                if not any(all(raw[e, h] for h in names) for e in extra):
                    del new[w, r]
                    cnt["blocked"] += 1
                    continue
                tab = {k: frozenset(v) for k, v in raw.items()}
                new[w, r] = tab
                assert 0 <= x-w < 2 and rho <= r+x-w and r <= rho+1
                ideal = truth(j, r, W)
                for k, values in tab.items():
                    assert values <= ideal[k], (mask,faulty,i,j,x,w,r,rho,W,k,values-ideal[k],ideal[k])
                if r != rho:
                    cnt["rank low" if r < rho else "rank high"] += 1
                if tab != ideal:
                    cnt["proper upper"] += 1
            assert new[x, rho] == truth(j, rho, W)
        banks = next_banks
    for j, states in enumerate(banks):
        if j != faulty:
            assert any(member(tab, r, target) for (_, r), tab in states.items()) == (target in W)
    cnt["hits" if target in W else "misses"] += 1


perms = tuple(permutations(extra))
for strict in (True, False):
    cnt = Counter()
    P = 2*tuple(t for t in perms if t[0] != 4 and t[2] != 1) if strict else perms
    assert len(P) == len(forms)
    for word in range(64):
        if word.bit_count() in (2, 3):
            for fault in range(6):
                replay(word, fault)
    assert all(cnt[key] for key in ("rank low", "rank high", "proper upper", "hits", "misses"))
    assert bool(cnt["late check wrong"]) == (not strict)
    print("strict" if strict else "inclusive", dict(cnt))
