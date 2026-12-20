"""Exact batch transfer controls. Standard Python, no third-party packages."""
from fractions import Fraction as F
from itertools import product
from math import comb, log2

letters = range(3)
obs = range(4)   # 3 is blank
half = F(1,2)
d = log2(3/2)


def lift(values):
    """Lift a ternary [0,1]-valued payoff to the fair-erasure sensor."""
    b = sorted(values)[1]
    # b is the median. The blank payoff is the integral of the
    # complement-of-singleton and constant-one cases, hence b-a+a.
    # Desired payoff is the mean on truth and on blank. Singleton
    # uses truth iff truth differs from the queried target.
    goal = tuple((sum(values)-z)/2 for z in values)
    ans = tuple(2*z-b for z in goal)+(b,)
    assert all(0<=t<=1 for t in ans)
    assert all((ans[i]+ans[3])/2==goal[i] for i in letters)
    return ans


def word_events():
    rows = [tuple(z for z in letters if z!=x) for x in letters]
    for bits in product([F(0),F(1)],repeat=9):
        slices = [lift(bits[3*i:3*i+3]) for i in letters]
        answer = [lift([row[v] for row in slices]) for v in obs]
        for x,y in product(letters,repeat=2):
            val = sum(answer[v][u] for u in (3,x) for v in (3,y))/4
            target = sum(bits[3*i+j] for i in rows[x] for j in rows[y])/4
            assert val==target


def tagged(p):
    # Uniform input. U chosen uniformly off the input, independent of Y given X.
    joint = {}
    for x in letters:
        side = [('reveal',x,half),('blank',3,p)]
        side += [('tag',w,(half-p)/2) for w in letters if w!=x]
        for tag,y,prob in side:
            for u in letters:
                if x!=u and prob:
                    joint[x,(tag,y),u] = prob/6
    assert sum(joint.values())==1
    mi = 0
    for (x,y,u),mass in joint.items():
        den = sum(t for (_,yy,_),t in joint.items() if yy==y)
        num = sum(t for (_,yy,uu),t in joint.items() if yy==y and uu==u)
        mi += float(mass)*log2(half*den/num)
    assert abs(mi-(p*d+(half-p)/2))<1e-13
    # Two events identify the full letter. Test all ordered pairs, including repeats.
    for f,g in product(product([0,1],repeat=3),repeat=2):
        for x in letters:
            for z in product([0,1],repeat=2):
                got = sum(t for (xx,_,u),t in joint.items()
                          if xx==x and (f[u],g[u])==z)
                target = sum(F(1,6) for u in letters if u!=x and (f[u],g[u])==z)
                assert got==target


def profile(n,bits):
    M = 2**bits
    return sum(F(comb(n,r),2**n)*min(1,M*F(2,3)**r) for r in range(n+1))


if __name__ == '__main__':
    word_events()
    for j in range(1,17):
        tagged(F(j,32))
    print('512 word events x 9 states, 16 positive blank laws x 64 ordered pairs')
    for n in (40,160,640):
        assert profile(n,0)==F(5,6)**n
        # At 0.275 bits/site, averaging first would suggest success one.
        b = n*11//40
        assert min(1,2**b*F(5,6)**n)==1
        print(n,b,float(profile(n,b)))
