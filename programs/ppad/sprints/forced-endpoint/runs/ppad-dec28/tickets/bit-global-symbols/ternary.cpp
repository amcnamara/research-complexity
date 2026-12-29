// Integer projection bounds for ternary lists. Run through the Python driver.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using I = int64_t;
constexpr int D = 24;
constexpr int bands[] = {34,36,39,43,47,49,52,55,59,62,65,69,74,78,86,94,100};
constexpr int B = sizeof(bands)/sizeof(bands[0]);
constexpr int cut = 10;
static_assert(bands[cut]==65);
constexpr I grid=32768, scale=100000, finer=100000000;
// The lower bounds at 7, 8 and 9 are external numerical inputs.
I defect[2][grid+1], q[D+1], lower[D+1]={1,2,3,5,8,12,18,29,44,68};

// A lower bound on -finer*log(x/grid) from the positive odd-power series.
I neglog(I x) {
    if(x==0) return 0;
    I u=(grid-x)*finer/(grid+x), power=u, sum=0;
    for (int j=1; j<100; j+=2) {
        sum+=2*power/j;
        power=power*u/finer*u/finer;
    }
    return sum;
}
void init() {
    q[0]=1;
    for(int i=1;i<=D;i++){
        q[i]=q[i-1]*3;
        if(lower[i]==0) lower[i]=(3*lower[i-1]+1)/2;
    }
    for(I j=1;j<=grid;j++){
        I a=neglog(j)/1099;
        I b=neglog(grid-j)*(grid-j)/(812*j);
        defect[0][j]=a;
        defect[1][j]=max(a,b);
    }
}
using Row=array<array<I,B>,D+1>;
vector<Row> A;
int band(int h, int m) {
    int b=0;
    while (bands[b]*m<100*h) ++b;
    return b;
}
// t is between lo and hi after dropping rows. A remaining varying
// column may have become constant only for t <= H.
I child(int lo, int hi, int H, int d) {
    if(hi<=H) return A[hi][0][B-1];
    I v=A[hi][d-1][band(H,hi)];
    if(lo<=H) v=max(v,A[H][0][B-1]);
    return v;
}
I entropy(I raw,I v,I w,I t,int d,I best){
    for(int k=0;k<4 && raw>best;++k){
        I j=min(grid,(raw*grid+q[d]-1)/q[d]);
        I a=d*scale, b=defect[d<D][j];
        I u=min(raw,3*a*(v+w)/(2*a+b));
        if(t>=0) u=min(u,a*(v+w+t)/(a+b));
        if(u==raw) break;
        raw=u;
    }
    return raw;
}
void compute(int m) {
    int first=(m+2)/3;
    for(int d=D;d>=1;--d){
        I low=d==D?I(1000000000000LL):min({q[d],m*q[d]/lower[d],
                                    m<lower[d]?q[d]-(I(1)<<d):q[d]});
        if(m==4)low=min(low,I(11));
        int prev=first-1;
        for(int b=0;b<B;b++){
            int H=min(m-1,m*bands[b]/100);
            I last=b?A[m][d][b-1]:0;
            I above=d<D?A[m][d+1][b]:0;
            I cap=0;
            int step=max(1,m/1200);
            // Use a column of greatest multiplicity.
            for(int l=prev+1;l<=H;l+=step){
                int h=min(H,l+step-1), j=m-h;
                I v=child(j,m-l,h,d);
                I w=child(j,m-(j+1)/2,h,d);
                cap=max(cap,2*v+w);
                if(cap>=low)break;
            }
            cap=min(cap,low);
            I best=max(last,above);
            // Now take a position of least full-fibre fraction.
            for(int l=first;l<=H && best<cap;l+=step){
                int h=min(H,l+step-1), j=m-h;
                I v=child(j,m-l,H,d);
                I w=child(j,m-(j+1)/2,H,d);
                I raw=min(cap,2*v+w);
                if(raw<=best) continue;
                I t=2*h<m?child(j,2*h,H,d):-1;
                best=max(best,entropy(raw,v,w,t,d,best));
            }
            A[m][d][b]=best;
            prev=max(prev,H);
        }
    }
    for(int b=0;b<B;++b) A[m][0][b]=max(I(1),A[m][1][b]);
    assert(A[m][0][B-1]>=A[m-1][0][B-1]);
    for (auto &row:A[m]) for (I v:row) assert(0<=v && v<=100000000000LL);
}
int main(){
    init();
    constexpr int M=4600;
    A.resize(M+1);
    for(int m=1;m<=M;++m){
        compute(m);
        cout<<m<<" "<<A[m][0][B-1];
        for(int d=0;d<=D;d++) cout<<" "<<A[m][d][cut];
        cout<<"\n";
    }
}
