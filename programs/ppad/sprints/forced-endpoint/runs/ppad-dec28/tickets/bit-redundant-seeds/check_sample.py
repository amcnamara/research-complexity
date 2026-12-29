"""Exact conditional two-sample laws and a control for uniform sampling."""
from collections import Counter, defaultdict
from itertools import product


def joint():
    # An address with prescribed parity on nine positions. Each of
    # two samples has two independent labels, with depth two per label.
    m = 9
    labels = tuple(product(range(4), repeat=2))
    words = range(1 << m)

    def path(x, z):
        i = 2*z
        b = (x >> i) & 1
        if z == 2 and not b:
            return ((i,b),)
        j = (i+1+b+z) % m
        return ((i,b), (j,(x >> j) & 1))

    def record(x, pair):
        return tuple((z,path(x,z)) for z in pair)

    trace = {x:tuple(record(x,p) for p in labels) for x in words}
    num = {h:j for j,h in enumerate(set(h for a in trace.values() for h in a))}
    obs = {x:tuple(num[h] for h in a) for x,a in trace.items()}
    blocks = defaultdict(list)
    for x in words:
        for h in obs[x]:
            blocks[h].append(x)
    tests = unequal = mixed = misses = changes = 0
    for rec,h in num.items():
        sites = {i for _,seq in rec for i,_ in seq}
        yset = blocks[h]
        assert len(yset) == 2**(m-len(sites))
        for rhs in range(2):
            xset = [x for x in yset if x.bit_count() % 2 == rhs]
            assert 2*len(xset) == len(yset)
            base = Counter(j for y in yset for j in obs[y])
            for i in range(m):
                prefix = (1 << i)-1
                pc = Counter(y & prefix for y in yset)
                sc = Counter(x & ~prefix for x in xset)
                hybrids = {a | b: pa*pb for a,pa in pc.items() for b,pb in sc.items()}
                assert sum(hybrids.values()) == len(xset)*len(yset)
                unequal += any(hybrids.get(y,0) != len(xset) for y in yset)
                # Replacing the full hybrid by uniform within the block
                # can change the word law. New transcripts still agree.
                tally = Counter()
                for x,c in hybrids.items():
                    for j in obs[x]:
                        tally[j] += c
                assert tally == {j:v*len(xset) for j,v in base.items()}
                tests += 1
                mixed += sum(hybrids.values())
                if i not in sites:
                    misses += 1
                    changes += sum(c for x,c in hybrids.items() if x >> i & 1)
    assert unequal and misses and changes
    return len(num), tests, unequal, mixed, misses


def masks():
    # For each list of labels group by the true observation, including
    # the locations read. A guess wins once per distinct transcript.
    cases = words = edges = 0
    for h in range(1,6):
        end = 1 << h
        vals = range(end)
        for x in vals:
            succ = lambda z: end | (x & ~z)
            arrows = [(z,succ(z)) for z in range(2*end)
                      if z == 0 and z != succ(z)]
            assert arrows == [(0,end+x)]
            edges += 1
            assert succ(0) == end+x
        for t in range(1,4):
            wins = 0
            for labels in product(vals, repeat=t):
                read = 0
                for z in labels:
                    read |= end-1-z
                wins += len({x & read for x in vals})
                words += end
                cases += 1
            # The separate leading input bits are ignored by both proposals.
            assert wins == (2**(t+1)-1)**h
    return edges, cases, words


if __name__ == "__main__":
    print("transcripts, joint tests, unequal laws, word pairs, missed sites",joint())
    print("graphs, samples, labelled inputs",masks())
