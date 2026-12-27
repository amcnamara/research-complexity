"""Arithmetic and structural tests, separate from the one-cell table in scans.py."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

stats = Counter()
rng = Random(74398)


def gaps():
    # Overapproximate wrong comparisons by allowing every nested nonempty
    # pair of distinct endpoints, regardless of reachability.
    for q, m in ((1, 6), (2, 3), (3, 2), (4, 1)):
        width = 2**q
        modulus = 4*width
        H = width**m
        for j in range(1, m+1):
            B = width**(m-j)
            old = width*B
            for lo in range(-1, H):
                for hi in range(lo+1, H+1):
                    if hi//old - lo//old != 2:
                        continue
                    for l in range(lo, hi):
                        for r in range(l+1, hi+1):
                            a, b = (l//B) % modulus, (r//B) % modulus
                            value = (b-a) % modulus
                            assert value == r//B-l//B
                            stats["nested brackets"] += 1
                            if value == 2:
                                assert B <= r-l-1 <= 3*B-2
                                stats["passed certificates"] += 1
                                stats["passes with wrap"] += int(b < a)
                                if B == 1:
                                    assert r == l+2
    # F = 4, B = 1. The unchanged bracket was legal at scale four,
    # but modulus 2F would pass it at unit scale.
    assert 10//4 - 0//4 == 2 and 10 % 8 == 2 and 10 % 16 != 2


def first_hit():
    for H in (1, 2, 4, 8, 16, 32):
        D = 2*H
        for n in range(1, H+1):
            w = [(D-1)**i * D**(n-1-i) for i in range(n)]
            total = sum(w)
            assert total + (D-1)**n == D**n
            assert 4*H*total >= n*D**n
            assert 2*n*min(w) >= total
            for B in range(1, n+1):
                excess = n-B
                for l in range(n-B+1):
                    r = excess-l
                    gain = list(range(1, l+1)) + [0]*B + list(range(r, 0, -1))
                    assert len(gain) == n
                    if excess >= B:
                        assert 16*sum(y*x for y, x in zip(w, gain)) >= total*excess
                        stats["positive excess tests"] += 1
                    else:
                        assert l < B and r < B
                    stats["pivot sections"] += 1


def fraction_string(bits):
    return int("".join(b+"0" for b in bits), 2)


def read_prefix(x, D, h, q):
    """Exercise extreme legal sample counts on the complete 16-field encoding."""
    raw = f"{x:0{D}b}"
    k = (h+15)//16
    length = (D+15)//16
    sample = 2**(4*k+4*q+8)
    half_window = sample//(4*4**k)
    decoded = []
    for j in range(16):
        bits = raw[j::16].ljust(length, "0")
        exact = F(fraction_string(bits)*sample, 4**length)
        minimum = max(0, (exact-half_window)//1 + 1)
        maximum = min(sample, -((-half_window-exact)//1) - 1)
        for count in (minimum, maximum):
            assert abs(count-exact) < half_window
            near = 2*((count*4**k + sample)//(2*sample))
            out = f"{near:0{2*k}b}"
            assert out[1::2] == "0"*k and out[::2] == bits[:k]
            stats["extremal field decodes"] += 1
        decoded.append(out[::2])
    word = "".join(x for col in zip(*decoded) for x in col)
    assert word[:h] == raw[:h]
    return int(word[:h], 2)


def parameters():
    for d in list(range(1, 301))+[2**j-1 for j in range(9, 16)]:
        q = d.bit_length()+8
        m = (d+q-1)//q
        D = q*m
        assert D < d+q and 2**q < 512*(d+1)
        assert m*(F(3, 2**(3*q)) + F(1088*q, 2**(4*q)) + F(1, 2**(q+2))) < F(1, 256)
        gsum = 0
        for j in range(1, m+1):
            g = 0 if j == 1 else 2**((j-1).bit_length()-1)
            h = j*q
            if g == j-1:
                gsum += (g+1)*q
            assert D-g*q+4*((h+15)//16)+4*q+8 <= D+5*q+12
            assert D-(j-1)*q+h+4*q == D+5*q
            stats["parameter rounds"] += 1
        assert gsum <= 4*D


def scripted_search():
    # Chosen pivot paths in the support of the sweep law. Use exact comparisons
    # or a deliberately wrong target throughout. Every update is in the bracket.
    for d in (1, 7, 10, 18, 53, 96, 128, 509):
        q = d.bit_length()+8
        D = (d+q-1)//q*q
        H = 2**D
        for x, h in product((0, 1, H-1, H//3, rng.randrange(H)),
                            (1, q, D//2, D)):
            assert read_prefix(x, D, h, q) == x//(2**(D-h))
        for address in (0, 2**d-1, rng.randrange(2**d)):
            # A target in an extreme first block cannot move both endpoints.
            # Test wrong decoded comparisons only on interior target blocks.
            target = address << (D-d)
            for wrong in (False, True):
                if wrong and target//(H >> q) in (0, 2**q-1):
                    continue
                aim = target if not wrong else target ^ (H//2)
                l, r = -1, H
                for h in range(q, D+1, q):
                    B = 2**(D-h)
                    b = aim//B
                    # A first or last block needs just one side. The remaining
                    # trials can all reoffer aim with an estimated tie.
                    actual = target//B
                    for x in (b*B-1, (b+1)*B):
                        if not l < x < r:
                            continue
                        report = x//B if not wrong else actual + (-1 if x < aim else 1)
                        assert 0 <= report < 2**h
                        if report < actual:
                            l = x
                        elif report > actual:
                            r = x
                    assert l < aim < r
                    mod = 4*2**q
                    assert ((r//B)%mod-(l//B)%mod)%mod == 2
                assert r-l == 2 and ((l+1 == target) == (not wrong))
                stats["scripted final literal checks"] += 1
                stats["wrong literals rejected"] += int(wrong)


def odds():
    # Depth a complete trees. Return subtree success, smallest conditional
    # middle probability and all child subproblems. Allow a certain root.
    def tree(a):
        if a == 0:
            return F(0), F(1), []
        l, c1, sub1 = tree(a-1)
        r, c2, sub2 = tree(a-1)
        p = F(1, 2**rng.randrange(1, 12))
        s = 1-(1-l)*(1-p)*(1-r)
        return s, min(c1, c2, (1-l)*p/s), [(s, p, l, r)]+sub1+sub2

    for a in range(1, 8):
        for _ in range(12):
            s, c, nodes = tree(a)
            if rng.choice((True, False)):
                _, _, l, r = nodes[0]
                nodes[0] = F(1), F(1), l, r
                c = min(c, 1-l)
            for s, p, l, r in nodes:
                assert l <= (1-c)*s
                if s <= 1-c:
                    t = s/(1-s)
                    assert l/(1-l)+r/(1-r)+p <= t
                    assert l/(1-l)+r/(1-r) <= (1-c*c)*t
                    stats["odds contractions"] += 1


if __name__ == "__main__":
    gaps()
    first_hit()
    parameters()
    scripted_search()
    odds()
    for key in sorted(stats):
        print(key, stats[key])
