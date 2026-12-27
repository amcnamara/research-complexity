"""Replay the prior interval and timer controls, with the new coefficients.
All large lengths are tested as integers. There is no full compiler here.
"""
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path

from controls import factor, length

HERE = Path(__file__).resolve().parent


def load(name, path):
    spec = spec_from_file_location(name, path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


heads = load("heads", HERE.parents[5] / "heads.py")
timer = load("sweeps", HERE.parent / "logic-clock-square" / "sweeps.py")


def table(*commands):
    q = {key: (5, 0, 0) for key in product(range(4), "<01>", "<01>")}
    for state, left, right, dest, x, y in commands:
        for a, b in product(left, right):
            q[state, a, b] = (dest, x, y)
    return q


def cases():
    # Hold one head at the left marker. Only all-zero words can succeed.
    scan = table((0, "<", "<", 1, 1, 0), (1, "0", "<", 1, 1, 0),
                 (1, ">", "<", 4, 0, 0))
    # Halt on a right move. The final configuration must still count.
    final = table((0, "<", "<", 1, 1, 0), (1, "0", "<", 1, 1, 0),
                  (1, "1", "<", 4, 1, 0))
    # Read bit zero, then demand the other head read one at that location.
    conflict = table((0, "<", "<", 1, 1, 0), (1, "0", "<", 2, 1, 0),
                     (2, "01>", "<", 3, 0, 1), (3, "01>", "1", 4, 0, 0))
    # An internal crossing and a nonterminating stationary branch.
    cross = table((0, "<", "<", 1, 1, 0), (1, "0", "<", 2, 0, 1),
                  (2, "0", "0", 3, 0, 1), (3, "0", ">", 4, 0, 0))
    stall = table((0, "<", "<", 0, 0, 0))
    return scan, final, conflict, cross, stall


def iter_count(j):
    if j == 1:
        return 1
    result = 2
    while j > 2:
        j = j.bit_length()
        result += 1
    return result


def profiles():
    for depth in (1, 2, 5):
        yield lambda j, a=depth: j*factor(j, a)
    yield lambda j: j*iter_count(j)
    for r in (1, 2, 7, 128):
        yield lambda j, k=r: j+(j-1)//k


def intervals():
    graphs = words = 0
    scan, final, conflict, _, _ = cases()
    for w in profiles():
        for m in range(9):
            cap = w((m+1).bit_length())
            for machine in cases():
                answers = [heads.direct("".join(bits), machine, cap)
                           for bits in product("01", repeat=m)]
                assert any(answers) == heads.graph(m, machine, cap)
                if machine == conflict:
                    assert not any(answers)
                words += len(answers)
                graphs += 1
    assert not heads.graph(6, scan, 6)
    assert heads.graph(6, scan, 7)
    assert not heads.direct("000001", final, 6)
    assert heads.direct("000001", final, 7)
    assert heads.graph(7, scan, 12)
    print("interval comparisons", graphs, "individual words", words)


def clocks():
    runs = steps = checks = 0
    for m in range(7):
        j = (m+1).bit_length()
        for d in (3, 4):
            end = (2*j+2)*2**(d*j)
            predicted = timer.length_map(m, d)
            for signal in (None, 1, end-1, end, end+1):
                seed = tuple(map(int, reversed(bin(m+1)[2:])))
                ticks, accepted, visits = timer.run(seed, d, signal)
                assert ticks == predicted and visits == j+2
                assert accepted == (signal is not None and signal <= end)
                for w in profiles():
                    assert max(visits, d*w(j)) <= w((ticks+1).bit_length())
                runs += 1
                steps += ticks
    for w, k in product(profiles(), (1, 3, 7, 23)):
        d = max(3, k, 2+(k+1).bit_length())
        for j in range(1, 129):
            for m in sorted({2**(j-1)-1, 2**j-2}):
                t = timer.length_map(m, d)
                assert t < timer.length_map(m+1, d)
                assert k*(m+2)**2 < 2**(d*j)
                assert max(j+2, k*w(j)) <= w((t+1).bit_length())
                checks += 1
    print("timer signals", runs, "transitions", steps, "space endpoints", checks)


def compositions():
    count = 0
    for depth in (1, 2):
        times = [timer.length_map(m, 4) for m in range(8)]
        targets = [length(t, depth) for t in times]
        for mask in range(2**8):
            indices = [i for i in range(8) if mask & (1 << i)]
            for n in range(8):
                for values in (times, targets):
                    image = {values[i] for i in indices}
                    point = values[n]
                    assert (n in indices) == (point in image)
                    assert any(i <= n for i in indices) == any(x <= point for x in image)
                    assert any(i < n for i in indices) == any(x <= point-1 for x in image)
                    count += 1
    print("abstract exact and inclusive comparisons", count)


if __name__ == "__main__":
    assert __debug__
    intervals()
    clocks()
    compositions()
