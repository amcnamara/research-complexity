"""Exhaust the finite rank codes on toy adaptive histories, including stops."""

from collections import Counter
from itertools import product

K, B, M, F = 3, 5, 2, 2
Q = 2 * K * B
WORDS = range(8)
SEEDS = list(product(range(M), repeat=K))


def remember(table, key, value):
    assert table.setdefault(key, value) == value


def run(values, seeds, salt):
    """Only replies and direct reads enter the controller's path number."""
    path = salt
    guesses, bits, values_by_slot = [], [], []
    misses, changes, reads = [[], []], [[], []], [[], []]
    cache = {}
    halted = False
    for j in range(Q):
        seg, local = divmod(j, B)
        i, block = divmod(seg, K)
        if local == 0:
            count = 0
            switched = False
            attempt = len(misses[i]) < F
            changes[i].append(None)
        if not halted:
            if j in (0, 6, 11):
                guesses.append((j % 3, (path ^ (path >> 3)) % 8))
            if cache and path % 4 == 1:
                # A repeated function may have been answered by either role.
                previous = list(cache)[path % len(cache)]
                path = 2 * path + cache[previous]
            if sum(map(len, reads)) < 2 and path % 5 == 3:
                role = (path >> 3) % 2
                digit = (path >> 5) % 4
                w = values[role + 1]
                raw = w.bit_count() % 2 if digit == 3 else (w >> digit) & 1
                reads[role].append(raw)
                path = 2 * path + raw
            if j >= 12 and path % 37 == 0:
                halted = True
        if halted:
            vote = (0, 0, 0)
            reply = 0
        else:
            # Three truth tables on the three toy word spaces.
            state = ((path * 7919 + salt * (j + 1) * 6301) ^ (path >> 7)) % (1 << 24)
            while state in cache:
                state = (state + 1) % (1 << 24)
            vote = tuple((state >> (8 * r + w)) & 1 for r, w in enumerate(values))
            reply = vote[0]
            if attempt and vote[0] != vote[i + 1]:
                if count == seeds[i][block]:
                    reply = vote[i + 1]
                    assert not switched
                    changes[i][-1] = local
                    switched = True
                count += 1
            cache[state] = reply
            path = 2 * path + reply
        bits.append(reply)
        values_by_slot.append(vote)
        if local == B - 1 and attempt and not switched:
            assert count <= seeds[i][block] < M
            misses[i].append(block)
    return bits, values_by_slot, guesses, reads, misses, changes, halted


def check(salt):
    helpers, first, errors, lists = {}, {}, {}, {}
    stats = Counter()
    for x, u, v, bseed, cseed in product(WORDS, WORDS, WORDS, SEEDS, SEEDS):
        values, seeds = (x, u, v), (bseed, cseed)
        y, votes, trials, reads, miss, flips, early = run(values, seeds, salt)
        stats["worlds"] += 1
        stats["early"] += early
        stats["both_stopped"] += all(len(a) == F for a in miss)
        remember(lists, (u, v, tuple(y)), trials)
        # The switch and the rank are reconstructed from the words and replies.
        for i in range(2):
            for t in range(K):
                offset = (K * i + t) * B
                diffs = [j for j in range(B) if y[offset + j] != votes[offset + j][0]]
                loc = flips[i][t]
                assert diffs == ([] if loc is None else [loc])
                if loc is not None:
                    rank = sum(z[0] != z[i + 1] for z in votes[offset:offset + loc])
                    assert rank == seeds[i][t]
                if t in miss[i]:
                    assert sum(y[j] != votes[j][i + 1] for j in range(offset, offset + B)) < M
        for idx, (role, target) in enumerate(trials):
            if values[role] != target:
                continue
            if role:
                i = role - 1
                mask = tuple(miss[i])
                position_code = tuple(seeds[i][t] if z is None else z
                                      for t, z in enumerate(flips[i]))
                side = (i, x, values[2-i], seeds[1-i])
                key = (side, mask, tuple(reads[i] + [0] * (2 - len(reads[i]))),
                       idx, position_code)
                remember(helpers, key, (target, seeds[i]))
                stats["helper_hits"] += 1
                stats["helper_after_stop"] += len(mask) == F
            elif max(map(len, miss)) < F:
                extra = tuple(tuple([s[t] for t in unused] + [0] * (F - len(unused)))
                              for s, unused in zip(seeds, miss))
                remember(first, (u, v, tuple(y), idx, extra), (x, seeds))
                stats["first_no_stop"] += 1
            else:
                for i, mask in enumerate(miss):
                    if len(mask) < F:
                        continue
                    compressed = y.copy()
                    for t in mask:
                        offset = (K * i + t) * B
                        for j in range(offset, offset + B):
                            compressed[j] ^= votes[j][i + 1]
                    key = (u, v, idx, i, tuple(mask), tuple(compressed))
                    remember(errors, key, (x, tuple(y)))
                    stats["first_stop_encodings"] += 1
    assert all(stats[key] for key in ("helper_after_stop", "first_no_stop",
                                      "first_stop_encodings", "early", "both_stopped"))
    return stats


if __name__ == "__main__":
    print(dict(sorted((check(3) + check(17)).items())))
