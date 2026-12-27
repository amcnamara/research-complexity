"""Geometric checks for patches.md and matched-lists.md. No lifting premises."""
from itertools import product
from collections import deque
from math import ceil
from fractions import Fraction

def grid(p, S, q):
    assert q > 10*S*p
    # Uniform grid bands at all centers even if the origin is absent.
    points={}
    for a in range(p):
        for x in range((a*q + S*p//10 + p-1)//p, (a*q+4*S*p//10)//p+1):
            assert 10*(p*x-q*a) >= p*S and 10*(p*x-q*a) <= 4*p*S
            points[x]=p*x-q*a
    count=0
    for y,v in points.items():
        mid=set()
        for x,u in points.items():
            if x+1 not in points:
                continue
            z=((x-2*y) if 100*(u-2*v)<8*p*S else (x+1+2*y))%q
            assert z not in mid and z not in points
            assert (z+2*y+1)%q==x+1 or (z-2*y)%q==x+1
            mid.add(z)
        count+=len(mid)
    # A transposed step has band membership reversed, ruling out cross-collisions.
    return count

def links(p,M,q):
    S=100000*M**3
    assert q>10*S*p
    sites=set()
    tails=0
    for a,b in product(range(p),repeat=2):
        if a==b==0:
            continue
        for j in range(M):
            for which,x0,y0 in [(0,120,120),(1,110,145)]:
                x=ceil(Fraction(a*q,p)+S*Fraction(x0,1000))
                y=ceil(Fraction(b*q,p)+S*Fraction(y0*M+j,1000*M))
                A,B,X,Y=(a+2*b,b,x+2*y,y) if which==0 else (a,b+2*a,x,y+2*x)
                for aa,bb,xx,yy in [(a,b,x,y),(A%p,B%p,X%q,Y%q)]:
                    u=xx*p-aa*q
                    v=yy*p-bb*q
                    assert 10*u>=p*S and 10*u<=4*p*S
                    assert 100*v>11*p*S and 10*v<=4*p*S
                    assert 100*u<13*p*S or 100*u>35*p*S
                    tag=aa,bb,100*u<13*p*S,yy
                    assert tag not in sites
                    sites.add(tag)
                tails+=1
    return tails


def port_graph(q):
    """The original eight-port graph, retaining each matching edge."""
    graph = {}
    def join(x, y):
        assert x != y and y not in graph.get(x, set())
        graph.setdefault(x, set()).add(y)
        graph.setdefault(y, set()).add(x)
    for x, y in product(range(q), repeat=2):
        for i in range(8):
            join((x, y, i), (x, y, (i+1) % 8))
        for a in range(2):
            join((x, y, a), ((x+2*y+a) % q, y, 4+a))
            join((x, y, a+2), (x, (y+2*x+a) % q, 6+a))
    assert len(graph) == 8*q*q and all(len(row) == 3 for row in graph.values())
    return graph


def connected(graph, vertices):
    reached = {next(iter(vertices))}
    queue = deque(reached)
    while queue:
        for v in graph[queue.popleft()]:
            if v in vertices and v not in reached:
                reached.add(v)
                queue.append(v)
    return reached == vertices


def strip_counts(q):
    graph = port_graph(q)
    total, cuts = 0, 0
    for length in range(1, (q-1)//4+1):
        groups = [{(x, 0, i) for i in range(8)} for x in range(length)]
        for extra in range(4):
            last = {(length, 0, 5+i) for i in range(extra)}
            parts = groups + ([last] if extra else [])
            inside = set.union(*parts)
            outside = graph.keys() - inside
            border = {(v, w) for v in inside for w in graph[v] if w in outside}
            assert len(border) == 4*length+extra and len(inside) == 8*length+extra
            assert (0, 0, 0) in inside and len(inside) < len(outside)
            assert connected(graph, inside) and connected(graph, outside)
            prefix = set()
            for part in parts[:-1]:
                prefix.update(part)
                bridge = [(v, w) for v in prefix for w in graph[v]
                          if w in inside and w not in prefix]
                assert len(bridge) == 1 and bridge[0][0][2] == 1 and bridge[0][1][2] == 5
            total += 1
            cuts += len(border)
    return total, cuts


if __name__ == "__main__":
    steps = ends = 0
    for p in (3, 5, 11):
        for s, gap, alphabet in [(100, 1, 2), (500, 71, 3), (1000, 103, 7)]:
            steps += grid(p, s, 10*p*s+gap)
            ends += links(p, alphabet, 10*p*100000*alphabet**3+gap)
    print("horizontal unit steps, links", steps, ends)
    scores = [strip_counts(q) for q in range(5, 34)]
    print("strips, boundary edges", sum(a for a, _ in scores), sum(b for _, b in scores))
