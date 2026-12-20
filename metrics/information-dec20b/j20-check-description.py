"""Nonnormal exact word source, invisible growth and paid step test."""
from fractions import Fraction as F
from itertools import product

E = range(3)
stationary = (F(1,3),)*3
u, v = (1, -1, 0), (1, 1, -2)
T = tuple(tuple(F(int(i == j), 2)+F(1,6)+F(u[i]*v[j],24) for j in E) for i in E)
assert min(map(min,T)) == F(1,12)


def step(x):
    return tuple(sum(x[i]*T[i][j] for i in E) for j in E)


def letter(x, b):
    return step([a*(F(1,300)+F(99,100)*int(i == b)) for i, a in enumerate(x)])


def normalize(x):
    return tuple(t/sum(x) for t in x)


def clean_with_invisible(word, visibility):
    x, hidden = stationary, 1
    for b in word:
        x = step([t*((1-visibility)/3+visibility*int(i == b)) for i,t in enumerate(x)])
        hidden *= 17
    return sum(x), hidden


def minor(visibility=F(1)):
    # Empty, 0, 1 on each side, with supplied invisible component ignored.
    ws = [(), (0,), (1,)]
    a, b, c = [[clean_with_invisible(i+j,visibility)[0] for j in ws] for i in ws]
    return abs(sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in E))


def corners(x):
    parts = []
    for t in x[:2]:
        f = M*t
        j = int(f)
        parts.append([(F(j,M), j+1-f), (F(j+1,M), f-j)])
    for (p,a), (q,b) in product(*parts):
        if a*b:
            y = (p,q,1-p-q)
            # Algebraic inverse of the row transition, restricted to mass one.
            z = [2*y[j]-F(1,3)-F(v[j],6)*sum(xi*ui for xi,ui in zip(y,u)) for j in E]
            assert min(z) >= 0 and step(z) == y
            yield a*b, y


def center(x):
    return tuple(t-F(1,3) for t in x)


def test():
    checks = 0
    for row in T:
        t = row
        for j in range(80):
            a = center(t)
            nxt = step(t)
            b = center(nxt)
            c = center(step(nxt))
            assert all(c[i]-b[i]+a[i]/4 == 0 for i in E)
            assert max(map(abs,a)) <= 108*F(3,4)**j
            t = nxt
    assert any(center(step(T[0]))[i] != center(T[0])[i]/2 for i in E)
    for x in [p for start in (stationary, normalize(letter(stationary,0)), normalize(letter(T[1],1))) for _,p in corners(start)]:
        for path in (lambda j: 0, lambda j: (j*j+1)%3, lambda j: j%3):
            raw = x
            for j in range(g):
                mass = sum(raw)
                assert mass >= F(1,300)**j
                assert sum(sum(letter(raw,b)) for b in E) == mass
                for b in E:
                    following = letter(raw,b)
                    prob = sum(following)/mass
                    law = normalize(following)
                    choices = list(corners(law)) if j+1 == g else [(F(1),law)]
                    target = letter(normalize(raw),b)
                    for i in E:
                        assert prob*sum(w*y[i] for w,y in choices) == target[i]
                    checks += 1
                raw = letter(raw,path(j))
    return checks


for j in (0, 1, 8, 32, 128):
    assert minor(F(1,2**j)) == F(1,108*2**(4*j))
h = minor()/18
assert h > 0 and step(stationary) == stationary
g = 1
while 108*F(3,4)**g > h/2:
    g += 1
ratio = 2*300**g / h
M = -(-ratio.numerator // ratio.denominator)
print("minor, block, grid bits, step tests:", minor(), g, M.bit_length(), test())
