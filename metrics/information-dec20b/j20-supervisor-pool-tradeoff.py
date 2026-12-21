"""Check the two swap classes and the cancellation with exact labels and physical rates."""
from itertools import combinations, permutations
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path

short = run_path(str(Path(__file__).with_name("j20-supervisor-short-cap.py")))
D, response = short["D"], short["response"]


def selection():
    # Use a filler and two unequal damping classes. Each mask may be selected from data.
    groups = (0, 0, 1, 1, 0)
    vectors = ((2, -1, 0, 0, -1), (0, 0, 1, -1, 0), (2, 2, -3, -3, 2))
    count = 0
    for pi in permutations(range(5)):
        for k in range(1,6):
            for mask in combinations(range(5),k):
                for g,vec in enumerate(vectors):
                    pos = [i for i in range(5) if g==2 or groups[pi[i]]==g]
                    score = sum(vec[pi[i]] for i in mask)
                    shifts = [(vec[pi[i]]-vec[pi[j]])*((i in mask)-(j in mask))
                              for i,j in combinations(pos,2)]
                    assert sum(shifts) == len(pos)*score
                    assert sum(v*v for v in shifts) <= k*len(pos)*(max(vec)-min(vec))**2
                    count += 1
    return count


def physical():
    count = 0
    for m in (10**3,10**5,10**8):
        for l in range(4):
            n = 4*m+l
            H = D(15)*m/2 + D(5)*l/4
            for t in (1,2,3,int(n**.5),int(n**.75),n//20):
                tau = D(t)/n
                def q(g,x):
                    return D('.75')/x * response(t,g*x/H,D(g))
                def lead(x):
                    return D('.375')/x * (1-(-4*x*t/H).exp())
                x,y,z = D(1),D('1.5'),D('1.25')
                v = [lead(x)-lead(z),lead(y)-lead(z)]
                assert abs(sum(v)) < 2*tau**3
                assert max(map(abs,v)) < 2*tau**2
                assert abs(sum(v)) > D('.0001')*tau**3
                rates = []
                for g in (1,2):
                    rates += [q(g,a) for a in (x,y,z)]
                    assert max(rates[-3:])-min(rates[-3:]) <= 4*tau**2
                    for a,b in zip((x,y),v):
                        assert abs(q(g,a)-q(g,z)-b) <= 20*tau/n
                assert max(rates)-min(rates) <= 4*(tau**2+1/D(n))
                for k in (1,n//3,n-1):
                    assert k*(n-k)*(F(1,k)+F(1,n-k)) == n
                count += 1
    return count


if __name__ == "__main__":
    print("swap identities, physical schedules",selection(),physical())
