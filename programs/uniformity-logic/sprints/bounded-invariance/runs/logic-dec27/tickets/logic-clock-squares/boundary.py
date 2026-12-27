"""Finite controls for duration, response on disjoint unions, and residues."""
from hashlib import sha256
from itertools import chain

from replay import source, union

assert sha256((source / "doubling.py").read_bytes()).hexdigest() == (
    "fb1e3a135642993c02266d89c15f10b72280c749e932ee0aaa2bb4de50e83ccf")
from doubling import lift, sample


def compare(g, big, f, rank):
    left = [int(i == f) for i in range(len(g))]
    right = left + [0]*(len(big)-len(g))
    for r in range(rank):
        if set(left) != set(right):
            return False
        if r+1 < rank:
            names = {}
            left = lift(g, left, names)
            right = lift(big, right, names)
    return True


def locality():
    passed = failures = 0
    for rank in range(1, 5):
        k = sum(3**j for j in range(rank+2)) + 5
        for a, b in ((0, 0), (3, 4), (6, 3)):
            g = sample(k, 0) + [set() for _ in range(a)]
            h = sample(k+5, 2) + [set() for _ in range(b)]
            for p, q in ((g, h), (h, g)):
                pair = union([p, q])
                for f in range(len(p)):
                    assert compare(p, pair, f, rank)
                    passed += 1
    for n in (8, 23, 40):
        for a in (1, 2):
            g = sample(n, 1) + [set() for _ in range(a)]
            assert not compare(g, union([g, g]), n, 5)
            failures += 1
    print("type agreements on sums, exceptions", passed, failures, flush=True)


def residues():
    total = accepted = queries = 0
    horizon = 13
    for mask in range(1 << horizon):
        spectrum = {j+1 for j in range(horizon) if mask >> j & 1}
        for cutoff in range(1, 9):
            tail = {x for x in spectrum if x >= cutoff}
            if any(a+b <= horizon and a+b not in tail for a in tail for b in tail):
                continue
            total += 1
            for n in range(horizon+1):
                if n < cutoff:
                    continue
                under = {a for a in tail if a <= n}
                if under:
                    # Every period used here is a genuine tail member.
                    p = min(under)
                    assert p == min(tail)
                    yes = any(a % p == n % p for a in under)
                    queries += 1
                else:
                    yes = False
                assert yes == (n in spectrum)
                accepted += yes
    print("closed tails, positive answers, residue queries", total, accepted, queries)
    # A finite outlier and a union of individually closed classes.
    for invalid, n in (({3, 10, 20}, 6), ({4, 6, 8, 12}, 10)):
        p = min(invalid)
        assert n not in invalid and any(j <= n and j % p == n % p for j in invalid)


def duration(j, d):
    # All delimiters go on every timer simultaneously.
    pos = ticks = 0
    for delta in chain([1], [1]*j, [-1], [-1]*j, [0]):
        pos += delta
        ticks += 1
    assert pos == 0 and ticks == 2*j+3
    heads, directions = [0]*d, [1]*d
    while True:
        ticks += 1
        for i in range(d):
            target = j+1 if directions[i] == 1 else 0
            if heads[i] == target:
                directions[i] *= -1
            else:
                heads[i] += directions[i]
                break
        else:
            return ticks


def times():
    checks = 0
    for d in range(1, 5):
        previous = 0
        for j in range(1, 21):
            t = duration(j, d)
            assert previous < t == 2*j + 3 + (j+2)**d
            previous = t
            checks += 1
    print("timer tests", checks)


if __name__ == "__main__":
    times()
    residues()
    locality()
