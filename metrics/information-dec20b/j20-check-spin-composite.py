"""Controls for singular histories and the clipped fair score. Exact arithmetic."""
from fractions import Fraction as F
from itertools import product
from math import comb


def near_singular(s):
    # s is a power of two. Omit the constant column and repeat each other s times.
    rows = [[(-1)**((i&j).bit_count()) for j in range(1,s)] for i in range(s)]
    for extra in (0,1):
        n = s*(s-1)+extra
        for i, x in enumerate(rows):
            for j,y in enumerate(rows):
                a = (s*sum(t*u for t,u in zip(x,y))+extra)/F(n)
                assert a == (1 if i==j else F(extra-s,n))
        assert 1+(s-1)*F(extra-s,n) == F(s*extra,n)
    return s*s*2


def odd_test(n):
    words = list(product((-1,1), repeat=n))
    alpha = F(1,n*n*256)
    d = alpha**2*comb(n,3)
    def kernel(x,y):
        r = sum(a*b for a,b in zip(x,y))
        return alpha*(r**3-(3*n-2)*r)/6
    hist = [words[0], words[1], words[-2], words[-1], words[n], words[n]]
    s, count = F(0),0
    for i,w in enumerate(hist):
        jumps = [sum((kernel(x,y) for x in hist[:i]),F(0)) for y in words]
        assert sum(jumps)==0
        assert sum(y*y for y in jumps)/len(words) == i*d+2*alpha*s
        for bound in (1,alpha,2*alpha):
            clipped = [min(bound,max(-bound,y)) for y in jumps]
            assert sum(clipped)==0
            assert sum(y*y for y in clipped)<=sum(y*y for y in jumps)
            count += len(words)
        s += sum(kernel(w,x) for x in hist[:i])
    return count


def window():
    # Three weight vectors over a binary alphabet. Raw products need not normalize.
    vectors = [(0,0),(1,1),(0,F(5,2)),(F(3,2),0),(8,1)]
    t = 6
    inside = [(w,sum(w)/F(2)) for w in vectors if F(3,4)<=sum(w)/F(2)<=F(5,4)]
    normalizer = sum(z**t for _,z in inside)
    count = 0
    for s in range(t+1):
        mass = 0
        for word in product((0,1),repeat=s):
            def score(w):
                v = F(1)
                for b in word:
                    v *= w[b]
                return v
            actual = sum(z**t * score(w)/z**s for w,z in inside)/normalizer
            bound = F(5,4)**(t-s)*sum(score(w) for w in vectors)/normalizer
            assert actual <= bound
            mass += actual
            count += 1
        assert mass == 2**s
    return count


if __name__ == "__main__":
    print("Gram entries", sum(near_singular(s) for s in (4,8,16,32)))
    print("clipped score histories", sum(odd_test(n) for n in (6,7,8)))
    print("window histories", window())
