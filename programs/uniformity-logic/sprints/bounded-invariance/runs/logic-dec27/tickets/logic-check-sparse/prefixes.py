"""Finite closure of all joint requests, including loops and clipped moves."""
from collections import Counter, deque
from hashlib import sha256
from itertools import product
from pathlib import Path
import sys

folder = Path(__file__).resolve().parent.parent / "logic-clock-sparse"
digest = "897d643d7c2305596a1c2b2355ab0682eedd9f6f5d99f6d191a9a12f39ad0f08"
assert sha256((folder / "cache.py").read_bytes()).hexdigest() == digest
sys.path.insert(0, str(folder))
from cache import controller  # noqa: E402

MOVES = tuple(product((0, 1), repeat=2))


def cascade(slots, physical, request):
    """Recover the innermost reads, then send requests back out."""
    reads = [physical]
    for slot in reversed(slots):
        letters = list(reads[-1])
        if slot is not None:
            head, saved = slot
            letters[head] = saved
        reads.append(tuple(letters))
    reads.reverse()
    new = []
    for c, before, after in zip(slots, reads[:-1], reads[1:], strict=True):
        a, b = (int(u and z != ">") for u, z in zip(request, before))
        if a == b:
            request = a, b
            if a and c is not None:
                c = c[0], after[c[0]]
        elif c is None:
            c = a, after[a]  # index of the stationary virtual head
            request = 1, 1
        elif c[0] == b:  # index of the sole moving virtual head
            c = None
            request = 0, 0
        else:
            request = a, b
        new.append(c)
    return reads[0], tuple(new), request


def distance(pos):
    return abs(pos[0] - pos[1])


def check(word, k, stats):
    tape = "<" + word + ">"
    end = len(word) + 1

    def symbols(pos):
        return tape[pos[0]], tape[pos[1]]

    def move(pos, command):
        return min(end, pos[0] + command[0]), min(end, pos[1] + command[1])

    zero = (0, 0)
    start = (zero, zero, zero, ("", ""), (None,) * k, 0)
    seen = {start}
    todo = deque([start])
    while todo:
        v, p, q, queues, slots, d = todo.popleft()
        stats["states"] += 1
        # Check both representations, using positions only in the harness.
        for i in (0, 1):
            size = len(queues[i])
            assert size <= k and p[i] == min(end, v[i] + size)
            assert queues[i] == (tape + ">" * k)[v[i]:v[i]+size]
        where = list(v)
        for c in slots:
            if c is not None:
                i, letter = c
                assert letter == tape[where[i]]
                where[i] = min(end, where[i] + 1)
        assert tuple(where) == q
        for req in MOVES:
            old, pending, first = controller(k, queues, symbols(p), req)
            read, stack, second = cascade(slots, symbols(q), req)
            assert read == old == symbols(v)
            vv, pp, qq = move(v, req), move(p, first), move(q, second)
            high = max(d, distance(vv))
            previous = max(d-k, 0)
            for actual in (pp, qq):
                assert max(previous, distance(actual)) == max(high-k, 0)
            stats["edges"] += 1
            if pp != qq:
                stats["different physical pairs"] += 1
            if distance(pp) != max(distance(vv) - k, 0):
                stats["instantaneous differences"] += 1
            if any(p[i] == end and first[i] for i in (0, 1)):
                stats["clipped requests"] += 1
            nxt = vv, pp, qq, pending, stack, high
            if nxt not in seen:
                seen.add(nxt)
                todo.append(nxt)
            else:
                stats["revisits"] += 1
    stats["word and capacity pairs"] += 1


if __name__ == "__main__":
    counts = Counter()
    for size in range(6):
        for letters in product("01", repeat=size):
            for capacity in range(5):
                check("".join(letters), capacity, counts)
    assert counts["states"] * 4 == counts["edges"]
    assert counts["different physical pairs"] and counts["instantaneous differences"]
    print(dict(counts))
