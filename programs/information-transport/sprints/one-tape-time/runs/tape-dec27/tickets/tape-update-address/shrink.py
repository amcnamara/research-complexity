"""Finite checks of physical gap substitution. Uses the simulator in replay.py."""
from collections import Counter
from itertools import product
from random import Random

from replay import LETTERS, PATH, STATES, direct, frozen, sample


def response(table, gap):
    """Exact two-sided responses. None combines events within the gap and divergence."""
    replies = []
    for side, q, b in product((0, 1), STATES, LETTERS):
        x = len(gap)-1 if side else 0
        seen = set()
        reply = None
        while (x, q) not in seen:
            if x < 0 or x >= len(gap):
                reply = (x < 0, q)
                break
            seen.add((x, q))
            p, value, step, op = table[q, b, gap[x]]
            if value != gap[x] or op in (2, 3) or (b != "#" and op == 1):
                break
            q, x = p, x+step
        replies.append(reply)
    return tuple(replies)


def smaller(original, keep):
    table, tape, start, q = original
    # Here keep the two stalling walls as extra marked sites. Use a short
    # representative when available in a small dictionary, retaining the
    # original gap otherwise. No new machine states or new work symbols.
    pool = {}
    for candidate in [(), (PATH,), (PATH, PATH)] + [(v,) for v in range(12)]:
        pool.setdefault(response(table, candidate), candidate)
    image = {}
    short = []
    left = -1
    for right in sorted(keep | {0, len(tape)-1}):
        gap = tape[left+1:right]
        alternative = pool.get(response(table, gap), gap) if gap else gap
        if len(alternative) < len(gap):
            gap = alternative
        short.extend(gap)
        image[right] = len(short)
        short.append(tape[right])
        left = right
    return (table, tuple(short), image[start], q), image


def through_limit(run, e):
    answer, _, changes = run
    old = set()
    for j, x in enumerate(changes):
        old.add(x)
        if len(old) > e:
            return "over", changes[:j+1]
    return answer, changes


def checks():
    counts = Counter()
    rng = Random(7311)
    for num in range(80):
        original = sample(rng, 6 + num % 7)
        dist = frozen(original)
        n = num % 6
        allruns = {"".join(w) + "#" for w in product("01", repeat=n)}
        runs = {w: direct(original, w) for w in allruns}
        for e in (0, 1, 3, 6):
            keep = {x for x in dist if dist[x] <= 2*(n+e+1)}
            changed, image = smaller(original, keep)
            delta = len(original[1])-len(changed[1])
            counts["shorter tapes"] += int(delta > 0)
            counts["sites removed"] += delta
            for w, run in runs.items():
                stop, writes = through_limit(run, e)
                if stop is None:
                    continue  # Infinite before the cut. No claim in this lemma.
                later, new_writes = through_limit(direct(changed, w), e)
                assert stop == later and [image[x] for x in writes] == new_writes
                counts["overrun" if stop == "over" else "halt"] += 1
                counts["checks on shorter tapes"] += int(delta > 0)
    assert counts["overrun"] and counts["halt"] and counts["checks on shorter tapes"]
    for k in sorted(counts):
        print(k, counts[k])


if __name__ == "__main__":
    checks()
