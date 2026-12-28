// Upper bounds for normalized pair contributions. See ranges.md.
// All proof arithmetic is integer. Inputs are checked with assertions enabled.
#ifdef NDEBUG
#error Assertions must be enabled
#endif
#include <algorithm>
#include <boost/multiprecision/cpp_int.hpp>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <utility>
#include <vector>
using namespace std;
using Big = boost::multiprecision::cpp_int;
using U = uint64_t;
using W = __uint128_t;
using Vec = vector<U>;
using Mat = vector<Vec>;
constexpr int shift = 49;
constexpr U Q = 1ULL << shift;
constexpr U unit = 1ULL << 38;
U ceilq(W x) {
    assert(x < (W(1) << (shift + 64)));
    return U((x + Q - 1) >> shift);
}
U divup(W x, U d) {
    assert(d && x < W(d) * UINT64_MAX);
    return U((x + d - 1) / d);
}
U ceilbig(const Big &a, const Big &b) {
    assert(a >= 0 && b > 0);
    Big r = (a + b - 1) / b;
    assert(r <= UINT64_MAX);
    return r.convert_to<U>();
}
U mul(U a, U b) { return ceilq(W(a) * b); }
U dot(const Vec &a, const Vec &b, int l, int h) {
    W w = 0;
    assert(h - l < 159);
    for (int k = l; k <= h; k++) {
        assert(a[k] < (1ULL << 56));
        w += W(a[k]) * b[k];
    }
    return ceilq(w);
}
void maximize(Vec &a, const Vec &b) {
    for (int i = 1; i < int(a.size()); i++)
        a[i] = max(a[i], b[i]);
}
// T acts on F(j)/f(j). Its entries, including f(l)/f(j), have scale Q.
// The iterated vectors have scale unit.
struct Op {
    int n;
    Mat t;
    vector<int> first;
    Op(Mat table) : n(int(table.size())), t(std::move(table)), first(n, 1) {
        for (int j = 1; j < n; j++) {
            while (first[j] < j && !t[j][first[j]])
                ++first[j];
            W sum = 0;
            for (int k = 1; k <= j; k++)
                sum += t[j][k];
            assert(sum < 8 * Q && t[j][j] < Q);
        }
    }
    Vec apply(const Vec &v) const {
        Vec w(n);
        for (int j = 1; j < n; j++)
            w[j] = dot(t[j], v, first[j], j);
        return w;
    }
    // Supersolution z >= start, z >= T z + T add.
    Vec bound(Vec z, const Vec &add) const {
        for (int j = 1; j < n; j++) {
            W num = W(t[j][j]) * add[j];
            for (int k = first[j]; k < j; k++)
                num += W(t[j][k]) * (W(z[k]) + add[k]);
            z[j] = max(z[j], divup(num, Q - t[j][j]));
            assert(z[j] < (1ULL << 60));
        }
        return z;
    }
    // A group has a >= 3 receivers. Start at a=3, then apply one more T
    // per additional receiver. The factors for degrees 0, 1 and 2 are
    // 1, a and a(a-1)/min(6,a), with an optional smaller bound for degree 2.
    Vec reps(Vec v, int fixed, int degree, int last, U cap = Q) const {
        assert(fixed >= 0 && last == 24 && degree >= 0 && degree <= 2 && cap <= Q);
        for (int r = 0; r < fixed; r++)
            v = apply(v);
        if (degree == 0)
            return v;
        Vec top(n), lin(n), quad(n);
        for (int a = 3; a <= last; a++) {
            for (int j = 1; j < n; j++) {
                assert(v[j] < (1ULL << 47));
                lin[j] = a * v[j];
                quad[j] = lin[j] * (a - 1);
                U val = degree == 1 ? lin[j] : divup(quad[j], min(6, a));
                if (degree == 2 && cap < Q)
                    val = min(val, divup(W(quad[j]) * cap, 2 * Q));
                top[j] = max(top[j], val);
            }
            if (a < last)
                v = apply(v);
        }
        Vec zero(n), z = bound(v, zero);
        Vec l = bound(lin, z);
        if (degree == 1)
            maximize(top, l);
        else {
            for (U &a : l)
                a *= 2;
            auto r = bound(quad, l);
            for (U &a : r)
                a = cap == Q ? divup(a, 6) : min(divup(a, 6), divup(W(a) * cap, 2 * Q));
            maximize(top, r);
        }
        return top;
    }
};

