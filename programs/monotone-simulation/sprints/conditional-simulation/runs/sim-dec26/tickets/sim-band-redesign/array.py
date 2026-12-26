"""Check record incidence, price, and adversarial outside flags."""
from itertools import permutations, product
from math import perm


def layout(p, assignment):
    buckets = [x//p for x in assignment]
    slots = {x//p: x for x in assignment}
    assert len(slots) == p
    permitted = {r: slots.get(r, r*p) for r in range(p*p)}
    return buckets, permitted


def vote(data):
    # One enable, two input values, either input suffices.
    return data[0] and (data[1] or data[2])


def check():
    cases = fail = 0
    codes = ((0, 4, 8), (9, 17, 21), (20, 5, 25), (2, 18, 15))
    roles = [layout(3, code) for code in codes]
    p = 3
    for word in product((0, 1), repeat=12):
        true = any(vote(word[3*i:3*i+3]) for i in range(4))
        for other in (0, 1):
            data = [[other]*27 for _ in range(4)]
            for i in range(4):
                for j, k in enumerate(codes[i]):
                    data[i][k] = word[3*i+j]
            seen = weak = False
            for i in range(4):
                names, rows = roles[i]
                for chosen in ((0, 1), (0, 2), (0, 1, 2)):
                    # A legal chosen role determines its bucket, then the
                    # one allowed address and the demanding option there.
                    needs = {rows[names[j]] for j in chosen}
                    assert len(needs) == len(chosen)
                    seen |= all(data[i][q] for q in needs)
                    # Negative control removes row consistency on the bucket.
                    weak |= all(any(data[i][3*names[j]+a] for a in range(3))
                                for j in chosen)
            assert seen == true
            fail += weak and not true
            cases += 1
    assert fail > 0
    return cases, fail


def pins():
    count = 0
    for p in (2, 3):
        good = 0
        for code in permutations(range(p**3), p):
            if len({x//p for x in code}) < p:
                continue
            names, addr = layout(p, code)
            assert [addr[k] for k in names] == list(code)
            assert len(names)+len(addr) == p+p*p
            good += 1
        assert 2*good >= perm(p**3, p)
        count += good
    return count


def size():
    cases = 0
    for p in range(2, 101):
        for h in (1, 2, p, 2*p):
            b = p**3
            for v in range(32*h*b, 32*h*b+32):
                r, c = v//32, v//(32*b)
                m = p-1
                t = (v//4-2*m-2)//4
                core = r+c+2*m+4*t+2+c*(2*b+p*p*(p+1)+p*(p*p+2))
                assert core <= v//2
                assert r*c*b*4096 >= v*v
                cases += 1
    return cases


if __name__ == "__main__":
    print("injective programs", pins())
    print("data placements, false without consistency", check())
    print("host sizes", size())
