"""Check the delayed gate sign table in xor.md. Uppercase is positive."""
from itertools import combinations_with_replacement

SYMBOLS = 'UVuv'


def implications(out, row):
    x, op, y = row
    for literal in (x, y):
        a, b = (out, literal) if op == '&' else (literal, out)
        yield a, b
        yield b.swapcase(), a.swapcase()


def kept(backward, output):
    result = set()
    for x, y in combinations_with_replacement(SYMBOLS, 2):
        if x.upper() == y.upper() == output:
            continue
        for op in '&|':
            # Value one on zero arguments at the first step.
            if op == '&' and not (x.islower() and y.islower()):
                continue
            if op == '|' and not (x.islower() or y.islower()):
                continue
            rule = x+op+y
            pairs = set(implications('U', backward)) | set(implications(output, rule))
            for m in SYMBOLS:
                pairs |= {(a, d) for a, b in pairs for c, d in pairs if b == m == c}
            if all(a != b for a, b in pairs):
                result.add(rule)
    return result


if __name__ == '__main__':
    expected = {
        'V&V': ('v&v u&v v|v u|v', 'u&u u&v u|u u|v U|v U|u'),
        'V&v': ('v&v u&v', 'u&u u&v U|v'),
        'V&u': ('v&v u&v v|v', 'u&u u&v u|u u|v U|v U|u'),
    }
    count = 0
    for row, columns in expected.items():
        for out, column in zip('UV', columns):
            matches = kept(row, out)
            assert matches == set(column.split())
            count += len(matches)
            print(row, out, *sorted(matches))
    print('surviving sign combinations', count)
