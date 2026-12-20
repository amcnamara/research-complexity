"""Exact controls for a fixed error and growing additive price gap."""
from fractions import Fraction as F
from itertools import product

q = [F(4,5), F(1,5)]
p = [F(3,5), F(1,20)]
e = F(7,25)
eta = F(1,10_000)


def path(row,i,j,k):
    # First reveal selects j, first erasure selects k.
    return [row[i]*row[j], row[i]*(1-row[j]), (1-row[i])*row[k],
            (1-row[i])*(1-row[k])]


def distance(i,j,k):
    return sum(max(0,a-b) for a,b in zip(path(q,i,j,k),path(p,i,j,k)))


def check_moments():
    total = 0
    for j in range(201):
        y = F(j,200)
        c = F(603,1000)-y/20
        for i in range(101):
            x = c*F(i,100)
            assert x+y/20<=F(603,1000)
            high = 8*c*c+(1-c)*y
            score = 8*x*x+(1-x)*y
            assert high-score==(c-x)*(8*(c+x)-y)
            assert score<=high<=F(291,100)
            total+=1
    return total


def wrong_reports():
    # x is actual correct, r actual erasure, remainder arbitrary wrong.
    count = 0
    for i,j,k in product(range(21),repeat=3):
        if i+j>20:
            continue
        x,r,y = F(i,20),F(j,20),F(k,20)
        assert x*x+r*y<=x*x+(1-x)*y
        count+=1
    return count


if __name__ == "__main__":
    fixed = [distance(i,j,j) for i,j in product(range(2),repeat=2)]
    assert fixed == [e,F(11,50),F(11,50),F(21,80)]
    assert distance(0,0,1)==F(3,10)
    need = 7*(q[0]**2-e-2*eta)+q[0]**2+(1-q[0])*q[1]-e-2*eta
    assert need>F(291,100)
    assert F(240,241)*F(603,1000)-p[0]==F(3,6025)
    print("fixed",fixed,"adaptive",distance(0,0,1),"demand",need)
    print("budget controls",check_moments(),"wrong outputs",wrong_reports())
