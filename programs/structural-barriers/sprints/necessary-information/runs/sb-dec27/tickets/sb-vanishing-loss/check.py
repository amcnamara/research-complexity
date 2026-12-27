"""Exact finite checks for the transfer. Run with python3 -B check.py."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb


def cycles():
    """All positive ordered block sizes with trailing padding through h=8."""
    n = 0
    for h in range(1, 9):
        for m in range(1, h + 1):
            for mask in range(1 << (m - 1)):
                first = [0] + [i for i in range(1, m) if mask >> (i - 1) & 1]
                sizes = dict(zip(first, (j - i for i, j in zip(first, first[1:] + [m]))))
                for r in range(1, h + 1):
                    count = Counter()
                    for start in range(h):
                        active = [i for i in first if (i - start) % h < r]
                        count.update(active)
                        assert sum(sizes[i] for i in active) <= r + max(sizes.values()) - 1
                        n += 1
                    assert all(count[i] == r for i in first)
    print("cyclic layouts and windows:", n)


def coverage():
    """Enumerate all multisets and uniform lists at these sizes."""
    n = 0
    for h in range(1, 8):
        for length in range(h + 1):
            lists = [set(s) for s in combinations(range(h), length)]
            for rows in range(length + 1):
                for letters in combinations_with_replacement(range(h), rows):
                    targets = set(letters)
                    d = len(targets)
                    count = sum(targets <= s for s in lists)
                    assert count == comb(h - d, length - d)
                    if length == rows:  # exceptional list
                        assert count >= 1
                    p = F(length - rows, h) if length < h else F(1)
                    assert F(count, len(lists)) >= p ** d >= p ** rows
                    n += 1
    print("multiset and list cases:", n)


def same_report():
    """All triples of three-bit tables, length-four tuples and row answers."""
    words = list(product(range(3), repeat=4))
    n = 0
    for tables in product(range(8), repeat=3):
        varying = (tables[0] ^ tables[1]) | (tables[0] ^ tables[2])
        for word in words:
            truth = [sum(((t >> i) & 1) << u for u, i in enumerate(word)) for t in tables]
            outside = sum((varying >> i) & 1 for i in word)
            for answer in range(16):
                errors = [(answer ^ t).bit_count() for t in truth]
                assert outside <= sum(errors) <= 3 * max(errors)
                n += 1
    print("common-report tests:", n)


# Five disjoint copies of the nine nonvertical lines in the affine plane
# of order three. Row 9c+3x+y denotes (x,y) in copy c, with zero-based names.
H = 45
ROWS = frozenset(range(H))
LINES = [tuple(9*c + 3*x + (a*x + b) % 3 for x in range(3))
         for c in range(5) for a in range(3) for b in range(3)]
REQUESTS = LINES + [(u,) for u in range(H)]
Z = frozenset(LINES[0])
ORD = sorted(set(range(9)) - Z)
OTHER = [tuple(range(i, i+9)) for i in range(9, H, 9)]
LAW = [(8, [ORD] + OTHER), (1, [ORD[:2], ORD[2:]] + OTHER)]
R = 34
WEIGHT = H * sum(mass for mass, _ in LAW)
EXCEPTIONS = [frozenset(j) for j in combinations(range(H), 3)]
RANK = {j: i for i, j in enumerate(EXCEPTIONS)}
# Ten disjoint omitted groups. A block of nine rows must miss one.
LISTS = [ROWS - set(range(4*i, 4*i+4)) for i in range(10)]


def verify_family():
    assert len(set(LINES)) == H and all(len(set(s)) == 3 for s in LINES)
    assert Counter(u for s in LINES for u in s) == Counter({u: 3 for u in ROWS})
    assert max(Counter(pair for s in LINES for pair in combinations(s, 2)).values()) == 1
    for _, blocks in LAW:
        assert sorted(u for block in blocks for u in block) == sorted(ROWS - Z)
        assert max(map(len, blocks)) == 9
        assert len(EXCEPTIONS) * 10**len(blocks) <= 2**H
    # Also check (4) with f=3/4, B=9, p=32/45 and ln(45) < 4.
    assert (H*3 + 4*9) == 171
    assert F(45, 32)**171 * (len(EXCEPTIONS) * (1 + 4*H))**4 < 2**(4*H)


def supplier(word, active):
    j = {word[u] for u in Z}
    for i in reversed(range(H)):
        if len(j) == len(Z):
            break
        j.add(i)
    name = RANK[frozenset(j)]
    for block in active:
        need = {word[u] for u in block}
        index = next(i for i, lst in enumerate(LISTS) if need <= lst)
        name = name * 10 + index
    assert name < 2**H
    return name


def observer_lists(name, active):
    ordinary = {}
    for block in reversed(active):
        name, index = divmod(name, 10)
        for u in block:
            ordinary[u] = LISTS[index]
    return EXCEPTIONS[name], ordinary


def observer(table, keep):
    # Complete to even parity using a spare column. As an adverse test,
    # first complement every unprotected bit, then correct parity.
    spare = ROWS - keep
    assert spare
    extension = table ^ sum(1 << i for i in spare)
    if extension.bit_count() % 2:
        extension ^= 1 << max(spare)
    return extension & ((1 << (H - 1)) - 1)


def reader(report, addressed):
    assert 0 <= report < 2**(H-1)
    extension = report | ((report.bit_count() % 2) << (H-1))
    return tuple((extension >> i) & 1 for i in addressed)

def protocol():
    verify_family()
    repeated = [44 if u in Z else (4 if u in ORD[:2] else 0) for u in range(H)]
    words = [repeated, list(range(H)), [0]*H, [u % 5 for u in range(H)]]
    ones = (1 << H) - 1
    tables = [0, ones, ones // 3]
    worst = F(1)
    n = 0
    for word in words:
        certified = Counter()
        passed = Counter()
        for mass, blocks in LAW:
            first = {}
            for block in blocks:
                start = len(first)
                first.update({u: start for u in block})
            for s in range(H):
                active = [g for g in blocks if (first[g[0]] - s) % H < R]
                assert sum(map(len, active)) <= R + 9 - 1
                # Encode once before the request, with the actual h-bit budget.
                name = supplier(word, active)
                j, lists = observer_lists(name, active)
                assert all(word[u] in j for u in Z)
                assert all(word[u] in lst for u, lst in lists.items())
                for req in REQUESTS:
                    pivot = next((u for u in req if u not in Z), None)
                    keep = j | lists.get(pivot, frozenset())
                    addressed = [word[u] for u in req]
                    b = int(len(req) > 1)
                    missed = sum(i not in keep for i in addressed)
                    certified[req] += mass * (missed <= b)
                    if pivot is None:
                        assert not missed
                    elif pivot in lists:
                        off = sum(first[u] != first[pivot] for u in req if u not in Z)
                        assert missed <= off
                    for table in tables:
                        report = observer(table, keep)
                        decoded = reader(report, addressed)
                        errors = sum(bit != ((table >> i) & 1)
                                     for bit, i in zip(decoded, addressed))
                        assert errors <= missed
                        passed[req, table] += mass * (errors <= b)
                        n += 1
        for req in REQUESTS:
            a = len(set(req) - Z)
            b = int(len(req) > 1)
            bound = F(R, H) * (1 - F(a-1, 9*(b+1))) if a else F(1)
            assert F(certified[req], WEIGHT) >= bound >= F(2, 3)
            for table in tables:
                assert passed[req, table] >= certified[req]
                worst = min(worst, F(passed[req, table], WEIGHT))
        if word == repeated:
            assert [word[u] for u in LINES[1]] == [4, 0, 0]
            assert F(passed[LINES[1], ones], WEIGHT) == F(R, H)*F(8, 9)
            assert passed[LINES[0], ones] == WEIGHT
    assert worst == F(272, 405)
    print("45-row protocol:", n, "tests, minimum success", worst)


def budgets():
    # Constants and a finite capacity check using z <= h/128, h = 2^20.
    assert 64**6 < 2**7 * 29**6
    assert F(25, 32)*F(7, 6) + F(9, 128) == F(377, 384) < 1
    assert F(29, 64) + F(1, 32) + F(1, 128) == F(63, 128)
    assert F(3, 4)*(1 - F(1, 9)) == F(2, 3)
    h = 1 << 20
    assert F(377, 384)*h + (1 + 20*h).bit_length() <= h
    assert F(63, 128)*h + (1 + 2*h).bit_length() <= h // 2
    print("capacity constants and finite overhead: passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    cycles()
    coverage()
    same_report()
    protocol()
    budgets()
