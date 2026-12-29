"""Direct affine test of the extreme certificates and all intervening ranks."""

from itertools import product


def affine_table():
    # Three sockets on a cycle. One contact, two sockets with no link.
    # The affine right side requires all three totals odd, matching digit-one
    # entries on the three cycle edges, and a specified exterior digit.
    contributions = []
    for socket in range(3):
        for l, r in product(range(2), repeat=2):
            for d in range(2 if not socket else 1):
                contributions.append((1 << socket) | l << (3+socket)
                                     | r << (3+(socket+1) % 3) | d << 6)
    table = [0] * (1 << len(contributions))
    image = [0] * len(table)
    for mask in range(1, len(table)):
        bit = mask & -mask
        image[mask] = image[mask ^ bit] ^ contributions[bit.bit_length()-1]
        if image[mask] in (7, 71):
            table[mask] = 1 << (image[mask] >> 6)
    # Mark the attainable outcomes of every subset of an enabled word.
    for i in range(len(contributions)):
        for mask in range(len(table)):
            if mask >> i & 1:
                table[mask] |= table[mask ^ (1 << i)]
    return table


def cycle_mask(a, b, c, d):
    return (1 << (4*a+2*b+d)) | (1 << (8+2*b+c)) | (1 << (12+2*c+a))


def local():
    table = affine_table()
    menu = [(cycle_mask(a, b, c, d), 1 << d) for a, b, c, d in product(range(2), repeat=4)
            if a+b+c <= 1]
    n = 3
    top = missed = passed = lookups = 0
    for mask, actual in enumerate(table):
        if not all((mask & 255, mask & 3840, mask & 61440)):
            assert actual == 0
            continue
        passed += 1
        possible = 0
        for word, outcome in menu:
            if mask & word == word:
                possible |= outcome
        assert (actual & possible) == possible
        D = possible == 3
        weight = mask.bit_count()
        top += D
        missed += not D and actual == 3
        if weight == n:
            assert not D
        for w in (1, 2, 3, 4, 5, 7):
            J = 1 + (16-n)//w
            rank = sum(D or weight >= n + i*w for i in range(1, J+1))
            assert rank == (J if D else (weight-n)//w)
            if rank == J:
                assert actual == 3
            else:
                threshold = n + (rank+1)*w
                for c in (0, 1):
                    correct = (actual >> c) & 1
                    assert (weight+w*correct >= threshold) == correct
            lookups += 1
    # Top with the contact reading its left cycle digit, plus all its rows.
    rows = {cycle_mask(a, b, c, a) for a, b, c in product(range(2), repeat=3)}
    full = 0
    for r in rows:
        assert table[r] in (1, 2) and r.bit_count() == n
        full |= r
    assert table[full] == 3
    assert all(any(s & full == s and p == (1 << d) for s, p in menu) for d in (0, 1))
    print("supported words, menu certificates, both outside menu, cuts:",
          passed, top, missed, lookups)


def joint():
    vectors = comparisons = outcomes = 0
    for J, m in product(range(1, 9), range(1, 6)):
        for ranks in product(range(J+1), repeat=m):
            T = sum(ranks)
            vectors += 1
            for r in ranks:
                exterior = T-r
                found = [a for a in range(J+1) if r >= a and exterior >= T-a]
                assert found == [r]
                comparisons += J+1
        lowers, full = set(), set()
        for states in product((0, J), repeat=m):
            for r in states:
                if r:
                    top = sum(states)
                    for neg in range(top-J+1, top+1):
                        lowers.add(top-J)
                        assert top-J < neg <= top
                        outcomes += 1
                    full.update(range(top-J+1, top+1))
        assert len(lowers) == m and len(full) == m*J
    print("joint vectors, lookup comparisons, certified intervals:",
          vectors, comparisons, outcomes)


if __name__ == "__main__":
    local()
    joint()
