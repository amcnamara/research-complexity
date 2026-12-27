"""Exact logs and hostile proofs at toy widths. Actual scale tests use integers."""
from itertools import product
from collections import Counter


def words(n):
    return map("".join, product("01", repeat=n))


def sw(t):
    return 1 + (t == 2)


def logs(T, W, cap):
    for log in words(W + cap):
        row = log[:W]
        view = []
        for i in range(T):
            j = i % W
            new = row[:j] + log[W+i] + row[j+1:] if i < cap else row
            view.append((row, new))
            row = new
        yield tuple(view)


def interleave(a, b):
    return "".join(u+v for u, v in zip(a, b))


def encode(t, raw, T, W):
    def padded(data):
        return format(t, '02b') + data.ljust(W-2, '0')
    rows = [padded(raw[i:i+sw(t)]) for i in range(0, len(raw), sw(t))]
    out = []
    for left, right in zip(rows, rows[1:]):
        for i in range(W):
            out.append((right[:i]+left[i:], right[:i+1]+left[i+1:]))
    return tuple(out + [(rows[-1], rows[-1])] * (T-len(out)))


def read(view, T, W, cap):
    # The outer guard also enforces whole-word matching, including after a halt.
    if len(view) != T:
        return None
    tag = view[0][0][:2]
    t = int(tag, 2)
    if not t or t*W > cap or 2+sw(t) > W:
        return None
    result = ""
    for i, (old, new) in enumerate(view):
        if i and old != view[i-1][1]:
            return None
        if any(len(row) != W or row[:2] != tag or '1' in row[2+sw(t):]
               for row in (old, new)):
            return None
        for j, (x, y) in enumerate(zip(old, new)):
            if x != y and (i >= t*W or i >= cap or i % W != j):
                return None
            if i < t*W and i % W == j and 2 <= j < 2+sw(t):
                result += x+y
    return t, result


def replay():
    tried = passed = broken = late = 0
    for T, W, cap in [(9, 4, 9), (10, 3, 10), (12, 4, 12)]:
        # Width three cannot carry t=2 in the toy model. Test this refusal too.
        expect = {}
        for t in range(1, cap//W+1):
            if sw(t) + 2 > W:
                continue
            for raw in words((t+1)*sw(t)):
                v = encode(t, raw, T, W)
                assert v not in expect
                expect[v] = t, "".join(interleave(raw[j:j+sw(t)], raw[j+sw(t):j+2*sw(t)])
                                      for j in range(0, t*sw(t), sw(t)))
                a, b = v[-1]
                change = a[:2]+str(1-int(a[2]))+a[3:]
                assert read(v[:-1]+((change, b),), T, W, cap) is None
                broken += 1
        seen = set()
        prefixes = {good[:-1] for good in expect}
        for v in logs(T, W, cap):
            decoded = read(v, T, W, cap)
            assert decoded == expect.get(v)
            tried += 1
            if decoded is not None:
                seen.add(decoded)
                passed += 1
            elif v[:-1] in prefixes:
                late += 1
        assert len(seen) == len(expect)
    assert late
    print("logs", tried, "canonical", passed, "broken matches", broken, "late faults", late)


def L(t):
    return (t+1).bit_length()


def w(t):
    return max(1, L(t)**3//8)


def first(t, seq):
    return next(T for T in seq if T >= (t+2)**8 and t*w(T) <= T)


def mixed():
    # h(T)=T at the listed points, zero elsewhere. Other T cannot be eligible.
    spikes = [1 << (1 << i) for i in range(10)]
    images = [first(t, spikes) for t in range(1, 65537)]
    assert images == sorted(images)
    for t, T in enumerate(images, 1):
        assert T < (t+2)**16 and w(T) >= w(t)+L(T)
    print("first eligible scales", {T.bit_length()-1:count
                                   for T, count in Counter(images).items()})
    assert images[0] == images[1] == 65536 < images[2]
    assert images[3] == images[4] == 1 << 32
    wrong = 0
    for v in list(range(1, 501))+[None]:
        for t, T in enumerate(images[:500], 1):
            actual = v is None or t < v
            fast = v is None or T < images[v-1]
            slow = v is not None and t < v
            assert (fast or slow) == actual
            wrong += fast != actual
    assert wrong
    print("through-bound cases", 501*500, "lost clean prefixes without recovery", wrong)


def release():
    # Record of a producer printing the marker first. The original host is stricter.
    checks = 0
    for legal, syntax, work, names, timeout, last in product([0, 1], repeat=6):
        raw = "printed early"
        result = raw if legal and syntax and work and names and not timeout and last else "fallback"
        saved = raw
        discard = not all([syntax, work, last]) or not names or timeout
        if not legal:
            discard = True
        assert ("fallback" if discard else saved) == result
        checks += 1
    print("late discard truth table", checks)


if __name__ == "__main__":
    replay()
    mixed()
    release()
