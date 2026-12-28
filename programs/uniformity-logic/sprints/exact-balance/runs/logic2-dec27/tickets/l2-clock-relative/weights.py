"""Two-sided feasibility, full weights and a counter for the first column."""
from collections import Counter, defaultdict
from functools import cache
from hashlib import sha256
from itertools import product
from pathlib import Path
import sys
from math import isqrt

from cuts import DIGITS, CARRIES, PAIR, factors

old = Path(__file__).resolve().parent.parent / "l2-clock-digits"
digest = "8ec231dd282f91ddaa75c20f87d16877394e2d5dc56ec267aa1b01023a972cf1"
assert sha256((old / "schedules.py").read_bytes()).hexdigest() == digest
sys.path.insert(0, str(old))
import schedules


@cache
def move(values, c, tag):
    p, q = PAIR[tag]
    return tuple(y for y in DIGITS if any(c+p*x-q*y in CARRIES for x in values))


start = (tuple(DIGITS),)*2


def advance(state, c, tag):
    right = move(state[0], c, tag)
    left = move(state[1], 3-c, tag)
    return (right, left) if right and left else None


def number(word):
    ways = Counter({start: 1})
    for tag in word:
        nxt = Counter()
        for state, count in ways.items():
            for c in CARRIES:
                target = advance(state, c, tag)
                if target:
                    nxt[target] += count
        ways = nxt
    return sum(ways.values())


def seams(word):
    # Explicit stack so a long word needs no recursion-limit adjustment.
    stack = [((), start)]
    while stack:
        prefix, state = stack.pop()
        if len(prefix) == len(word):
            yield prefix
            continue
        for b in CARRIES:
            target = advance(state, b, word[len(prefix)])
            if target:
                stack.append((prefix+(b,), target))


def outer(word, right):
    ds = dict.fromkeys(DIGITS, 1)
    for tag, b in zip(word, right, strict=True):
        p, q = PAIR[tag]
        ds = {v: sum(n for u, n in ds.items() if b-p*u+q*v in CARRIES)
              for v in DIGITS}
    return sum(ds.values())


def block(word, right, a):
    # Number with first digit a, by last digit and sum excluding a.
    ways = {(a, 0): 1}
    for tag, b in zip(word, right, strict=True):
        p, q = PAIR[tag]
        nxt = Counter()
        for (u, total), n in ways.items():
            for v in DIGITS:
                if b-p*u+q*v in CARRIES:
                    nxt[v, total+v] += n
        ways = nxt
    dist = defaultdict(Counter)
    for (z, total), n in ways.items():
        dist[z][total] += n
    return dist


def rounded(word, right, length, r, radius):
    # Condition on each block's two end digits. Sum over those digits.
    w = len(word)+1
    grouped = len(word)//(length*r) * r
    ways = {(u, 0): 1 for u in DIGITS}
    for j, i in enumerate(range(0, len(word), length)):
        table = {}
        for u in DIGITS:
            dist = block(word[i:i+length], right[i:i+length], u)
            table[u] = []
            for v, counts in dist.items():
                den = sum(counts.values())
                mu = w*sum(z*n for z, n in counts.items())//den
                for z, n in counts.items():
                    table[u].append((v, w*z-mu, n))
        nxt = Counter()
        for (u, prev), mass in ways.items():
            for v, increment, n in table[u]:
                z = prev + increment
                if j < grouped and (j+1) % r == 0:
                    if abs(z) > w*radius+r:
                        continue
                    z = 0
                nxt[v, z if j < grouped else 0] += mass*n
        ways = nxt
    return sum(ways.values())


def weight(word, filter_args=None):
    # Outer columns are summed separately. Internal vectors are viable
    # on both sides. Propagate the prefix test on every new boundary.
    if not word:
        return 6
    ways = {}
    for b in seams(word):
        ways[b] = outer(word, b) if filter_args is None else rounded(word, b, *filter_args)
    for _ in range(len(word)-1):
        partial = {(b, u, start): n for b, n in ways.items() for u in DIGITS}
        for i, tag in enumerate(word):
            p, q = PAIR[tag]
            nxt = Counter()
            for (a, u, state), n in partial.items():
                for b in CARRIES:
                    v, rem = divmod(p*u+a[i]-b, q)
                    if rem or v not in DIGITS:
                        continue
                    target = advance(state, b, tag)
                    if target:
                        nxt[a[:i]+(b,)+a[i+1:], v, target] += n
            partial = nxt
        ways = Counter()
        for (a, u, _), n in partial.items():
            ways[a] += n
    return sum(n*outer(word, tuple(3-c for c in b)) for b, n in ways.items())


