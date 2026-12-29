"""Check full binary template length, literal placement and unfolded pin counts."""
from layout import Layout


def gamma(value):
    digits = bin(1+value)[2:]
    return '0'*(len(digits)-1) + digits


def template(net):
    width = (net.start+len(net.gates)).bit_length()

    def number(value):
        assert 0 <= value < 1 << width
        return format(value, f'0{width}b')

    header = ''.join(map(gamma, (net.m, net.local, net.n, len(net.gates), width)))
    body = []
    for op, args in net.gates:
        body.append({'not': '00', 'and': '01', 'or': '10'}[op])
        body.append(number(len(args)))
        body.extend(map(number, args))
    body.extend(map(number, net.outputs))
    return header, ''.join(body)


def verify(net, data, stream):
    offset = 0

    def read(width):
        nonlocal offset
        end = offset+width
        assert end <= len(stream)
        number = int(stream[offset:end], 2)
        offset = end
        return number

    def field():
        zeros = 0
        while stream[offset+zeros] == '0':
            zeros += 1
        return read(2*zeros+1)-1

    m, k, n, gates, width = [field() for _ in range(5)]
    assert (m, k, n, gates) == (net.m, net.local, net.n, len(net.gates))
    assert [read(1) for _ in range(n)] == data
    for i, (op, args) in enumerate(net.gates):
        assert ('not', 'and', 'or')[read(2)] == op
        inputs = tuple(read(width) for _ in range(read(width)))
        assert inputs == args and max(inputs) < 2+2*(m+7)+n+i
    assert [read(width), read(width)] == net.outputs and offset == len(stream)


def copies(net):
    counts = [0]*(net.start+len(net.gates))
    for out in net.outputs:
        counts[out] += 1
    for i in reversed(range(len(net.gates))):
        for pin in net.gates[i][1]:
            counts[pin] += counts[net.start+i]
    return counts[net.start-net.n:net.start]


def check(m, k):
    net = Layout(m, k)
    header, body = template(net)
    size = net.costs()['bits']
    assert len(header)+net.n+len(body) == size
    # The whole stream for each basis vector differs only at the associated
    # literal slot. Check the one-hot positions on the smaller prints.
    if m <= 5:
        zero = header + '0'*net.n + body
        for t in range(net.n):
            one = header + '0'*t + '1' + '0'*(net.n-1-t) + body
            assert int(zero, 2) ^ int(one, 2) == 1 << (len(body)+net.n-1-t)
    data = [int((i*i+3*i+1) % 7 < 3) for i in range(net.n)]
    verify(net, data, header + ''.join(map(str, data)) + body)
    leaves = copies(net)
    print(f'm={m} K={k} bits={size} slots={net.n} parameter leaves={sum(leaves)}'
          f' most copies of a slot={max(leaves)}')


if __name__ == '__main__':
    for m, k in [(1, 1), (3, 1), (3, 2), (5, 3), (9, 2), (33, 2), (65, 2)]:
        check(m, k)
