"""Checks for construction.md and proof.md. Python 3, standard library.

Use exact rational probabilities and counts. The logarithmic cross-checks
alone use floating point. These tests do not generate exponential-size
protocols, prove concentration or establish an asymptotic rate.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt, log2, prod

P = F(1, 4)
R = F(8203, 10000)  # Rational surrogate for the ordinary permission.


def thresholds(n):
    """Fresh law from (6)-(10). n=4 is an extra small coupling test."""
    root = isqrt(n)
    assert root**2 == n
    tau = F(1, 100000*root)
    sigma = tau/1000
    d, s = R**3, R+tau
    reduced = d-4*sigma
    y = reduced/s**2
    u = (4*y-1)/3
    assert F(73, 100) < u < F(77, 100) and u*R > d
    law = {(bit, i): (P if bit else 1-P)*comb(n-1, i)*P**i*(1-P)**(n-1-i)
           for bit in (0, 1) for i in range(n)}

    def mean(f):
        return sum(mass*f(bit, bit+i) for (bit, i), mass in law.items())

    phi = [min(F(1), max(F(-1), (j-n*P)/(2*root))) for j in range(n+1)]
    center = mean(lambda bit, j: phi[j])
    gate = (u, F(1))
    cov = mean(lambda bit, j: gate[bit]*(phi[j]-center))
    assert cov > F(1, 100*root)
    coeff = reduced*(1-reduced/s**3)/cov
    assert 0 < coeff < F(4, 1000)
    level = [reduced/s + coeff*(x-center) for x in phi]
    assert F(65, 100) < min(level) <= max(level) < F(69, 100)
    assert all(0 <= b-a <= F(1, 2*root) for a, b in zip(level, level[1:]))
    assert s * mean(lambda bit, j: level[j]) == reduced
    assert s**2 * mean(lambda bit, j: gate[bit]) == reduced
    assert mean(lambda bit, j: gate[bit]*level[j]) == reduced
    assert s**2*reduced >= R**5*(1+tau)
    return reduced, gate, level


def divergence(q):
    return float(q)*log2(q/P)+float(1-q)*log2((1-q)/(1-P))


def coupling(n):
    """Enumerate the pushforward of all common-uniform choices.

    A single repeated letter occurs in every block. Test the virtual
    marginals, the actual coordinatewise domination, and the reservations.
    """
    reduced, gate, level = thresholds(n)
    words = list(product(range(2), repeat=n))
    base = {w: prod(P if b else 1-P for b in w) for w in words}
    targets, params, costs = [], [], []
    for g in range(n):
        target = {w: base[w]*gate[w[g]]*level[sum(w)]/reduced for w in words}
        assert sum(target.values()) == 1
        targets.append(target)
        prefixes = Counter()
        for w, prob in target.items():
            for i in range(n+1):
                prefixes[w[:i]] += prob
        prob1 = {v: prefixes[v+(1,)]/mass for v, mass in prefixes.items() if len(v)<n}
        params.append(prob1)
        prices = [0.0]*n
        for v, q in prob1.items():
            assert P <= q < 1
            if len(v) != g:
                assert q-P <= F(1, isqrt(n))
            prices[len(v)] += float(prefixes[v])*divergence(q)
        costs.append(prices)
        kl = sum(float(p)*log2(p/base[w]) for w, p in target.items())
        local = -sum(float(p)*(log2(gate[w[g]])+log2(level[sum(w)]))
                     for w, p in target.items())
        assert abs(sum(prices)-kl) < 1e-12
        assert abs(kl + local + log2(reduced)) < 1e-12
    states = {((), ((),)*n): F(1)}
    histories = 0
    strict = 0
    for j in range(n):
        new = Counter()
        actual_cost = 0.0
        for (actual, virtual), mass in states.items():
            histories += 1
            qs = [p[v] for p, v in zip(params, virtual)]
            q = max(qs)
            actual_cost += float(mass)*divergence(q)
            cuts = sorted(set([F(0), F(1)]+qs))
            for lo, hi in zip(cuts, cuts[1:]):
                a = int(hi <= q)
                bits = tuple(int(hi <= b) for b in qs)
                assert a == max(bits)
                # Reconstruct the shared uniform conditional on the actual bit.
                start, length = (0, q) if a else (q, 1-q)
                assert 0 <= (lo-start)/length < (hi-start)/length <= 1
                extended = tuple(v+(b,) for v, b in zip(virtual, bits))
                new[actual+(a,), extended] += mass*(hi-lo)
        assert actual_cost <= sum(row[j] for row in costs)+1e-12
        assert sum(new.values()) == 1
        states = new
    for g in range(n):
        marginal = Counter()
        for (actual, virtual), mass in states.items():
            v = virtual[g]
            marginal[v] += mass
            assert all(a >= b for a, b in zip(actual, v))
            assert gate[actual[g]] >= gate[v[g]]
            assert level[sum(actual)] >= level[sum(v)]
            strict += actual != v
        assert marginal == targets[g]
    assert strict
    print("Coupled histories", histories, "terminal states", len(states),
          "strict dominations", strict, "virtual marginal entries", n*len(words))


def rejection():
    """Exact accept/retain identity including truncation and a fresh spare bit."""
    rows = 0
    for qs in product([P, F(2, 7), F(3, 5), F(4, 5)], repeat=3):
        for cap in (F(9, 8), F(2), F(4), F(64)):
            accepted, retained = Counter(), Counter()
            for w in product(range(2), repeat=4):
                prefix, spare = w[:-1], w[-1]
                p = prod(P if b else 1-P for b in prefix)
                q = prod(t if b else 1-t for b, t in zip(prefix, qs))
                if q <= cap*p:
                    accepted[w] = p*(P if spare else 1-P)*q/(cap*p)
                    retained[prefix] = q
                rows += 1
            total = sum(accepted.values())
            assert total > 0 and total*cap == sum(retained.values())
            for w, p in accepted.items():
                assert p/total == retained[w[:-1]]/sum(retained.values()) * (
                    P if w[-1] else 1-P)
    print("Rejection states", rows)


def budget():
    """Exact reservations, lottery and supplier slack at (2) and (3)."""
    l0 = F(3000, 3499)
    for m in (2, 3, 4, 10, 100, 1000, 10**4, 10**8, 10**16):
        n = m**4
        a1 = F(1, 10000*m)
        sigma = a1**2
        tau = 1000*sigma
        t = sigma*tau/100
        epsilon = 4*a1/n
        assert t == F(1, 10**15*m**4)
        assert (18*sigma+3*a1)/n < epsilon
        assert (1+2*tau)*(1-8*sigma) > 1+tau
        x, a = F(1001, 2501)+t, F(502, 3003)+3*t
        b, c = F(499, 3000)-t, F(2501, 1001000)-t
        price = l0+t/2
        assert x*(1-a) < F(1, 3) and (1-x)*(1-b) < F(1, 2)
        assert x*c < F(1, 1000)
        assert (1+a-c/3)*price-sigma*tau < 1 and (1+b)*price < 1
        assert F(1, 8)*t/epsilon == F(m, 32*10**11)
    print("Nine budgets through m=10^16")


def layout():
    """Test exact containment and field accessibility with packed toy masks.

    The test uses literal masks with exposed zero padding instead of names.
    D and the special widths here stress the layout, not the limiting rate.
    """
    D = 127
    h = D**3
    letters = 31
    # Four blocks of unequal lengths, with both short and long requests.
    widths = (5, 10, 5)
    centers = (D//3, D//3, -2*(D//3))
    offsets, group = {}, {}
    for i, width in enumerate(widths):
        for j in range(-width, width+1):
            value = (centers[i]+j) % D
            offsets[i, value] = "s"
            if i == 2:
                group[value] = (j+width) % 4
        for j in range(-3, 4):
            assert (i, j % D) not in offsets
            offsets[i, j % D] = "o"

    incident, required = {}, {}
    fields, attached = defaultdict(int), defaultdict(list)
    # A letter repeated across every block. Neither all zero nor all one.
    shared = [sum(1 << l for l in range(letters) if (l+g) % 5 < 2)
              for g in range(4)]
    plain, ordinary, special = [[0]*D for _ in range(3)]
    for x, y in product(range(D), repeat=2):
        w = ((y-x) % D, (-2*(y-2*x)) % D, (y-3*x) % D)
        assert sum(w) % D == 0
        keys = tuple(k for k in enumerate(w) if k in offsets)
        v = x, y
        incident[v] = keys
        if 0 < len(keys) <= 2:
            attached[keys[0]].append(v)
        elif len(keys) == 3:
            assert len({offsets[k] for k in keys}) == 1
        st = len(keys) == 3 and offsets[keys[0]] == "s"
        needed = 0
        for z in range(D):
            letter = ((x + 7*y + z % 3) % 8 if not st else 8 + (z % 7))
            if st and z == 0:
                letter = 15 + w[2] % 4
            bit = 1 << letter
            needed |= bit
            if len(keys) < 3:
                plain[z] |= bit
            elif st:
                special[z] |= bit
            else:
                ordinary[z] |= bit
        required[v] = needed
        for k in keys:
            if st and k[0] == 2:
                fields[k] |= needed & ~shared[group[k[1]]]
            else:
                fields[k] |= needed

    def bits(mask):
        return format(mask, f"0{letters}b")

    addresses, blocks, residual = {}, {}, {}
    message = ""

    def pack(key):
        nonlocal message
        start = len(message)
        message += bits(fields[key])
        for v in attached[key]:
            residual[v] = len(message)-start
            message += bits(required[v])
        addresses[key] = (start, len(message))
        assert len(message)-start <= 3*D**2

    for g, c in enumerate(shared):
        start = len(message)
        message += bits(c).zfill(h//20)
        for w3 in group:
            if group[w3] == g:
                pack((2, w3))
        blocks[g] = start, len(message)
        assert 3*D**2 < len(message)-start <= h//16
    for k in offsets:
        if k not in addresses:
            pack(k)
    assert len(message) + 3*D*letters < h

    uses, inside, partial, mixed = [0]*4, 0, 0, 0
    for v, keys in incident.items():
        uses[len(keys)] += 1
        mixed += len({offsets[k] for k in keys}) == 2
        # Pass only public offsets and the replies for these particular reads.
        replies = []
        for pos, k in enumerate(keys):
            envelope = addresses[k]
            if k[0] == 2 and k[1] in group:
                if pos == 2:
                    envelope = blocks[group[k[1]]]
                else:
                    inside += 1
            left, right = envelope
            assert right-left <= (h//16 if pos == 2 else 3*D**2)
            replies.append((left, message[left:right]))
        answer = (1 << letters)-1
        for pos, (key, (start, data)) in enumerate(zip(keys, replies)):
            permission = addresses[key][0]-start
            assert 0 <= permission <= len(data)-letters
            mask = int(data[permission:permission+letters], 2)
            if pos == 2 and offsets[key] == "s":
                end = h//20
                assert 0 < end <= len(data)
                partial += bool(required[v] & ~mask)
                mask |= int(data[end-letters:end], 2)
            answer &= mask
        if 0 < len(keys) <= 2:
            j = residual[v]
            assert j+letters <= len(replies[0][1])
            answer &= int(replies[0][1][j:j+letters], 2)
        if keys:
            assert required[v] & ~answer == 0
        by_slope = dict(keys)
        for z in range(D):
            st = len(keys) == 3 and offsets[keys[0]] == "s"
            x, y = v
            l = (x+7*y+z % 3) % 8 if not st else (8+z % 7 if z else 15+keys[2][1] % 4)
            for i in range(3):
                horizontal = plain[z]
                if i in by_slope:
                    key = i, by_slope[i]
                    mask = fields[key]
                    if offsets[key] == "s":
                        horizontal |= special[z]
                        if i == 2:
                            mask |= shared[group[key[1]]]
                    else:
                        horizontal |= ordinary[z]
                    horizontal &= mask
                assert horizontal & (1 << l)
    assert all(uses) and mixed and inside and partial
    print("Toy layout by read count", uses, "mixed pairs", mixed,
          "short inside blocks", inside, "triples needing extension", partial)


def converse():
    """Finite extremizers and failures of the two bounds used in (14)."""
    r = R
    d = r**3
    # Ordinary permission: c=t=r² with probability r and otherwise zero.
    assert r*(r**2)**2 == r**5 and 1-r > F(1, 10)
    assert d**2 < r**5
    # Setting t=c=1 with probability d, zero otherwise, meets p=t*c
    # but violates the product upper bound p^3 <= t^2*c*d^2 at one.
    assert d > r**5 and d**2 < 1
    count = 0
    for c, t, x in product([F(i, 12) for i in range(13)], repeat=3):
        a = r**2
        p = min(t*x, a*(2*t+c)/3)
        assert abs(t-c)**3 <= (2*t+c)**3-27*t*t*c
        assert c*max(a-x, 0) <= max(a*(2*t+c)/3-p, 0)+max(p-t*x, 0)+abs(t-c)
        if t and c == t and p == a*c:
            assert x >= a
        count += 1
    print("Two-bound tests", count)


if __name__ == "__main__":
    budget()
    for size in (4, 16, 81, 256):
        thresholds(size)
    coupling(4)
    rejection()
    layout()
    converse()
