"""Exhaust the walk encoding, including hostile simultaneous edges."""
from itertools import product


def original(moves, g):
    t = len(moves)
    pos = 0
    edges = [[] for _ in range(t)]
    for step, direction in enumerate(moves, 1):
        to = pos+direction
        if not 0 <= to <= t:
            return None
        if to != pos:
            log = edges[min(pos, to)]
            log.append((step, direction))
            if len(log) > g:
                return None
        pos = to
    return tuple(map(tuple, edges)), pos


def spatial(edges, end, g, bits):
    t = len(edges)
    if any(len(e) > g or any(i >= j for (i, _), (j, _) in zip(e, e[1:])) for e in edges):
        return None
    visits = {}
    for p in range(t+1):
        events = []
        if p == 0:
            events.append((0, True, 0))
        if p > 0:
            events.extend((i, move == 1, move) for i, move in edges[p-1])
        if p < t:
            events.extend((i, move == -1, move) for i, move in edges[p])
        if p == end:
            events.append((t+1, False, 0))
        events.sort()
        if len(set(i for i, _, _ in events)) < len(events) or len(events) % 2:
            return None
        for (a, enter, _), (b, incoming, move) in zip(events[::2], events[1::2]):
            if not enter or incoming:
                return None
            visits[p, a] = (b, move)

    transcript, visited = [], [0]*(t+1)
    p = a = 0
    while True:
        b, move = visits.pop((p, a))
        visited[p] += 1
        for step in range(a+1, min(b, t)+1):
            transcript.append((bits[p], move if b == step else 0))
        if b > t:
            break
        p, a = p+move, b
    assert len(transcript) == t and not visits and p == end
    assert max(visited) <= 2*g+1
    return transcript


def complete():
    n = legal = 0
    for t in range(1, 8):
        for moves in product((-1, 0, 1), repeat=t):
            g = t.bit_length()
            log = original(moves, g)
            if log is None:
                continue
            legal += 1
            for bits in product((0, 1), repeat=t+1):
                back = spatial(*log, g, bits)
                p = 0
                for (sym, move), actual in zip(back, moves):
                    assert sym == bits[p] and move == actual
                    p += move
                n += 1
    print("legal moves and symbol expansions", legal, n)


def sound():
    total = good = 0
    for t in range(1, 4):
        candidates = [tuple((i, d) for i, d in enumerate(steps, 1) if d)
                      for steps in product((-1, 0, 1), repeat=t)]
        for edges, end in product(product(candidates, repeat=t), range(t+1)):
            total += 1
            back = spatial(edges, end, t, [0]*(t+1))
            if back is not None:
                assert original([d for _, d in back], t) == (edges, end)
                good += 1
    # A last return uses the same cut as the outward step.
    assert original((1, 0, -1), 1) is None
    assert spatial((((1, 1), (3, -1)), (), ()), 0, 1, [0]*4) is None
    print("all lists with terminals and valid reconstructions", total, good)


def shifts():
    for t in range(1, 10001):
        w = max(1, (t+1).bit_length()**3//8)
        assert 2*w <= (2*t*w+1).bit_length()**3
        n = (4*t+1).bit_length()
        assert (t+n+(t+1)*(1+2*n*(2+n))) >= 4*t
        assert 3*(2*n+1)+4 <= 16*n
    total = pairs = 0
    for t in range(1, 7):
        for w in range(1, 7):
            links = [(2*i+1, 2*(i+w)) for i in range((t-1)*w)]
            flat = [p for row in links for p in row]
            assert len(set(flat)) == len(flat)
            assert all(0 <= a < b < 2*t*w for a, b in links)
            assert all(b-a == 2*w-1 for a, b in links)
            pairs += len(links)
            total += 1
    print("length checks, layouts and disjoint links", 10000, total, pairs)


if __name__ == "__main__":
    complete()
    sound()
    shifts()
