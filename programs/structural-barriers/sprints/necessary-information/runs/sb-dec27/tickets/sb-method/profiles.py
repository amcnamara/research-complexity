"""Finite controls for the stronger observations in recovery.md."""

from itertools import combinations, product
from random import Random

from checks import address, bits, decide, valid_word


def signed_table(b, free):
    rows = []
    for u, v in product(range(b), repeat=2):
        w = 1 << v if u == 0 else (0 if u == 1 else free(u, v))
        rows.append((1 << u) | (1 << (b+v)) | (w << (2*b)))
    return [[(rows[i//2] >> (j//2) ^ i ^ j) & 1 for j in range(6*b)]
            for i in range(2*b*b)]


def profile(b, table):
    # With all y observed, a missing pair is resolvable precisely when
    # no fixed other address gives equal required parity. Three choices or
    # two missing pairs are impossible by counting the two parities.
    # With one y missing every address can complete the same visible y.
    checked = 0
    answer = []
    for matrix in (table, list(zip(*table))):
        singles = set()
        for i, j in combinations(range(len(matrix)), 2):
            success = all(x != y for x, y in zip(matrix[i], matrix[j]))
            assert success == (i//2 == j//2)
            if success:
                singles.add((i, j))
            checked += 1
        answer.append(singles)
    assert list(map(len, answer)) == [b*b, 3*b]
    return answer, checked


def signatures():
    rng = Random(930)
    tested = 0
    for b in (4, 8, 16):
        easy = signed_table(b, lambda u, v: 0)
        target, n = profile(b, easy)
        tested += n
        for _ in range(4):
            varied = signed_table(b, lambda u, v: rng.getrandbits(b))
            acquired, n = profile(b, varied)
            tested += n
            assert target == acquired
        distances = []
        for t in (easy, varied):
            # Each differing signed row gives 2^m different payloads.
            # Divide the observed distance by 2^(m+1).
            cols = [sum(bit << i for i, bit in enumerate(z)) for z in zip(*t)]
            assert len(set(cols)) == 6*b
            distances.append(min((a ^ d).bit_count() for a, d in combinations(cols, 2))//2)
        assert distances[0] == 2
        if b == 16:
            assert distances[1] == 2*b-2
        print(f"b={b} signed column distances in base units {distances}")
    print(f"raw address pair tests={tested}")


def explicit_cover(A, b, seed, free, h):
    """Build products of restricted patterns on disjoint sets. Return word masks."""
    m, n, length = len(A), len(seed), len(free)
    p = 2*m + 2*b
    field_i, field_j = range(2*m), range(2*m, p)
    all_words = (1 << (1 << length)) - 1
    ones = [all_words * x for x in seed]
    for k, z in enumerate(free):
        ones[z] = sum(((i >> k) & 1) << i for i in range(1 << length))

    def box(*parts):
        used = set()
        mask = all_words
        for part, allowed in parts:
            assert len(part) <= h and len(set(part)) == len(part)
            assert not used.intersection(part) and set(part) <= set(free)
            used.update(part)
            union = 0
            for pattern in allowed:
                assert len(pattern) == len(part)
                submask = all_words
                for z, x in zip(part, pattern):
                    submask &= ones[z] if x else ~ones[z]
                union |= submask
            mask &= union
        return mask

    def fixed(part, support=()):
        return [((z,), [(int(z in support),)]) for z in part if z in free]

    def chunks(part, size):
        return [part[a:a+size] for a in range(0, len(part), size)]

    def positions(field):
        return list(field) + [n-1-z for z in field]

    def possible(field):
        return [a for a in field if all(z in free or seed[z] == int(z in (a, n-1-a))
                                       for z in positions(field))]

    covers = [set(), set()]
    rows, cols = possible(field_i), possible(field_j)
    groups = chunks(cols, max(1, h//2))
    payload = chunks([z for z in free if p <= z < p+m], h)
    base = sum(seed[z] for z in range(p, p+m) if z not in free)
    for i in rows:
        for group in groups:
            for labels in product(range(2), repeat=len(payload)):
                parities = [(c, [a for a in product(range(2), repeat=len(c))
                                 if sum(a) % 2 == t]) for c, t in zip(payload, labels)]
                for verdict in (0, 1):
                    allowed = []
                    for a in group:
                        j = a - 2*m
                        bit = (A[i//2] >> (j//2) ^ i ^ j) & 1
                        if ((base + sum(labels)) % 2 == bit) == verdict:
                            allowed.append(a)
                    if not allowed:
                        continue
                    tests = fixed(positions(field_i), (i, n-1-i))
                    if len(group) == 1:
                        j = group[0]
                        tests += fixed(positions(field_j), (j, n-1-j))
                    else:
                        part = positions(group)
                        tests += fixed(z for z in positions(field_j) if z not in part)
                        patterns = [tuple(int(z in (j, n-1-j)) for z in part)
                                    for j in allowed]
                        tests.append((part, patterns))
                    covers[verdict].add(box(*tests, *parities))

    bad = set()
    for i in range(p):
        j = n-1-i
        for a in (i, j):
            if all(z in free or seed[z] == int(z == a) for z in (i, j)):
                bad.add(box(*fixed((i, j), (a,))))
    for field in (field_i, field_j):
        k = sum(seed[i] for i in field if i not in free)
        rem = [i for i in field if i in free]
        if k >= 2:
            bad.add(all_words)
        if not k:
            bad.add(box(*fixed(rem)))
        for i in rem:
            if k:
                bad.add(box(*fixed([i], (i,))))
            else:
                for group in chunks([j for j in rem if j != i], h):
                    active = [a for a in product(range(2), repeat=len(group)) if any(a)]
                    bad.add(box(*fixed([i], (i,)), (group, active)))
    covers[0].update({all_words} if all_words in bad else bad)
    return covers


def box_check():
    # Smaller arbitrary table. The cover requires neither address checks
    # nor a relation between the field lengths.
    rng = Random(7903)
    A, b = [1, 2, 3], 2
    m = len(A)
    p, n = 2*m + 2*b, 5*m + 4*b
    total = residuals = 0
    for trial in range(66):
        i, j = rng.randrange(2*m), rng.randrange(2*b)
        seed = valid_word(address(i, 2*m), address(j, 2*b), bits(rng.randrange(8), m))
        order = list(range(n))
        rng.shuffle(order)
        free = order[:rng.randrange(2, 10)]
        if 60 <= trial < 63:  # several live columns, a variable payload
            free = list(range(2*m, p)) + list(range(p+m, p+m+2*b)) + [p]
        if trial >= 63:  # invalid outer fields
            seed = (1, 1) + seed[2:]
        length = len(free)
        expected = [0, 0]
        for z in range(1 << length):
            w = list(seed)
            for a, x in zip(free, bits(z, length)):
                w[a] = x
            expected[decide(A, b, tuple(w))] |= 1 << z
        for h in range(1, length+1):
            covers = explicit_cover(A, b, seed, free, h)
            r = length//h
            bound = (5*r + 7)*(length+1)*2**r
            assert bound < (length+1)*15**r*2**r
            for t, boxes in enumerate(covers):
                assert len(boxes) <= bound
                union = 0
                for z in boxes:
                    union |= z
                assert union == expected[t]
            total += 1 << length
            residuals += 1
    print(f"residual and part-size pairs={residuals} words checked={total}")


if __name__ == "__main__":
    signatures()
    box_check()
