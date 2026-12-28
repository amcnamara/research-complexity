"""Three distinguishable rim directions with no centre comparisons.
Uses only the fixed port geometry, without a clock or ballot.
"""
from collections import defaultdict, deque
from hashlib import sha256
from itertools import permutations
from math import factorial
from pathlib import Path
import subprocess
import sys


def ports_at_pin():
    root = Path(__file__).resolve().parents[8]
    revision = "65c92b2356fd6c203e4bb7815879cd642ee42c06"
    source = ("programs/uniformity-logic/sprints/bounded-invariance/runs/"
              "logic-dec27/tickets/logic-symmetry-degree/ports.py")
    raw = subprocess.check_output(["git","show",revision+":"+source],cwd=root)
    assert sha256(raw).hexdigest() == (
        "16e28bd0933705a6cadd44345012c3dc31d2a22a68a6797e33790836f56be456")
    assert (root/source).read_bytes() == raw
    sys.path.insert(0,str((root/source).parent))
    import ports
    return ports


def bfs(g, start, limit):
    dist = {start:0}
    q = deque([start])
    while q:
        a = q.popleft()
        if dist[a] < limit:
            for b in g[a]:
                if b not in dist:
                    dist[b] = dist[a]+1
                    q.append(b)
    return dist


def ball(g, start, radius):
    seen = set(bfs(g,start,radius))
    return {v:g[v]&seen for v in seen}


def first_step(g, dist, v):
    while dist[v] > 1:
        v, = (u for u in g[v] if dist[u]+1 == dist[v])
    return v


def geometry(ports,p):
    # Use a region safely within half the circumference.
    side = 17
    ids = range(side*side)
    d = 2*p+1
    right = [i-i%side+(i+1)%side for i in ids]
    up = [(i+side)%(side*side) for i in ids]
    g, blocks = ports.make([i%(p-10) for i in ids],right,up,p)
    _, weak = ports.reader(g,p)
    h = weak(blocks[0][0]).hubs[0]
    tails = {v for _,t,_ in blocks for v in t}
    codes = {x:next(iter(depths))-1 for x,depths in
             ports.terminal_depths(g,h,p-1).items()}
    assert set(codes.values()) == {3,4,5}
    dist = bfs(g,h,8*d)
    rays = {}
    for code,cell,which in [(4,7,0),(5,side-7,0),(3,5*side,1)]:
        v = weak(blocks[cell][0]).hubs[which]
        assert dist[v] == 7*d
        ray = [v]
        while ray[-1] != h:
            w = ray[-1]
            u, = (u for u in g[w] if dist[u]+1 == dist[w])
            ray.append(u)
        ray.reverse()
        assert codes[ray[1]] == code and not (set(ray) & tails)
        for k in range(2*d+1,7*d):
            x = ray[k]
            assert dist[x] == k
            assert {u for u in g[x] if dist[u] <= k} == {ray[k-1]}
        rays[code] = ray
    print("arm, radius choices checked on each of three rays", p, 5*d-1)
    return g,h,rays

def merge_and_read(ports,p,g,h,rays,radius,sigma):
    a = len(sigma)
    pairs = [((i,4),(i+1,5)) for i in range(2*a-1)]
    pairs += [((i,3),(a+t,3)) for i,t in enumerate(sigma)]
    assert len({(i,j) for (i,_),(j,_) in pairs}) == len(pairs)
    remap = {(j,rays[y][radius]):(i,rays[x][radius]) for (i,x),(j,y) in pairs}
    def name(i,v):
        return remap.get((i,v),(i,v))
    part = ball(g,h,radius)
    merged = defaultdict(set)
    observed = {}
    for i in range(2*a):
        copy = {name(i,v):{name(i,w) for w in nb} for v,nb in part.items()}
        observed[i,h] = copy
        for x,nb in copy.items():
            merged[x].update(nb)
    assert all(1 <= len(nb) <= 3 for nb in merged.values())
    members = defaultdict(list)
    for c,obs in observed.items():
        assert ball(merged,c,radius) == obs
        for v in obs:
            members[v].append(c)
    # Only named balls are used in the decoding, no ambient coordinates.
    ports_at = {c:{x:next(iter(depths))-1 for x,depths in
                   ports.terminal_depths(b,c,p-1).items()} for c,b in observed.items()}
    levels = {c:bfs(b,c,radius) for c,b in observed.items()}
    relation = defaultdict(dict)
    for v,cs in members.items():
        if len(cs) == 1:
            continue
        u,w = cs
        for c,other in [(u,w),(w,u)]:
            direction = first_step(observed[c],levels[c],v)
            code = ports_at[c][direction]
            assert code not in relation[c]
            relation[c][code] = other
    first, = [x for x in observed if 5 not in relation[x]]
    path = [first]
    for _ in range(2*a-1):
        path.append(relation[path[-1]][4])
    assert set(path) == set(observed) and 4 not in relation[path[-1]]
    recovered = tuple(path.index(relation[x][3])-a for x in path[:a])
    assert recovered == sigma
    return recovered


def main():
    ports = ports_at_pin()
    for p in [11,12,17]:
        g,h,rays = geometry(ports,p)
        d = 2*p+1
        for radius in [2*d+1,3*d,4*d-1]:
            a = 4
            records = {merge_and_read(ports,p,g,h,rays,radius,sigma)
                       for sigma in permutations(range(a)) if sigma[-1] != 0}
            assert len(records) == factorial(a)-factorial(a-1)
            print("radius, recovered matchings on eight centres",radius,len(records))


if __name__ == "__main__":
    main()
