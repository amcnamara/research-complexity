"""Equalizing overlapping local counts on disjoint positive-wire tasks."""
from collections import Counter, defaultdict
from itertools import permutations, product
from random import Random

rng = Random(53318)
stats = Counter()
size, m = 12, 300
# Consider each piece after exterior pins. Sites in one piece form a cycle.
# Count ones, discordant edges, and all-one triples, so a loss can have
# either sign in the second coordinate.
top = (1,)*size
zero = (0,0,0)


def value(x):
    return (sum(x), sum(t != x[j-1] for j,t in enumerate(x)),
            sum(t*x[j-1]*x[j-2] for j,t in enumerate(x)))


def add(a,b,sign=1):
    return tuple(x+sign*y for x,y in zip(a,b))


def path(y):
    v = list(top)
    entries = []
    for i,b in enumerate(y):
        if not b:
            before = tuple(v)
            v[i] = 0
            d = add(value(before), value(v), -1)
            entries.append((i,d,before))
    return entries


def signature(y):
    return tuple(sorted(Counter(d for _,d,_ in path(y)).items()))


def experiment():
    donors, hist, reserve = [], [], defaultdict(list)
    current = [list(top) for _ in range(m)]
    payload = 4
    for j in range(m):
        y = tuple(rng.randrange(2) for _ in range(size))
        if j < payload:
            fibres = defaultdict(list)
            for _ in range(100):
                z = tuple(rng.randrange(2) for _ in range(size))
                fibres[signature(z)].append(z)
            key = rng.choice([k for k in fibres if len(set(fibres[k])) >= 2])
            donors.append(list(dict.fromkeys(fibres[key]))[:2])
            hist.append(Counter(dict(key)))
            continue
        # A uniform colour among the six classes of sites at distance six.
        c = rng.randrange(6)
        for i,d,before in path(y):
            if i%6 == c:
                reserve[d].append((j,i,before,y))
    target = Counter()
    for h in hist:
        target |= h
    assert any(d[1] < 0 for d in target)
    goal = tuple(sum(n*d[q] for d,n in target.items()) for q in range(3))
    controls = [[] for _ in range(payload)]
    for a,h in enumerate(hist):
        for d,missing in (target-h).items():
            for _ in range(missing):
                j,i,before,y = reserve[d].pop()
                for k in range(i-2,i+3):
                    current[j][k%size] = before[k%size]
                controls[a].append((j,i,y))
                stats['assigned switches'] += 1
    for perm in permutations(range(payload)):
        for tie in product(range(2), repeat=payload):
            v = [x.copy() for x in current]
            for a in perm:
                loss = add(value(v[a]),value(donors[a][tie[a]]),-1)
                v[a][:] = donors[a][tie[a]]
                for j,i,y in controls[a]:
                    assert v[j][i] == 1
                    old = value(v[j])
                    v[j][i] = 0
                    assert all(z <= x for x,z in zip(v[j],y))
                    loss = add(loss, add(old,value(v[j]),-1))
                assert loss == goal
                stats['equal changes'] += 1
            stats['executions'] += 1


for _ in range(8):
    experiment()
for D,r,n,L in product(range(1,9),range(1,9),range(1,10),range(1,151)):
    N = 16*D*r*n
    c = 4*r*L//N
    assert 4*D*n*c <= L
    stats['supply tests'] += 1
print(dict(stats))
