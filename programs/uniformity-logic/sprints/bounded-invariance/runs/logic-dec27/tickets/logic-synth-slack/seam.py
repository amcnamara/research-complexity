"""One wrong read in the receiver's unamplified square rule."""
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from math import isqrt
from pathlib import Path
import sys

sys.dont_write_bytecode = True


def original(name, digest):
    source = Path(__file__).resolve().parents[1] / "logic-symmetry-degree" / (name + ".py")
    assert sha256(source.read_bytes()).hexdigest() == digest
    spec = spec_from_file_location("pinned_" + name, source)
    mod = module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ports = original("ports", "16e28bd0933705a6cadd44345012c3dc31d2a22a68a6797e33790836f56be456")
squares = original("squares", "5eba8ed90e0be63fccb9d8522f54795f8583b6a3dd794748b687a12993808b2c")


def example(w):
    # Positions, tags and fields below are never supplied directly to the decoder.
    right = [(z//w)*w+(z+1) % w for z in range(w*w)]
    up = [(z+w) % (w*w) for z in range(w*w)]
    digits = squares.digits(w, w)
    assert squares.local_digits(digits)
    fields = [(i == 0, t == 0, (i > t)-(i < t), digits[t][i],
               min(2, max(0, t+3-w)), 0, int(i == 0))
              for t in range(w) for i in range(w)]
    return right, up, fields


def local(cur, left, right, above):
    x, y, sign, (d, p, q, a, b), tag, tape, head = cur
    # Tags 0 and 1 are loop and final step, 2 is the accepting halt.
    steps = {(-1, -1), (-1, 0), (0, 1), (1, 1)}
    if x != above[0] or y != right[1] or (x and sign > 0) or (y and sign < 0):
        return False
    if not x and left[4] != tag:
        return False
    if right[0]:
        if sign < 0:
            return False
    elif ((sign, right[2]) not in steps or right[3][1:4] != (p, q, b)):
        return False
    if y and (tag == 2 or tape or head != int(x)):
        return False
    if above[1]:
        return tag == 2 and sign <= 0
    if ((-sign, -above[2]) not in steps or p*d-q*above[3][0] != b-a):
        return False
    return (tag in (0, 1) and (above[4] == 2) == (tag == 1)
            and (not head or tape == tag) and above[5:] == (0 if head else tape, head))


def control():
    total = starts = votes = 0
    for w in range(2, 66):
        h, v, fields = example(w)
        bad = [i for i, cur in enumerate(fields) if not local(
            cur, fields[(i//w)*w+(i-1) % w], fields[h[i]], fields[v[i]])]
        assert bad == [(w-2)*w]
        total += len(fields)
        if w > 3:
            continue
        # A small instance with a table restricted to the letters in this fixture.
        k = 10+len(fields)
        graph, blocks = ports.make(list(range(w*w)), h, v, k=k)
        assert max(map(len, graph)) == 3

        def rule(here, left, right, below, above):
            ports.need(local(fields[here], fields[left], fields[right], fields[above]))

        read, _ = ports.reader(graph, k, rule)
        true = {z for z in range(len(graph)) if read(z) is not None}
        assert true == {z for i, (_, tail, _) in enumerate(blocks) if i not in bad for z in tail}
        assert len(true) == ports.size(k)*(w*w-1)
        votes += len(true)
        starts += len(graph)
    print("local cells", total, "defective reads", 64, "decoded starts", starts, "true", votes)
    # Full Cartesian alphabet including unused letters. Compute the exact
    # threshold without allocating a graph of the corresponding size.
    alphabet = 2*2*3*(6*2*4*4)*3*2*2
    for k in (11, 12, 23, 10+alphabet, 10**20):
        c = ports.size(k)
        first = 1+isqrt((c-1)//2)
        for w in (2, first-1, first, first+1, 10**40):
            n, b = 2*c*w*w, c*(w*w-1)
            for slack in (c-1, c, isqrt(n)):
                assert (min(b, n-b) >= max(1, (n+1)//2-slack)) == (slack >= c)
            assert (isqrt(n) >= c) == (w >= first)
    print("full alphabet", alphabet, "c", ports.size(10+alphabet),
          "first false side", 1+isqrt((ports.size(10+alphabet)-1)//2))


if __name__ == "__main__":
    control()
