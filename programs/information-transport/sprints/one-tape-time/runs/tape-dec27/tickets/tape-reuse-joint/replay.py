"""Exercise paired visit replay on a local deterministic toy control.

The prepared tape marks home, cell one and the selector cell. It does not encode
any seed. Branch zero accepts. Branch one checks that the first two bits agree.
"""
from collections import Counter, defaultdict
from itertools import product
from math import prod

from controls import data, pi


def run(D, b):
    # The marker is represented by 2. Ties and marker work are explicit.
    word = D+(b, 2)
    tape = defaultdict(int)
    i, p, state = 0, 0, "first"
    trace = []
    while state not in ("ok", "no"):
        x, old = word[i], tape[p]
        step, move, value = 0, 0, old
        if state == "first" and p == len(D):  # selector guard
            step, move, q = 1, 1, ("skip" if x == 0 else "even")
        elif state == "first":
            if x == 0:
                step, move, q = 1, 1, "second"
            else:
                move, q = 1, "bounce"
        elif state == "bounce":
            move, q = -1, "again"
        elif state == "again":
            move, q = 1, "late"
        elif state == "late":
            step, value, q = 1, x, "second"
        elif state == "second":
            step, move, value, q = 1, 1, old ^ x, "first"
        else:
            assert x == 2 and state in ("skip", "even", "odd")
            q = state
            if p == 1 and old and state != "skip":
                q = "odd" if state == "even" else "even"
            if p:
                move = -1
            else:
                q = "no" if q == "odd" else "ok"
        trace.append((p, i, state, x, old, value, p+move, i+step, q))
        tape[p] = value
        i, p, state = i+step, p+move, q
    assert state == ("no" if b and D[0] != D[1] else "ok")
    return trace


def describe(D, tapes, w, offset):
    def tile(p):
        return (p+offset)//w
    m = len(D)//3
    owners = [tile(p) for p,i,_,_,_,_,_,j,_ in tapes[0] if j > i and i < 3*m]
    heavy = min((t for t,n in Counter(owners[:2*m:2]).items() if 4*n > m),
                default=None)

    def label(t, i):
        return t, (t == heavy and i >= 2*m)
    labels = tuple(label(t,i) for i,t in enumerate(owners))
    pair, events = [], []
    for b,path in enumerate(tapes):
        word, crossing, snapshot = D+(b,2), [], None
        visited = defaultdict(list)
        cells = defaultdict(int)
        seen = []
        for ev in path:
            p,i,_,_,_,value,r,j,q = ev
            visited[label(tile(p),i)].append(ev)
            if j > i and i < 3*m:
                seen.append(label(tile(p),i))
            cells[p] = value
            if tile(p) != tile(r):
                crossing.append((r-p, q, j, word[j]))
            if heavy is not None and i < j == 2*m:
                start = heavy*w-offset
                snapshot = (len(crossing), tile(p) != tile(r), q, (r+offset)%w,
                            word[j], tuple(cells[pos] for pos in range(start,start+w)))
        assert tuple(seen) == labels
        pair.append((tuple(crossing), snapshot, path[-1][-1]))
        events.append(visited)
    assert pair[0][1] == pair[1][1]
    return tuple(pair), labels, events


