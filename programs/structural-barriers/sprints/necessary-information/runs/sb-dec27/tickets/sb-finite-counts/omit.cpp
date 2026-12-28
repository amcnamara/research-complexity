// Union test for the one-row comparison. See omissions.md and six.md.
#ifdef NDEBUG
#error Build with assertions enabled
#endif
#include <algorithm>
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
using namespace std;
using I = int64_t;
using Wide = __int128_t;
using U = unsigned;
constexpr int limit = 6, length = 2*limit-1;
constexpr U bit(int i) { return U(1) << i; }
int size_of(U x) { return popcount(x); }

int choose(int n, int k) {
    int a = 1;
    for (int i = 1; i <= k; ++i) a = a*(n-i+1)/i;
    return a;
}

// Both tables scaled by 2^(r(r+1)/2), A also by 2^r.
I prob(int r, int h, int scale) {
    if (h > r) return 0;
    I x = I(1) << scale;
    for (int i = 0; i < h; ++i) {
        assert(x % bit(r-i) == 0);
        x -= x >> (r-i);
    }
    return x;
}
I A[limit+1][limit+1][limit+1][limit+1];
I B[limit+1][limit+1][limit+1][limit+1];
void tables() {
    for (int r=1; r<=limit; ++r)
        for (int d=1; d<=limit; ++d)
            for (int j=0; j<=d; ++j)
                for (int h=0; h<=j; ++h) {
                    int k=d-j, scale=r*(r+1)/2;
                    if (k<=r) B[r][d][j][h]=choose(r,k)*prob(r-k,h,scale);
                    if (h && k<r)
                        A[r][d][j][h]=choose(r-1,k)*bit(k)*prob(r-1-k,h-1,scale);
                }
}

// Word supports on n positions. Low w bits are the distinguished word.
int n, w, d, s, a;
U W, all, columns[length], basis[length], words[1<<length];
int h[1<<length];
I cases, units, positive[limit+1], zeroes[limit+1];
int max_r;
bool prune = true;
bool balance;
I exceptional;

// Representatives of coordinate vectors modulo the shortened code.
// Test membership of a sum in C by looking up its zero remainder.
bool special() {
    if (d!=6 || n!=11 || (w!=2 && w!=3)) return false;
    U col[length];
    for (int i=0; i<n; ++i) {
        col[i]=bit(i);
        for (U j=0; j<bit(s+1); ++j)
            col[i]=min(col[i],bit(i)^words[j]);
        if (!col[i]) return false;
    }
    assert((col[0]^col[1]^(w==3 ? col[2] : 0U))==0);
    for (int i=w; i<n; ++i) {
        U e=col[i], x=col[0]==e ? col[1] : col[0];
        if (e==x) continue;
        auto reduce = [e,x](U y){ return min({y,y^e,y^x,y^e^x}); };
        if (w==3 && reduce(col[2])) continue;
        int copies=0, other=0, used=0;
        U basis_coset[3]{};
        int counts[3]{}, red[3]{};
        bool ok=true;
        for (int j=w; j<n; ++j) {
            U v=col[j], t=reduce(v);
            if (v==e) { ++copies; continue; }
            if (v==(e^x)) { ++other; continue; }
            if (!t) { ok=false; break; }
            int k=0;
            while (k<used && basis_coset[k]!=t) ++k;
            if (k==3) { ok=false; break; }
            if (k==used) basis_coset[used++]=t;
            ++counts[k];
            if (v==t || v==(t^e)) ++red[k];
        }
        if (!ok || copies<2 || copies+other!=5-w || used!=3) continue;
        if (!reduce(basis_coset[0]^basis_coset[1]^basis_coset[2])) continue;
        for (int k=0; k<3; ++k)
            if (counts[k]!=2 || red[k]!=1) ok=false;
        if (ok) return true;
    }
    return false;
}

