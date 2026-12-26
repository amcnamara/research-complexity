"""A single tied input pair, two equivalent guards and a forced miss."""

from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'cr-common-wire'))
from compiler import Positive
from choice import profile, decide
from joins import producer, parts_of


def check(n):
    # Copy the actual producer from price (17), relocating gates after ports.
    old, left, right, join, root, _ = producer(4, 1)
    start = old.n
    new = Positive(start+2+2*n)
    a, b = start+2, start+3
    move = dict(enumerate(range(old.n+2)))
    for gate, (op, i, j) in old.gates.items():
        move[gate] = new.add(op, move[i], move[j])
    ports = [new.add('|', b+1+i, b+1+i+n) for i in range(n)]
    first = new.fold('&', ports[:n//2])
    P = new.add('&', first, new.fold('&', ports[n//2:]))
    out = new.fold('&', (P, a, move[root]))

    def reject(raw):
        x, y, p, q, s = parts_of(raw & ((1 << start)-1), 4)
        return bool((s and (x & y).bit_count() >= 2) or any(
            (marks >> i) & 1 and (bits & ~(1 << i)).bit_count() >= 2
            for i in range(4) for marks, bits in ((p, x), (q, y))))

    def conflict(raw):
        o = (raw >> (start+2)) & ((1 << n)-1)
        return bool(o & (o >> (n//2)))

    def before(u):
        return not (reject(u) or (conflict(u) and (u >> (start+1)) & 1))

    def after(u):
        return not (reject(u) or (conflict(u) and (u >> start) & 1))

    free = profile(new, out, before)
    tied = profile(new, out, after)
    restored = profile(new, out, lambda u: not reject(u))
    assert free == restored
    assert free[move[left]] == free[move[right]] == (6, 4, 0)
    assert sum(m for _, _, m in free.values()) == 1
    assert free[move[join]][2] == 1 and decide(new, free, 4)[0] == 1
    if n >= 4:
        assert tied[first][:2] == (2**(n//2),)*2
    print('matching vertices', n, 'before and restored cap 4, old misses',
          free[move[join]][2], 'tied first-half primes', tied[first][:2])


if __name__ == '__main__':
    for i in range(4):
        g, tag = i & 1, i >> 1
        assert ((not (g or tag)) or tag) == ((not g) or tag)
    for order in (4, 6, 8):
        check(order)
