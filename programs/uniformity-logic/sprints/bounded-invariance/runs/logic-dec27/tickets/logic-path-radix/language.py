"""Base-r sentence compiler. No bound or graph is an input to compilation."""
from syntax import Terms


class Layout:
    def __init__(self, r, tiles):
        assert r >= 2
        self.r, self.tiles = r, tiles
        self.bits = (r-1).bit_length()
        h = self.bits+2
        q = max(2, len(tiles.tiles))
        d = 3
        while True:
            c = (r-1)*r**(d-1)
            g = 1+(q*(c+h)+r**d-1).bit_length()
            slots = 1+sum(range(3, g+5))
            if c >= h+5 and slots < r**d:
                break
            d += 1
        self.d, self.c, self.g, self.h = d, c, g, h
        self.L = g+3
        self.lengths = range(3, self.L+2)
        self.fill = r**d-1-slots
        self.channels = ["I"]+["Q"+str(i) for i in range(1, self.bits)]
        self.sparse = ["D"+str(i) for i in range(h)]
        self.full = ["S", "H", "V"]+["W"+str(i) for i in range(c-h-5)]
        self.words = ["A", "B"]+self.sparse+self.full
        self.tiled = ("A", "S", "H", "V")
        self.codes = [("I", a) for a in "XY"]
        self.codes += [(a, None) for a in ["M", "R"]+self.channels[1:]]
        self.codes += [(a, t) for a in self.words for t in
                       (range(len(tiles.tiles)) if a in self.tiled else [None])]
        self.codes += [("pad", i) for i in range(self.fill)]
        self.index = {x: i for i, x in enumerate(self.codes)}
        assert len(self.words) == c and len(self.index) == len(self.codes) <= 1 << (g-1)
        assert g >= d