void check() {
    words[0]=0;
    for (int i=0; i<=s; ++i)
        for (U z=0; z<bit(i); ++z) words[z+bit(i)]=words[z]^basis[i];
    U unitmask=0;
    fill(h,h+all+1,0);
    for (U i=0; i<bit(s+1); ++i) {
        U word=words[i];
        if (size_of(word)==1) {
            if (word&W) return;
            unitmask|=word;
        }
        assert(!h[word]);
        h[word]=1;
    }
    // Dimension of the words supported inside each subset.
    for (U b=1; b<=all; b*=2)
        for (U v=0; v<all; v+=2*b)
            for (U u=v; u<v+b; ++u) h[u+b]+=h[u];
    for (U v=0; v<=all; ++v) {
        assert(has_single_bit(U(h[v])));
        h[v]=countr_zero(U(h[v]));
    }
    ++cases;
    if (unitmask) ++units;
    Wide diff[limit+1]{};
    // u contains W, v covers its complement, so u union v is the whole set.
    for (U u=W; u<=all; u+=bit(w)) {
        int j=size_of(u);
        if (j>d || n-j>d) continue;
        int z=h[u];
        assert(z>=1 && z<=j);
        for (U sub=u;; sub=(sub-1)&u) {
            U v=(all^u)|sub;
            int l=size_of(v);
            if (l<=d && j+l<2*d) {
                int t=h[v];
                assert(t<=l);
                for (int r=1; r<=max_r; ++r) {
                    if (balance && r==2 && size_of(v&unitmask)>=2) continue;
                    diff[r]+=Wide(A[r][d][j][z])*B[r][d-1][l][t]
                            -Wide(A[r][d-1][j][z])*B[r][d][l][t];
                }
            }
            if (!sub) break;
        }
    }
    for (int r=1; r<=max_r; ++r) {
        if (r==1 && unitmask) continue;
        if (diff[r]<0 && balance && r==1 && special()) {
            ++exceptional;
            continue;
        }
        if (diff[r]<0) {
            cerr<<"negative group d="<<d<<" r="<<r<<" n="<<n<<" rows";
            for (int j=0; j<=s; ++j) cerr<<" "<<basis[j];
            cerr<<endl;
            exit(1);
        }
        if (diff[r]) ++positive[r];
        else ++zeroes[r];
    }
}

// First position in W, then a more pivots in W and s-a in its complement.
// The remaining columns carry the coordinates below the distinguished word.
void complete() {
    if (prune) {
        for (int j=0; j<n-1-s; ++j) {
            U v=columns[j];
            for (U b=v; b; b&=b-1) {
                U e=b&-b;
                int delta=0;
                for (int i=0; i<n-1-s; ++i)
                    if (i!=j && (columns[i]&e))
                        delta+=size_of(columns[i]^v^e)-size_of(columns[i]);
                if (delta<0) return;
            }
        }
    }
    basis[0]=W;
    for (int b=0; b<s; ++b) {
        U x=bit(b<a ? 1+b : w+b-a);
        for (int j=0; j<n-1-s; ++j)
            if (columns[j]&bit(b))
                x|=bit(j<w-1-a ? a+1+j : s+1+j);
        basis[1+b]=x;
    }
    check();
}

void extend(int j, U breaks) {
    if (j==n-1-s) { complete(); return; }
    U start=(j==0 || j==w-1-a || !prune) ? 0 : columns[j-1];
    for (U v=start; v<bit(s); ++v) {
        // A higher bit cannot be used without its identical lower neighbor.
        if (prune && (v & ~(v<<1) & ~breaks)) continue;
        columns[j]=v;
        extend(j+1, breaks|(v^(v<<1)));
    }
}

void run() {
    for (w=2; w<d; ++w) {
        W=bit(w)-1;
        max_r=d-2;
        while (w*int(bit(max_r+1-(d-1))) < d) ++max_r;
        assert(max_r<=limit);
        cases=units=exceptional=0;
        fill(begin(positive),end(positive),0);
        fill(begin(zeroes),end(zeroes),0);
        for (n=w; n<=2*d-1; ++n) {
            all=bit(n)-1;
            for (s=0; s<n; ++s)
                for (a=max(0,s-(n-w)); a<=min(w-1,s); ++a)
                    extend(0,1|bit(a));
        }
        cout<<"d "<<d<<" w "<<w<<" presentations "<<cases<<" units "<<units<<" exceptions "<<exceptional<<" positive / zero";
        for (int r=1; r<=max_r; ++r) {
            assert(positive[r]+zeroes[r]==cases-(r==1 ? units+exceptional : 0));
            cout<<" "<<positive[r]<<"/"<<zeroes[r];
        }
        cout<<endl;
    }
}

int main(int argc, char** argv) {
    int first=argc>1 ? atoi(argv[1]) : 3;
    int last=argc>2 ? atoi(argv[2]) : 5;
    assert(first>=3 && first<=last && last<=limit);
    balance=last==6;
    prune=argc<=3;
    tables();
    for (d=first; d<=last; ++d) run();
}
