"""Structural replay for paired signed guards. Each signed integer is a
falsification test (+i means bit i is one). No search for a refutation.
The published witness constructor is unchanged. Local overrides below choose
the last slot during repair and insert optional intermediate chain positions.
"""
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
import sys

programs = Path(__file__).resolve().parents[7]
prior = (programs / "guaranteed-existence/sprints/proofs-and-total-search/"
         "runs/total-dec25/tickets/ge-surplus-minimal")
sys.path.insert(0, str(prior))
from minimal import Family, edge, literal  # noqa: E402

SWAP = 2


class Common(Family):
    def replace(self, i, clause, need):
        # Variable 2 has no deficit and is always last if it occurs.
        q = tuple(sorted(clause, key=lambda x: abs(x) == SWAP))
        if SWAP in map(abs, q):
            assert not need[SWAP]
        super().replace(i, q, need)

    def __init__(self, raw, extra):
        super().__init__(raw)
        if not extra:
            return
        # Keep all unpadded positions. Rebuild the implication section in
        # dependency order so the original private witness code applies.
        self.image = self.image[:self.size0+1]
        m = len(self.triples)
        before = self.edges
        old = self.owner
        self.owner = old[:m]
        self.middle = self.middle[:m]
        self.edges = []

        def append(idx, p, q, private):
            self.edges.append((len(self.middle), p, q, *private))
            self.middle.extend(edge(p, q, *private))
            self.owner.extend([idx]*7)

        target = next(e[0] for e in before if abs(e[1]) != SWAP)
        for start, p, q, *private in before:
            if start == target:
                for _ in range(extra):
                    h = self.fresh(literal(self.image,p))
                    group = [self.fresh(self.one) for _ in range(5)]
                    append(old[start],p,h,group)
                    p = h
            append(old[start],p,q,private)

        self.size0 = len(self.image)-1
        cap = Counter(abs(x) for clause in self.middle for x in clause)
        assert len(cap) == self.size0 and set(cap.values()) <= {2,3,4}
        host = {}
        for i,clause in enumerate(self.middle):
            for x in clause:
                host.setdefault(abs(x),i)
        deficit = defaultdict(Counter)
        for x,c in cap.items():
            if c < 4:
                deficit[host[x]][x] = 4-c
        self.final, self.origin, self.replacements = [], [], []
        for i,clause in enumerate(self.middle):
            self.replace(i,clause,deficit[i])
        self.size = len(self.image)-1
        self.check_projection()


def aligned(left,right):
    assert len(left) == len(right)
    changed = []
    for i,(u,v) in enumerate(zip(left,right)):
        assert tuple(map(abs,u)) == tuple(map(abs,v))
        for a,b in zip(u,v):
            if a != b:
                assert a == -b and abs(a) == SWAP
                changed.append((i,a))
    assert len(changed) == 2 and changed[0][1] == -changed[1][1]
    assert changed[0][0] != changed[1][0]
    return [i for i,_ in changed]


def block_columns(clauses,tables):
    return tuple(not all(tab[j] == int(x > 0) for x,j,tab in zip(
                 C,indices,(tables[abs(lit)] for lit in C)))
                 for C in clauses for indices in product((0,1),repeat=3))


def replay(other, fresh, extra):
    u = max(abs(x) for C in other for x in C)
    filler = [(-(u+2*i+1),-(u+2*i+2)) for i in range(fresh)]
    square = list(product((1,-1),(2,-2)))
    rest = square[1:] + other + filler
    easy = Common([(1,2)] + rest,extra)
    hard = Common([(1,-2)] + rest,extra)
    assert easy.image == hard.image
    assert easy.edges == hard.edges
    assert easy.replacements == hard.replacements
    assert easy.origin == hard.origin
    for key in ("triples","middle","final"):
        changes = aligned(getattr(easy,key),getattr(hard,key))
    M = len(rest)+1
    expected = 435*M+60*(2+sum(map(len,rest)))-15*(u+2*fresh)+12*extra
    for f in (easy,hard):
        assert f.size == expected
        assert 3*len(f.final) == 4*f.size
        assert len(set(map(frozenset,f.final))) == len(f.final)
        assert all(len(set(map(abs,C))) == 3 for C in f.final)
        assert Counter(abs(x) for C in f.final for x in C) == Counter(
            {i:4 for i in range(1,expected+1)})
        assert Counter(x for C in f.triples for x in C if abs(x)==SWAP) == {2:4,-2:4}
        assert Counter(x for C in f.final for x in C if abs(x)==SWAP) == {2:2,-2:2}
        f.check_projection()
        f.witnesses()  # every final clause after all modifications

    first = [easy.final[i] for i in changes]
    second = [hard.final[i] for i in changes]
    scope = sorted({abs(x) for C in first for x in C})
    assert len(scope) == 5
    distances = set()
    for columns in product(list(product((0,1),repeat=2)),repeat=len(scope)):
        b = dict(zip(scope,columns))
        p,q = block_columns(first,b),block_columns(second,b)
        distances.add(sum(x != y for x,y in zip(p,q)))
    assert distances == {0,2,4,6,8,10,12,16}
    # On the hard image the old 11 is selected, so only easy Main fails.
    cols = {}
    for v in scope:
        sym = easy.image[v]
        assert abs(sym) in (1,2,easy.one)
        bit = int(sym > 0)
        cols[v] = (bit,bit)
    assert block_columns(first,cols) == (False,)*8+(True,)*8
    assert block_columns(second,cols) == (True,)*16
    print("extra, N, triples per signing, ports, changed triples (zero-based)",
          extra,expected,len(easy.final),8*len(easy.final),changes)


if __name__ == "__main__":
    four = list(product((3,-3),(4,-4)))
    eight = list(product((3,-3),(4,-4),(5,-5)))
    replay(four,0,0)
    replay(eight,2,1)
    replay(four,1,174)
    for gap in range(2088,2088+525,3):
        d = (44*(gap//3)) % 175
        assert 0 <= d <= 174 and (gap-12*d)%525 == 0 and gap >= 12*d
    print("all 175 admissible residues covered")
