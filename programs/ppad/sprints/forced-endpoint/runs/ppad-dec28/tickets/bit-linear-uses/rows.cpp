// Stream the two fixed examples from replay.py. A byte holds eight simultaneous
// assignments to one physical bit. Only the small outer trace is stored as rows.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <vector>

using namespace std;
using Byte = uint8_t;
using Word = vector<Byte>;
constexpr int ID = 2, AND = 8, OR = 14, DIFF = 4, REV = 2;

int read_int() {
    int32_t i;
    cin.read(reinterpret_cast<char*>(&i), sizeof(i));
    assert(cin.good());
    return i;
}

vector<int> read_list(int size) {
    vector<int> xs(size);
    for (int& x : xs) x = read_int();
    return xs;
}

struct Gate {
    int op, x, y, tag;
};

struct Layout {
    int n = read_int(), r = read_int(), d = read_int(), Q = 2*d+3;
    int bad = read_int(), M = read_int();
    vector<int> L = read_list(d+1), off = read_list(L[d]);
    vector<int> proxy = read_list(n), f = read_list(n), g = read_list(n);
    vector<int> failure = read_list(bad);
    int out = read_int();
    vector<int> inc = read_list(1+3*r/2);
    vector<Gate> gates;
    vector<int> a, full, part;
    int z, e, guard;
    Word audit;
    int reads = 0, truth = 0;
    bool ablate = false;
    map<int, int> mentions;

    int T(int j) const { return j+1; }
    int E(int j) const { return Q-1-j; }

    Layout() : gates(L[d]), a(Q), full(Q), part(Q), audit(M) {
        assert(L[0] == 0 && L[1] == n && r/2 >= 2*n+Q);
        for (int k = n; k < L[d]; ++k)
            gates[k] = {read_int(), read_int(), read_int(), read_int()};
        int at = 0;
        for (int p = 0; p < Q; ++p) {
            full[p] = at;
            at += L[d];
        }
        for (int j = 0; j <= d; ++j)
            for (int p : {T(j), E(j)}) {
                part[p] = at;
                at += L[j];
            }
        for (int p = 0; p < Q; ++p) {
            a[p] = at;
            at += r;
        }
        z = at;
        e = z+r/2;
        guard = e+r/2;
        assert(guard+Q*(Q-1)+2*Q*(n+1+bad) == M);
        assert(off[out] && all_of(inc.begin(), inc.end(), [&](int k){ return !off[k]; }));
        for (int k : failure) assert(!off[k]);
        for (int k : proxy) assert(!off[k]);
    }

    // Conjugate each input and output of a row. This just permutes and
    // complements truth entries. Null argument slots have address -1.
    Byte mask(int k) const {
        return (a[0] <= k && k < a[0]+r) || (z <= k && k < e) ? 255 : 0;
    }

    template<bool F, bool price>
    void evaluate(const Word& X, Word& Y) {
        auto row = [&](bool forward, int k, int op, int x=-1, int y=-1, int tag=-1) {
            if (forward != F) return;
            if (price) {
                int size = (x >= 0) + (y >= 0);
                assert(0 <= k && k < M && (y < 0 || x >= 0));
                assert(0 <= op && op < (1 << (1 << size)));
                assert(!(audit[k] & (F ? 4 : 8)));
                audit[k] |= F ? 4 : 8;
                for (int j : {x, y}) if (j >= 0) {
                    assert(j < M && (audit[j] & 3) < 3);
                    ++audit[j];
                }
                reads += size;
                truth += 1 << size;
                if (tag >= 0) {
                    assert(size == 1 && (op == 0 || op == ID));
                    ++mentions[tag];
                }
            }
            Byte b = 0;
            if (x < 0) b = op ? 255 : 0;
            else {
                Byte u = X[x] ^ mask(x);
                if (y < 0) b = op == ID ? u : op == 1 ? Byte(~u) : op ? 255 : 0;
                else {
                    Byte v = X[y] ^ mask(y);
                    if (op & 1) b |= ~(u | v);
                    if (op & 2) b |= ~u & v;
                    if (op & 4) b |= u & ~v;
                    if (op & 8) b |= u & v;
                }
            }
            Y[k] = b ^ mask(k);
        };

        auto fresh = a;
        for (int p = 0; p < Q; ++p) {
            int q = (p+1)%Q;
            for (int i = 0; i < r; ++i) {
                row(true, a[q]+i, ID, a[p]+i);
                int v = a[q]+(i+1)%r;
                if (p == 0) row(false, a[p]+i, OR, v, z+i/2);
                else if (p == E(0)) row(false, a[p]+i, AND, v, full[0]+inc[i]);
                else row(false, a[p]+i, ID, v);
            }
        }
        for (int i = 0; i < r/2; ++i) {
            row(true, z+i, 0);
            row(false, z+i, OR, z+i, e+i);
            for (int p : {0, T(1)})
                row(p == 0, e+i, DIFF, a[p]+r/2+i, full[p]+inc[r+i]);
        }

        auto refresh = [&](bool direction, int from, int to, int have, int want,
                           int p=-1) {
            for (int k = 0; k < n; ++k) {
                if (p < 0) row(direction, to+k, ID, from+k);
                else {
                    int t = (direction ? f : g)[k];
                    row(direction, to+k, off[t] ? DIFF : AND, fresh[p]++, full[p]+t);
                }
            }
            for (int k = n; k < want; ++k) {
                auto [op, x, y, tag] = gates[k];
                assert(x < have && y < have);
                row(direction, to+k, op, x < 0 ? -1 : from+x, y < 0 ? -1 : from+y, tag);
            }
            for (int k = 0; k < have; ++k) row(!direction, from+k, ID, to+k);
        };
        int all = L[d];
        refresh(true, full[0], full[T(0)], all, all);
        refresh(true, full[E(0)], full[0], all, all);
        for (int j = 0; j < d; ++j) {
            refresh(true, full[T(j)], full[T(j+1)], all, all);
            refresh(true, part[T(j)], part[T(j+1)], L[j], L[j+1], T(j));
            refresh(true, full[E(j+1)], full[E(j)], all, all);
            refresh(false, part[E(j)], part[E(j+1)], L[j], L[j+1], E(j));
        }
        refresh(true, part[T(d)], full[E(d)], all, all, T(d));
        refresh(false, part[E(d)], full[T(d)], all, all, E(d));

        int pos = guard;
        auto forbid = [&](int op, int x, int y=-1) {
            row(true, pos, op, x, y);
            row(true, pos+1, ID, pos);
            row(false, pos, DIFF, pos, pos+1);
            row(false, pos+1, 0);
            pos += 2;
        };
        for (int p = 0; p < Q; ++p) {
            for (int q = p+1; q < Q; ++q) forbid(AND, fresh[p]++, fresh[q]++);
            for (int t : proxy) forbid(REV, fresh[p]++, full[p]+t);
            int flag = p >= E(d) ? inc.back() : out;
            forbid(off[flag] ? AND : DIFF, fresh[p]++, full[p]+flag);
            for (int t : failure) forbid(ablate ? 0 : ID, full[p]+t);
            assert(fresh[p] <= a[p]+r/2);
        }
        assert(pos == M);
    }

