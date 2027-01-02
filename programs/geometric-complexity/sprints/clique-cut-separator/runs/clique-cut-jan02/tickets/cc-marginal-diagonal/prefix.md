# A first omitted label test for arbitrary positive products

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · candidate for the [registered test](../../../../MODEL.md#the-registered-test). A polynomial branch includes every genuine array with some real completion of rank at most **one**. The observations are just the two signed fields on each pair. No upper bound on factor ratios, probability floor or separation from ties is needed.

## A conditional two-moment inequality

Use unnormalized weights. Write $m$ for total mass, $`p_i`$ for singleton mass, $`z_{ij}`$ for pair readings, $P(T)$ for their sum inside $T$, and

```math
 F(H)=m-p(H)+P(H),\qquad d_i(H)=p_i-z(i,H),\qquad
 D_H(T)=\sum_{i\in T}d_i(H).
```

Here $`z(i,H)=\sum_{j\in H}z_{ij}`$ for $`i\notin H`$. Always require, on the listed disjoint sets,

```math
               F(H)\ge0,\qquad 3F(H)\ge 2D_H(T)-P(T).             \qquad (1)
```

On a genuine mask with $a$ hits in $H$ the first reading is $`g(a)=(a-1)(a-2)/2`$. It dominates the indicator that $a=0$. If the mask has $b$ hits in $T$, its second right side is $`2(1-a)b-\binom b2`$. This is nonpositive for $`a\ge1`$ and at most three otherwise, by $`(b-2)(b-3)\ge0`$ on integers. This proves (1) on every mixture, with no normalization. The second inequality is a conditional use of a classical union bound. It is allowed to fail on the free gap.

## Observable procedure

Reject any negative pair. Include zero. Drop labels with zero row and reject nonzero arrays with fewer than three remaining labels. If $r\le8$ simply check every cut, a bounded test. Otherwise verify on distinct remaining labels that

```math
                             z_{ij}=\lambda x_i x_j
```

with all factors positive. Require all such pairs positive. For distinct $a,b,c$ take $`\lambda=z_{ab}z_{bc}/z_{ac}`$, $`x_b=1`$, $`x_i=z_{ib}/\lambda`$ otherwise, and check all entries. This restriction includes every required case. A nonzero symmetric rank-one matrix is a signed multiple of a square. A negative multiple cannot have all pair readings nonnegative on three nonzero coordinates. A genuine nonzero array uses at least $r$ labels. Divide readings by $\lambda$ in what follows.

Process the labels by decreasing $`x_i`$, breaking ties by index. Start with $`H=\varnothing`$. At each step let $L$ be the remaining list and put

```math
         e=1/(r-1),\quad q=e\sum_i x_i-\sum_{i\in H}x_i,\quad
                       d_i(H)=x_i(q-e x_i).
```

1. Check $`F(H\cup U)\ge0`$ on all subsets of $L$ of size at most seven. Check (1) with $T$ every prefix of $L$.
2. If $L$ is empty, finish. Otherwise let $j$ be its first label and $y=x_j$. Adjoin $j$ to $H$ exactly when $y\lt q$. Remove $j$ from $L$ in either case and repeat.

Accept when all checks pass.

## Why a violation cannot escape

Suppose the array passes but a cut has negative loss. Among global minimizers take one of smallest size, preferring earlier labels at ties. While the decisions so far agree with this cut, write it as $`S=H\cup U`$ with $`U\subseteq L`$. There must be at least eight labels in $U$. Every deletion has strictly positive cost. If $`y\ge q`$, choosing $j$ makes deletion of any other chosen label in $L$ nonpositive by the displayed formula for $`d_i(H)`$. Hence that skip agrees with $S$.

Suppose instead $`y\lt q`$ and $S$ omits $j$. Every $`x_i`$ in $U$ is strictly smaller than $y$, since at equal factors the exchange is free. Put $`s=\sum_{i\in U}x_i`$ and $`d=q-s`$. The deletion costs on $U$ and addition cost at $j$ are

```math
              a_i=x_i(d+(1-e)x_i)\gt0,\qquad
                         b=y(ey-d)\ge0 .
```

Exchanging $i$ for $j$ costs $`a_i+b-x_i y=(y-x_i)(ey-d-(1-e)x_i)\ge0`$. Thus $`a_i\le e x_i y`$. Also $`s=q-d\gt (1-e)y`$ and $`-d\le\min_{i\in U} x_i\le s/8`$. With $`A=\sum_{i\in U}a_i`$ and $Z=ys$, we have

```math
            8A\le Z,\quad 8b\le y^2+Z,\quad 7y^2\le8Z,\quad
                         Z-A-2b\gt y^2/8.                           \qquad (2)
```

For $`T=U\cup\{j\}`$ use $`D_H(U)=A+2P(U)`$, $`d_j(H)=Z-b`$ and $`F(H)=F(S)+A+P(U)`$. Consequently

```math
            2D_H(T)-P(T)-3F(H)=Z-A-2b-3F(S)\gt y^2/8.             \qquad (3)
```

It remains to pay for this hidden $T$. For any subset of $L$ with factor sum $t$ and sum of factor squares $w$ its score on the right of (1) is

```math
                      2qt-t^2/2+(1/2-2e)w .                     \qquad (4)
```

Mix the two successive prefixes bracketing the target sum $t$, interpolating linearly in that sum. A prefix at $t$ itself suffices on equality. The interpolated $w$ dominates the target's $w$, since it assigns the mass $t$ to the largest factors first with capacities $`x_i`$ and returns $`x_i`$ per unit. Its coefficient in (4) is positive. For bracketing sums $l,u$ the quadratic costs $`(t-l)(u-t)/2\le y^2/8`$ since $`u-l\le y`$. At least one **tested** prefix violates (1), by (3). This contradiction proves agreement at the next step. Eventually the small-subset check applies. Thus acceptance excludes every strict loss. The hidden minimizer and interpolation probabilities occur only in this proof.

## Price, limits and checks

At most $k+1$ stages, each with $`O(k^7)`$ cut checks and $k+1$ prefixes, suffice. Use the same exact signed subtraction, integer width calculation and pointed gate constraints as in [the earlier price](../cc-marginal-exchange/counts.md#paying-for-the-test-on-the-stated-grid) at `63d018f987a269c5c91eaf36670ec80cd3d303cc`. In particular compare the scores using the unscaled fields cleared by $r(r-1)$. Factor comparisons have a common denominator of $O(W)$ bits for field width $W=dJ$. Sums and products here have $`O(W+\log k)`$ bits after common clearing. Fixed loops with index comparisons, Boolean selection and integer operations give polynomial gate count and generation. For $G$ two-input AND gates with NOT and copies given by equations the linear price including the cube is $`2N+4G`$. The output is forced by equation. This works on all encodings, with arbitrary cancellation and exact boundary signs. The earlier [positive product family](../cc-marginal-exchange/compare.md#a-one-pivot-obstruction-to-a-single-decomposition) was near flat. This proof applies throughout the rank-one promise. Disjoint positive product blocks are also allowed, since no genuine mask can cross a zero edge. The total mass and loss are the sums of the block readings, so testing each nonzero block suffices.

[Prefix.lean](Prefix.lean) checks the consecutive roots, exchange implication, identity (3), margin arithmetic and interpolation error at trust zero. [prefix.py](prefix.py) has two strict skip cases on restricted scores with eight or more small labels, 4,001 strict bracketing checks and 18 marker perturbations. The marker is always selected at the tie, followed by a uniform choice of $r-1$ labels. Its correction $`p_i-x_i^2`$ is negative and the other corrections are positive. Increasing its factor by one makes its one-label loss strictly negative. A further exact example has $r=9$ and 27 distinct singleton readings, one factor one and all others greater than $`2^{257}`$. It is genuine by 26 weighted uniform laws requiring the rare label and one specified other label, then 325 weighted uniform laws on the remaining labels each requiring a specified pair. The script checks positivity and the pair equations using the conditional inclusion frequencies. These tests concern the identities. The global proof and price are manual.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-diagonal
python3 -B "$D/prefix.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Prefix.lean")
```

For the classical two-moment comparison see [Dawson and Sankoff, An inequality for probabilities, 1967](https://doi.org/10.1090/S0002-9939-1967-0211424-0) and [Yang, Alajaji and Takahara, Remark 2, p. 7](https://arxiv.org/pdf/1401.5543#page=7). The bound used at $H$ empty is one fixed consecutive-root inequality. The proposed additions are its use on the residual scores after each prefix decision, the swap margin and paying for the hidden subset. Priority and independent review are open.