struct Data {
    int n;
    vector<vector<Big>> c;
    vector<Big> f;
    Mat ratio;
    vector<Mat> hyper, tilt;
    Data(int n, int minm)
        : n(n), c(n + 1, vector<Big>(n + 1)), f(n + 1), ratio(n, Vec(n)), hyper(n), tilt(n) {
        for (int a = 0; a <= n; a++) {
            c[a][0] = 1;
            f[a] = (Big(1) << a) - 1;
            for (int b = 1; b <= a; b++)
                c[a][b] = c[a - 1][b - 1] + c[a - 1][b];
            if (a < n)
                for (int j = 1; j <= a; j++)
                    ratio[a][j] = ceilbig(Q * f[j], f[a]);
        }
        for (int a = minm; a < n; a++) {
            // hyper[a][b] is the overlap law. tilt weights it by f.
            hyper[a] = Mat(n, Vec(n));
            tilt[a] = Mat(n, Vec(n));
            for (int b = 1; b < n; b++) {
                vector<Big> raw(n);
                Big den = 0;
                for (int j = max(1, a + b - n); j <= min(a, b); j++) {
                    raw[j] = c[b][j] * c[n - b][a - j];
                    hyper[a][b][j] = ceilbig(Q * raw[j], c[n][a]);
                    raw[j] *= f[j];
                    den += raw[j];
                }
                if (b >= minm)
                    for (int j = max(1, a + b - n); j <= min(a, b); j++)
                        tilt[a][b][j] = ceilbig(Q * raw[j], den);
            }
        }
    }
    // Exact normalized distributions, rounded up entrywise.
    Vec law(int k, int a, int b, bool low) const {
        assert(6 <= k && k <= n - 4 && 0 <= a && a <= b && b > 0);
        Vec ans(n);
        if (!a || a == b) {
            ans[a ? n - 1 : k] = Q;
            return ans;
        }
        vector<Big> values(n);
        Big sum = 0;
        // Common factors at count k are immaterial.
        Big prod = 1;
        for (int m = k; m < n; m++) {
            if (m > k) {
                if (low)
                    prod *= a;
                else
                    prod *= Big(a) * f[m];
            }
            values[m] = prod * c[n][m];
            if (low)
                values[m] *= m;
        }
        Big rem = 1;
        for (int m = n - 1; m >= k; m--) {
            values[m] *= rem;
            sum += values[m];
            if (low)
                rem *= 2 * (b - a);
            else
                rem *= Big(b - a) * (f[m] - f[k]);
        }
        for (int m = k; m < n; m++)
            ans[m] = ceilbig(Q * values[m], sum);
        return ans;
    }
};
struct Grid {
    const Data &d;
    int n, k, b, g;
    vector<Op> ops;
    vector<Mat> initial;
    Mat budget;
    Vec law(int dim, int x, bool low) const {
        if (n <= 20)
            return d.law(dim, 2 * g * x - x * x, g * g, low);
        return d.law(dim, x * x, x * x + (g - x) * (g - x), low);
    }
    // Fixed K only. Bound C_ij / (nu^(-5)-1) from above on each bin pair.
    void small() {
        assert(n <= 20 && n >= 13 && k == b && k >= 6 && k <= n - 4);
        vector<vector<Big>> D(n + 1, vector<Big>(k + 1, 1));
        for (int i = k; i <= n; i++)
            for (int h = 1; h <= k; h++)
                D[i][h] = D[i][h - 1] * d.f[i - h + 1];
        Mat cov(n, Vec(n));
        for (int a = k; a < n; a++)
            for (int z = k; z <= a; z++) {
                Big tot = 0;
                for (int j = max(1, a + z - n); j <= z; j++) {
                    Big r = 1, v = 0;
                    for (int l = 0; l < min(k, j); l++) {
                        Big divisor = (Big(1) << l) * d.f[l + 1];
                        r *= (d.f[j] - d.f[l]) * (d.f[k] - d.f[l]);
                        assert(r % divisor == 0);
                        r /= divisor;
                        v += r * (D[a][k] / D[a][l + 1]) * (D[z][k] / D[z][l + 1]);
                    }
                    tot += v * d.c[a][j] * d.c[n - a][z - j];
                }
                cov[a][z] = cov[z][a] = ceilbig(Q * tot, D[a][k] * D[z][k] * d.c[n][z]);
                assert(cov[a][z] < 4 * Q);
            }
        Big den = 1, num = Big(1) << (5 * (n * k - k * (k - 1) / 2));
        for (int t = 0; t < 5; t++)
            den *= D[n][k];
        Big lb = (num - den) * Q / den;
        assert(lb > 0 && lb <= UINT64_MAX);
        U lower = lb.convert_to<U>();
        budget.assign(g, Vec(g));
        Mat pr;
        for (int x = 0; x < g; x++)
            pr.push_back(law(k, x, false));
        for (int x = 0; x < g; x++) {
            Vec t(n);
            for (int z = k; z < n; z++)
                t[z] = dot(cov[z], pr[x], k, n - 1);
            for (int y = x; y < g; y++) {
                U v = dot(t, pr[y], k, n - 1);
                budget[x][y] = v >= lower ? Q : divup(W(Q) * v, lower);
            }
        }
    }
    Grid(const Data &d, int k, int b, int g, bool maxima = true) : d(d), n(d.n), k(k), b(b), g(g) {
        assert(k >= 6 && k <= b && b <= n - 4 && g >= 1 && g <= 128);
        if (n <= 20)
            small();
        vector<Vec> lo, hi;
        for (int i = 0; i < g; i++) {
            lo.push_back(law(k, i, true));
            int z = i + 1;
            hi.push_back(law(b, z, false));
        }
        // At m, upper[j][l] majorizes the weighted tail at l over all
        // counts from k through m. Difference it before any averaging.
        Mat upper(n, Vec(n));
        vector<Mat> trans(g, Mat(n, Vec(n)));
        for (int m = k; m < n; m++) {
            Vec cost(n, Q);
            if (maxima)
                for (int l = 1; l <= m; l++)
                    cost[l] = l <= b ? ceilbig(Big(cost[l - 1]) * (Big(1) << m),
                                               (Big(1) << m) - (Big(1) << (l - 1)))
                                     : cost[l - 1];
            for (int j = 1; j < n; j++) {
                U tail = 0;
                for (int l = min(j, m); l >= 1; l--) {
                    tail += mul(d.hyper[m][j][l], cost[l]);
                    assert(tail < 4 * Q);
                    upper[j][l] = max({upper[j][l], upper[j - 1][l], tail});
                }
            }
            for (int i = 0; i < g; i++)
                if (hi[i][m]) {
                    auto &a = trans[i];
                    U w = hi[i][m];
                    for (int j = 1; j < n; j++) {
                        U prev = 0;
                        for (int l = min(j, m); l >= 1; l--) {
                            U cur = upper[j][l];
                            assert(cur >= prev);
                            a[j][l] += mul(w, cur - prev);
                            prev = cur;
                        }
                    }
                }
        }
        for (int i = 0; i < g; i++) {
            Mat &a = trans[i];
            for (int j = 1; j < n; j++)
                for (int l = 1; l <= j; l++)
                    a[j][l] = mul(a[j][l], d.ratio[j][l]);
            ops.emplace_back(std::move(a));
        }
        // Two independent B counts at lower endpoints and f-tilted overlap.
        initial.resize(g);
        for (int x = 0; x < g; x++) {
            Mat aux(n, Vec(n));
            for (int a = k; a < n; a++)
                if (lo[x][a]) {
                    for (int z = k; z < n; z++)
                        for (int l = max(1, a + z - n); l <= min(a, z); l++)
                            aux[z][l] += mul(lo[x][a], d.tilt[a][z][l]);
                }
            initial[x] = Mat(g, Vec(n));
            for (int y = x; y < g; y++)
                for (int z = k; z < n; z++)
                    if (lo[y][z])
                        for (int l = 1; l < n; l++)
                            initial[x][y][l] += mul(lo[y][z], aux[z][l]);
        }
    }
    // For N=13, first fixes the lowest channel bin across all six terms.
    vector<Mat> test(int last, int first = -1) const {
        vector<Mat> costs;
        for (int i = 0; i < 3; i++)
            for (int j = i; j < 3; j++) {
                Vec base(n, unit);
                base[0] = 0;
                base = ops.back().reps(base, 3 * (2 - j), 0, last);
                Mat row(g, Vec(g));
                for (int y = max(first, 0); y < g; y++) {
                    Vec inner = i == j ? base : ops[y].reps(base, 2 + 3 * (j - i - 1), 1, last);
                    for (int x = i == j ? y : 0; x <= y; x++) {
                        if (first >= 0 && (x < first || (!i && x != first)))
                            continue;
                        int r = i && first >= 0 ? 3 : 0;
                        U cap = budget.empty() ? Q : budget[x][y];
                        Vec outer =
                            ops[x].reps(inner, 3 * i + 1 + (i != j) - r, i == j ? 2 : 1, last, cap);
                        if (r)
                            outer = ops[first].reps(outer, r, 0, last);
                        for (int l = n - 2; l >= 1; l--)
                            outer[l] = max(outer[l], outer[l + 1]);
                        U val = divup(dot(initial[x][y], outer, 1, n - 1), i == j ? 1 : 3);
                        if (i != j && cap < Q)
                            val = min(val, mul(val, 3 * cap));
                        assert(val < (1ULL << 60));
                        row[x][y] = val;
                    }
                }
                costs.push_back(std::move(row));
            }
        return costs;
    }
};
U combine(vector<Mat> c, const vector<Mat> &other = {}) {
    int g = c[0].size();
    if (!other.empty())
        for (int i = 0; i < 6; i++)
            for (int x = 0; x < g; x++)
                for (int y = x; y < g; y++)
                    c[i][x][y] = divup(2 * W(c[i][x][y]) + other[i][x][y], 3);
    U best = 0;
    for (int x = 0; x < g; x++)
        for (int y = x; y < g; y++)
            for (int z = y; z < g; z++) {
                U v = c[0][x][x] + c[1][x][y] + c[2][x][z] + c[3][y][y] + c[4][y][z] + c[5][z][z];
                best = max(v, best);
            }
    return best;
}
// Use bin endpoints, never point samples.
U check(const Data &d, int k, int b, int g, int last) {
    Grid grid(d, k, b, g);
    if (d.n > 20)
        return combine(grid.test(last));
    Grid other(d, k, b, g, false);
    if (d.n > 13)
        return combine(grid.test(last), other.test(last));
    U ans = 0;
    for (int first = 0; first < g; first++) {
        ans = max(ans, combine(grid.test(last, first), other.test(last, first)));
    }
    return ans;
}
U bands(const Data &d, int k, int b, int g, int &count) {
    int last = 24;
    U cur = check(d, k, b, g, last);
    if (cur > unit && k < b) {
        int mid = (k + b) / 2;
        U left = bands(d, k, mid, g, count);
        U right = bands(d, mid + 1, b, g, count);
        return max(left, right);
    }
    if (cur > unit && g < 64)
        return bands(d, k, b, g * 2, count);
    if (cur > unit)
        cout << "failed " << d.n << " " << k << " " << b << " " << g << " " << cur << endl;
    assert(cur <= unit);
    count++;
    return cur;
}
int main(int argc, char **argv) {
    int start = argc > 1 ? atoi(argv[1]) : 13, end = argc > 2 ? atoi(argv[2]) : 159;
    assert(start >= 13 && start <= end && end <= 159);
    U worst = 0;
    int total = 0;
    for (int n = start; n <= end; n++) {
        Data d(n, 6);
        int g = n <= 13   ? 28
                : n <= 20 ? 32
                : n <= 26 ? 36
                : n <= 39 ? 24
                : n <= 60 ? 18
                : n <= 99 ? 16
                          : 12;
        int k = 6, count = 0;
        U best = 0;
        while (k <= n - 4) {
            int b = n <= 20 ? k : k == 6 ? 6 + (n - 20) / 16 : k * 2;
            b = min(b, n - 4);
            best = max(best, bands(d, k, b, g, count));
            k = b + 1;
        }
        cout << n << " " << count << " " << divup(W(1000000) * best, unit) << endl;
        worst = max(worst, best);
        total += count;
    }
    cout << "bands " << total << " upper millionths " << divup(W(1000000) * worst, unit) << endl;
}
