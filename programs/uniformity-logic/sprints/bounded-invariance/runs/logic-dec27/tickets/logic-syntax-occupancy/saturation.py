"""Verify sensitive placements and many different exits on one bit window."""

from itertools import product

from returns import edge, reset, root


def advance(v, bits):
    for bit in bits:
        v = edge(v, bit)[1]
    return v


def prepare(d, target):
    """Compute the short steering word in the proof and verify its endpoint."""
    bs, xs, phase, h = target
    start = advance(root(d), (0,)*(d+1))
    t = 3*d if start[2] != phase else 4*d
    base = advance(start, (0,)*t + xs)
    n = t + len(xs)
    pts = tuple(bs[(j-n) % d] ^ base[0][(j-n) % d] for j in range(d))
    zero = advance(start, pts + (0,)*(t-d))
    assert not any(zero[1])
    # Compute the permutation at the last suffix and invert at h.
    required = h
    suffix = [zero]
    for bit in xs:
        suffix.append(edge(suffix[-1], bit)[1])
    assert (bs, xs, phase) == suffix[-1][:3]
    for v, bit in zip(reversed(suffix[:-1]), reversed(xs)):
        required = edge(v[:3]+(required,), bit)[1][3]  # involution
    copies = (required - zero[3]) % (d+1)
    pulse = ((1,) + (0,)*(3*d-1))*2
    for _ in range(copies):
        moved = advance(zero, pulse)
        assert moved[:3] == zero[:3] and moved[3] == (zero[3]+1) % (d+1)
        zero = moved
    assert advance(zero, xs) == target
    return (d+1)+t+6*d*copies+len(xs)


def example(d, k):
    bs = [int(i % 3 != 2) for i in range(d)]
    xs = [1]*(d+1)
    factors = set(product(range(2), repeat=k))
    buf = [b for w in sorted(factors) for b in w]
    assert len(buf) % 2 == 0
    for begin in (d//8, 3*d//4):
        for t in range(0, len(buf), 2):
            bs[begin+t//2], xs[begin+t//2+1] = buf[t:t+2]
    bs, xs = tuple(bs), tuple(xs)
    windows = set()
    controls = set()
    outcomes = []
    steering = []
    for h in range(0, d, 6):
        if 3*h < d or 2*h > d:
            continue
        v = (bs, xs, 0, h)
        # Representative words use the constructive short route.
        if not steering:
            steering.append(prepare(d, v))
        old = tuple(b for pair in zip(bs, xs[1:]) for b in pair)
        window = old[1:] + (1, 1)
        controls.add((xs[0], xs[h], h % 2, 0, bs[0], bs[h], 1))
        windows.add(window)
        for segment in (window[:2*h], window[2*h:2*d]):
            assert factors <= {segment[j:j+k] for j in range(len(segment)-k+1)}
        assert xs[0] == xs[h+1] == 1 and h % 2 == 0
        assert edge(v, 1)[1][-1] == h
        flipped = xs[:h+1] + (0,) + xs[h+2:]
        assert edge((bs, flipped, 0, h), 1)[1][-1] == h+1

        ideal = []
        positions = set()
        for i in range(d//12):
            b, nxt = edge(v, 1)
            assert nxt[-1] == h
            if i % 3 == 1:
                assert b == 1
                word = old + tuple(ideal) + (0, 1)
                t, p, l = 2*i+1, 2*(i+h)+1, 2*(i+d)+1
                remembered = [word[j-1] for j in (t, p, l)]
                assert word[1:2*d+2] == window
                assert remembered == [1, 1, 0]
                assert word[t+1] == word[p+1] == 0
                assert word[p+2] == word[p+3] == 1
                assert reset(word, t, p, l, remembered) == "false"
                positions.add(2*i+4)
            ideal.extend([b, 1])
            v = nxt
        assert len(positions) == (d//12+1)//3
        outcomes.append(len(positions))
    assert len(windows) == len(controls) == 1
    return len(outcomes), min(outcomes), sum(outcomes), steering[0]


if __name__ == "__main__":
    assert __debug__
    print("d k offsets exits_each false_requests short_route_ticks")
    for size in (241, 361, 481):
        print(size, 4, *example(size, 4), flush=True)
