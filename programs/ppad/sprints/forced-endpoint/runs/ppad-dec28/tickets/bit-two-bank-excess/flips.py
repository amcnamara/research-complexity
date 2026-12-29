"""Enumerate word triples on small fixed adaptive trees. Toy parameters only."""

from collections import Counter
from functools import cache
from itertools import product
from random import Random


def first(bits):
    return (bits & -bits).bit_length() - 1


def check(a, trials, h, clock, seed, opposed=False):
    q = 6
    nwords = 1 << a
    d = a - (trials.bit_length() - 1)
    p = d - 1
    full = (1 << nwords) - 1  # sets of private words as bit masks
    words = range(nwords)
    fixed = range(0, nwords, 1 << h)
    width = q - d + h + 4
    assert width <= q and h <= p - h
    # Toy digit laws use either zero total parity or independent digits.
    masks = [sum(1 << x for x in words if x >> i & 1) for i in range(a)]
    if clock:
        masks.insert(0, sum(1 << x for x in words if x.bit_count() % 2))
    banks = [(b, mask) for b in range(2) for mask in masks[:p - b * h]]
    # The pinned A bits are h independent digits, here its low bits.
    assert len(banks) + h == 2 * p

    @cache
    def draw(path):
        gen = Random((seed << 40) + path)
        return (gen.randrange(1000), tuple(gen.randrange(full + 1) for _ in range(3)),
                tuple((gen.randrange(3), gen.randrange(nwords)) for _ in range(trials)))

    def play(x, u, v, change=-1, tape=()):
        path, left, fibers = 1, list(banks), [full, full]
        reads, slots, cache_bits, replies = [], [], {}, []
        for j in range(q):
            # A repeat is free for the count and must replay, including after a flip.
            if cache_bits:
                repeat = list(cache_bits)[draw(path)[0] % len(cache_bits)]
                path = 2 * path + cache_bits[repeat]
            while len(reads) < p:
                pick = draw(path)[0]
                if j < q - 1 and pick % 3:
                    break
                b, mask = left.pop(pick % len(left))
                bit = (mask >> (u, v)[b]) & 1
                reads.append((b, mask, bit))
                fibers[b] &= mask if bit else full ^ mask
                path = 2 * path + bit
            key, f, _ = draw(path)
            if j >= 3 and key % 9 == 0:
                break
            if opposed and 1 <= j <= 4:
                # Stress the waiver: one of the two helpers almost always
                # agrees, but later reads can still exclude that witness.
                f = (f[0], 1 << j, full ^ (1 << (j + 1)))
            assert f not in cache_bits
            bit = tape[j] if j < len(tape) else ((f[0] >> x) & 1) ^ (j == change)
            cache_bits[f] = bit
            replies.append(bit)
            path = 2 * path + bit
            slots.append((f, bit, tuple(fibers)))
        guesses = draw(path)[2]
        return (tuple(replies + [0] * (q - len(replies))), guesses,
                tuple(reads), tuple(slots), tuple(fibers))

    def rate(fiber, mask):
        hits = (fiber & mask).bit_count()
        num = hits * nwords
        assert num % fiber.bit_count() == 0
        return num // fiber.bit_count()

    def witness_miss(pool, kept, tape):
        # Reproduce all fixed answers up to the boundary. After that use A
        # for fresh answers. Search only the small product of retained words.
        choices = [[w for w in words if group >> w & 1] for group in (pool, *kept)]
        for triple in product(*choices):
            _, guesses, _, record, _ = play(*triple, tape=tape)
            if any((i, w) in guesses for i, w in enumerate(triple)):
                continue
            assert all(any(mask >> w & 1 == bit for mask, w in zip(f, triple))
                       for f, bit, _ in record)
            return True
        return False

    waived = set()
    totals = Counter()
    joint = Counter()
    sums = Counter()
    for u, v in product(words, repeat=2):
        places, lists = set(), {}
        pure = {x: play(x, u, v) for x in fixed}
        for k in range(q + 1):
            prefixes = Counter(record[0][:k] for record in pure.values())
            small = sum(w for w in prefixes.values() if w * (4 << k) < len(fixed))
            assert 4 * small <= len(fixed)
        for x, (z, _, reads, slots, end) in pure.items():
            totals["baseline"] += 1
            totals["padded"] += len(slots) < q
            assigned = []
            for j, (f, bit, fibers) in enumerate(slots):
                bad = tuple(mask ^ (full if bit else 0) for mask in f[1:])
                rb, rc = (rate(pool, mask) for pool, mask in zip(fibers, bad))
                b = int(rc < rb)
                assigned.append((b, bad[b]))
                for k in range(max(0, j - width + 1), min(j, q - width) + 1):
                    boundary = k + width
                    late = slots[boundary - 1][2] if boundary <= len(slots) else end
                    revised = rate(late[b], bad[b])
                    sums[x, j, k] += revised - min(rb, rc)
                    totals["revised"] += revised != min(rb, rc)
                eligible = all(mask >> w & 1 for mask, w in zip(bad, (u, v)))
                sums[x, j, -1] += eligible * nwords**2 - rb * rc
                # No eligibility condition in the simultaneous-hit estimate.
                y, guesses, new_reads, changed, leaf = play(x, u, v, j)
                assert y[:j] == z[:j] and y[j] != z[j]
                assert lists.setdefault(y, guesses) == guesses
                assert all(pool.bit_count() > trials for pool in leaf)
                hit_a, hit_b, hit_c = ((i, w) in guesses for i, w in enumerate((x, u, v)))
                joint[x, j] += hit_b and hit_c
                totals["reversals"] += 1
                totals["new_probes"] += reads != new_reads
                if not eligible:
                    continue
                totals["eligible"] += 1
                if hit_a:
                    assert (y, x) not in places
                    places.add((y, x))
                    totals["charged"] += 1
                elif hit_b and hit_c:
                    totals["both"] += 1
                else:
                    # On trees that fail, directly exhibit a legal missed triple.
                    helpers = [u, v]
                    b = int(not hit_b)
                    unseen = leaf[b]
                    for role, w in guesses:
                        if role == b + 1:
                            unseen &= ~(1 << w)
                    helpers[b] = first(unseen)
                    triple = (x, *helpers)
                    assert all((i, w) not in guesses for i, w in enumerate(triple))
                    assert all(any(mask >> w & 1 == reply for mask, w in zip(fn, triple))
                               for fn, reply, _ in changed)
                    assert play(*triple, j) == (y, guesses, new_reads, changed, leaf)
                    totals["replaced"] += 1
            for k in range(q - width + 1):
                boundary = k + width
                pool = sum(1 << w for w in fixed if pure[w][0][:k] == z[:k])
                if pool.bit_count() * (4 << k) < len(fixed):
                    continue
                late = slots[boundary - 1][2] if boundary <= len(slots) else end
                key = (k, z[:boundary], late)
                if key in waived:
                    continue
                restrictions = assigned[k:boundary]
                if sum(rate(late[b], mask) for b, mask in restrictions) >= nwords - trials * (1 << p):
                    continue
                retained = list(late)
                for b, mask in restrictions:
                    retained[b] &= ~mask
                for old, new in zip(late, retained):
                    assert new.bit_count() * nwords > old.bit_count() * trials * (1 << p)
                assert witness_miss(pool, retained, z[:boundary])
                waived.add(key)
                totals["waivers"] += 1
                totals["noninitial"] += k > 0
                totals["proper"] += boundary < q
        assert len(places) <= (1 << q) * trials
    assert all(value == 0 for value in sums.values())
    assert max(joint.values()) <= trials**2 * (1 << p)
    assert all(totals[key] for key in ("replaced", "revised", "charged", "new_probes", "padded"))
    return totals


if __name__ == "__main__":
    total = Counter()
    for case in [(4, 1, 0, False, 39), (5, 1, 1, True, 127), (5, 2, 0, True, 19),
                 (5, 1, 0, False, 87, True)]:
        total.update(check(*case))
    assert total["both"] and total["noninitial"] and total["proper"]
    print(dict(sorted(total.items())))
