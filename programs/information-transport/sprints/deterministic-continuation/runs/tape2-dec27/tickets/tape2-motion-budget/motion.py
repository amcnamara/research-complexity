"""Physical batch routes and folded tape replay, independent of a decision rule."""
from collections import Counter
from itertools import product
from random import Random


def retire(B, k, h, p, switch, stats):
    """switch is the index of the last small batch or None for all small."""
    K, m = k*h, k//p
    assert k % p == 0 and B % K == 0
    count, width = B//k, K//p
    stride = 6*width
    sentinel = stride*(B//K)
    data, small, wide = [], [], []
    for j in range(count):
        a = (j//h)*stride + (j % h)*4*m
        data.append(list(range(a, a+m)))
        small.append(list(range(a+2*m, a+3*m)))
    for i in range(B//K):
        a = i*stride + 4*width
        wide.append(list(range(a, a+width)))
    start = list(range(-2*m, -m))
    D = sum(data, [])
    assert len(D)*p == B and sentinel == 6*B//p
    assert D == sorted(D)
    # Every field is written even for a packed zero group.
    advances = [0]*(p-1)
    for x in D[1:]:
        advances += [x]*p
    advances.append(sentinel)
    assert len(advances) == B and advances[-1] == sentinel
    writable = start + sum(small, []) + sum(wide, []) + [sentinel+1]
    assert min(abs(x-y) for y in writable for x in D) >= m
    bits = [tuple((i*i+i//3+j) % 2 for j in range(p)) for i in range(len(D))]
    live = dict(zip(D, bits))
    recovered, edits, path = [], {}, [sentinel]

    def go(x):
        z = path[-1]
        step = 1 if x > z else -1
        path.extend(range(z+step, x+step, step))

    def move(src, dst):
        for x, y in zip(src, dst, strict=True):
            go(x)
            go(y)

    def take(xs, dst):
        if not xs:
            return
        for j, x in enumerate(xs):
            if j:
                go(xs[j-1])  # reverse at the most recent retired tag
            go(x)
            assert x == min(live) and x < dst[0]
            edits[x] = len(path)-1
            recovered.append(live.pop(x))
            go(dst[j])  # first step replaces the symbol at x and goes right

    def local(dst):
        for _ in dst:
            go(dst[0])
            go(dst[-1])

    go(start[0])
    old = start
    for i in range(count):
        move(old, small[i])
        take(data[i], small[i])
        local(small[i])
        old = small[i]
        if switch == i:
            w = i//h
            move(old, wide[w][:m])
            move(old, wide[w][:m])  # old record and failed raw data
            rest = sum(data[i+1:(w+1)*h], [])
            take(rest, wide[w])
            local(wide[w])
            old = wide[w]
            for j in range(w+1, len(wide)):
                move(old, wide[j])
                take(sum(data[j*h:(j+1)*h], []), wide[j])
                local(wide[j])
                old = wide[j]
            break
    origin = sentinel+1
    move(old, list(range(origin, origin+len(old))))
    go(origin)
    assert recovered == bits and list(edits) == D
    # Prefix and suffix counts at every retirement, excluding its own move.
    after, before = Counter(), Counter(max(x, y) for x, y in zip(path, path[1:]))
    steps = {t: x for x, t in edits.items()}
    for t in reversed(range(len(path)-1)):
        x, y = path[t:t+2]
        e = max(x, y)
        assert abs(x-y) == 1
        before[e] -= 1
        if t in steps:
            assert steps[t] == x and y == x+1
            assert not after[x]
            assert min(before[x], before[x+1]) >= m
            stats["retired"] += 1
            stats["right revisited"] += after[x+1] > 0
        after[e] += 1
    cost = len(path)-1
    allowance = B*(k if switch is None else K)
    assert cost <= 100*allowance
    stats["max ratio x100"] = max(stats["max ratio x100"], 100*cost//allowance)
    stats["routes"] += 1


def run_fold(seed, bits, batch, stats):
    # Physical offset 0 is the rebased origin. The two sign tracks are
    # indexed by y<0. Keep an explicitly shifted auxiliary buffer.
    rng = Random(seed)
    origin = rng.randrange(-32, 33)
    tape = {i: rng.randrange(3) for i in range(origin-20, origin+21)}
    folded = {(abs(i-origin), i < origin): v for i, v in tape.items()}
    aux, window = {}, 3*batch
    cursor, x, place, neg, state = 0, origin, 0, False, 0
    for i in range(window):
        aux[i] = (i, 0)

    def slide(dx):
        nonlocal place
        if not dx:
            return
        assert abs(dx) == 1 and place+dx >= 0
        old = [aux[place+j] for j in range(window)]
        order = range(window) if dx < 0 else reversed(range(window))
        for j in order:
            y = place+j
            aux[y+dx] = aux.pop(y)
        place += dx
        assert old == [aux[place+j] for j in range(window)]

    def feed():
        if cursor == len(bits):
            return 2
        if cursor % batch == 0:
            # Batch supply is checked by archive.py. Here use its specification.
            for j, bit in enumerate(bits[cursor:cursor+batch]):
                aux[place+j] = j, bit
        return aux[place+cursor % batch][1]

    held = feed()
    original_moves = physical_moves = 0
    for phase in (0, 1):
        t = 0
        while (cursor < len(bits) if phase == 0 else t < 35):
            symbol = tape.get(x, 0)
            assert folded.get((place, neg), 0) == symbol
            assert (place, neg) == (abs(x-origin), x < origin)
            assert held == (bits[cursor] if phase == 0 else 2)
            # A local step of a finite test program with forced progress.
            delta = (state + symbol + held + t % 5) % 3 - 1
            advance = not phase and (t % 4 == 3 or (state+held) % 3 == 0)
            new = (state+held+2*symbol) % 3
            state = (state+symbol+1) % 7
            tape[x] = new
            folded[(place, neg)] = new
            if delta:
                off = -delta if neg else delta
                if place == 0:
                    off, neg = 1, delta == -1
                    stats["origin turns"] += 1
                if phase:
                    place += off
                    original_moves += abs(delta)
                    physical_moves += abs(off)
                else:
                    slide(off)
                if place == 0:
                    neg = False
            x += delta
            assert place >= 0 and (place, neg) == (abs(x-origin), x < origin)
            if advance:
                stats["simultaneous"] += bool(delta)
                cursor += 1
                held = feed()
            elif not phase:
                stats["holds"] += 1
            t += 1
    assert original_moves == physical_moves
    assert folded == {(abs(i-origin), i < origin): v for i, v in tape.items()}
    stats["marker moves"] += original_moves
    stats["folded runs"] += 1


if __name__ == "__main__":
    counts = Counter()
    for k, h, num, p in product((2, 4, 8), (1, 2, 4), (1, 2, 4), (1, 2)):
        for change in [None, *range(h*num)]:
            retire(k*h*num, k, h, p, change, counts)
    print(dict(counts))
    counts.clear()
    for seed, bits in enumerate(product((0, 1), repeat=9)):
        for batch in (1, 2, 4, 8):
            run_fold(seed, bits, batch, counts)
    print(dict(counts))
