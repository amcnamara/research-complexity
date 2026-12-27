"""Check rotating flags, correction sweeps and the late conjunction.

Lists are used to check physical positions, not as unit-cost tape operations.
"""
from itertools import product
from math import comb, isqrt


def grid(k, v):
    a, c = divmod(v, k)
    return (v, ((a+2*c) % k)*k+c, ((a+2*c+1) % k)*k+c,
            a*k+(c+2*a) % k, a*k+(c+2*a+1) % k)


def make(k, seed):
    return tuple(seed[t] for v in range(k*k) for t in grid(k, v)) + tuple(seed)


def selected(k, block, bit):
    ports = (0, 3, 4) if bit else (0, 1, 2)
    return all(block[5*v+j] == block[5*k*k+grid(k,v)[j]]
               for v in range(k*k) for j in ports)


def layout(k, block, guess):
    p = k*k
    order = [(a,c) if guess else (c,a) for a in range(k) for c in range(k)]
    raw, y = [None]*p, [None]*p
    fields = [[None]*3 for _ in range(p)]
    flags = [[0, (2*j) % k, (2*j+1) % k] for j in range(k)]
    initial = [row.copy() for row in flags]
    pos, span = 0, 0
    for v, (j,ell) in enumerate(order):
        assert flags[j][0] == ell
        source = j*k+ell
        assert raw[source] is None
        raw[source] = block[5*v:5*v+5]
        for q,port in enumerate((0,3,4) if guess else (0,1,2)):
            t = j*k+flags[j][q]
            assert fields[t][q] is None
            fields[t][q] = raw[source][port]
            flags[j][q] = (flags[j][q]+1) % k
            span += abs(pos-t)
            pos = t
    assert flags == initial
    fast = True
    for v,(j,ell) in enumerate(order):
        t = j*k+flags[j][0]
        assert t == j*k+ell and y[t] is None
        y[t] = block[5*p+v]
        fast &= fields[t] == [y[t]]*3
        flags[j][0] = (flags[j][0]+1) % k
        span += abs(pos-t)
        pos = t
    assert flags == initial and span <= 10*k*p
    # Opposite orientation. Each fixed local coordinate ell gives one
    # marked cell per group. The target group rotates with the source.
    slow = True
    for ell in range(k):
        t0, t1 = 2*ell % k, (2*ell+1) % k
        for j in range(k):
            s = j*k+ell
            a,b = (1,2) if guess else (3,4)
            slow &= raw[s][0] == y[s]
            slow &= raw[s][a] == y[t0*k+ell]
            slow &= raw[s][b] == y[t1*k+ell]
            t0,t1 = (t0+1) % k, (t1+1) % k
    assert (fast, slow) == (selected(k, block, guess), selected(k, block, 1-guess))
    return fast, slow


def check_block():
    tests = 0
    for k in range(2,33):
        p = k*k
        seed = tuple(((v*v+3*v+7) >> 3) & 1 for v in range(p))
        full = make(k, seed)
        edits = range(6*p) if k <= 6 else (0, 2, 4, 5*p-1, 5*p, 6*p-1)
        for h in (-1,*edits):
            block = tuple(x ^ int(i == h) for i,x in enumerate(full))
            for g in (0,1):
                fast,slow = layout(k,block,g)
                assert h >= 0 or (fast and slow)
                assert h < 0 or not (fast and slow)
                tests += 1
    return tests


def check_conjunction():
    trials = 0
    for k in range(2,7):
        blocks = [make(k,tuple((i+j) % 2 for j in range(k*k))) for i in range(k)]
        for change in (False,True):
            if change:
                blocks = [tuple(x ^ int(j == 1+2*(i%2)) for j,x in enumerate(row))
                          for i,row in enumerate(blocks)]
            ready = {(i,e):layout(k,row,e)
                     for i,row in enumerate(blocks) for e in (0,1)}
            for B in range(k+1):
                hist = [0]*(k+1)
                for b in product((0,1), repeat=k):
                    answers = []
                    for w in product((0,1), repeat=B):
                        if b[:B] != w:
                            continue  # failed check of guessed bits
                        prediction = w+(0,)*(k-B)
                        misses = [int(x != y) for x,y in zip(b,prediction)]
                        flags = [ready[i,e][misses[i]] for i,e in enumerate(prediction)]
                        answers.append(all(flags))
                        hist[sum(misses)] += 1
                    expected = all(selected(k,row,bit) for row,bit in zip(blocks,b))
                    assert answers == [expected]
                    trials += 1
                assert hist == [(1 << B)*comb(k-B,j) for j in range(k+1)]
    return trials


def format_check(word):
    p = word.find("0")
    if p < 4 or isqrt(p)**2 != p:
        return False
    k = isqrt(p)
    it = iter(word[p+1:])
    return all(next(it,None) is not None for _ in range(k*(6*p+1))) and next(it,None) is None


def check_format():
    count = 0
    for p in range(50):
        for delta in (-2,-1,0,1,2):
            tail = isqrt(p)*(6*p+1)+delta
            word = "1"*p+"0"+"1"*max(0,tail)
            assert format_check(word) == (p>=4 and isqrt(p)**2==p and delta==0)
            count += 1
        assert not format_check("1"*p)
        count += 1
    return count


if __name__ == "__main__":
    print("block tests", check_block())
    print("late conjunction and budget tests", check_conjunction())
    print("format tests", check_format())
