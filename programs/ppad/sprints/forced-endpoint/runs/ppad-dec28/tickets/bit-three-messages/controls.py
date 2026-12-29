"""Finite adverse tests for the message restriction and the cut simulation."""
from collections import defaultdict
from itertools import product


def trim_test():
    # A word has two letters, each from a four-symbol alphabet.
    universe = tuple(product(range(4), repeat=2))
    cuts = retained = 0
    for mask in range(1, 1 << len(universe)):
        C = [w for j, w in enumerate(universe) if mask >> j & 1]
        # At a boundary before the last letter, keep a mate which
        # agrees on the block, then differs in every remaining letter.
        groups = defaultdict(list)
        for x in C:
            groups[x[0]].append(x)
        classes = defaultdict(list)
        for x in C:
            if not any(x[0] != y[0] and x[1] != y[1] for y in C):
                continue
            tail = groups[x[0]]
            y = next((t for t in tail if t != x), None)
            if y is None:
                continue
            # A variable-length message from x only. Its mate need
            # not send this message if asked to speak instead.
            message = format(x[0]^x[1], "b")[:1+x[1]%2]
            pos = ((x[1]^y[1]) & -(x[1]^y[1])).bit_length()-1
            classes[message,pos,x[1] >> pos & 1].append((x,y))
            retained += 1
        for pairs in classes.values():
            for (x,_),(_,y) in product(pairs,repeat=2):
                assert x[1] != y[1]
                cuts += 1
    return retained,cuts


def samples():
    count = 0
    for p in range(1,80):
        for r in range(1,6):
            h = next(i for i in range(2,p+2) if i**r >= p+1)
            for t in range(p+1):
                lo,hi = 0,p
                for _ in range(r):
                    # Current possibilities are the integers in [lo,hi].
                    step = (hi-lo+h)//h
                    probes = list(range(lo+step,hi+1,step))
                    assert len(probes) < h
                    hits = sum(z <= t for z in probes)
                    lo,hi = ([lo]+probes)[hits], (probes+[hi+1])[hits]-1
                    assert lo <= t <= hi
                assert lo == hi == t
                count += 1
    return count


def verify_network(owner, parents):
    # Gate index is topological order. All gates are XOR, with copying
    # as the unary case. The pins are vertices 0,1,2.
    nodes = range(len(owner))
    pins = range(3)
    P,S = 0,1
    out = [set() for _ in nodes]
    for i, row in enumerate(parents):
        for j in row:
            out[j].add(i)
    ports = [{i for i in nodes if owner[i] == a and
              any(owner[j] != a for j in out[i])} for a in (P,S)]

    def possible(cut):
        free = set()
        for i in nodes:
            if i not in cut and (i in pins or any(
                    j in free and owner[i] == owner[j] for j in parents[i])):
                free.add(i)
        return free

    def marked(free, local):
        reached = set()
        for i in nodes:
            for j in parents[i]:
                if ((j in ports[P] & free and owner[i] == S)
                        or (j in reached and (not local or owner[j] == owner[i]))):
                    reached.add(i)
        return ports[S] & reached

    # Precompute truth tables for each local vertex after substituting
    # its own pins, with one argument for each opposite producer.
    runs = []
    for inp in product(range(2),repeat=3):
        values = list(inp)
        for i in range(3,len(owner)):
            values.append(sum(values[j] for j in parents[i])%2)
        tables = [[] for _ in nodes]
        private = []
        for a in (P,S):
            private.append(tuple(inp[i] for i in pins if owner[i] == a))
            incoming = sorted(ports[1-a])
            for args in product(range(2),repeat=len(incoming)):
                state = dict(zip(incoming,args))
                for i in nodes:
                    if owner[i] == a:
                        state[i] = inp[i] if i in pins else sum(state[j] for j in parents[i])%2
                        tables[i].append(state[i])
        runs.append((values,private,[tuple(t) for t in tables]))
    checks = flaws = 0
    for bits in range(1 << len(owner)):
        cut = {i for i in nodes if bits >> i & 1}
        free = possible(cut)
        for local in (False,True):
            need = marked(free,local)
            if need & free:
                continue
            seen1,seen2 = {},{}
            for values,private,tables in runs:
                def summary(a):
                    return tuple(tables[i] for i in sorted(cut) if owner[i] == a)
                unmarked = tuple(values[i] for i in sorted(ports[S]-need))
                key = private[S],summary(P)
                if seen1.setdefault(key,unmarked) != unmarked:
                    assert local
                    flaws += 1
                    break
                key = private[P],unmarked,summary(S)
                all_P = tuple(values[i] for i in nodes if owner[i] == P)
                assert seen2.setdefault(key,all_P) == all_P
                checks += int(not local)
    return checks,flaws


if __name__ == "__main__":
    print("retained words, cross pairs", trim_test())
    print("sampling intervals", samples())
    # In the relay, x is a predecessor pin and y,z are successor pins.
    relay = ((0,1,1,1,0,1,0), ((),(),(),(0,1),(3,),(4,2),(5,)))
    fanout = ((0,1,1,1,0,1,0,1,0),
              ((),(),(),(0,1),(3,),(4,2),(5,4),(6,3),(7,5)))
    for name, network in (("relay",relay),("fanout",fanout)):
        checks,flaws = verify_network(*network)
        assert checks and flaws
        print(name,"runs on cuts, failures of local rule",checks,flaws)
