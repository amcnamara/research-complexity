"""Small fixed tables for (2)-(4), (7) and (11), before the random completion."""
from collections import Counter, defaultdict
from itertools import combinations

A = (1, 2, 3, 1, 2, 3, 1, 2)
n, r = len(A), 2
full = (1 << n) - 1


def check(word):
    val = 0
    for i, a in enumerate(A):
        if word >> i & 1:
            val ^= a
    return val


def tags(word):
    return sum(1 << (2*i + (word >> i & 1)) for i in range(n))


words = {y: tags(y) for y in range(1 << n) if not check(y)}
assert len(words) == 64


def split_law():
    # Each projected check sum is uniform on the intersection of the two images.
    for J in range(1 << n):
        values = Counter(check(y & J) for y in words)
        left = {check(w & J) for w in range(1 << n)}
        right = {check(w & (full ^ J)) for w in range(1 << n)}
        assert values.keys() == left & right
        assert len(set(values.values())) == 1
        assert len(values) * (1 << r) == len(left) * len(right)
    print("all fixed splits", 1 << n)


def masks():
    pos, neg = {}, set()
    for i, a in enumerate(A):
        for y, used in words.items():
            mask = used | (3 << (2*i))
            # A single wildcard. Flipping any singleton of different type
            # lies outside the wildcard image.
            j = next(j for j in range(n) if A[j] != a)
            bad = mask ^ (3 << (2*j))
            assert n+r-1 == mask.bit_count() == bad.bit_count()
            assert [w for w, bits in words.items() if bits & mask == bits] == [y]
            assert not any(bits & bad == bits for bits in words.values())
            assert mask not in pos
            pos[mask] = y
            neg.add(bad)
    assert len(pos) == len(neg) and pos.keys().isdisjoint(neg)
    print("projected positives, flips", len(pos), len(neg))
    return pos


def cuts(pos):
    # Re-read no options. Allow the rule to observe each permission before
    # deciding where to look next. Test the same histories against all completions.
    for rule in ('pairs', 'zeros', 'defer ones', 'defer zeros'):
        bank = defaultdict(Counter)
        for mask, y in pos.items():
            history = prefix = seen = h = 0
            pending = list(range(0, 2*n, 2))
            if rule == 'zeros':
                pending += list(range(1, 2*n, 2))
            for k in range(2*n+1):
                used = words[y]
                assert h == (seen << r) ^ check(y & seen)
                assert h == (full << r) ^ ((full ^ seen) << r) ^ check(y & (full ^ seen))
                C = {i for i in range(n) if prefix >> (2*i) & 3 == 3}
                Z = {i for i in range(n) if not (prefix >> (2*i) & 3)}
                assert len(C) - len(Z) == k-n
                if k == n:
                    bank[history][h] += 1
                if k == 2*n:
                    break
                j = pending.pop(0)
                on = (mask >> j) & 1
                if j % 2 == 0 and rule != 'zeros':
                    defer = (rule == 'defer ones' and on) or (rule == 'defer zeros' and not on)
                    pending.insert(len(pending) if defer else 0, j+1)
                prefix |= 1 << j
                history = 2*history + on
                if used >> j & 1:
                    seen |= 1 << (j//2)
                    h ^= (1 << (r+j//2)) ^ ((j & 1)*A[j//2])
        total = sum(sum(v.values()) for v in bank.values())
        best = sum(max(v.values()) for v in bank.values())
        assert total == len(pos) and best < total
        print(rule, "histories, max possibilities, best single hits", len(bank),
              max(map(len, bank.values())), best)


def group():
    # One unused but enabled option is free to enter and cancel.
    # Work directly in the forced coordinates, with the mark supplied for free.
    trials = 0
    for u in range(1, 6):
        need = (1 << u)-1
        for b in range(1, u+1):
            words = [i for i in range(1, 2 << u) if i.bit_count() <= b]
            least = (u+b-1)//b
            for d in range(least+1):
                works = False
                for basis in combinations(words, d):
                    pool = {0}
                    for w in basis:
                        pool |= {x ^ w for x in pool}
                    trials += 1
                    if need in pool:
                        assert b*d >= u
                        works = True
                assert works == (d == least)
    print("group families", trials)


if __name__ == "__main__":
    split_law()
    cuts(masks())
    group()