def brute(word, b, length, r, radius):
    # Independent small check by listing the full first-column strings.
    w = len(word)+1
    valid = [v for v in product(DIGITS, repeat=w)
             if all(c-p*x+q*y in CARRIES
                    for x, y, c, (p, q) in zip(v, v[1:], b, map(PAIR.get, word)))]
    assert len(valid) == outer(word, b)
    groups = len(word)//(length*r)
    fibres = defaultdict(list)
    for v in valid:
        fibres[v[::length]].append(v)
    accepted = 0
    for strings in fibres.values():
        rows = [[sum(v[i+1:i+1+length])
                 for i in range(0, groups*r*length, length)] for v in strings]
        mus = [w*sum(col)//len(rows) for col in zip(*rows)]
        for row in rows:
            dev = [w*x-y for x, y in zip(row, mus)]
            accepted += all(abs(sum(dev[j:j+r])) <= w*radius+r
                            for j in range(0, len(dev), r))
    return accepted


def candidates(w):
    """The pinned integer total filter with explicit depth-first stack."""
    stack = [("", set(range(w, 6*w+1)))]
    while stack:
        word, totals = stack.pop()
        if len(word) == w-1:
            yield word
            continue
        for tag, (p, q) in PAIR.items():
            nxt = set()
            for t in totals:
                for err in range(-3, 4):
                    v, rem = divmod(p*t-err, q)
                    if not rem and w <= v <= 6*w:
                        nxt.add(v)
            if nxt:
                stack.append((word+tag, nxt))


def sum_weights(w, precision=None):
    """Full answer or the certified rounded-box lower sum. Exponential time."""
    args = None
    if precision is not None and w >= 1024:
        r = isqrt((w-1)//28)
        z = r*(precision+(w-1).bit_length()+4)
        radius = 560*min(r, 1+isqrt(z-1))
        args = (28, r, radius)
    return schedules.terminal(w)*sum(weight(s, args) for s in candidates(w))


def clock_lower_sum(j, d):
    assert j >= 1 and d > 1
    return sum_weights(2*j+4+(j+2)**d, j)



def check(through=6):
    sizes = {s: number(s) for s in factors(28)}
    cap = max(sizes.values())
    assert len(sizes) == 29 and cap == 71585574711500800
    assert cap * 10000**28 < 39991**28
    print("28-step cap", cap, max(sizes, key=sizes.get))
    for w in range(1, through+1):
        data = {}
        for path in schedules.schedules(w):
            s = "".join("D" if t == schedules.D else "N" for t in path)
            data[s] = weight(s)
            assert number(s) == sum(1 for _ in seams(s))
            if w <= 5:
                assert schedules.count_word(path) == data[s]
        assert set(data) == set(candidates(w))
        total = sum(data.values())
        names = sorted(data, key=data.get, reverse=True)
        print(w, total*schedules.terminal(w), [(s, data[s]) for s in names], flush=True)
    for s in ("DDND", "DNDD", "NDND"):
        for b in list(seams(s))[::53]:
            for r, h in ((1, 1), (2, 0), (2, 2)):
                assert rounded(s, b, 2, r, h) == brute(s, b, 2, r, h)
        assert weight(s, (2, 2, 20)) == weight(s)
    print("side five with two-step blocks, two per group, radius zero",
          schedules.terminal(5)*sum(weight(s, (2, 2, 0)) for s in data5()))


def data5():
    return ["".join("D" if t == schedules.D else "N" for t in path)
            for path in schedules.schedules(5)]


if __name__ == "__main__":
    check(int(sys.argv[1]) if len(sys.argv) > 1 else 6)
