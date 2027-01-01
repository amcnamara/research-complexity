"""Exact small instances for rays.md. Use integer numerators for tiny masses."""
from fractions import Fraction
from itertools import combinations, permutations, product


def label(slot, sign):
    return 1 << (2 * slot + (sign > 0))


def masks(perm, signs):
    """All independent left signs, with the matching shared by two replicas."""
    m = len(perm)
    for left in product((-1, 1), repeat=2*m):
        mask = 0
        for rep, i in product(range(2), range(m)):
            a = left[rep*m+i]
            mask |= label(2*rep*m+i, a) | label(2*rep*m+m+perm[i], a*signs[i])
        yield mask


def loss(mask, word, shift=-1):
    j = (word & mask).bit_count() + shift
    return j*(j-1)//2


def probes(mask, m):
    """First a sign, then all within-replica differences of positive bits."""
    def diff(i, j):
        return int(bool(mask & i)) - int(bool(mask & j))

    yield tuple(diff(label(i, 1), label(i, -1)) for i in (0, 2*m))
    for i, j in product(range(m), repeat=2):
        yield tuple(diff(label(base+i, 1), label(base+m+j, 1)) for base in (0, 2*m))


def blocks(m, perm, signs, law):
    observed = list(zip(*(probes(a, m) for a in law)))
    target = [1] + [Fraction(1 - (perm[i] == j)*signs[i], 2) for i, j in product(range(m), repeat=2)]
    for vectors, beta in zip(observed, target, strict=True):
        assert sum(x*y for x, y in vectors) == 0
        assert sum(x*x for x, _ in vectors) == sum(y*y for _, y in vectors) == beta*len(law)
    return len(target)


def matching_test():
    m = 2
    payments = zeros = block_count = 0
    for perm, signs in product(permutations(range(m)), product((-1, 1), repeat=m)):
        law = list(masks(perm, signs))
        assert len(law) == 16 and all(a.bit_count() == 8 for a in law)
        block_count += blocks(m, perm, signs, law)
        # Include every word selecting at most one sign per slot.
        for chosen in product((-1, 0, 1), repeat=4*m):
            word = sum(label(i, a) for i, a in enumerate(chosen) if a)
            sides = [[(base, i) for base in (0, 2*m) for i in range(m)
                      if chosen[base+side*m+i]] for side in range(2)]
            u, v = map(len, sides)
            z = u+v
            residual = 8 - 4*z + z*(z-1) - 2*min(u, v)
            assert residual >= 0
            pay = residual
            small = int(v < u)
            for base, index in sides[small]:
                i = perm.index(index) if small else index
                a, b = chosen[base+i], chosen[base+m+perm[i]]
                coeff = 2*(1+signs[i]*a*b)
                assert coeff >= 0
                pay += coeff
            assert pay*len(law) == 8*sum(loss(a, word) for a in law)
            payments += 1
            zeros += pay == 0
    return payments, zeros, block_count


def readings(x, y):
    # Z11+Z22 = 1, 0 <= Z11 <= 1, -1 <= 2 Z12 <= 1 for the ternary tests.
    return (x*x+x*y, x*x-x*y, y*y+x*y, y*y-x*y)


def pure_payment(k, a, guess, word, shift):
    pay = loss(guess, word, shift)
    for i in range(k):
        direction = ((a >> i) & 1) - ((guess >> i) & 1)
        if not direction:
            continue
        active = (word >> i) & 1
        pay += 1 + direction*shift*active
        for j in range(k):
            if i != j:
                bits = a if j < i else guess
                fee = 1 + direction*active*((word & bits) >> j & 1)
                assert fee >= 0
                pay += fee
    assert pay == loss(a, word, shift) + k*(a ^ guess).bit_count()
    return pay


