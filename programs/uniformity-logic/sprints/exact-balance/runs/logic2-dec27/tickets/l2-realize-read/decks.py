"""Small integer fixtures for the restricted one-row observation in decks.md."""
from collections import Counter


def subsequences(arr, k):
    total = Counter({(): 1})
    for letter in arr:
        add = Counter()
        for word, count in total.items():
            if len(word) < k:
                add[word + (letter,)] += count
        total.update(add)
    return total


def example():
    x, y, d = "0", "1", 1
    for _ in range(2):
        x, y = y+x+x+y, x+y+y+x
        d += min(d, 2)
        assert subsequences(x, d-1) == subsequences(y, d-1)
    return x, y, d-1


def check(x, y, k):
    table = []
    assert len(x) == len(y) and x[0] != y[0]
    for p in range(k+1):
        def padded(word):
            full = "".join("0"*k + bit + "0"*k for bit in word)
            return full[k-p:]
        a, b = padded(x), padded(y)
        assert len(a) == len(b) and a[:p] == b[:p] and a[p] != b[p]

        def labels(w):
            tail = w + "#"*p
            return [tail[i:i+p+1] for i in range(len(w))]
        left = subsequences(labels(a), k)
        right = subsequences(labels(b), k)
        assert left == right
        table.append((p, len(a), len(left)))
    return table


if __name__ == "__main__":
    print("prefix, length, distinct subsequences including empty word")
    print(check(*example()))
    a, b = "0", "1"
    for i in range(1, 6):
        a, b = a+b, b+a
        print(check(a, b, i))
