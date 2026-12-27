// Port-by-port check of the subdivision for the two-value test alphabet.
// No host adjacency list is allocated. Every traversed matching edge is checked
// against the four defining moves. Each visited interior base point is recorded.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

using namespace std;
using Z = int64_t;
struct Pt { Z x, y; };
bool operator==(Pt a, Pt b) { return a.x == b.x && a.y == b.y; }
Pt shear(Pt p, int j, Z n) {
    assert(0 <= j && j < 4);
    if (j < 2) p.x = (p.x + 2*p.y + j) % n;
    else p.y = (p.y + 2*p.x + j-2) % n;
    return p;
}

struct Vertex {
    int home;
    Pt end{-1,-1};
    Z col = -1;
    vector<Z> rows{};
    vector<int> ports{};
    Pt center() const { return {col,rows.at(1)}; }
};
struct Link { int a,b,move; Z row = -1; };

struct Layout {
    const Z k,q;
    vector<Vertex> nodes;
    vector<Link> edges;
    vector<Z> occupied;
    Z matched = 0, cycle = 0, wraps = 0;
    array<int,8> usage{};
    Layout(Z side, Z modulus) : k(side), q(modulus) {
        assert(q/800000 == k);
        occupied.reserve(8000000*k*k);
    }
    int add(int cell) {
        nodes.push_back(Vertex{cell});
        return int(nodes.size())-1;
    }
    Z coord(int a, int thousandths, int half = 0) const {
        return ((2000*a + 2*thousandths + half)*q + 2000*k-1)/(2000*k);
    }
    Z off(Z x) const { return 1000*((k*x)%q); }
    bool band(Z x) const { return 100*q <= off(x) && off(x) <= 400*q; }
    int cell(Pt p) const {
        assert(0 <= p.x && p.x < q && 0 <= p.y && p.y < q);
        assert(band(p.x) && band(p.y));
        return int((k*p.x/q)*k + k*p.y/q);
    }
    void mark(Pt p) { occupied.push_back(q*p.x+p.y); }
    void local(int a, int b) { edges.push_back({a,b,-1}); }

    // Rebuild the cubic guest from its tuple bits, with one tree per
    // incidence and address. The extra degree-two source vertex is last.
    void guest() {
        int r = int(8*k*k);
        using Pair = array<int,2>;
        vector<array<Pair,3>> root(r+1);
        vector<int> degree(r+1);
        for (int v = 0; v <= r; ++v) {
            int c = v == r ? 0 : v/8, d = v == r ? 2 : 3;
            vector<int> tuple(1<<d);
            for (int& z : tuple) z = add(c);
            auto fork = [&](int u, int w) {
                int z = add(c);
                local(z,u);
                local(z,w);
                return z;
            };
            for (int i = 0; i < d; ++i) for (int j : {0,1}) {
                vector<int> a;
                for (int x = 0; x < (1<<d); ++x)
                    if (((x>>i)&1) == j) a.push_back(tuple[x]);
                int l = fork(a[0],a[1]);
                root[v][i][j] = d == 2 ? l : fork(l,fork(a[2],a[3]));
            }
            if (v == r) {
                int z = fork(tuple[0],tuple[1]);
                local(z,fork(tuple[2],tuple[3]));
            }
        }
        auto join = [&](int u, int v, int m) {
            assert(u != v && degree[u] < 3 && degree[v] < 3);
            auto l = root[u][degree[u]++], h = root[v][degree[v]++];
            for (int j : {0,1}) {
                if (m < 0) { local(l[j],h[j]); continue; }
                int c = u/8;
                const int x[] = {120,360,110,390}, y[] = {120,380,145,360};
                Pt p{coord(c/k,x[m]),coord(c%k,y[m],j)};
                Pt t = shear(p,m&2,q);
                assert(cell(p) == c && cell(t) == v/8);
                assert(nodes[l[j]].end.x < 0 && nodes[h[j]].end.x < 0);
                nodes[l[j]].end = p;
                nodes[h[j]].end = t;
                edges.push_back({l[j],h[j],m&2});
            }
        };
        for (int i = 0; i < r; ++i) {
            if (i == 0) { join(i,r,-1); join(r,1,-1); }
            else join(i,8*(i/8)+(i+1)%8,-1);
            if (i%8 < 4) {
                int c = i/8;
                Pt dest = shear({c/k,c%k},i%8,k);
                join(i,int(8*(dest.x*k+dest.y)+4+i%8),i%8);
            }
        }
        assert(degree[r] == 2 && count(degree.begin(),degree.end(),3) == r);
        assert(nodes.size() == size_t(208*k*k+10) && 2*edges.size() == 3*nodes.size());
    }

