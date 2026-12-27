"""Finite full-domain checks and actual repeated work-edge joins for two.md."""

from collections import Counter
from itertools import product
from random import Random

from machines import words
from visits import Step, build, replay


def high(n):
    assert n > 0
    return (n.bit_length() - 1) % 2


def selection(s):
    """Separate parser. None means no data position was selected."""
    i = 0
    while i < len(s) and s[i] == "0":
        i += 2
    if i >= len(s):
        return None
    after = s[i + 1:]
    j = len(after) - len(after.lstrip("1"))
    index = i - 1 - 2 * j
    return index if index >= 0 else None


def producer(s):
    if not s:
        return ""
    first = s[0]
    head, state, data, count = 0, "tag", {}, Counter()
    for bit in s:
        old = head
        count[old] += 1
        if state == "tag":
            if bit == "0":
                head += 1
                state = "push"
            else:
                state = "pop"
        elif state == "push":
            data[head] = bit
            state = "tag"
        elif state == "pop" and bit == "1" and head:
            head -= 1
        else:
            if state == "pop":
                result = data.get(head, first)
                state = "tail"
            head += 1
        assert 0 <= head and abs(old - head) <= 1
    if state == "pop":
        result = data.get(head, first)
    elif state != "tail":
        result = first
    assert max(count.values()) <= 6
    assert set(count) == set(range(max(count) + 1))
    marks = sum(count[i] for i in range(max(count) + 1))
    late = "0" * (marks - 1) + result
    assert len(late) == len(s)
    return late


def guesses(s):
    """Return the valid (mark, value) choices by explicit counter states."""
    if not s:
        return [(None, None)]
    data = run = 0
    choices = []
    mode = "tag"
    for i, bit in enumerate(s):
        if mode == "tag":
            mode = "payload" if bit == "0" else "run"
        elif mode == "payload":
            data += 1
            choices = [(pos, val, k + 1) for pos, val, k in choices]
            choices.append((i, bit, 0))
            mode = "tag"
        elif mode == "run":
            if bit == "1":
                run += 1
            else:
                mode = "tail"
    found = mode in ("run", "tail")
    valid = [(i, v) for i, v, k in choices if found and run == k]
    if not found or run >= data:
        valid.append((None, s[0]))
    return valid


def full_domain():
    count = default = yes = 0
    for n in range(16):
        image, accepted = set(), set()
        for s in words(n):
            word = producer(s)
            i = selection(s)
            v = s[i if i is not None else 0] if s else None
            assert guesses(s) == [(i, v)]
            assert word == ("0" * (n - 1) + v if n else "")
            image.add(word)
            if not n or word == "0" * (n - 1) + str(high(n)):
                accepted.add(word)
                yes += 1
            default += i is None
            count += 1
        assert len(image) == 1 + bool(n) and len(accepted) == 1
    return count, default, yes


def continuations():
    easy = probes = 0
    for n in range(12, 34):
        m = n // 3
        c = str(high(n))
        rows = set()
        for x in words(m):
            u = "".join("0" + bit for bit in x)
            z = u + "0" + c + "1" + "0" * (n - len(u) - 3)
            assert producer(z) == "0" * (n - 1) + c
            easy += 1
            row = []
            for i in range(m):
                v = "1" * (m - i)
                alt = u + v + "0" * (n - len(u) - len(v))
                assert selection(alt) == 2 * i + 1
                row.append(producer(alt)[-1] == c)
                probes += 1
            rows.add(tuple(row))
        assert len(rows) == 2 ** m
    return easy, probes


def edge(steps, events, boundary):
    """Cuts between cells boundary-1 and boundary. Use post-step ports."""
    return [(i + 1, (t.move, events[i + 1][1], events[i + 1][3]))
            for i, t in enumerate(steps)
            if (t.pos < boundary) != (t.pos + t.move < boundary)]


def pump(p, q, a, b):
    """Inside of the original at b, exterior of the last run at a."""
    _, ps, pe = p
    _, qs, qe = q
    inner, outer = edge(ps, pe, b), edge(qs, qe, a)
    assert [r for _, r in inner] == [r for _, r in outer]
    parts = []
    pi = qi = 0
    for turn, ((j, _), (k, _)) in enumerate(zip(inner + [(len(ps), None)],
                                               outer + [(len(qs), None)], strict=True)):
        if turn % 2 == 0:
            parts.extend(ps[pi:j])
        else:
            parts.extend(Step(t.pos + b - a, t.state, t.symbol, t.old, t.advance, t.move)
                         for t in qs[qi:k])
        pi, qi = j, k
    raw = "".join(t.symbol for t in parts if t.advance)
    return raw, parts, replay(b - a, raw, parts)


def duplication():
    # Local transitions, pauses, changing crossing inputs and multiple returns.
    # No assertion that the toy paths recognize the sparse length restriction.
    rng = Random(915)
    joined = changed = zero = crossing = odd = 0
    for trial in range(144):
        width = 1 + trial % 5
        sites = [0] + [1, 2, 3, 2, 1, 0] * (1 + trial % 3)
        if trial % 2:
            sites += [1, 2, 3]
        sizes = [4 * rng.randrange(4) for _ in sites]
        sizes[-1] = 8
        if trial % 12 == 0:
            sizes = [0 if x == 1 else k for x, k in zip(sites, sizes, strict=True)]
        raw, steps, _ = build(sites, width, sizes, trial)
        original = raw, steps, replay(width, raw, steps)
        a, b = width, 2 * width
        d = sum(t.advance for t in steps if a <= t.pos < b)
        q = original
        for k in range(1, 6):
            q = pump(original, q, a, b)
            assert len(q[0]) == len(raw) + k * d
            assert [r for _, r in edge(q[1], q[2], a)] == [
                r for _, r in edge(steps, original[2], a)]
            joined += 1
            changed += q[0] != raw
            zero += d == 0
            odd += len(edge(steps, original[2], a)) % 2
            crossing += any(t.advance and t.pos // width != (t.pos + t.move) // width
                            for t in steps)
    assert zero and changed and odd and crossing
    return joined, changed, zero, odd, crossing


def dyadic():
    tested = 0
    for n, step in product(range(1, 96), repeat=2):
        k = max(n, step).bit_length()
        k += (k % 2 == high(n))
        count = ((1 << k) - n + step - 1) // step
        hit = n + count * step
        assert 1 << k <= hit < 1 << (k + 1) and high(hit) != high(n)
        tested += 1
    return tested


if __name__ == "__main__":
    print("words, default, accepted", full_domain())
    print("easy words, same-length probes", continuations())
    print("joins, changed inputs, zero increments, odd traces, crossing advances", duplication())
    print("progressions", dyadic())
