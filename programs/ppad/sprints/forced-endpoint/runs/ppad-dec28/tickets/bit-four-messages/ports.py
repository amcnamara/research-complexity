"""Exhaust small circuits and all their cuts, with repeated returns."""
from itertools import product


def subsets(nodes):
    nodes = tuple(nodes)
    for mask in range(1 << len(nodes)):
        yield {v for j,v in enumerate(nodes) if mask >> j & 1}


def circuit(owner, parents):
    nodes = range(len(owner))
    pins = [v for v in nodes if not parents[v]]
    out = [{j for j in nodes if i in parents[j]} for i in nodes]
    ports = [{v for v in nodes if owner[v] == side and
              any(owner[w] != side for w in out[v])} for side in (0,1)]

    def leads(v, local):
        seen = {w for w in out[v] if owner[w] != owner[v]}
        for z in nodes:
            if z in seen:
                seen.update(w for w in out[z] if not local or owner[w] == owner[z])
        return seen

    def open_ports(cut):
        live = set()
        for z in nodes:
            if z not in cut and (z in pins or any(u in live and owner[u] == owner[z]
                                                   for u in parents[z])):
                live.add(z)
        return (live & ports[0], live & ports[1])

    def run(inp):
        bits = dict(zip(pins,inp))
        for v in nodes:
            if parents[v]:
                bits[v] = sum(bits[u] for u in parents[v])%2
        tables = [[] for _ in nodes]
        private = []
        for side in (0,1):
            private.append(tuple(bits[v] for v in pins if owner[v] == side))
            # Full local tables give valid summaries. Irrelevant arguments repeat.
            incoming = sorted(ports[1-side])
            for values in product(range(2),repeat=len(incoming)):
                state = dict(zip(incoming,values))
                for v in nodes:
                    if owner[v] != side:
                        continue
                    state[v] = bits[v] if v in pins else sum(state[u] for u in parents[v])%2
                    tables[v].append(state[v])
        return bits,private,list(map(tuple,tables))

    runs = [run(inp) for inp in product(range(2),repeat=len(pins))]
    total = invalid = 0
    for local in (False,True):
        follow = [leads(i,local) for i in nodes]
        for T in subsets(nodes):
            S,P = open_ports(T)
            late = {v for v in P if any(v in follow[u] for u in S)}
            if any(follow[v] & S for v in late):
                continue
            early = P-late
            known = [{} for _ in range(4)]
            for bits,private,tables in runs:
                def summary(side):
                    return tuple(tables[v] for v in sorted(T) if owner[v] == side)
                def values(group):
                    return tuple(bits[v] for v in sorted(group))
                def owned(side):
                    return tuple(bits[v] for v in nodes if owner[v] == side)
                steps = [
                    ((private[1],summary(0)),values(early)),
                    ((private[0],summary(1),values(early)),values(S)),
                    ((private[1],summary(0),values(S)),owned(1)),
                    ((private[0],summary(1),values(early),values(late)),owned(0))]
                if any(view.setdefault(key,expected) != expected
                       for view,(key,expected) in zip(known,steps,strict=True)):
                    assert local
                    invalid += 1
                    break
                total += int(not local)
    return total,invalid


def packing():
    # Two starting ports, two middle ports, two ending ports.
    # Each role has two unit pins feeding arbitrary subsets of its ports.
    # The first two ports can both reach the first middle port, but only
    # the second can reach the second middle port. Both can lead to either end.
    triples = [(a,b,c) for a,b,c in product(range(2),repeat=3) if a >= b]
    def linkable(arcs, ends):
        return any(len(set(assignment)) == len(assignment)
                   and all((q,e) in arcs for q,e in zip(assignment,ends,strict=True))
                   for assignment in product(range(2),repeat=len(ends)))
    cases = tight = gains = 0
    small = list(subsets(product(range(2),repeat=2)))
    for graph in product(small,repeat=3):
        used = [[] for _ in range(3)]
        assigned = [set() for _ in range(3)]
        while True:
            available = []
            for i in range(3):
                good = {e for e in range(2) if linkable(graph[i],used[i]+[e])}
                available.append(good)
                if used[i]:
                    gains += len(good - {e for q,e in graph[i] if q not in assigned[i]})
                # A pin cut of capacity at most the current packing size
                # simultaneously blocks every nonaugmentable endpoint.
                cut = {q for q,e in graph[i] if e not in good}
                assert len(cut) <= len(used[i])
            t = next((t for t in triples if all(t[i] in available[i] for i in range(3))),None)
            if t is None:
                break
            for i,e in enumerate(t):
                used[i].append(e)
                q = next((q for q in range(2) if q not in assigned[i] and
                          (q,e) in graph[i]),None)
                if q is not None:
                    assigned[i].add(q)
        cost = 3*len(used[0])
        blocked = [{q for q,e in graph[i] if e not in available[i]} for i in range(3)]
        assert sum(map(len,blocked)) <= cost
        live = [{e for q,e in graph[i] if q not in blocked[i]} for i in range(3)]
        assert not any(all(t[i] in live[i] for i in range(3)) for t in triples)
        tight += cost > 0 and sum(map(len,blocked)) == cost
        cases += 1
    return cases,tight,gains


if __name__ == "__main__":
    relay = ((0,1,0,1,0,1,0,1,0), ((),(),(),(0,1),(3,),(4,),(5,2),(6,),(7,)))
    reused = ((0,1,0,1,0,1,0,1,0,1,0),
              ((),(),(),(0,1),(3,),(4,),(5,2),(6,3),(7,4),(8,3),(9,6)))
    for name,net in (("relay",relay),("reuse",reused)):
        result = circuit(*net)
        print(name,"valid runs, failed local cuts",result)
        assert min(result) > 0
    print("three independent routes",packing())
