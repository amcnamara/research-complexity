"""One literal diagram, chosen before the degree, increment and bit string."""
from array import array
from itertools import repeat

from caps import caps, copies, core
from common import Family
from torus import (TORUS, data, frame, interaction, inv, joined, mul,
                   pairs, perm, power, propagate, reverse, shift, transitive)
from blocks import conjugator
from periphery import walk


def shifted(w, n):
    for s in w:
        yield s+n if s > 0 else s-n


class Source:
    def __init__(self, family):
        self.family = family
        self.q = q = copies(family.K)
        capn = 6*q
        self.total = capn+6+family.n
        self.w = w = array("i", family.braid())
        a = perm(5)
        const = pairs(a, a, a)
        _, prefix = joined([(const, TORUS)]*q)
        self.prefix = [capn, capn+1, capn+6, capn+7] + prefix
        v = interaction()
        self.pos = len(self.prefix)+len(w)+len(v)+2
        self.before = array("i", self.prefix)
        self.before.extend(-s for s in reversed(array("i", shifted(w, capn+6))))
        self.before.extend(shift(v + [-8, 10, 8, -10] + reverse(v), capn))
        self.before.extend(shifted(w, capn+6))
        self.before.extend(range(capn+7, capn+family.n+6))
        self.before.extend(shift(TORUS, capn))
        assert list(self.before[self.pos-1:self.pos+2]) == [capn+10, capn+8, -capn-10]
        assert len(self.before) == 24*(q+1)+2*len(w)+family.n+3+2*len(v)
        assert len(self.before) <= 830000*family.K**6
        assert self.total <= 23*family.K**3
        print("source ports, crossings, edited position:", self.total, len(self.before),
              self.pos+1, flush=True)

    def edited(self, p):
        word = self.before[:]
        word[self.pos:self.pos] = array("i", repeat(word[self.pos], p))
        assert len(word) == len(self.before)+p
        return word

    def top(self, prior, torus, moving):
        t, w = joined([prior, (torus, []), (moving, [])])
        assert len(t) == self.total and w == self.prefix and transitive(t)
        return t

    def activated(self, k, p, r, mask):
        family = self.family
        key = (r, (p//2) % r)
        assert p % 2 == 0 and key in family.rows and core(r) <= k
        v = family.initial(key, mask, k)
        u = propagate(v, self.w)
        assert u == family.expected(key, mask, k)
        left = caps(family.K, k, r)
        m = u[0]
        t = self.top(left, pairs(m, m, m), u)
        out = walk(t, self.edited(p))
        assert out and mul(t[0], power(out[0], 15)) == perm(k)
        assert walk(t, self.before) is None
        print("degree, increment, row, set bits, writhe:", k, p, key, mask.bit_count(),
              out[2], flush=True)

    def framing(self):
        # P=30: every old table closes again. Test both directions of the
        # preferred longitude change with the full word in place.
        m = data["ops"]["A"]
        a = pairs(perm(5, (2, 5), (3, 4)), perm(5, (1, 3), (4, 5)), m)
        g = conjugator(m, a[0])
        for active in (False, True):
            end = [frame(x, g) for x in a] if active else pairs(a[0], a[0], a[0])
            const = pairs(end[0], end[0], end[0])
            left = joined([(const, TORUS)]*(self.q-1)+[(end, TORUS)])
            top = self.top(left, a, pairs(*([m]*(self.family.n//2))))
            old, new = walk(top, self.before), walk(top, self.edited(30))
            assert old and new and new[0] == mul(top[0], old[0])
            assert (old[0] == top[0]) == (not active)
            assert (new[0] == top[0]) == active
            print("five sheets, filled before and after 30:", not active, active, flush=True)


def test():
    family = Family(7)
    source = Source(family)
    for k, p, r, mask in [(5, 20, 3, 0), (5, 12, 5, (1 << family.b)-1),
                          (6, 60, 4, 1), (7, 120, 7, 1 << (family.b-1)),
                          (7, 420, 4, sum(1 << j for j in range(0, family.b, 2)))]:
        source.activated(k, p, r, mask)
    source.framing()


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run without -O")
    test()
