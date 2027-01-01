# Cutting the full parabolic grid at a smaller cost

ESCAPE · [slack](../../../../../../OBLIGATIONS.md) · author candidate. Consider precisely the [single polygon problem](../../reports/2027-01-01-parabola.md#a-planar-version-with-small-coordinates) at `2c97e9081444a2b8d20db1fb2552dd55402dad00`. I obtain

```math
 c,\ p,\ B(n)\ \le\ \exp\big(O(n^{1/3}\log(n+2))\big) .                 \qquad (1)
```

Here $c$ pays all lift inequalities for **one inner polytope** keeping every required vertex and missing every forbidden vertex. The bound uses all encodings and lets the gap vertices fall anywhere. The cube separator cost is $p$. The same bound holds for exact nonnegative rank in the supervisor's fixed-scale comparison, subject to its scale lemma. That lemma is unnecessary for (1).

For [the actual table](../../../../TRANSFER.md#1-the-actual-table) one can keep the polynomial-lift physical comparison body up to dilation and pay the entire joint width at the rate in (1). This improves the [previous square-root exponent](../../reports/2027-01-01-forced-bits.md) for the **sum** of costs and would preclude the proposed $`2^{\Omega(\sqrt n)}`$ lower target for $B$. It leaves open polynomial cost, the counting floor, and the upper problem for $`V(C_n)`$.

## Incidence and first adverse tests

Use [the checked grid](../tp-check-grid/review.md) at `0229dcfad04f55ed1f5223e97474fc43c76e6d8e`. Write $`r=\lfloor n/12\rfloor\ge3`$, $`k=3r`$, $`d=\binom k2`$,

```math
 H_0=d!\,2^{k(d-1)},\qquad
 U_0=2^{\lceil d(d+1)/4+d\log_2(8H_0)\rceil},\qquad
 J=\lceil\log_2(4H_0U_0+2)\rceil,\qquad N=2d^2J .
```

Each string of length $N$ specifies an integer pair array $Y$ by subtracting two unsigned $`dJ`$-bit fields per entry. Required arrays are all nonnegative combinations of pair indicators of $r$-sets. Forbidden arrays have negative loss on some word. The loss in mode $`(0,0)`$ on a two-label selection is just the corresponding entry. For entrywise nonnegative arrays all modes except $`(0,1)`$ have nonnegative loss. For that mode set

```math
 M=2^{dJ+\lceil\log_2(16 k^2)\rceil},\qquad y=Y/M,\qquad
 \mu=\frac{\sum_{i\lt j}y_{ij}}{\binom r2},\qquad
 p_i=\frac{\sum_{j\ne i}y_{ij}}{r-1},\qquad
 F_U=\mu-\sum_{i\in U}p_i+\sum_{\{i,j\}\subseteq U} y_{ij}.
```

Here $U$ is the selected label set and $`F_U`$ is the scaled loss. A mask of weight $w$ contributes $`w g(|A\cap U|)`$ with $`g(x)=(x-1)(x-2)/2`$ when $w$ denotes weight in $y$. The other three losses are the pair sum, with the singleton sum added in mode $`(1,0)`$, directly by expanding the objective.

* The full reflection lift keeps all the equal-field strings encoding zero. It also keeps every single negative unit pair. Even enforcing entrywise positivity on nonzero arrays would miss a second failure. Use two disjoint edges of weight one and select one endpoint from each. The unscaled loss is $`2/\binom r2-2/(r-1)\lt0`$. Multiply the array by $`r^4`$ and add one everywhere. The magnitude of the negative part is now at least 27 and the added loss at most $`\binom{3r}2/\binom r2+1\le13`$. The resulting strictly positive forbidden array fits the fields.
* On this very cut complete the labels arbitrarily. With $`K_0=2^{\lceil N/3\rceil}`$, [SHIFT's three-address bound](../tp-shift-threshold/packing.md#three-addresses-cost-the-cube-root-of-the-table-size) at `80dbc57b63712044a293987d907b0e83abe9e72b` pays the count of inconsistent addresses less $`4^{-K_0}`$ by $`7K_0`$ products. The nonnegative excess of Hamming over that count costs at most $`3K_0`$ by grouping each block by its row address. The checked Hamming comparison gives $`p\le10K_0+2N`$. The endpoint linkage below then gives $`c\le10K_0+6N`$. This guarantee is exponential in $N$. At a split along whole pair fields even the required zero encodings realize exponentially many local addresses per block. This tests the direct cost, without a lower inference about other encodings or factorizations.

## Endpoint linkage

For a string $b$ put $`w_i=2^{N-i}`$, $`f_{N+1}=0`$ and $`f_i=(2b_i-1)(w_i+f_{i+1})`$. In the full hull of $`(f_1,f_1^2)`$ use the reflected segments of the supervisor's report. With terminal $`t_{N+1}=v_{N+1}=0`$ impose

```math
 -(w_i+t_{i+1})\le t_i\le w_i+t_{i+1},\qquad
 v_i=w_i^2+2w_i t_{i+1}+v_{i+1}.
```

The projection onto $`(t_1,v_1)`$ is the full hull by convexification between the two affine endpoint images at each step. Since $`|t_{i+1}|\le w_i-1`$, every half-length is at least one. At a parabola vertex all segment choices are endpoints by telescoping

```math
 v_i-t_i^2=(v_{i+1}-t_{i+1}^2)+(w_i+t_{i+1})^2-t_i^2 .
```

The signs uniquely specify the string. In fact the nonzero sign of $`t_i`$ gives the next bit and $`t_{i+1}=|t_i|-w_i`$. Couple the reflection to any admissible cube separator on variables $`b_i`$ by

```math
             2b_i\le w_i+t_{i+1}+t_i,\qquad
             2(1-b_i)\le w_i+t_{i+1}-t_i .
```

At an endpoint these force exactly the indicated bit and permit it. Consequently $`c\le p+4N`$ with every forbidden vertex absent even from fractional fibers. We construct the cube separator by imposing acceptance at the output of one fixed Boolean circuit. Put each wire in $`[0,1]`$, use equations for complements, and for an AND impose $`z\le x,z\le y,z\ge x+y-1`$. Binary inputs force their entire unique evaluation by induction. This costs at most $`2N+5G`$ inequalities for $G$ gates, with no requirement on the meaning of fractional evaluations. The remaining work is a bound on $G$ for this partial incidence.

## One test on a mandatory set and an optional set

Reject negative pairs first. Use disjoint $`U,D\subseteq[k]`$, and let $`a_i=p_i-\sum_{j\in U} y_{ij}`$ for $`i\in D`$. Then for every $`W\subseteq D`$,

```math
 F_{U\cup W}=F_U-\sum_{i\in W}a_i+\sum_{\{i,j\}\subseteq W}y_{ij}.
```

All $`|F_U|, |a_i|, |y_{ij}|`$ are at most one by the choice of $M$ and the triangle inequality. Every $`F_U`$ is a multiple of $`1/(RM)`$ where $`R=r(r-1)`$. We need a fixed bit $`B_0(U,D)`$ with two implications.

1. Acceptance implies $`F_{U\cup W}\ge0`$ for **all** $`W\subseteq D`$.
2. Accept whenever there are nonnegative masses on subsets of $D$ of size at most $s$ with total at most $`F_U`$, singleton totals at least $`a_i`$ and pair totals at most $`y_{ij}`$ for indices in $D$.

Take $`s=\lceil k^{2/3}\rceil`$ and $`m,t`$ as in the [capped moment lemma](hit.md). First assume $`s\ge t+1`$ and $`s\le k-2`$, which hold for all sufficiently large $k$. The finitely many smaller sizes can use the hull of the required vertices.

Use the moment form $L$ of that lemma on **all** $k$ labels. Bound each reduced moment through degree $`2t`$ by $`[-2,2]`$, and give the linear requirements a common allowance $`0\le\tau\le8`$,

```math
 L(1)\le F_U+\tau,\qquad L(X_i)\ge a_i-\tau,\qquad
 L(X_iX_j)\le y_{ij}+\tau\qquad(i,j\in D,\ i\ne j).
```

The singleton inequalities include isolated labels. Require the two matrices of the lemma to be positive semidefinite. Let $`\tau_*`$ be the least allowance. It exists by compactness and the universal interior point below.

The masses of implication 2 give actual evaluation moments with $`\tau=0`$. Indeed their total is at most one. Conversely, at any feasible point expand $`g(x_W)=1-x_W+\sum_{\{i,j\}\subseteq W}X_iX_j`$ in the Boolean ring. The lemma gives

```math
 0\le L(g(x_W))\le F_{U\cup W}+
               \left(1+|W|+\binom{|W|}2\right)\tau .
```

Put $`\epsilon=1/(8RM(k+1)^2)`$. Take a fixed rational readout within $`\epsilon`$ of $`\tau_*`$, and accept when the readout is at most $`2\epsilon`$, including equality. Exact feasible masses guarantee acceptance, and acceptance implies $`\tau_*\le3\epsilon`$. This forces every extension loss strictly above $`-1/(RM)`$, hence nonnegative, including at lattice zero. No margin on a real mixture is used.

### Bit cost at the vertices

The readout here needs a size bound on this particular list of endpoint tests. Use the established bit theorem [Grötschel, Lovász and Schrijver as stated by de Klerk and Vallentin, Theorem 1.1](https://arxiv.org/pdf/1507.03549#page=2). Its input is a rational affine slice of the positive semidefinite cone with a rational center and known inner and outer Frobenius radii relative to the slice. It gives a rational feasible value within prescribed additive error in polynomial bit cost in the description, matrix dimensions, log radius ratio and log inverse error. We use only this size consequence. Here are the details ensuring its hypotheses, in particular on the zero arrays and on forbidden vertices.

Write the two matrices explicitly with entries $`L(X_{I\cup J})`$ for $`|I|,|J|\le t`$ and $`sL(X_{I\cup J})-\sum_i L(X_{I\cup J\cup\{i\}})`$ for $`|I|,|J|\le t-1`$, using $`X_I=\prod_{i\in I}X_i`$. Put them in diagonal blocks of a single matrix. Include each scalar slack as a one-by-one block. This is an affine slice since every moment occurs in the first block by splitting its index into two sets, and $`\tau`$ occurs as a nonnegative scalar. Set off-block entries to zero and use these designated entries in the equations for all other entries. An unused budget slot may be fixed to one. Thus the dimension and equation count are $`k^{O(t)}`$, with data of bit length polynomial in $N$ per entry. The objective is one diagonal coordinate.

Put $`b=\sum_{j=0}^t\binom kj`$. Use $`\tau=4`$ and the uniform moments on the $b$ subsets of size at most $t$. The first block is $`V^\top V/b`$ with $`V_{I,J}=\mathbf1_{J\subseteq I}`$. Inclusion inversion has entries $`(-1)^{|I\setminus J|}\mathbf1_{J\subseteq I}`$ by the binomial theorem, so its operator norm is at most $b$. The least eigenvalue is at least $`b^{-3}`$. The cap block dominates the corresponding principal submatrix since each weight is multiplied by $`s-|I|\ge1`$. All scalar blocks are at least one. The center is rational with polynomial bit lengths, using counts of subsets containing given indices.

Consequently the relative ball of radius $`1/(2b^3)`$ fits by the Frobenius bound on operator norm. For total block order $l$, the radius $`32l(s+k+1)`$ covers the slice's feasible set about the same center by the moment and scalar bounds. These estimates hold for every legal bit input. The affine equations can be written with designated free entries, so redundant rows need not be used. All data bits for these fixed blocks and the endpoint budgets have ordinary Boolean expressions of size $`k^{O(t)}\mathrm{poly}(N)`$, by fixed indexing, sums and rational scaling. The same size bound covers the readout by the cited theorem and polynomial Boolean simulation of a bounded bit computation, since $`\log(1/\epsilon)=O(dJ+\log k)`$. Fix one deterministic choice throughout. No semidefinite block is charged as a polyhedral inequality. Only the resulting Boolean gates at a binary input are used in the lift.

## Covering all label sets

Set $`h=\lceil 7k/s\rceil`$. At depth $`j\gt0`$ take $`D^0=D`$ and define

```math
 D^{a+1}=\{i\in D^a:B_{j-1}(U\cup\{i\},D^a\setminus\{i\})=0\}
 \quad(0\le a\lt k),\qquad B_j(U,D)=B_0(U,D^k).
```

Accept at the root $`B_h(\varnothing,[k])`$ subject to the pair signs. If the root accepts, every selected set has nonnegative loss. Indeed at each node a subset of the final optional set is covered by implication 1. For any other subset take one of its first removed labels. Its removal certifies an accepting child with all the remaining labels of the subset still optional. Induction on depth applies even for several simultaneous removals.

Conversely suppose the input is required. A zero array accepts at every leaf by zero masses. Otherwise divide its mask weights by their total $`\mu\gt0`$ to get one probability law. Feasible short-trace masses for this law scale back by $`\mu`$ to exactly the budgets in implication 2. Thus the deterministic bit at our fixed input satisfies the premise of [the independent depth check](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-depth/review.md#a-necessary-inequality-for-a-rejecting-leaf) at `38884242a408962919eee6d5a1d405f4110156ae`. Its conclusion is root acceptance at this $h$. In particular, it allows **arbitrary extra acceptances** by a fixed leaf predicate and does not require monotonicity in $D$.

For clarity, the quantity driving that depth bound is the weighted sum $T$ of sizes of traces on $D$ of masks missing $U$ and leaving more than $s$ labels. Write $G_3$ for mass with at least three hits in $U$. At $`T\le sG_3`$ leave shorter missed traces intact and distribute each longer one of size $l$ over all its $s$-subsets, giving each the mask weight divided by $`\binom{l-1}{s-1}`$. This meets singleton demands since discarded masks have nonpositive demands. Pair usage cannot increase. The extra total is at most $`T/s`$ and fits in the loss from three or more hits. Thus every rejecting leaf has $`T\gt sG_3`$. This is precisely the strict inequality used in the cited deletion proof. No actual enumeration of these subsets enters the circuit.

At each positive depth unroll $k$ rounds with up to $k$ calls per round plus a final leaf. Membership and masking cost polynomially many gates per node. Optional membership is a wire, so there is no table indexed by all optional sets. Inactive calls may use fixed blanks. Hence

```math
 G\le k^{O(h+t)}\mathrm{poly}(N),\qquad
 h=O(k^{1/3}),\quad t=O(k^{1/3}),\quad N=O(n^9).
```

This proves (1) for both polyhedral costs. Moment tests are applied only at forced binary endpoints. A relaxation directly in the continuous pair coordinates would have to charge a different operation.

## Paying every deficit

The needed transfer is the [grid upper comparison](../tp-escape-residual/grid.md#3-one-cone-for-all-losing-values) at `aacbdcb5295355dcec68e91ff18700c13400a3c3`, including [CHECK's audit of the original construction](../tp-check-grid/review.md). Specifically, let $`g_0`$ count maxima and $`m_0`$ count comparison copies there, both polynomial in $n$. The undilated body $P$ is the original comparison body, realized by negating physical pair slots. We have

```math
 a\le2g_0,\qquad b\le 2g_0+m_0d\,p+\mathrm{poly}(n)
```

on **one** positive dilation of $P$. The auxiliary epigraph uses one scaled separator per copy and candidate last live round. It keeps all genuine graph rows. On closed cell vertices positive activation is needed only on terminating endpoint prefixes. Each such prefix packs a required string, and interpolation of the full feasible witness includes cell boundaries. At any contact some successful copy forces all its live bits, including every earlier block. Its packed input is accepted so all word signs there are nonnegative, with the radix comparison preserving exact zeros. The zero direction itself is safe. This needs no regularity of the bit test away from the endpoints.

On the resulting lifted cone in direction and height $`(y,z)`$, the deficit $`z-y^\top v`$ is nonnegative for every vertex $v$ of $P$. At zero deficit each word reading $`y^\top a_x`$ is nonnegative by the contact test. On a finite conic generating set, including both signs for lineality, one $`\Lambda\ge1`$ therefore makes

```math
                  y^\top a_x+\Lambda(z-y^\top v)\ge0
```

for all $`x,v`$, by taking all ratios on strictly positive deficits. The same inequalities hold on the cone. Express each reading by nonnegative combinations of the common inequality slacks via homogeneous duality. At each genuine direction choose one lifted graph preimage with $`z=h_P(y)`$. The slack values on this preimage are shared row factors and the combinations are column factors, paying the exact losses of **all** vertices of $`\Lambda P`$ including ties and arbitrarily small positive deficits for every real law. Dilation costs no inequalities.

This proves the last assertion of (1) directly from the verified grid comparison. Separately the supervisor's fixed-matrix comparison gives $`\mathrm{rank}_+(Z)\le p+4N+1`$ using its scale premise. Since $`B(n)\le V(C_n)`$, the upper bound here does not bound $`V(C_n)`$ from above. The first unpaid improvement to polynomial lift cost is to avoid both the growing degree in a leaf and the growing number of nested mandatory labels. No unrestricted lower bound follows from either growth rate for this construction.
