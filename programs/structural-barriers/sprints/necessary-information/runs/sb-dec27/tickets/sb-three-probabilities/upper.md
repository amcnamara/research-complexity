# Few omissions at intermediate lengths

**Candidate lemma.** For $160\le N\le511$ and $4\le D=N-K\le25$ the three-law comparison holds for independent masks uniform within counts. We use a finite certificate [upper.py](upper.py) and [the reduction to three nonfull groups](dense.md). The proof works with arbitrary available count distributions.

For each pair use $f(j)=2^j-1$. Start with its intersection size $I$, and expose the $\ell=L-2$ other masks, ending at size $J$. By [pair shortening](dense.md), it suffices to bound the expected product over these steps of

```math
\mathbf1_{\{j-h\gt0\}}2^{-h}M_{N-d}(j-h),
```

where $j$ is the incoming size, $d$ the number missed by the receiver and $h$ the number of those misses in the intersection. We can condition on every count. Each product has expectation at most one, by [the single-step estimate](absolute.md#a-uniform-contraction). Here $1\le d\le D$.

Use either interval $`[a,b]=[4,8]`$ or $`[9,25]`$ for $D$. Write $t=N-j$ for the number already missing. Then $t+h\ge d$ and the gap between $N-d$ and $\min(j-h,K)$ is at least $\max(a,t+h)-d$. By the column product and union bound the maximum factor is at most

```math
B(\max(a,t+h)-d),\qquad B(0)=32/9,\quad B(r)=(1-2^{-r})^{-1}\quad(r\ge1).
```

Take $V_0(t)=1$ and always set $V_e(t)=1$ for $t\ge160$. When $t\lt160$, let $H_d$ count marked elements in a uniform sample of size $d$ from 160 positions with all but $t$ marked. At the true length $N$ we add more marked positions, so $h$ dominates $H_d$ by sampling via a uniform ordering. The following recursion bounds the expected product on the next $e+1$ steps, by induction using the coupling.

```math
V_{e+1}(t)=\min\left(1,\ \max_{1\le d\le b}
\mathbb E\left[\max_{H_d\le u\le d}
  2^{-u} B(\max(a,t+u)-d) V_e(t+u)\right]\right).
```

The extra maximum permits all $u$ through $d$, even when those values have zero mass under $H_d$. A path reaching zero intersection gives zero contribution and can safely be overestimated.

Initially $t\le2b$. Thus we can use $`w_e=\max_{0\le t\le 2b} V_e(t)`$ for every pair. The sum of the multiplicity factors in [the pair criterion](size.md) is at most $L(L-1)/6+3$. Indeed the extra amount from any one group of size $r\ge3$ is $r(r-1)(1/\min(6,r)-1/6)\le1$. At each $7\le e=\ell\le80$ the certificate checks

```math
w_e((e+2)(e+1)/6+3)\lt1.
```

For $e=80+x$ with $x\ge0$, appending the last $x$ steps costs at most $e^{-x/(6N)}$ by the same single-step estimate, where the exponential uses the natural base. The multiplicity factor times this discount is below $200\cdot512^2$. Indeed bound the factor by $(x+82)^2\le2x^2+2\cdot82^2$ and use $y^2\exp(-y)\le1$ for $y\ge0$. The certificate checks $`200\cdot512^2 w_{80}\lt1`$.

All divisions in the bounds round up at scale $2^{56}$, including the hypergeometric masses. All operations on these bounds are monotone with nonnegative factors. The decimal diagnostics play no role. The largest scores through 80 steps were below 0.259 and 0.828, respectively, and both tail scores were below 0.0001. Run `python3 -B upper.py` with assertions enabled.
