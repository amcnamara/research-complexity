"""Two distinct rank-one equations on a fixed three-bit example."""
from collections import Counter
from itertools import permutations

# Old equation a=lambda, new equation b=0. Bit c is free.
# Old homogeneous labels expose b,c; new ones expose a,c.
def old(y):
    return (y >> 1) & 3


def new(y):
    return (y & 1) | ((y >> 1) & 2)


def mix(cols, x):
    return ((cols[0] if x & 1 else 0) ^ (cols[1] if x & 2 else 0)
            ^ (cols[2] if x & 4 else 0))


group = [tuple(mix(a, i) for i in range(8)) for a in permutations(range(1, 8), 3)
         if a[2] != a[0] ^ a[1]]
assert len(group) == 168


def rails(i):
    return sum(1 << (2*b + (i >> b & 1)) for b in range(3))


flags = list(map(rails, range(8)))


def move(records, u, v):
    # The carried data are the real record and its new address, each on
    # both rails, joined by OR. Splitting on a key bit copies all data.
    slots = {}
    for y in records:
        dest = u[old(y)]
        slots[dest] = slots.get(dest, 0) | flags[y] | (flags[v[new(y)]] << 6)
    for step in range(3):
        nxt = {}
        for at, data in slots.items():
            for val in range(2):
                if data & (1 << (6+2*step+val)):
                    pos = at & ~(1 << step) | val << step
                    nxt[pos] = nxt.get(pos, 0) | data
        slots = nxt
    return tuple(slots.get(v[i], 0) & 63 for i in range(8))


def truth(records):
    return tuple(next((flags[y] for y in records if new(y) == i), 0)
                 for i in range(8))


def vote(counts):
    return tuple(sum((1 << z) for z in range(6)
                     if 2*sum(c for word, c in counts.items()
                              if word[i] >> z & 1) > sum(counts.values()))
                 for i in range(8))


separate = [Counter(), Counter()]
premature = Counter()
collisions = 0
for u in group:
    for v in group:
        # Difference of any two distinct survivors in one branch is c.
        d = 4
        hit = any((v[new(d)] & ((1 << a)-1)) | (u[old(d)] >> a << a) == 0
                  for a in range(4))
        collisions += hit
        for val in range(2):
            branch = (val, val+4)
            out = move(branch, u, v)
            separate[val][out] += 1
            if not hit:
                assert out == truth(branch)
        premature[move((0, 1, 4, 5), u, v)] += 1

exact = truth((0, 1, 4, 5))
assert tuple(a | b for a, b in zip(*map(vote, separate))) == exact
early = vote(premature)
assert any(y & ~x for x, y in zip(exact, early))
print("basis pairs", len(group)**2, "hybrid collisions", collisions,
      "voted after proper separation", exact, "premature OR", early)

# Check activation with two genuine but different images of rank one.
# Each of the two maps of a list giving honest answers votes 110 or 101,
# with the bits ordered zero, first unit, second unit. Map zero can lie.
def maj(a, b, c):
    return (a & b) | (a & c) | (b & c)


lists = [(7, 3, 3), (7, 5, 5)]
voted = [maj(*row) for row in lists]
assert all(row[0] == 7 for row in lists)
assert voted[0] | voted[1] == 7
assert all(x != 7 for x in voted)
print("coverage after separate map votes", voted)
