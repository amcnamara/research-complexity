// c++ -std=c++17 -O3 -Wall -Wextra pairs.cpp -o pairs
// Audit the two-row inequality in two.md by integer counts only.
#include <algorithm>
#include <array>
#include <bitset>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

namespace {
using Tests = std::bitset<512>;
using Candidates = std::vector<int>;
constexpr int A = 33, B = 50; // test for credit greater than 33/50
constexpr int depth = 48; // fail loudly if reached
void require(bool ok) {
    if (!ok) { std::cerr << "check failed\n"; std::exit(1); }
}

class Audit {
    bool shared;
    int m = 0, t = 0; // local patterns, tests per endpoint
    int point[256], orbit[256], chosen[depth];
    Tests keep[256], live[depth][depth];
    int maximum[depth] = {};
    std::uint64_t nodes = 0, ties = 0;

    // Swap rows, permute coordinates privately on each row. If rows
    // meet, coordinate zero on each row is the single shared edge.
    int type(int x) const {
        int a = __builtin_popcount(x & 15), b = __builtin_popcount(x >> 4);
        if (a > b) std::swap(a,b);
        return 5*a+b+(shared ? 25*(x&1) : 0);
    }

    bool extend(int k, int j, int least, int &sum) {
        // All k earlier centers lose the tests resolved by j.
        // For center j intersect the tests unresolved by every earlier point.
        Tests own = keep[0];
        sum = 0;
        for (int i=0;i<k;i++) {
            int z = j ^ chosen[i];
            if (orbit[z] < least) return false;
            const Tests &allowed = keep[z];
            own &= allowed;
            live[k+1][i] = live[k][i] & allowed;
            int c = int(live[k+1][i].count());
            if (B*c <= A*t) return false;
            sum += c;
        }
        live[k+1][k] = own;
        int c = int(own.count());
        sum += c;
        return B*c > A*t;
    }

    void visit(int k, int sum, int least, const Candidates &rest) {
        require(k+1 < depth);
        nodes++;
        maximum[k] = std::max(maximum[k],sum);
        int gap = (B-A)*t*(m/16) - (B*sum - A*k*t);
        if (gap <= 0) {
            bool first = true, second = true;
            for (int i=0;i<k;i++) {
                int x = point[chosen[i]];
                first = first && !(x&15);
                second = second && !(x>>4);
            }
            if (gap != 0 || k != m/16 || !(first || second)) {
                std::cerr << "exception shared=" << shared << " gap=" << gap;
                for (int i=0;i<k;i++) std::cerr << " " << point[chosen[i]];
                std::cerr << "\n";
                std::exit(2);
            }
            ties++;
        }
        // Branch only over extensions still possible. A failed extension
        // cannot become possible in any superset. Add in descending order.
        Candidates passed;
        for (int j : rest) {
            int next;
            if (extend(k,j,least,next)) {
                chosen[k] = j;
                visit(k+1,next,least,passed);
                passed.push_back(j);
            }
        }
    }

public:
    explicit Audit(bool overlap): shared(overlap) {
        for (int x=0;x<256;x++) {
            int u=x&15, v=x>>4;
            if (shared && ((u^v)&1)) continue;
            point[m] = x;
            orbit[m] = type(x);
            for (int d=0;d<256;d++) {
                int a=d&15, b=d>>4;
                if (shared && ((a^b)&1)) continue;
                int lo=__builtin_parity(u&a), hi=__builtin_parity(v&b);
                if (__builtin_popcount(a)>=2 && !(lo && !hi)) keep[m].set(2*d);
                if (__builtin_popcount(b)>=2 && !(hi && !lo)) keep[m].set(2*d+1);
            }
            m++;
        }
        t = int(keep[0].count())/2;
        require(shared ? (m==128 && t==88) : (m==256 && t==176));
        for(int i=0;i<m;i++) for(int j=0;j<m;j++)
            require(point[i^j] == (point[i]^point[j]));
    }
    void run(bool translatedOnly) {
        // Translation puts one endpoint of a least-type pair at zero.
        // Permuting the bits puts the other at our representative.
        chosen[0] = 0;
        live[1][0] = keep[0];
        if(translatedOnly) {
            // No orbit pruning. Recheck all translated sets containing zero.
            Candidates rest;
            for(int j=1;j<m;j++) rest.push_back(j);
            visit(1,2*t,0,rest);
            require(ties == 2);
            report();
            return;
        }
        visit(1,2*t,0,{});
        bool used[50] = {};
        for(int i=1;i<m;i++) if (!used[orbit[i]]) {
            int least = orbit[i];
            used[least] = true;
            int c = int(keep[i].count());
            if(B*c <= A*t) continue;
            live[2][0] = live[2][1] = keep[i];
            chosen[1] = i;
            Candidates rest;
            for(int j=1;j<m;j++) if(j!=i) rest.push_back(j);
            visit(2,2*c,least,rest);
        }
        require(ties>0);
        report();
    }
    void report() const {
        std::cout << "shared=" << shared << " nodes=" << nodes << " ties=" << ties << "\n";
        for(int k=1;k<depth;k++) if(maximum[k]) std::cout << k << "=" << maximum[k] << " ";
        std::cout << std::endl;
    }
};
}
int main(int argc, char**) { Audit(true).run(argc>1); Audit(false).run(argc>1); }
