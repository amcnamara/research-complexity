"""Checks on the actual simple-cycle printer. Run without -O."""
from collections import Counter, defaultdict
from io import StringIO
from itertools import combinations, groupby, pairwise
import json
from pathlib import Path
import sys

from simple import build, print_json
from section import Section, project
from network import edge

# Reuse the published link and orientability checks.
base = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(base / "short-stems"), str(base / "linear-mesh")]
from check import sphere
import importlib.util

spec = importlib.util.spec_from_file_location("prior", base / "short-stems" / "verify.py")
prior = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prior)


def manifold(tets):
    keys = [tuple(sorted(t)) for t in tets]
    assert len(set(keys)) == len(tets)
    prior.oriented(keys)
    links = defaultdict(list)
    for tet in keys:
        assert len(set(tet)) == 4
        for i, v in enumerate(tet):
            links[v].append(tet[:i]+tet[i+1:])
    for link in links.values():
        sphere(link)
    return len(links), max(map(len, links.values()))


def clean(xs):
    return [a for a, _ in groupby(xs)]


def circle():
    # Four layers of the boundary of a tetrahedron times a circle.
    out = []
    for j in range(4):
        for t in combinations(range(4), 3):
            for k in range(3):
                out.append(tuple(4*j+i for i in t[:k+1]) +
                           tuple((4*j+4) % 16+i for i in t[k:]))
    return out


def check(tets, walk, *, full=False, serial=False, wind=None):
    manifold(tets)
    proj = {}
    if serial:
        buf = StringIO()
        print_json(dict(tetrahedra=tets, walk=walk), buf)
        out = json.loads(buf.getvalue())
        cycle, new, proj = out["cycle"], out["tetrahedra"], dict(out["projection"])
        del out, buf
    else:
        new = []
        cycle = build(tets, walk, new.append, proj)
    assert cycle[0] == cycle[-1] and len(cycle) >= 4
    assert len(set(cycle)) == len(cycle)-1
    old = {tuple(sorted(s)) for t in tets for i in range(1, 5) for s in combinations(t, i)}
    vertices = set()
    needed = {edge(a, b) for a, b in pairwise(cycle)}
    mark = set(cycle)
    for tet in new:
        vertices.update(tet)
        assert tuple(sorted({proj[v] for v in tet})) in old
        for a, b in combinations(mark.intersection(tet), 2):
            needed.discard(edge(a, b))
    assert not needed and proj.keys() == vertices
    sec = Section(new, proj, root=cycle[0])
    old_edges = {s for s in old if len(s) == 2}
    assert set(sec.cross) == old_edges | {(b, a) for a, b in old_edges}
    for a, b in old_edges:
        assert project(proj, sec.lift([a, b])) == [a, b]
    lifted = sec.lift(walk)
    assert lifted[0] == lifted[-1] == cycle[0] and project(proj, lifted) == clean(walk)
    del sec
    image = clean([proj[v] for v in cycle])
    w = clean(walk)
    if len(w) > 1:
        assert image == w
        assert len(cycle)-1 == 8*(len(w)-1)-2*len({edge(a,b) for a,b in pairwise(w)})
    else:
        assert cycle[0] == w[0] and len(cycle) == 4
    if wind is not None:
        ds = [(proj[b]//4-proj[a]//4+2) % 4-2 for a,b in pairwise(cycle)]
        assert max(map(abs, ds)) <= 1 and sum(ds) == 4*wind
    if full:
        n, peak = manifold(new)
    else:
        n, peak = len(vertices), max(Counter(v for t in new for v in t).values())
    assert n == len(vertices)
    print("W, tets, vertices, peak, cycle, links tested, winding",
          len(w)-1, len(new), n, peak, len(cycle)-1, full, wind)


def forced_links():
    """Check a hierarchy at both endpoints using packed incidence lists."""
    from array import array
    from stress import Ledger
    m = Ledger()
    vertices = array('I')
    cycle = build(list(combinations(range(5), 4)), [0, 1, 0],
                  lambda tet: vertices.extend(sorted(tet)), m, force_network=True)
    n, size = len(m.image), len(vertices)//4
    assert clean(m.image[x] for x in cycle) == [0, 1, 0] and len(cycle) == 15
    head = array('i', [-1])*n
    below = array('i')
    mate = array('i', [-1])*len(vertices)
    faces = {}
    marks = {edge(a, b) for a, b in pairwise(cycle)}
    for i in range(size):
        t = list(vertices[4*i:4*i+4])
        assert len(set(t)) == 4
        for j, v in enumerate(t):
            item = 4*i+j
            below.append(head[v])
            head[v] = item
            x, y, z = t[:j]+t[j+1:]
            key = (x*n+y)*n+z
            k = faces.pop(key, None)
            if k is None:
                faces[key] = item
            else:
                mate[k] = item
                mate[item] = k
    assert not faces and min(mate) >= 0
    parity = bytearray([2])*size
    parity[0] = 0
    todo = [0]
    while todo:
        i = todo.pop()
        for j in range(4):
            other, k = divmod(mate[4*i+j], 4)
            bit = parity[i] ^ ((j+k+1) % 2)
            if parity[other] == 2:
                parity[other] = bit
                todo.append(other)
            assert parity[other] == bit
    assert 2 not in parity
    peak = 0
    for v, p in enumerate(head):
        link = []
        while p >= 0:
            i, j = divmod(p, 4)
            t = tuple(vertices[4*i:4*i+4])
            link.append(t[:j]+t[j+1:])
            p = below[p]
        assert len(link) == len(set(link))
        sphere(link)  # Also excludes more than two tetrahedra at a triangle.
        if v in cycle:
            for t in link:
                for x in t:
                    marks.discard(edge(v, x))
        peak = max(peak, len(link))
    assert not marks
    print("forced closed tets, vertex links, peak, length", size, n, peak, len(cycle)-1)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    s3 = list(combinations(range(5), 4))
    check(s3, [3], full=True)
    check(s3, [0, 0, 1, 0], full=True, serial=True)
    check(s3, [0, 1, 2, 0], full=True)
    check(s3, [0, 1, 0, 2, 0], full=True)
    check(s3, [0, 1, 0, 1, 0, 2, 0, 3, 0])
    check(circle(), [0, 4, 8, 12, 0], full=True, wind=1)
    check(circle(), [0, 12, 8, 4]*2+[0], wind=-2)
    forced_links()
