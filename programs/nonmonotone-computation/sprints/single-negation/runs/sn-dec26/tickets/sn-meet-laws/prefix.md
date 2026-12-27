# A fixed power loss with a cover for every law

Assume the same sparse matching input as in the [fixed-loss review](https://github.com/amcnamara/research-complexity/blob/05f3ab61e48a1b7f2d13c730c6dfb838bf67d134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md#where-the-exponent-comes-from). For some fixed $`\rho\gt1`$, at infinitely many lengths $m$, there is a nonconstant increasing bit $f$ with a supplied one-NOT circuit of size $s$ and a budget $`P\le s`$ with the following properties.

* For **each** law on its rejecting inputs, a positive circuit of size at most $P$ accepts every positive and rejects the meet of two independent draws with probability at least $`1/2`$. This works also for $`D=896`$, including laws on maximal rejects.
* For any fixed $`a\gt1`$ the lengths and examples can be chosen with

```math
P\le s\le (1+o(1))P,\qquad s+P\le m^a,\qquad
S_0(f)\ge m^{a\rho-o(1)} .
\qquad (1)
```

Thus $`S_0(f)/(s+P)\ge m^{a(\rho-1)-o(1)}`$. The control uses unbalanced splits of the same weight clips. It gives a fixed exponent, leaving the polynomial question open.

All costs are for a single exact output on the full cube, in nonuniform DAGs with binary AND and OR, paid unary NOTs including literals, free inputs, wires, constants and fan-out, and unrestricted depth. A cover is exact on positives only. Write $`S_0`$ for the minimum positive cost over **all** designs. The supplied source need not minimize one-NOT cost.

## The two covers

Identify words on $n$ bits with their supports. Let $g$ be increasing, and let $`g_{[a,b]}`$ agree with $g$ on the indicated weights, take value zero below and one above. For $`0\le a\lt p\le b\le n`$ set

```math
f=g_{[a,b]},\qquad L=g_{[a,p-1]},\qquad U=g_{[p,b]},
\qquad w=b-p+1,\qquad B(n,k)=\sum_{i=0}^{\min(k,n)}\binom ni .
```

For any law on rejects, let $X,Y$ be independent draws. If $`\Pr[|X\cap Y|\lt p]\ge1/2`$, use $L$. It dominates $f$ and on that event the meet rejects since $`X\cap Y\subseteq X`$ and $L$ agrees there with $f$.

Otherwise, by averaging, fix a word $x$ in the support for which $`\Pr[|x\cap Y|\ge p]\gt1/2`$. All rejects have size at most $b$. On this event each difference between $x$ and $Y$ has size at most $`w-1`$. Take all **rejecting** words $z$ in the Hamming ball of radius $`2(w-1)`$ about $x$ and use

```math
C(v)=\bigwedge_z\ \bigvee_{i\notin z}v_i .
```

Every positive escapes every such $z$ by monotonicity. Whenever $Y$ belongs to this list, $C$ rejects $`X\cap Y`$ regardless of $X$. The center was fixed before drawing the test pair. There are at most $`B(n,2w-2)`$ clauses. Nonuniform choice of the list costs no gates. The entire cover costs at most

```math
P_*=\max\{S_0(L),(n+1)B(n,2w-2)\} .
\qquad (2)
```

Both alternatives still reject if more samples are intersected. Independence lets the fixed center give the stated probability for the original marginal. This is the step missing from a [single tagged law](https://github.com/amcnamara/research-complexity/blob/deb0411ca509979189a16bdc53f79a333640c507/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-raw-ballot/laws.md#a-fixed-law-counterexample).

The exact source, including its guard, is

```math
U\lor(L\land\neg[|v|\ge p]),\qquad
s\le S_0(L)+S_0(U)+2n^2+3 .
\qquad (3)
```

Use two separate optimal positive circuits and a unary table updating each prefix threshold by one AND and one OR. Below $p$ the answer is $L$ and from $p$ onward it is $U$.

## Two costs for moving the endpoint

Suppose $g$ has an ordinary circuit of size $t$. With a fixed polynomial $Q=Q(n,t)$, take $`F_j=g_{[0,j]}`$ and use the following bounds for $`1\le p\le b`$.

```math
S_0(U)\le Q B(n,w),\qquad
S_0(F_b)\le (S_0(F_{p-1})+Q)B(n,w).
\qquad (4)
```

For the first inequality compare [the shared interval construction](https://github.com/amcnamara/research-complexity/blob/f65a639bdca7329e36db65864ec498546f1fff43/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-signed/bands.md#positive-circuits-for-intervals) and [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10). Here we use a top-down recursion in the weight, which also gives the second inequality with the actual price of the old prefix.

For a subset $T$ fixed to zero, use $`r=n-|T|`$ live bits and current endpoint $`j=b-|T|`$. A clipped single layer at $j$ of the restricted $g$ costs polynomial size. At weight $j$ replace a negative literal by the positive threshold $j$ on the other live bits. Propagate both signs through the ordinary circuit by duality and swap at a NOT. Gate the answer by the lower threshold and OR in the upper threshold for clipping. All thresholds use binary gates.

For lower endpoint $`d\le j`$, OR this single layer with the test that at least $`r-j+1`$ children return one. The children fix one more live bit to zero and have interval $`[d,j-1]`$ on their remaining inputs. Only use the recursion when $`j\gt d`$.

* Below $j$, every zero position leaves the word unchanged and there are at least $`r-j+1`$ of them. If the parent accepts, all those children accept. If the parent rejects, no child can accept, by monotonicity and the lower cutoff.
* At $j$, if the parent rejects, every one position gives a rejecting child. Only the $`r-j`$ zero positions can return one. The single layer decides correctly. Above $j$ the single layer already accepts.

For $U$ stop at $`d=p`$ with the single layer. For $`F_b`$ take $d=0$ and stop when $`j=p-1`$, supplying an optimal circuit for $`F_{p-1}`$ with $T$ fixed to zero. Each set $T$ needs just one circuit regardless of the order of fixing its positions. There are at most $`B(n,w)`$ such sets. This proves (4) with all local simulations and counting tests in $Q$.

## Finding a step that pays for both covers

Use the [nonuniform degree-three host premise](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L82-L107) as in the fixed-loss review. We need only increasing bits $g$ with $`t=n^{O(1)}`$ and $`S_0(g)\ge2^{cn}`$ for a fixed $`0\lt c\lt1`$ and unbounded $n$. In that application use three edge slots per left vertex, with unused slots ignored. Each word encodes a subgraph. Ordinary size is polynomial by bipartite matching. Wiring slots back to the all-pairs inputs and fixing unused positions would give correctness throughout the host promise at no extra gate cost. This transfers the lower bound to total bits.

Choose a fixed integer $`J\gt4`$ so large that $`H_2(2/J)\lt c/8`$, with $`H_2`$ binary entropy. Split the weights $`1,\ldots,n`$ into $J$ consecutive groups ending at $`b_i=\lfloor in/J\rfloor`$, starting with $`b_0=0`$. For large $n$ each width $w$ is positive and at most $`\lceil n/J\rceil`$. Then

```math
(Q+2n^2+n+5) B(n,2w)\le 2^{cn/6}.
\qquad (5)
```

Indeed for $`u=2w/n\lt1/2`$ the binomial terms through $2w$ each have weight at least $`u^{2w}(1-u)^{n-2w}`$ in the expansion of $`(u+1-u)^n`$. Thus $`B(n,2w)\le2^{nH_2(u)}`$ and there is fixed exponential slack.

Write $`M_i=S_0(F_{b_i})`$ and $`R_i=\max(M_i,2^{2cn/3})`$. The initial prefix is an OR since $g$ is nonconstant. The last is $g$. Consequently

```math
\prod_{i=1}^{J}\frac{\log R_i}{\log R_{i-1}}
=\frac{\log R_J}{\log R_0}\ge\frac32 .
```

Some step has log ratio at least $`\rho=(3/2)^{1/J}\gt1`$. For this step take $`p=b_{i-1}+1`$, $`b=b_i`$, $`a=0`$ in the clip construction and let $`K=M_{i-1}`$. The numerator is an actual circuit cost $`M_i`$ strictly above the floor. Equations (4) and (5) give

```math
K^\rho\le R_{i-1}^\rho\le M_i
\le \max(1,K)2^{cn/6},
\qquad K\ge2^{cn/2}.
\qquad (6)
```

This last bound is why the auxiliary cover and the upper child are affordable even if the previous level was floored. Use $P=K$. Equation (2) fits this budget. In (3) retain the supplied copy of $L$ of price $K$. Thus $`K\le s\le K+2^{cn/6}`$. The conclusion concerns the sum of the two supplied prices and a lower bound valid against arbitrary positive redesign.

Finally fix the exponent $`a\gt1`$ from (1) and use $`m=\lceil(s+P)^{1/a}\rceil`$ inputs by adding ignored bits. This exceeds $n$ eventually by (6). Every law projects to one on the active rejects and projection commutes with intersection. Fixing the ignored bits returns the active function. Since $`K=m^{a-o(1)}`$, (6) proves (1) along an unbounded sequence of lengths. On the active coordinates alone the supplied prices are exponential. After padding they are polynomial and the lower bound is a **fixed** power comparison.
