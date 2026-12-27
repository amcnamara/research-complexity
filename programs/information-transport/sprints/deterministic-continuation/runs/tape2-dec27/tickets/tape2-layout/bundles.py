"""One local column decoder. None means exact fallback is needed."""
from itertools import product


def contains(x, query, k):
    return int(all((x >> (2*i)) & 3 == 3 for i in range(2*k) if query & (1 << i)))


def template(k, width, query, beta, flip, copies=16):
    record = (1,)*(width-1) + (beta,)
    out = []
    for x in range(1 << (4*k)):
        bit = contains(x, query, k)
        out.extend((record if bit else (0,)*width)*copies)
    out[-1] ^= flip
    return tuple(out)


def decode(body, k, width, copies=16):
    # A completed block is kept only by two bits. The last block is checked
    # separately, permitting just the last bit to change.
    size = 1 << (4*k)
    block = width * copies
    if len(body) != block*size:
        return None
    summaries = []
    for i in range(size-1):
        chunk = body[i*block:(i+1)*block]
        h, term = chunk[0], chunk[width-1]
        if any(b != (term if j % width == width-1 else h) for j, b in enumerate(chunk)):
            return None
        summaries.append((h, term))

    query = sum((1-h) << i for i in range(2*k)
                for h, _ in [summaries[(size-1) ^ (1 << (2*i))]])
    flags = [True, True]
    for i, (h, term) in enumerate(summaries):
        if h != contains(i, query, k):
            return None
        for beta in range(2):
            flags[beta] &= term == (beta & h)

    last = body[-block:]
    beta = last[width-1]
    if not flags[beta]:
        return None
    for j, b in enumerate(last[:-1]):
        if b != (beta if j % width == width-1 else 1):
            return None
    return query, beta, beta ^ last[-1]


def test():
    generated = mutants = accepted = 0
    for k in (1, 2):
        for width in (2, 4):
            book = {}
            for t, beta, flip in product(range(1 << (2*k)), range(2), range(2)):
                word = template(k, width, t, beta, flip)
                assert word not in book
                book[word] = t, beta, flip
                assert decode(word, k, width) == book[word]
                generated += 1
            for word in book:
                at = range(len(word)) if k == 1 else {0, width-1, len(word)//2, len(word)-1}
                for j in at:
                    alt = word[:j] + (1 ^ word[j],) + word[j+1:]
                    answer = decode(alt, k, width)
                    assert answer == book.get(alt)
                    mutants += 1
                    accepted += answer is not None
    print('legal bundle templates, one-bit mutations, still legal', generated, mutants, accepted)

    # Formal flags for an arbitrary row of eight verdicts.
    # Test all choices of a distinguished match position.
    rows = queries = misses = 0
    for labels in product(range(2), repeat=8):
        for u in range(len(labels)):
            other = {labels[i] for i in range(len(labels)) if i != u}
            summary = labels[u], next(iter(other)) if len(other) == 1 else None
            rows += 1
            for v in range(len(labels)):
                answer = summary[v != u]
                assert answer is None or answer == labels[v]
                misses += answer is None
                queries += 1
    print('residual rows, queries, fallback calls', rows, queries, misses)


if __name__ == '__main__':
    test()
