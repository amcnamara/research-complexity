"""Direction splitting and explicit one-slot versus joint-bypass fixtures."""
from itertools import product


def chart():
    checks=0
    for e,z,t,u in product(range(2),range(2),range(-2,3),range(-2,3)):
        for a,s,f in product(range(-2,3),repeat=3):
            whole=a-(e*t+(s+e*u)*z+f)
            assert (a,s)==(e*t+(a-e*t),-e*u+(s+e*u))
            assert whole==(a-e*t)-((s+e*u)*z+f)
            checks+=1
    print(checks,'chart identities')


def slots():
    # Subtract a fixed common value from both arms at a required contact.
    # Repeated choices are distinct physical gates in these test cases.
    checks=0
    for c,t in product(range(-4,5),repeat=2):
        pos=max(t,0)
        assert c+pos==max(c,c+t)
        # At the canonical center a discarded incident input has
        # increment 0 in the slice and may be positive transversely.
        assert (c+pos!=c)==(t>0)
        for u,v in product(range(2),repeat=2):
            # Either one alone suffices in the first wire.
            x=c+max(pos if u else 0,pos if v else 0)
            y=max(c,c+t)
            assert (x!=y)==(u==v==0 and t>0)
            # The two independent arms must be removed together here.
            x=c+(pos if u else 0)
            y=max(c,c+t) if v else c
            assert (x!=y)==(u!=v and t>0)
            checks+=1
    print(checks,'joint bypass patterns')


if __name__=='__main__':
    chart()
    slots()