    vector<Word> traces;

    // The expected words are direct trace encodings. A negative slot is blank.
    void batch(Word& X) {
        for (int k = 0; k < M; ++k) X[k] = mask(k);
        for (int lane = 1; lane < 256; lane *= 2) {
            int p = read_int(), i = read_int(), j = read_int();
            int marker = read_int(), fault = read_int();
            if (p < 0) continue;
            for (int k = 0; k < r; ++k) X[a[p]+k] ^= lane;
            for (int k = 0; k < L[d]; ++k) if (traces[i][k]) X[full[p]+k] ^= lane;
            if (p) {
                int count = L[min(p-1, Q-1-p)];
                for (int k = 0; k < count; ++k) if (traces[j][k]) X[part[p]+k] ^= lane;
            }
            if (marker) {
                assert(p == 0 || p == T(0));
                for (int k = 0; k < r/2; ++k) X[(p ? e : z)+k] ^= lane;
            }
            switch (fault) {
                case 0: break;
                case 1: X[a[p]+r-1] ^= lane; break;
                case 2: for (int k=0; k<r; ++k) X[a[(p+1)%Q]+k] ^= lane; break;
                case 3: X[full[(p+1)%Q]] ^= lane; break;
                case 4: X[guard] ^= lane; break;
                case 5: X[guard+1] ^= lane; break;
                case 6: X[z] ^= lane; break;
                case 7: X[e+r/2-1] ^= lane; break;
                case 8: X[full[p]+inc.back()] ^= lane; break;
                case 9: X[full[p]+proxy[0]] ^= lane; break;
                case 10: assert(p == T(d)); X[part[p]+L[d]-1] ^= lane; break;
                case 11: X[full[p]+failure[0]] ^= lane; break;
                default: assert(false);
            }
        }
    }

    void run() {
        traces.resize(read_int());
        for (Word& v : traces) {
            v.resize(L[d]);
            cin.read(reinterpret_cast<char*>(v.data()), L[d]);
            assert(cin.good());
        }
        Word X(M), Y(M), Z(M);
        int count = read_int();
        for (int t = 0; t < count; ++t) {
            ablate = read_int();
            assert(ablate == (t == count-1));
            batch(X);
            if (!t) {
                for (int k = 0; k < M; ++k) assert(!(X[k] & 1));  // source
                assert((X[0]&15) == 12 && (X[1]&15) == 10);
                assert(!(X[0]&32));  // the spare would be a blue answer
            }
            for (bool forward : {true, false}) {
                if (forward) {
                    if (!t) evaluate<true, true>(X, Y);
                    else evaluate<true, false>(X, Y);
                } else evaluate<false, false>(X, Y);
                int want = read_int(), compare = read_int();
                batch(Z);
                for (int k = 0; k < M; ++k) assert(!((Y[k]^Z[k]) & compare));
                if (forward) {
                    if (!t) evaluate<false, true>(Y, Z);
                    else evaluate<false, false>(Y, Z);
                } else evaluate<true, false>(Y, Z);
                int different = 0;
                for (int k = 0; k < M; ++k) different |= X[k]^Z[k];
                assert((different ^ 255) == want);
                // Lane five of the first and last batches is the same damaged T_d.
                if (!t || ablate) assert(bool(want & 32) == (ablate && !forward));
            }
        }
        int peak = 0;
        for (auto [tag, copies] : mentions) peak = max(peak, copies);
        assert(mentions.size() == 16 && peak <= 20*Q);
        int histogram[4] = {};
        for (Byte b : audit) {
            assert(12 <= b && b <= 15);
            ++histogram[b-12];
        }
        assert(reads <= 3*M && truth <= 8*M);
        cout << "M " << M << " reads " << reads << " truth " << truth << " histogram";
        for (int v : histogram) cout << ' ' << v;
        cout << " max parameter mentions " << peak << " words " << 8*(count-1)
             << " ablated 8 spare sink only after ablation" << endl;
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    Layout layout;
    layout.run();
    assert(cin.peek() == EOF);
}
