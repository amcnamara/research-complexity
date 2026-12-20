"""Uniform projective feedback functions and small exact controls, no advice."""
from fractions import Fraction as F
from itertools import product
from math import prod


def mul2(a, b, r):
    """Tower multiplication. r is the binary field dimension, a power of 2."""
    if r == 1:
        return a & b
    h = r//2
    u, v = a % (1 << h), a >> h
    x, y = b % (1 << h), b >> h
    c = 1 << (h-1)
    p = mul2(v, y, h)
    return (mul2(u, x, h) ^ mul2(p, c, h)) | (
        (mul2(u, y, h) ^ mul2(v, x, h) ^ p) << h)


def power(a, j, r):
    out = 1
    while j:
        if j & 1:
            out = mul2(a, out, r)
        a = mul2(a, a, r)
        j >>= 1
    return out


def answer(word, n, j):
    """Alice on the canonical binary representative and the received index."""
    r = 1 << ((n//2).bit_length()-1)
    mask = (1 << r) - 1
    a, b = word & mask, (word >> r) & mask
    return (power(a,j,r) & b).bit_count() % 2


def field(s, e):
    """Prime s, degree e. Enumerate monic polynomials and trial divisors."""
    size = s**e
    def digits(x):
        return [(x//s**i) % s for i in range(e)]
    def pack(p):
        return sum((x % s)*s**i for i,x in enumerate(p))
    def rem(p, mod):
        p = p[:]
        d = len(mod)-1
        while len(p)>d:
            v = p.pop()
            for i in range(d):
                p[len(p)-d+i] = (p[len(p)-d+i] - v*mod[i]) % s
        return p
    def irreducible(f):
        for d in range(1,e//2+1):
            for g in product(range(s),repeat=d):
                if not any(rem(f, list(g)+[1])):
                    return False
        return True
    f = next(digits(i)+[1] for i in range(size) if irreducible(digits(i)+[1]))
    add, mul = {}, {}
    for a,b in product(range(size), repeat=2):
        x,y = digits(a), digits(b)
        add[a,b] = pack([u+v for u,v in zip(x,y)])
        p = [0]*(2*e-1)
        for i,u in enumerate(x):
            for h,v in enumerate(y):
                p[i+h] += u*v
        mul[a,b] = pack(rem(p,f))
    return add,mul


def root64(x):
    l, h = 0, x+1
    while l+1<h:
        m = (l+h)//2
        if m**64 <= x:
            l = m
        else:
            h = m
    return l


def move(g, word):
    return sum(((word>>i)&1)<<v for i,v in enumerate(g))


class Projective:
    """Construction for the specified prime and extension degree."""
    def __init__(self,s,e):
        add,mul = field(s,e)
        z = s**e
        inv = {a:next(b for b in range(1,z) if mul[a,b]==1) for a in range(1,z)}
        def div(x,y):
            return mul[x,inv[y]] if y else z
        group = set()
        for a,b,c,d in product(range(z),repeat=4):
            if mul[a,d] != mul[b,c]:
                line = tuple(div(add[mul[a,i],b],add[mul[c,i],d]) for i in range(z))
                group.add(line + (div(a,c),))
        self.n = z+1
        self.k = s+1
        self.group = sorted(group)
        self.edges = sorted({sum(1<<i for i in g[:s]) + (1<<g[z]) for g in group})
        self.ids = {edge:i+1 for i,edge in enumerate(self.edges)}
        self.cap = root64(1 << (23*self.k))
        self.width = len(self.edges).bit_length()
        self.length = 1 + self.width*self.cap

    def canonical(self, d):
        return min(move(g,d) for g in self.group)

    def index(self, mask):
        active = [e for e in self.edges if 32*(mask & e).bit_count() <= self.k]
        if len(active)>self.cap:
            return 1 << (self.length-1)
        ids = min(sorted(self.ids[move(g,e)] for e in active) for g in self.group)
        return sum(v << (i*self.width) for i,v in enumerate(ids))

    def mass(self,x,d,mask,labels,tags):
        """Exact conditional probability of a valid report, represented as bitmasks."""
        assert labels & ~mask == 0
        j = self.index(mask)
        intended = answer(self.canonical(d),self.n,j)
        agree = tags.bit_count() % 2 == intended
        t = mask.bit_count()
        wrong = ((labels ^ x) & mask).bit_count()
        return F((3 if agree else 1)*(2**2048-1)**(t-wrong),
                 1 << (2*self.n+1+2048*t))

    def generate(self,d,mask,labels,random_bits):
        """Use random_bits(t) supplying t fresh fair bits as an integer."""
        j = self.index(mask)
        reply = answer(self.canonical(d),self.n,j)
        head = random_bits(self.n-1)
        bit = (head.bit_count() + reply + (random_bits(2)==0)) % 2
        return mask, labels, (head << 1) | bit


def from_length(n):
    """Return the uniform design or None outside the length sequence."""
    if n < 3:
        return None
    s = next(i for i in range(2, n) if (n-1) % i == 0)
    t,e = n-1,0
    while t%s==0:
        t //= s
        e += 1
    if t != 1 or not s**(8*e) <= 2**(3*(s+1)) < s**(8*(e+1)):
        return None
    return Projective(s,e)


def controls():
    assert from_length(8).n == 8 and from_length(10) is None
    for r in [1,2,4,8]:
        c = 1 << (r-1)
        for a in range(1 << r):
            assert mul2(a,a,r)^a != c
            if a:
                assert power(a,(1 << r)-1,r) == 1
    # Uniform 8-bit raw words, first 8 exponent positions, all signed products.
    signs = [[(-1)**answer(d,8,j) for j in range(8)] for d in range(256)]
    for subset in range(1,256):
        avg = F(sum(prod(row[j] for j in range(8) if subset>>j&1)
                    for row in signs),256)
        assert 0 <= avg <= F(subset.bit_length()-1,16)
    for choices in product((-1,1), repeat=8):
        mean = F(sum(prod(16+c*s for c,s in zip(choices,row))
                     for row in signs),256*16**8)
        assert mean <= 1+F(7,16)*F(17,16)**8
    # Toy projective instance, separate from the asymptotic size schedule.
    model = Projective(3,2)
    assert len(model.group)==720 and len(model.edges)==30
    assert model.cap==2 and model.length==11
    indices = [model.index(i) for i in range(1024)]
    words = [model.canonical(d) for d in range(1024)]
    assert max(indices)==1024 and 0 in indices
    table = {(d,j):answer(d,10,j) for d in set(words) for j in set(indices)}
    for g in model.group:
        for i in range(1024):
            j = move(g,i)
            assert indices[i]==indices[j] and words[i]==words[j]
    for i in range(1024):
        d = (i*13+47)%1024
        x = 677
        l = i & 769
        a = model.mass(x,d,i,l,0)
        b = model.mass(x,d,i,l,1)
        assert max(a,b)==3*min(a,b)
        for coin in range(4):
            _,_,c = model.generate(d,i,l,lambda t: 111 if t==9 else coin)
            assert c.bit_count()%2 == table[words[d],indices[i]]^(coin==0)
    assert 17**32 < 2**3 * 16**32
    print("tower inputs 278, products 255, signed tests 256")
    print("transported pairs",720*1024,"distinct indices",len(set(indices)),
          "tag samples",4*1024)


if __name__ == "__main__":
    controls()
