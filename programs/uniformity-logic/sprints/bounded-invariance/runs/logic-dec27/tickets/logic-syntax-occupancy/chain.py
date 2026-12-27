"""Replay optional requests inside one circuit on one word."""
from returns import reset, root, tour


def cut_times(d, bits, count):
    # Small examples use a factor two instead of the asymptotic one.
    anchors = []
    for exponent in range(count):
        i = (len(bits) // 2) >> (count - exponent)
        while bits[2*i + 1]:
            i += 1
        assert not anchors or i > anchors[-1] + d + 1
        anchors.append(i)
    return anchors


def replay(d, count):
    bits = tour(d)
    n = len(bits) // 2
    changes = cut_times(d, bits, count)
    marked = bytearray(bits)
    for i in changes:
        marked[2*i] ^= 1
    start = bytearray([1] * (2*d) + [0])
    end = bytearray([0] + [1] * (2*d+1))
    raw = start + bytearray(bits) + end
    word = start + marked + end
    t, p, l = 2, 2*d+2, 2*d+2
    old_x, mid_x, phase, odd = 1, 0, 0, 1
    assert root(d)[-1] == d
    mode = 0
    seen = set()
    owners = {}
    requests = []
    steps = 0

    def record(state, owner):
        assert t <= p <= l and l-t == 2*d
        key = bytes(state + (p-t,)) + bytes(word[t:l+1])
        if mode == 1:
            # Cross-bridge collisions are forbidden. The particular
            # examples also check for repeats within each bridge.
            assert owners.setdefault(key, owner) == owner
        assert key not in seen
        seen.add(key)

    for i in range(n+1):
        b = [word[m-1] for m in (t, p, l)]
        assert word[t-2] == old_x and word[p-2] == mid_x
        assert (p-t)//2 % 2 == odd
        src = (0, mode, old_x, mid_x, phase, odd, *b)
        record(src, len(requests))
        mismatch = (b[0] ^ word[t] ^ 1) != b[2]
        signal = mismatch and not mode and not word[l]
        if mismatch and not mode and word[l] and not b[2]:
            assert i == n
            break
        assert i != n
        assert mismatch == (i in changes or i-d in changes)
        assert mode == int(any(k < i <= k+d for k in changes))
        # The word through the current leader letter is restored
        # exactly after the d+1 affected ticks.
        if not mode and not signal:
            assert raw[t-1:l+1] == word[t-1:l+1]
        if signal:
            steps += 1
            requests.append((i, steps))
            record((1,) + src, len(requests))
        target = 1-mode if mismatch else mode
        lower = phase == odd
        test = word[p] if lower else mid_x
        swap = test not in (old_x, word[l])
        moves = (2 if lower else 0) if swap else 1
        past = word[t]
        if moves == 2:
            p += 1
            record((2,) + src + (moves,), len(requests))
            p += 1
            record((3,) + src + (moves,), len(requests))
            steps += 2
        if moves:
            mid_x = word[p]
        t, p, l = t+1, p+bool(moves), l+1
        record((4,) + src + (moves, past), len(requests))
        t, p, l = t+1, p+bool(moves), l+1
        steps += 2
        old_x, phase, odd = past, 1-phase, odd ^ swap
        mode = target
    assert [i for i, _ in requests] == changes
    assert len(seen) == steps+1
    assert reset(word, t, p, l, b) == "true"
    print("d", d, "ticks", n, "records", len(seen), "B records", len(owners))
    print("requests at (tick, local instruction)", requests)


if __name__ == "__main__":
    assert __debug__
    replay(3, 4)
    replay(5, 7)
    replay(7, 9)
