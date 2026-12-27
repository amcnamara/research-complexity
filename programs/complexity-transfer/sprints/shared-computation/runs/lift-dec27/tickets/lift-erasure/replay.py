"""Structural checks only. Integers within a clause specify falsifying values.
The two fixtures have explicit gate assignments and private words.
"""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

programs = Path(__file__).resolve().parents[7]
prior = (programs / "guaranteed-existence/sprints/proofs-and-total-search/"
         "runs/total-dec25/tickets/ge-surplus-minimal")
sys.path.insert(0, str(prior))
from minimal import Family  # noqa: E402

BITS = (0, 1)


def bad(c, values):
    return all(values[abs(l)] == (l > 0) for l in c)


def specs(inputs, output, fn):
    """The clauses forbidding the wrong output for each listed input."""
    for x in product(BITS, repeat=len(inputs)):
        yield tuple(u if t else -u for u, t in zip(inputs, x)) + (
            -output if fn(*x) else output,)


def xor(a,b):
    return a ^ b


def shares(left, right, seed):
    """One selector AND with two-bit parity encodings on both sides."""
    a,b,*masks = seed
    v = {3:a, 4:left ^ a, 5:b, 6:right ^ b}
    cs = []
    first, second = [], []
    for m,(i,j) in zip(masks,product((3,4),(5,6))):
        r = max(v)+1
        aux, out = r+1, r+2
        v[r], v[aux] = m, m ^ v[j]
        v[out] = m ^ (v[i] & v[j])
        first.append(r)
        second.append(out)
        cs.extend(specs((r,j),aux,xor))
        for bit,h in enumerate((r,aux)):
            # Under i = bit require that h and out agree.
            cs.extend([(i if bit else -i, h, -out), (i if bit else -i, -h, out)])

    def parity(words):
        x,*tail = words
        for y in tail:
            z = max(v)+1
            v[z] = v[x] ^ v[y]
            cs.extend(specs((x,y),z,xor))
            x = z
        return x

    p,q = parity(first),parity(second)
    assert (v[p] ^ v[q]) == (left & right)
    assert len(cs) == 56 and not any(bad(c,v) for c in cs)
    return v,cs,p,q


def strong_fixture():
    good = None
    old = None
    for l,r in product(BITS,repeat=2):
        rows = []
        for seed in product(BITS,repeat=6):
            values,cs,p,q = shares(l,r,seed)
            assert old is None or old == (cs,p,q)
            old = cs,p,q
            rows.append(values)
        pairs = set()
        for i in values:
            assert sum(v[i] for v in rows) == 32
            for j in values:
                if max(Counter((v[i],v[j]) for v in rows).values()) == 16:
                    pairs.add((i,j))
        good = pairs if good is None else good & pairs
    # Two opposite parity tests guarded by D and two clauses forcing D.
    data, aux = q+1, q+2
    cs = cs + [(data,u,v) for u,v in product((p,-p),(q,-q))]
    cs += [(-data,aux), (-data,-aux)]
    base = list(range(3,aux+1))
    sym = {i:i for i in values}
    before, after, designated = [], [], []
    for j,x in enumerate(base):
        y,d = aux+2*j+1, aux+2*j+2
        if x in sym:
            sym[y] = sym[x]
        before.append((-d,x,-y))
        after.extend([(d,x,-y),(-x,y)])
        designated.append((x,y))
    print("AND cases 256,",len(values),"balanced wires,",len(cs),"base clauses")
    return before+after+cs,sym,good,designated


def old_fixture():
    # Each raw bit varies under a complementary name change. Prefix ANDs
    # are deliberately treated as fixed, even if sometimes they vary.
    cs = list(specs((3,4),6,lambda u,v: u & v))
    cs += list(specs((6,5),7,lambda u,v: u & v))
    cs += list(product((7,-7),(8,-8)))
    return cs,{i:i for i in range(3,8)},None,[]