def joint_test():
    """m=1, h=1. At a background E[left sign * right sign] = H.
    The first body reads p*H for p in {-1,1}. The second is the pure cube.
    Average over the masks directly to score all lifted corner choices.
    """
    k, size = 12, 4
    predictions = range(1 << k)
    signs = [list(masks((0,), (tau,))) for tau in (-1, 1)]
    laws = [*signs, signs[0] + signs[1], signs[0]*3 + signs[1]]
    tips = (0b000000001111, 0b000001010101, 0b111100000000, 0b010001010010)
    assert all(a.bit_count() == size for a in tips)
    weights = (Fraction(0), Fraction(1, 2**160), Fraction(1, 3),
               Fraction(2**160-1, 2**160), Fraction(1))
    count = ties = zero_contacts = rows = pure_count = 0
    c0, c1 = k*k+4, 3
    for x, y in product((-1, 0, 1), repeat=2):
        assert min(readings(x, y)) == 0 and max(readings(x, y)) <= 2
    for num, a in enumerate(tips):
        word = (0b000100000101, 0b000000000011, 0b111000100000, 0b001100110011)[num]
        shift = (-1, -1, 0, 1)[num]
        tail = [pure_payment(k, a, g, word, shift) for g in predictions]
        pure_count += len(tail)
        for law in laws:
            blocks0 = [list(probes(b, 1)) for b in law]
            h = sum(x*x for (x, _), _ in blocks0) - 2*sum(y*y for _, (y, _) in blocks0)
            assert h == sum(loss(b, label(0, 1) | label(1, 1), 0)*4-1 for b in law)
            head_loss = sum(loss(b, word, shift) for b in law)
            # Both raw menu readings come from pairs and singles of the actual law.
            all_raw = [list(zip(*(readings(*v[j]) for v in blocks0))) for j in range(2)]
            raw_tip = [readings(*v) for v in probes(a, 1)]
            for weight in weights:
                u, denom = weight.numerator, weight.denominator * len(law)
                v = denom-u*len(law)
                raw = [[u*sum(s) + v*t for s, t in zip(rr, tt, strict=True)]
                       for rr, tt in zip(all_raw, raw_tip, strict=True)]
                m0, m1 = map(min, raw)
                assert (m0, m1) == (u*len(law), u*(len(law)-h)//2)
                target = u*head_loss + v*loss(a, word, shift)
                support = u*abs(h) + v*k*size - c0*m0 - c1*m1
                best = None
                winners = 0
                for g in predictions:
                    # Score of the unscaled tip-body point on the actual mixture.
                    score_q = k*(u*sum(2*(b & g).bit_count()-g.bit_count() for b in law)
                                 + v*(2*(a & g).bit_count()-g.bit_count()))
                    for p in (-1, 1):
                        l0 = c0 - p - k*(g >> 8).bit_count()
                        l1 = c1 + 2*p
                        assert min(l0, l1) >= 1
                        endpoints = u*(head_loss+abs(h)-p*h) + v*tail[g]
                        for r0, r1 in product(*raw):
                            score = score_q-l0*r0-l1*r1
                            if best is None or score > best:
                                best = score
                            payment = endpoints+l0*(r0-m0)+l1*(r1-m1)
                            assert payment == target+support-score >= 0
                            count += 1
                            winners += score == support
                            zero_contacts += score == support and not payment
                assert best == support and winners
                ties += winners > 1
                rows += 1
    return count, rows, ties, zero_contacts, pure_count


def layer_test():
    l = 4
    active = range(3*l)
    masks4 = list(combinations(active, l))
    layer_pairs = pad_pairs = 0
    # Nonsymmetric nonnegative quadratic readings on the slice.
    for b in masks4:
        layers = [[] for _ in range(l+1)]
        for a in masks4:
            t = len(set(a).intersection(b))
            layers[t].append(2**16*(t-2)**2 + 1 + (0 in a) + 7*(1 in a and 3 in a))
            layer_pairs += 1
        total = sum(map(sum, layers))
        p = [Fraction(sum(group)*len(masks4), total*len(group)) for group in layers]
        assert p[2] <= Fraction(1, 8*l*l) and p[0] >= Fraction(2, l*l)-p[2]
        for t, val in enumerate(p):
            assert 2*val == (t-1)*(t-2)*p[0]-2*t*(t-2)*p[1]+t*(t-1)*p[2]
    for l in range(4, 15):
        def doubled(x, start):
            pairs = {j for j in range(2*(l//2)) if x & (1 << (j//2))}
            return pairs | set(range(start, start+l-len(pairs)))
        for x, y in product(range(1 << (l//2)), repeat=2):
            a, b = doubled(x, l), doubled(y, 2*l)
            assert len(a) == len(b) == l and len(a & b) == 2*(x & y).bit_count()
            pad_pairs += 1
    return layer_pairs, pad_pairs


if __name__ == "__main__":
    print("matching payments, zeros, blocks", matching_test())
    print("lifted readings, rows, tied preimages, zero contacts, pure payments", joint_test())
    print("layer pairs, doubled pairs", layer_test())