    // An attachment has one of three distinct heights on its vertex rail.
    // The middle height is the branch point. Crop both unused rail tails.
    void place() {
        for (int c = 0; c < k*k; ++c) {
            vector<int> left, mid, right;
            for (int i = int(nodes.size())-1; i >= 0; --i) {
                auto& v = nodes[i];
                if (v.home != c) continue;
                if (v.end.x < 0) { mid.push_back(i); continue; }
                v.rows.push_back(v.end.y);
                (off(v.end.x)<130*q ? left : right).push_back(i);
            }
            assert(left.size()==8 && right.size()==8);
            auto below = [&](int u,int v){return nodes[u].end.y < nodes[v].end.y;};
            sort(left.begin(),left.end(),below);
            sort(right.rbegin(),right.rend(),below);
            Z col = coord(c/k,150), row = coord(c%k,104);
            for (const auto group : {&left,&mid,&right})
                for (int i : *group) nodes[i].col = col++;
            for (auto it = edges.rbegin(); it != edges.rend(); ++it) {
                if (it->move >= 0 || nodes[it->a].home != c) continue;
                assert(nodes[it->b].home == c);
                it->row = row++;
                nodes[it->a].rows.push_back(it->row);
                nodes[it->b].rows.push_back(it->row);
            }
        }
        for (auto& v : nodes) {
            sort(v.rows.begin(),v.rows.end());
            assert(v.rows.size()==3 && v.rows[0]<v.rows[1] && v.rows[1]<v.rows[2]);
            assert(cell(v.center()) == v.home);
            mark(v.center());
        }
    }

    void path(Link e) {
        auto& a = nodes[e.a];
        auto& b = nodes[e.b];
        Pt cur = a.center();
        int incoming = -1;
        auto jump = [&](int out, Pt next) {
            assert(!(cur==next) && out>=0 && out<8);
            assert(out<4 ? shear(cur,out,q)==next : shear(next,out-4,q)==cur);
            if (incoming < 0) a.ports.push_back(out);
            else {
                mark(cur);
                assert(incoming != out);
                cycle += abs(out-incoming); // port chain 0 through 7
            }
            ++usage[out];
            ++matched;
            if (abs(cur.x-next.x)>q/2 || abs(cur.y-next.y)>q/2) ++wraps;
            cur = next;
            incoming = out^4;
        };
        auto walk = [&](Pt dest) {
            assert(cell(cur)==cell(dest) && (cur.x==dest.x || cur.y==dest.y));
            bool vertical = cur.x==dest.x;
            while (!(cur==dest)) {
                Z t = vertical ? cur.y : cur.x, goal = vertical ? dest.y : dest.x;
                Z h = vertical ? cur.x : cur.y;
                bool fwd = t<goal;
                Z x = fwd ? t : t-1;
                bool plus = off(h)<=155*q ? off(x)>=250*q :
                            off(h)>=345*q && off(x)<250*q;
                Z w = (plus ? x+1+2*h : x-2*h+2*q)%q;
                assert(!band(w));
                int j = vertical ? 2 : 0;
                jump(j+(fwd ? (plus ? 1:4) : (plus ? 0:5)), vertical ? Pt{h,w}:Pt{w,h});
                Z u = fwd ? t+1 : t-1;
                jump(j+(fwd ? (plus ? 4:1) : (plus ? 5:0)), vertical ? Pt{h,u}:Pt{u,h});
            }
        };
        if (e.move < 0) {
            Pt l{a.col,e.row}, h{b.col,e.row};
            walk(l);
            jump(0,shear(l,0,q));
            walk(shear(h,0,q));
            jump(4,h);
        } else {
            walk({a.col,a.end.y});
            walk(a.end);
            jump(e.move,b.end);
            walk({b.col,b.end.y});
        }
        walk(b.center());
        b.ports.push_back(incoming);
    }

    void run() {
        guest();
        place();
        for (auto e : edges) path(e);
        for (auto& v : nodes) {
            auto& p = v.ports;
            sort(p.begin(),p.end());
            assert(p.size()==3 && p[0]>=0 && p[0]<p[1] && p[1]<p[2] && p[2]<8);
            cycle += p[2]-p[0]; // center at p[1], two disjoint arms
        }
        sort(occupied.begin(),occupied.end());
        assert(adjacent_find(occupied.begin(),occupied.end()) == occupied.end());
        assert(occupied.size() == nodes.size()+matched-edges.size());
        assert(wraps>0 && *min_element(usage.begin(),usage.end())>0);
        cout << "k=" << k << " q=" << q << " nodes=" << nodes.size()
             << " paths=" << edges.size() << " fine points=" << occupied.size()
             << " matching edges=" << matched << " cycle edges=" << cycle
             << " large coordinate jumps=" << wraps << '\n';
    }
};

int main() {
    Layout(1,800000).run();
    Layout(2,1600001).run();
}
