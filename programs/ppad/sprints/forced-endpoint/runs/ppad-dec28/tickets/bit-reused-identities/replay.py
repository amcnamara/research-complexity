"""Finite capacity checks for the uncapped print argument."""
from itertools import product
from pathlib import Path
import shutil
import subprocess
import sys


def local_rows():
    tested = tight = 0
    for w in range(8, 17):
        for d in (1, 2):
            W = d*w
            for a in range(2*W+1):
                for b in range(2*W+1-a):
                    t = a+b

                    def check(v, reserve=0, marked=0, claims=0):
                        nonlocal tested, tight
                        if v < 0:
                            return
                        cost = 3*a + 11*t + 8*v + 6*reserve
                        budget = 22*W + 3*marked + 6*claims
                        assert cost <= budget, (w, d, a, b, v, reserve, marked, claims)
                        tested += 1
                        tight += cost == budget

                    # In each case take the largest possible heavy load.
                    if d == 1:
                        check(2*w-t, claims=w)
                        check(w-t, reserve=w)
                        if a <= w:
                            check(2*w-t, marked=b)
                        check(2*w-t, claims=max(0, t-w))
                    else:
                        check(3*w-t)
                        check(2*w-t, reserve=2*w)
                        check((5*w+1)//2-t, reserve=w)
                        if a <= 2*w:
                            for reserve in (0, w):
                                check(4*w-t-reserve, reserve, max(0, 2*a+b-4*w))
    print(tested, "row inequalities,", tight, "tight")


def options(limit, u, bypass, m):
    # A hit uses one of u unpaid destinations. m of these are
    # mixed parents whose child receives another extra read.
    # Record the greatest deficit at each load on the m names.
    scores = {}
    for n in range(3 if limit == 3 else 4, 8):
        for v in range(n+1):
            if n == 3 and not v:
                continue
            for hits in range(min(n-v, u)+1):
                if v+hits < 3:
                    continue
                for load in range(min(hits, m)+1):
                    if hits-load > u-m:
                        continue
                    if n == 3:
                        z = load
                        marked = 0 if v == 1 or (u == 2 and bypass == 1 and v == 2) else v
                        # Even a triple-paid position may have all three marked.
                        deficit = 3*marked + 6*z - (0, 0, 8, 19)[v]
                    else:
                        z = min(n-v, 1+load) if n == 4 else n-v
                        deficit = 6*z - 8 - 22*(n-4) - 8*v
                    scores[load] = max(scores.get(load, -1000), deficit)
    return scores


def gate_prices():
    checks = tight = 0
    for limit in (3, 4):
        for u, bypass in product(range(limit+1), repeat=2):
            if u+bypass > limit:
                continue
            for m in range(min(u, bypass)+1):
                scores = options(limit, u, bypass, m)
                for k in range(3, 26):
                    # 2k positions, k positions per mixed name.
                    state = {0: 0}
                    for _ in range(2*k):
                        later = {}
                        for cost, score in state.items():
                            for load, gain in scores.items():
                                if cost+load <= m*k:
                                    j = cost+load
                                    later[j] = max(later.get(j, -100000), score+gain)
                        state = later
                    worst = max(state.values())
                    assert worst <= 0, (limit, u, bypass, m, k, worst)
                    checks += 1
                    tight += worst == 0
    # The relaxed per-position inequality can fail. One twice-paid
    # triple with an extra hit on its mixed parent and both slots
    # marked costs 12 against 8. It cannot fill both arguments.
    assert options(3, 1, 1, 1)[1] == 4
    print(checks, "two-argument profiles,", tight, "tight, one-position deficit", 4)


def joint():
    # At most four central records, one or two linked parents.
    # Each partner reaches three records including its own parent.
    # Let the remaining reads restore ANY missing central records.
    tested = 0
    for n, live in ((3, 3), (4, 3), (4, 4)):
        partners = live-2
        for tips in product(range(8), repeat=2*partners):
            reached = set(range(live))
            shared = set()
            for i in range(partners):
                triple = {i, tips[2*i], tips[2*i+1]}
                shared.update(triple)
                reached.update(triple.intersection(range(n)))
            assert len(reached | shared) <= 3*(partners+1)-1
            tested += 1
    print(tested, "one- and two-partner restorations")


def decision_tap():
    # Given an already computed colour bit, check the constant target
    # image. This tests the scope of the length argument.
    labels = list(product(range(2), repeat=2))
    zero = labels[0]
    for bit in range(2):
        records = [(0, 1) + (d,)*4 for d in (bit, 1-bit, 0, 0)]
        assert sum(map(len, records)) == 24

        def outputs(x, start):
            return tuple(t[2+2*x[t[0]]+x[t[1]]] for t in records[start:start+2])

        edges = [(x, y) for x, y in product(labels, repeat=2)
                 if outputs(x, 0) == y and outputs(y, 2) == x]
        assert outputs(zero, 2) == zero and outputs(zero, 0) != zero
        assert edges == [(zero, (bit, 1-bit))]
    print("two colours, 24 printed bits given a computed decision")


def main():
    if not __debug__:
        raise RuntimeError("assertions required")
    here = Path(__file__).resolve().parent
    for script in ("identity_check.py", "both_check.py"):
        subprocess.run([sys.executable, "-B", script], cwd=here, check=True)
    local_rows()
    gate_prices()
    joint()
    decision_tap()
    project = next(p / "lean" for p in here.parents if (p / "lean/lean-toolchain").is_file())
    lean = shutil.which("lean") or Path.home() / ".elan/bin/lean"
    for name in ("Identity.lean", "Cost.lean"):
        subprocess.run([lean, here / name], cwd=project, check=True)


if __name__ == "__main__":
    main()
