"""Use just the printed simplices and projection to lift old edge words."""

from collections import defaultdict
from itertools import combinations, groupby, pairwise


def project(projection, walk):
    return [k for k, _ in groupby(projection[v] for v in walk)]


class Section:
    def __init__(self, tetrahedra, projection, root=None):
        """One based representative per old vertex, optionally pinning one."""
        self.projection = projection
        self.cross = {}
        reps, forest, comp = {}, defaultdict(list), {}
        if root is not None:
            reps[projection[root]] = root

        def find(x):
            while x != comp[x]:
                comp[x] = comp[comp[x]]
                x = comp[x]
            return x

        for t in tetrahedra:
            for x in t:
                comp.setdefault(x, x)
                reps.setdefault(projection[x], x)
            for x, y in combinations(t, 2):
                a, b = projection[x], projection[y]
                if a != b:
                    if (a, b) not in self.cross:
                        self.cross[a, b] = (x, y)
                        self.cross[b, a] = (y, x)
                else:
                    u, v = find(x), find(y)
                    if u != v:
                        comp[u] = v
                        forest[x].append(y)
                        forest[y].append(x)
        self.reps = reps
        self.parent = {x: None for x in reps.values()}
        todo = list(self.parent)
        while todo:
            x = todo.pop()
            for y in forest[x]:
                if y not in self.parent:
                    self.parent[y] = x
                    todo.append(y)
        if self.parent.keys() != comp.keys():
            raise ValueError("a vertex inverse image is disconnected")

    def down(self, x):
        out = []
        while x is not None:
            out.append(x)
            x = self.parent[x]
        return out

    def lift(self, old):
        out = [self.reps[old[0]]]
        for a, b in pairwise(old):
            if a != b:
                x, y = self.cross[a, b]
                out.extend(self.down(x)[-2::-1])
                out.extend(self.down(y))
        return out