class Sentence:
    def __init__(self, r, tiles):
        self.layout = Layout(r, tiles)
        self.m = Terms()
        self.parse, self.bonus, self.role, self.tag = self.reader()
        self.local, self.grid = self.checks()
        # The emitted sentence existentially closes this unary root.
        t = self.m
        self.root = t.meet(self.parse, t.start,
                           t.join(self.bonus, t.meet(self.role["I"], self.local, self.grid)))

    def layers(self, seed, depth):
        t = self.m
        ball = seed
        out = [seed]
        for _ in range(depth):
            new = t.ball(ball)
            out.append(t.diff(new, ball))
            ball = new
        return out, ball

    def reader(self):
        t, a = self.m, self.layout
        m, j, d, N = t.meet, t.join, t.diff, t.near
        shells, ball = self.layers(t.start, 2*a.L+1)
        far = shells[0]
        for shell in shells[1:]:
            far = j(shell, m(t.none(shell), far))
        guides, _ = self.layers(far, a.L+1)
        first_choice = t.one(guides[a.L+1])
        center = j(m(first_choice, guides[a.L+1]), d(guides[a.L], first_choice))
        guards = [t.sub(t.all, ball), t.one(far), t.one(center)]
        shells, _ = self.layers(center, a.L+2)
        taken = center
        arms = []
        for length in a.lengths:
            v = d(shells[length], N(shells[length+1]))
            steps = []
            for height in range(length, 0, -1):
                guards.extend((t.one(v), t.none(m(taken, v))))
                taken = j(taken, v)
                steps.append(v)
                v = m(shells[height-1], N(v))
            guards.append(t.some(m(v, center)))
            arms.append(steps[::-1])

        data = t.neg(taken)
        sites = [arm[0] for arm in arms]
        guards.extend((t.sub(N(center), j(*sites)), t.sub(data, shells[2]),
                       t.sub(data, N(sites[0]))))
        for idx, arm in enumerate(arms):
            for k, v in enumerate(arm):
                allowed = arm[k-1] if k else center
                if k+1 < len(arm):
                    allowed = j(allowed, arm[k+1])
                if not k and idx < a.g:
                    allowed = j(allowed, data)
                guards.append(t.sub(N(v), allowed))
        roles, tags = {}, {}
        for k, (role, tag) in enumerate(a.codes):
            z = data
            for p in range(a.g-1):
                z = (m if k >> p & 1 else d)(z, N(sites[p+1]))
            if role == "pad":
                guards.append(t.one(z))
            tags[role, tag] = z
            roles[role] = j(roles.get(role, t.empty), z)
        guards.extend((t.sub(data, j(*roles.values())), t.some(roles["I"])))
        return m(*guards), j(*sites[:a.d]), roles, tags

    def checks(self):
        t, a, role, tag = self.m, self.layout, self.role, self.tag
        m, j, d, N = t.meet, t.join, t.diff, t.near
        I, M, R, A, B = (role[z] for z in ("I", "M", "R", "A", "B"))
        words = j(*(role[z] for z in a.words))
        row = m(R, N(t.start))
        more = N(d(R, row))
        includes = t.every(row)
        before = d(d(I, more), includes)
        after = m(I, more, includes)
        tests = [t.some(row), t.sub(I, j(before, after, t.start))]
        private = {}
        for r in ["M"]+a.channels[1:]:
            v = m(role[r], N(t.start))
            tests.extend((t.one(v), t.sub(m(I, N(v)), t.start)))
            private[r] = v
        at = m(words, N(private["M"]))
        tests.append(t.none(m(at, N(d(M, private["M"])))))
        below = m(A, N(m(M, N(before))))
        above = m(A, N(m(M, N(j(after, t.start)))))
        hereA, hereB = m(A, at), m(B, at)

        def ports(rows):
            return [rows]+[m(role[q], N(rows)) for q in a.channels[1:]]

        def constant(rows, value):
            # Every selected position must agree on every channel, zeros included.
            return m(*(t.every(p) if value >> k & 1 else t.neg(N(p))
                       for k, p in enumerate(ports(rows))))

        digit = [m(words, constant(t.start, z)) for z in range(a.r)]
        tests.append(t.sub(words, j(*digit)))
        copies = d(words, j(A, B))
        for code in digit:
            witness = m(hereB, code)
            tests.extend((t.some(witness), t.sub(below, N(witness)),
                          t.none(m(above, code, N(d(B, code)))),
                          t.none(m(A, code, N(d(copies, code))))))
        tests.append(t.sub(hereB, N(hereA)))
        nonzero = N(j(*(role[q] for q in a.channels)))
        for r in a.full+a.sparse:
            tests.append(t.sub(m(hereA, nonzero) if r in a.sparse else hereA, N(m(at, role[r]))))
        T = a.tiles
        for k in range(len(T.tiles)):
            for r in ("S", "H", "V"):
                tests.append(t.none(m(tag["A", k], N(d(role[r], tag[r, k])))))

        # Axis order and successor checked relative to the actual F.
        last = t.none(after)
        next_rows = d(after, N(d(R, t.every(after))))
        axis = {v: tag["I", v] for v in "XY"}
        grid = [t.join(t.some(before), t.some(m(t.start, axis["X"]))),
                t.join(t.some(after), t.some(m(t.start, axis["Y"])))]
        top = []
        for v, r in (("X", "H"), ("Y", "V")):
            active = t.some(m(t.start, axis[v]))
            grid.append(t.none(m(active, next_rows, axis[v])))
            carry = m(active, constant(m(before, axis[v]), a.r-1))
            for z, code in enumerate(digit):
                sources = m(role["S"], code)
                for cond, out in ((carry, (z+1) % a.r), (t.neg(carry), z)):
                    grid.append(t.none(m(cond, sources, N(d(role[r], digit[out])))))
            edge = N(m(at, role[r]))
            end = constant(axis[v], a.r-1)
            top.extend((t.sub(d(m(at, role["S"]), end), edge),
                        t.none(m(at, role["S"], end, edge))))
        left, right = constant(axis["X"], 0), constant(axis["X"], a.r-1)
        initial, final = constant(axis["Y"], 0), constant(axis["Y"], a.r-1)
        for k, tile in enumerate(T.tiles):
            src = m(at, tag["S", k])
            top.extend((t.sub(src, left if tile[0] is None else t.neg(left)),
                        t.sub(src, right if tile[2] is None else t.neg(right))))
            if not T.initial_ok(tile):
                top.append(t.none(m(src, initial)))
            if not T.final_ok(tile):
                top.append(t.none(m(src, final)))
            for r, choices in (("H", T.h[k]), ("V", T.v[k])):
                allowed = j(*(tag[r, item] for item in choices))
                top.append(t.none(m(src, N(m(at, d(role[r], allowed))))))
        grid.append(t.join(t.neg(last), m(*top)))
        return m(*tests), m(*grid)


if __name__ == "__main__":
    from tiles import stationary
    for r in (2, 3, 4, 5, 8):
        f = Sentence(r, stationary())
        print(r, f.layout.d, len(f.m.nodes), f.m.length(f.root))
