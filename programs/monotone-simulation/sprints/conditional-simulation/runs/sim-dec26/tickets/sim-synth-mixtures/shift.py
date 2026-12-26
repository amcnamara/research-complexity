"""Finite endpoint and signed-charge checks. All margins are integers."""
from itertools import product


def check_shifts():
    total = drops = extra = 0
    # Columns give the response at yes, three interior no levels and no.
    # Endpoint at W+D+2 is also the last interior level.
    chains = [v for v in product([0, 1], repeat=4)
              if list(v) == sorted(v)]
    for D in range(1, 8):
        s = D+2
        for n in (10*s, 16*s, 30*s):
            for k in (s, n//5, n//2, n-2*s):
                room = min(k, n-k-s)
                for left, right in product(chains, repeat=2):
                    a, c = left[0], left[-1]
                    b, d = right[0], right[-1]
                    diff = (n-k)*a+k*b - (n-k-s)*c-(k+s)*d
                    for current in (0, 1):
                        # For a pivot, setting to 0 shifts by -current.
                        grad = right[3-current]-left[2-current]
                        for mass in range(room//s+1):
                            line = (left, right)[current]
                            for other in (0, 1):
                                inc = line[3-other]-line[2-other]
                                assert diff <= -s*(grad+mass*inc)
                                assert 0 <= mass*inc*s <= (n-k-s)*(c-a)+k*(d-b)
                                total += 1
                                drops += grad < 0
                                extra += mass*inc > 0
    print("comparisons, negative derivatives, charged extras", total, drops, extra)


def check_clips():
    total = 0
    for n in range(3, 27):
        for D in range(1, n-1):
            for W in range(n-D-1):
                for j in range(n+1):
                    for d in range(1, D+1):
                        chain = [int(W >= j)] + [
                            int(W+D+k >= j+d) for k in range(3)]
                        assert chain == sorted(chain)
                        total += 1
    print("clip endpoint chains", total)
    # D alone leaves no space for a one-step decrease of the auxiliary
    # weight. The yes at W passes, but the no at W+D-1 fails.
    W, D, j = 7, 3, 7
    assert W >= j and W+D-1 < j+D


def prefix():
    # Predictable coefficients on two edges. A prefix may select its own
    # tree, but the two second moments are taken before selection.
    count = adaptive = 0
    for denominator in range(4, 10):
        for c, d in product(range(5), repeat=2):
            moments = [0, 0]
            selected = 0
            for x, y in product((0, 1), repeat=2):
                weight = (denominator-1)**(2-x-y)
                z = [c*(denominator*x-1), d*(denominator*y-1)]
                for j in range(2):
                    moments[j] += weight*z[j]**2
                selected += weight*z[1-x]**2
            assert selected <= sum(moments)
            assert moments == [denominator**2*(denominator-1)*z*z for z in (c, d)]
            adaptive += selected > max(moments)
            count += 1
    print("weighted suffix checks, naive maximum violated", count, adaptive)
    assert adaptive


if __name__ == "__main__":
    check_shifts()
    check_clips()
    prefix()
