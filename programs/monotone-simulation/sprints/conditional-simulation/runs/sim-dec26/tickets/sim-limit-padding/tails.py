"""Check the shortened support interval, with adversarial answers on both tails."""
from itertools import product


def check_tails():
    count = 0
    for r in range(1, 81):
        for m in range(r + 1, 3 * r + 1):
            for d in (2 * r, 2 * r + 1):
                assert d // 2 == r
                ambient = 4 * d
                offset = ambient // 2 - r
                assert 0 <= offset <= ambient - m
                assert r + offset == ambient // 2
                assert m - 1 + offset < ambient // 2 + d
                for w in (0, r - 1, r, (r + m) // 2, m - 1, m):
                    for draw, answer in product((0, 1), repeat=2):
                        if (w < r and answer) or (w == m and not answer):
                            continue
                        clipped = (draw and w >= r) or w == m
                        if r <= w < m:
                            assert (clipped == answer) == (draw == answer)
                        else:
                            assert clipped == answer
                        count += 1
    return count


if __name__ == "__main__":
    print("tail cases", check_tails())