class Fixture(Family):
    def __init__(self, fixture):
        cs,self.sym,self.good,self.designated = fixture
        raw = [(1,-2),(1,-2),(-1,2),(-1,-2)] + cs
        self.paid = 0
        super().__init__(raw)
        assert 3*len(self.final) == 4*self.size
        for idx,(x,y) in enumerate(self.designated,4):
            start, blocks, splits = self.groups['main',idx]
            assert len(blocks) == 3
            last = self.middle[start+2]
            assert last == (splits[-1],x,-y)
            assert self.origin.count(start+2) == 1
            assert self.final[self.origin.index(start+2)] == last
        for stage in (self.triples,self.middle,self.final):
            for c in stage:
                if self.good is None:
                    assert any(self.mobile(x) for x in c)
                else:
                    assert all(any(self.independent(x,y) for y in c if y!=x) for x in c)
        self.witnesses()
        print("repairs",self.paid,"unmodified comparison blocks",len(self.designated),
              "private witnesses",len(self.final),"ports",8*len(self.final))

    def key(self,x):
        return self.sym.get(abs(self.image[abs(x)]))

    def mobile(self,x):
        return self.key(x) in (None,3,4,5)

    def independent(self,x,y):
        i,j = self.key(x),self.key(y)
        return i is None or j is None or (i,j) in self.good

    def replace(self,i,c,need):
        x = next((x for x in c if need[abs(x)]),None)
        if x is None:
            return super().replace(i,c,need)
        self.paid += 1
        assert abs(x) != 2
        def usable(y):
            if self.good is None:
                return self.mobile(x) or self.mobile(y)
            return self.independent(x,y)
        y = next(t for t in c if t!=x and abs(t)!=2 and usable(t))
        z, = [t for t in c if t not in (x,y)]
        super().replace(i,(x,y,z),need)


def local():
    # Check the mask and the legal response for every table, including
    # different preimages of the very same comparison block.
    tables = list(product(BITS,repeat=2))
    images = {}
    cases = 0
    for x,y,z,d in product(tables,repeat=4):
        if x[0]==x[1] and y[0]==y[1]:
            continue
        ts = list(product(BITS,repeat=3))
        block = tuple(int(not (z[i] and x[j] and not y[k])) for i,j,k in ts)
        loss = {t for t in ts if x[t[1]]==y[t[2]]}
        assert len(loss) == 4
        assert all(block[i] for i,t in enumerate(ts) if t in loss)
        images.setdefault(block,set()).add(frozenset(loss))
        for t,a in product(ts,BITS):
            if t not in loss:
                u,v = x[t[1]],y[t[2]]
                assert sum(bad(c,{1:d[a],2:u,3:v}) for c in
                           [(-1,2,-3),(1,2,-3),(-2,3)]) == 1
            cases += 1
    assert any(len(x)>1 for x in images.values())
    print("mixed comparison and missed tuple cases",cases)
    # Check all orientations in the mux, including each wrong output.
    for x,y,r,out in product(BITS,repeat=4):
        w = {1:x,2:r,3:r^y,4:out}
        cs = [(-1,2,-4),(-1,-2,4),(1,3,-4),(1,-3,4)]
        assert any(bad(c,w) for c in cs) == (out != r^(x&y))
    # Distinct complementary name pairs at each of 32 small alphabets.
    for q in range(1,33):
        width = (2*q-1).bit_length()
        full = 2**width - 1
        names = [(i,i^full) for i in range(q)]
        assert len({s for pair in names for s in pair}) == 2*q
        assert all((a^b)==full for a,b in names)


def control():
    # Test the two local cases of the unrestricted degree six-loss rule
    # on all eight falsifying words over one triple (degree eight here).
    rows = list(product(BITS,repeat=3))
    tally = Counter()
    for b in product(list(product(BITS,repeat=2)),repeat=3):
        zero = {c:[t for t in rows if tuple(tab[i] for tab,i in zip(b,t))==c]
                for c in rows}
        full = next((c for c in rows if len(zero[c])>=2),None)
        if full is not None:
            support = [(full,t) for t in rows]
            tally['block'] += 1
        else:
            live = [(c,z[0]) for c,z in zero.items() if z]
            (c,t),(d,u) = live[:2]
            i = next(j for j in range(3) if t[j]!=u[j])
            support = [(c if a[i]==t[i] else d,a) for a in rows]
            tally['opposed'] += 1
        assert len(set(support))==8
        assert sum(t not in zero[c] for c,t in support)<=6
        assert all(any(t==a for c,t in support) for a in rows)
    print("six-loss control",dict(tally))
    assert tally == {'block':56,'opposed':8}


if __name__ == "__main__":
    control()
    local()
    Fixture(old_fixture())
    Fixture(strong_fixture())