def test(m=8):
    seeds = list(product(range(2), repeat=m))
    words = [data(u) for u in seeds]
    originals = set(words)
    paths = [tuple(run(D,b) for b in range(2)) for D in words]
    indices = tuple(c for i in range(m) for c in (i,pi(i,m)))+tuple(range(m))
    tally = Counter()
    for width in (3,4,5,6,7,9,12,16,24):
        for off in range(width):
            classes = defaultdict(list)
            labeled = [describe(D,trace,width,off) for D,trace in zip(words,paths)]
            for j,(key,labels,_) in enumerate(labeled):
                classes[key].append(j)
                H = sum(labels[2*i] != labels[2*i+1] for i in range(m))
                R = sum(labels[4*i] != labels[4*i+2] for i in range(m//2))
                assert max(H,R) <= min(len(t[0]) for t in key)
                counts = Counter(labels[:2*m:2])
                split = sum(len({l for l,c in zip(labels,indices) if c == i}) >= 2
                            for i in range(m))
                if key[0][1] is None:
                    d = m.bit_length()-1
                    assert m*m-sum(v*v for v in counts.values()) <= m*d*(H+R+split)
                else:
                    assert 4*split > m
            for key,E in classes.items():
                labels = labeled[E[0]][1]
                assert all(labeled[j][1] == labels for j in E)
                groups = {l:[i for i,x in enumerate(labels) if x == l] for l in labels}
                covered = Counter(c for pos in groups.values() for c in {indices[i] for i in pos})
                single = sum(n == 1 for n in covered.values())
                sizes = [len({tuple(words[j][i] for i in pos) for j in E})
                         for pos in groups.values()]
                assert len(E)**2 <= prod(sizes) * (1 << single)
                tally["classes"] += 1
                if len(E) == 1:
                    continue
                # Enumerate all different projection tuples from two donors.
                pair = (E[0], E[-1])
                choices = [{tuple(words[j][i] for i in pos):j for j in pair}
                           for pos in groups.values()]
                mixed = set()
                for donors in product(*(ch.values() for ch in choices)):
                    assignment = dict(zip(groups, donors))
                    D = tuple(words[assignment[l]][i] for i,l in enumerate(labels))
                    assert D not in mixed
                    mixed.add(D)
                    visits = tuple(run(D,b) for b in range(2))
                    newkey,newlabels,events = describe(D,visits,width,off)
                    assert newkey == key and newlabels == labels
                    for b in range(2):
                        for l in set(events[b]) | set(labeled[E[0]][2][b]):
                            donor = assignment.get(l,E[0])
                            assert events[b][l] == labeled[donor][2][b][l]
                    tally["replayed"] += 1
                    if D not in originals:
                        tally["heavy mix" if key[0][1] else "light mix"] += 1
                        if all(record[-1] == "ok" for record in key):
                            tally["both accept"] += 1
                        if key[0][1] and key[0][1][1]:
                            tally["cut on crossing"] += 1
                        if any(len(visits[b]) != len(paths[pair[0]][b]) for b in range(2)):
                            tally["changed duration"] += 1
    print(dict(tally))
    assert all(tally[f] for f in ("heavy mix","light mix","both accept",
                                 "cut on crossing","changed duration"))


def marked(D, b):
    """A second control checks x[3] = y[3] or z[6] = y[5] at m = 8."""
    assert len(D) == 24
    path = [(p,p,"put",v,0,v,p+1,p+1,"put") for p,v in enumerate(D)]
    path.append((24,24,"put",b,0,0,23,25,(b,0)))
    checks = ((6,19), (13,21))[b]
    parity = 0
    for p in range(23,-1,-1):
        prev = parity
        if p in checks:
            parity ^= D[p]
        q = (b,parity) if p else ("no" if parity else "ok")
        path.append((p,25,(b,prev),2,D[p],D[p],max(0,p-1),25,q))
    return path


def omissions():
    def record(D,width):
        return describe(D,[marked(D,b) for b in (0,1)],width,0)
    zero = data((0,)*8)
    for b,j,pos in ((0,3,6),(1,5,13)):
        other = data(tuple(int(i==j) for i in range(8)))
        for width in (4,32):
            left,labels,_ = record(zero,width)
            right,same,_ = record(other,width)
            assert same == labels and left != right
            if width == 4:
                assert left[1-b] == right[1-b]
                assert all(s[1] is None for s in left)
            else:
                for x,y in zip(left,right):
                    # Only the tape snapshot differs.
                    assert x[0] == y[0] and x[2] == y[2]
                    assert x[1][:-1] == y[1][:-1] and x[1][-1] != y[1][-1]
            mixed = tuple(other[i] if l == labels[pos] else zero[i]
                          for i,l in enumerate(labels))
            result,_,_ = record(mixed,width)
            assert result[b][-1] == "no" and result[1-b][-1] == "ok"
            print("wrong selector after dropping", "its record" if width==4 else "snapshot", b)


if __name__ == "__main__":
    omissions()
    test()
