// A direct rank check on concrete spanning prefixes. No family formula is used.
#ifdef NDEBUG
#error Enable assertions
#endif
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <utility>
#include <vector>
using namespace std;
using U = uint64_t;
using I = int64_t;
using Classes = vector<pair<int,int>>;
constexpr U bit(int j) { return U(1)<<j; }

struct Prefix {
    int n, k = 0, d;
    U row[40]{}, label[40]{};
    I P[16]{}, Q[16]{};
    vector<U> numer[16];
    vector<pair<U,int>> denom[16];
    vector<U> outside;
    U extra[3]{}, excluded=0;
    bool check_family;
    // The list starts with two positions labeled x. For class i the two
    // labels are z_i and z_i+x. First occurrences of x and z_i are pivots.
    Prefix(const Classes& classes, bool test) : check_family(test) {
        n=2;
        label[0]=label[1]=1;
        column(3);
        d=int(classes.size())+2;
        int i=0;
        for (auto [a,b] : classes) {
            ++i;
            assert(a>=1 && b>=0);
            int first=n;
            U mask=0;
            for (int j=0; j<a+b; ++j) {
                assert(n<40);
                mask|=bit(n);
                label[n]=bit(i)^(j>=a ? 1 : 0);
                if (j) column(bit(first)|bit(n)|(j>=a ? 1 : 0));
                ++n;
            }
            if (i>1) outside.push_back(mask);
        }
        assert(n-k+1==d && d<16 && n<=32 && k>=1 && k<=32);
        // Every column is a relation. Its own nonpivot row is unique.
        for (int j=0; j<k; ++j) {
            U z=0;
            int unit=0;
            for (int a=0; a<n; ++a) {
                if ((row[a]>>j)&1) z^=label[a];
                unit+=row[a]==bit(j);
            }
            assert(z==0 && unit>=1);
        }
        assert(deficiency(0)==0);
        for (int j=0; j<n; ++j) assert(deficiency(bit(j))==0);
        if (test) {
            // Fix a single triple of plane positions outside W.
            auto [a,b]=classes[0];
            assert(a>=2 && a+b>=3);
            extra[0]=bit(2);
            extra[1]=bit(3);
            extra[2]=bit(b ? a+2 : 4);
            excluded=(bit(2+a+b)-1) ^ (3|extra[0]|extra[1]|extra[2]);
        }
    }
    U triple(U mask) const {
        U z=0;
        for (int j=0; j<3; ++j)
            if (mask&extra[j]) z|=bit(j);
        return z;
    }
    void column(U mask) {
        while (mask) {
            row[countr_zero(mask)]|=bit(k);
            mask&=mask-1;
        }
        ++k;
    }
    int deficiency(U omit) const {
        U basis[32]{};
        int h=k;
        for (U use=(bit(n)-1)^omit; use; use&=use-1) {
            U v=row[countr_zero(use)];
            while (v) {
                int j=countr_zero(v);
                if (basis[j]) v^=basis[j];
                else { basis[j]=v; --h; break; }
            }
        }
        return h;
    }
    void visit(U omit, int start, int j) {
        int h=deficiency(omit);
        if (h>1) return; // Removing more rows cannot restore rank.
        int weight=2-h;
        Q[j]+=weight;
        if (!h && j<d) Q[j+1]+=2;
        bool contributing=h==1 && (omit&3)==3;
        if (contributing) ++P[j];
        if (check_family && !(omit&excluded)) {
            if (contributing && j>=d-1) numer[j].emplace_back(omit);
            if (j>=d-1) denom[j].emplace_back(omit,weight);
            if (!h && j<d && j>=d-2) denom[j+1].emplace_back(omit,2);
        }
        if (j<d)
            for (int a=start; a<n; ++a) visit(omit|bit(a),a+1,j+1);
    }
    I sum_family(int j, int l) const {
        I s=0;
        vector<pair<U,int>> entries[8];
        for (auto [mask,wt] : denom[l])
            for (U need=0; need<8; ++need)
                if ((triple(mask)&need)==need) entries[need].emplace_back(mask,wt);
        for (U a : numer[j]) {
            U need=7^triple(a);
            for (auto [b,wt] : entries[need]) {
                U u=a|b;
                bool ok=true;
                for (U block : outside) {
                    int used=popcount(block&u);
                    if (used<1 || used>2) { ok=false; break; }
                }
                if (ok) s+=2*wt;
            }
        }
        return s;
    }
    void run(I target, I wanted=0) {
        visit(0,0,0);
        I delta=2*(P[d]*Q[d-1]-P[d-1]*Q[d]);
        cout<<"N K d "<<n+1<<" "<<k<<" "<<d
            <<"  P Q previous "<<P[d-1]<<" "<<Q[d-1]
            <<"  P Q top "<<P[d]<<" "<<Q[d]<<"  total "<<delta;
        assert(delta==target);
        if (check_family) {
            I positive=sum_family(d,d-1), negative=sum_family(d-1,d);
            cout<<"  family "<<positive<<" - "<<negative<<" = "<<positive-negative;
            assert(positive-negative==wanted);
        }
        cout<<endl;
    }
};

int main() {
    Prefix({{3,0},{1,1},{1,1},{1,1}},true).run(4992,96);
    Prefix({{3,0},{1,1},{1,1},{1,1},{1,1}},true).run(14592,0);
    Prefix({{3,0},{1,1},{1,1},{1,1},{1,1},{1,1}},true).run(32256,-1536);
    Prefix({{2,1},{2,2},{2,2},{2,2},{3,2}},true).run(2279424,-8192);
    Prefix({{4,0},{1,1},{1,1},{1,1},{1,1},{1,1},{1,1}},true).run(-49152,-12288);
    Prefix(Classes(5,{2,2}),true).run(2097152,0);
    Prefix(Classes(5,{3,3}),true).run(-80621568,-1119744);
}
