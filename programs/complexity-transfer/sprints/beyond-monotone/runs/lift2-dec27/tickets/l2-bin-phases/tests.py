"""Finite checks of the exterior substitution, endpoints and positive selectors."""
from itertools import product


def ceil_div(x, y):
    return (x + y - 1) // y


def toy():
    # Start 0->1. Two outside components, three crossing edges, a triangle inside.
    inside = (6, 7, 8)
    internal = ((6, 7), (6, 8), (7, 8))
    exterior = ((0, 1), (0, 2), (0, 3), (3, 6), (1, 4), (4, 7), (5, 8), (5, 9))
    edges = internal + exterior
    sites = tuple(range(10))
    fixed = dict(zip(exterior, (1, 1, 0, 1, 0, 1, 1, 0)))
    caps = {0, 1, 2, 3}
    spare = (4, 5, 9)

    def ports(vertices, graph):
        return {(u, frozenset(e for e, b in zip(incident, bits) if b))
                for u in vertices for incident in [[e for e in graph if u in e]]
                for bits in product(range(2), repeat=len(incident))}

    small, big = ports(inside, internal), ports(sites, edges)
    # A zero crossing address does not enter the index set of a retained tuple.
    assert small <= big
    charge = {u: (int(u == 7) + sum(fixed[e] for e in exterior if u in e)) % 2
              for u in sites}
    reduced = {u: (charge[u] + sum(fixed[e] for e in exterior if u in e)) % 2
               for u in inside}
    assert reduced == {6: 0, 7: 1, 8: 0} and sum(charge.values()) % 2

    def row(vertices, address):
        return {(u, frozenset(e for e in address if u in e and address[e]))
                for u in vertices}

    def column(domain, graph, sigma, tables):
        return {(u, subset) for u, subset in domain
                if sum(tables[e][int(e in subset)] for e in graph if u in e) % 2
                == sigma[u]}

    r, c, cap = 16, 4, 1
    w = ceil_div(len(big) + c * cap + 1, r)
    assert w == len(spare) + 1
    base = {(u, s) for u, s in big if u in caps or (u in spare and not s)}
    extra = [(u, frozenset([next(e for e in exterior if u in e)])) for u in spare]
    pads = [base | set(extra[:d]) for d in range(w)]
    for d, pad in enumerate(pads):
        assert pad <= big and not pad & small and len(pad) == len(base) + d
        assert (0, frozenset(exterior[:3])) in pad
        assert (1, frozenset([exterior[0]])) in pad  # Immediate success, cap reached.
        for bits in product(range(2), repeat=len(internal)):
            address = dict(zip(internal, bits))
            full = address | {e: 0 for e in exterior}
            assert row(sites, full) <= (pad | row(inside, address))
        for bits in product(range(2), repeat=2*len(internal)):
            tables = dict(zip(internal, zip(bits[::2], bits[1::2])))
            full = tables | {e: (b, b) for e, b in fixed.items()}
            assert (pad | column(small, internal, reduced, tables)) <= column(
                big, edges, charge, full)
    for a in range(len(small) + 2 - w):
        pad = pads[-(len(base) + c * cap + a) % w]
        j = (len(pad) + c * cap + a) // w
        for bits in product(range(2), repeat=len(small)):
            word = pad | {p for p, b in zip(small, bits) if b}
            assert ((len(word) + c * cap) // w == j) == (a <= sum(bits) < a + w)
    print("Toy host", len(big), "ports, retained", len(small), "width", w,
          "pads", len(pads), "raw witnesses per pad", 8 + 64)


def selectors():
    cases = live = unsafe = collisions = 0
    for p, cap, c, k in product(range(1, 31), range(7), range(1, 7), range(6)):
        r = 1 << k
        w = ceil_div(p + c*cap + 1, r)
        if w > p + 1:
            continue
        q = ceil_div(w, c)
        for x, m in product(range(p + 1), range(cap + 1)):
            j = (x + c*m) // w
            assert 0 <= j < r
            slots = {}
            for t in range(m + 1):
                left = j*w - c*t
                a = min(max(left, 0), p + 1 - w)
                if x < left:
                    # Without the lower guard a nonempty window can miss x.
                    unsafe += int(left <= p and x < a)
                    continue
                assert 0 <= a <= x < a + w <= p + 1
                assert t % q not in slots
                slots[t % q] = t
                live += 1
            assert slots[m % q] == m
            if q > 1:
                collisions += int(len({t % (q-1) for t in slots.values()}) < len(slots))
            cases += 1
    assert unsafe and collisions
    print("Weight/count cases", cases, "live guesses", live,
          "misses without lower guard", unsafe, "collisions at q-1", collisions)


if __name__ == "__main__":
    toy()
    selectors()
