"""One local path predicate on reordered arrays of the paired switches."""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "cc-reflect-features"))
from switches import assembled, build, key, pool, scaffold  # noqa: E402


def observe(star, r, base, slots, shift):
    q = 2*r-1
    L = r*(r-1)
    unit = base**(slots+2)
    y = {i: (a-b) >> shift for i, (a, b) in star.items()}
    if min(y.values()) < 0 or sum(z//unit == L for z in y.values()) != 1:
        return False, set()
    variable = {i: z for i, z in y.items() if z < unit}
    low = {i: (z % base)//(2*L) for i, z in variable.items()}
    fixed = {i for i, z in low.items() if z >= 2*(q-3)}
    degree = 2*len(fixed)
    adj = {i for i in fixed if low[i]-2*(q-3)-degree != degree}
    for i, z in variable.items():
        if i not in fixed and z % (unit//base) >= base:
            # Background degree contributions may also occupy every slot.
            a = z//base
            for _ in range(slots):
                if (a % base) >= 2*L*(q-1):
                    adj.add(i)
                    break
                a //= base
    return len(fixed) >= 7, adj


def path_sum(signed, r, base, slots, shift, height):
    stars = defaultdict(dict)
    for (i, j), pair in signed.items():
        stars[i][j] = stars[j][i] = pair
    assert len(stars) == 3*r and all(len(v) == 3*r-1 for v in stars.values())
    terms, adj = set(), {}
    for i, star in stars.items():
        terminal, adj[i] = observe(star, r, base, slots, shift)
        if terminal:
            terms.add(i)
    assert all(i in adj[j] for i in adj for j in adj[i])

    def count(walk):
        length = len(walk)-1
        i = walk[-1]
        if length and i in terms:
            return int(length >= 7 and length % 2)
        if length == 3*height+1:
            return 0
        return sum(count(walk+[j]) for j in adj[i] if j not in walk)

    # Skip zero summands of the fixed all-tuples sum.
    return sum(count([i]) for i in terms), adj, terms


def double(scaf):
    r, fixed, switches, _ = scaf
    u = r-2
    two = fixed | {(i+2*u, j+2*u) for i, j in fixed}
    copied = [(i+u, j+u, s+len(switches)//2, b) for i, j, s, b in switches]
    return 2*u+2, two, switches+copied, set(range(4*u, 4*u+3))


def check_case(scaf, bits, h, rng, shift=17, restore=False):
    r, fixed, switches, dummy = scaf
    base = 1 << (128*r**4).bit_length()
    permuted = switches.copy()
    rng.shuffle(permuted)
    layout = r, fixed, permuted, dummy
    data = build(layout, bits)
    y = assembled(layout, data)
    (vertices, labels) = pool(r), list(range(3*r))
    rng.shuffle(labels)
    image = dict(zip(vertices, labels))
    signed = {}
    cap = base**(len(switches)+3) << shift
    for i, j in combinations(vertices, 2):
        z = y[key(i, j)]
        if restore and min(i, j) >= 2*r:
            z += r*(r-1)
        name = (z << shift)+int(bool(shift))
        minus = rng.randrange(cap-name)
        signed[key(image[i], image[j])] = name+minus, minus
    number, adj, terms = path_sum(signed, r, base, len(switches), shift, h)
    expected = {key(image[i], image[j]) for i, j in data[0] if i//2 != j//2}
    assert {key(i, j) for i in adj for j in adj[i]} == expected
    assert len(terms) == 2*len(bits)//h
    completed = sum(all(bits[i:i+h]) for i in range(0, len(bits), h))
    assert number == 4*completed
    return number, data[2] is None


def variance():
    checks = 0
    for m in (4, 8):
        words = list(product(range(2), repeat=m))
        for x in words:
            if sum(x) % 8 != 4:
                continue
            for y in words:
                if sum(y) % 8:
                    continue
                d = [a-b for a, b in zip(x, y)]
                residual = sum((a-b)**2 for a, b in combinations(d, 2))
                f = sum(d)**2-16
                assert f >= 0 and residual+f == m*sum(z*z for z in d)-16
                a, b = sum(x), sum(y)
                oriented = sum(i*(m-a)*(1-j)+i*((1-j)*b)
                               +(1-i)*a*j+(1-i)*(j*(m-b)) for i, j in zip(x, y))
                assert oriented == residual
                checks += 1
    return checks


if __name__ == "__main__":
    rng = Random(4301)
    print("variance pairs", variance())
    for h in (2, 3):
        layout = scaffold(3, h)
        outcomes = Counter()
        for i, bits in enumerate(product(range(2), repeat=3*h)):
            total, genuine = check_case(layout, bits, h, rng, shift=17*(i % 2))
            assert total % 8 == 4*genuine
            outcomes[total] += 1
        print("h, path counts", h, sorted(outcomes.items()), flush=True)
        assert check_case(layout, (0,)*(3*h), h, rng, shift=0, restore=True) == (0, False)
        one = (1,)*h+(0,)*(2*h)
        assert check_case(double(layout), one*2, h, rng) == (8, True)
        print("restored tie before low noise and two separated odd rings checked", flush=True)
