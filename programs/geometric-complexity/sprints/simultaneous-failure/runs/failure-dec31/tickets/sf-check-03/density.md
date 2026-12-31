# Independent check of the two forbidden intersection sizes

**Confirmed.** I checked [(1) and its list implication](https://github.com/amcnamara/research-complexity/blob/ba1f3c98beb0491b36d004ae501880be24c03624/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-replace/pairs.md) at `ba1f3c98beb0491b36d004ae501880be24c03624`. The argument below uses a single exponential weight for both types of error. It measures dimensions at the final selected sum, so it tests the bound even when many columns and edges use the same directions.

Let $`m\ge1`$ be integral. For each $`B\subseteq[2m]`$ take any subspace $`Y_B`$ of a common real vector space of dimension $d$. Define

```math
 S_A=\sum_{B':\, |A\cap B'|\in\{1,2\}}Y_{B'},\qquad
 K(A,B)=[Y_B\not\subseteq S_A].
```

Let $p$ be the fraction satisfying $K$ among all $`3^{2m}`$ ordered disjoint pairs, including the empty sets. I obtain

```math
 p\gt0\quad\Longrightarrow\quad
 m^2/288\le d+4m\log_2(1/p)\le d+5m\log_2(1/p).
```

I use the requested coefficient five for the list calculation.

## A dimension bound at the final sum

Take subspaces $`P,W_1,\ldots,W_s\subseteq U`$. Adjoin each $`W_i`$ to $P$ independently with probability $`2/3`$, writing $Q$ for the final sum. For a nonnegative integer cap $h$ put

```math
 g(P,W)=\dim(P+W)-\dim P,\qquad
 L_h(Q)=\sum_i\min\{h,g(Q,W_i)\}.
```

For $`r\ge1`$ with $`r^h\le2`$,

```math
 \mathbb E r^{L_h(Q)}\le r^{\dim U-\dim P}.
```

Indeed, $`g(P,W)=\dim W-\dim(P\cap W)`$ decreases as $P$ grows. Induct on the list. The empty list is immediate. For the first space let $`a=\min\{h,g(P,W_1)\}`$. If skipped it contributes at most $a$ at the end, and if included it contributes zero and reduces the available dimension by at least $a$. Thus the two induction bounds relative to the claimed right side average to at most $`(r^a+2r^{-a})/3\le1`$, since $`1\le r^a\le2`$. [Residual.lean](Residual.lean) proves this statement using the actual subspace sums. With cap one each summand is the indicator of noncontainment.

## Sampling and the inverse moment

Split the labels into fixed sides $L$ and $R$ of size $m$. Choose a fair random subset $T$. Given $T$, place each outside label in $A$ with probability $`2/3`$ and each inside label in $B$ with probability $`2/3`$, all independently. Independently mask each inside label with probability $`1/2`$, giving $`H\subseteq T`$. The three possibilities for each label in the disjoint pair have probability $`1/3`$ each, independently, so the event $`E=\{K(A,B)\}`$ has probability $p$.

As in the pinned proof reveal $A$ and $`C=B\cup H`$. For a cross pair $`e=\{i,j\}`$ outside $`A\cup C`$, mark it when some $`B'\subseteq C`$ has $`K(A,B'\cup e)`$. Let $F$ count marked pairs outside $T$ and $M$ count unmarked pairs inside $`T\setminus C`$. Put $`\rho=3/2`$. I checked the following inverse moment before imposing success.

```math
 \mathbb E\rho^{-(F+M)/m}\le (431/432)^m .
```

Each label outside the revealed sets has unrevealed inside and outside masses $`1/12`$ and $`1/6`$ respectively. Given $`A,C`$, the remaining membership bits are independent with inside probability $`1/3`$. Every eligible pair has error probability $`4/9`$ if marked and $`1/9`$ otherwise. Although a mark can depend on all revealed coordinates, after the reveal it is fixed.

On a fixed perfect matching, errors on eligible edges are conditionally independent. Each eligible edge contributes a conditional mean factor at most $`1-(1-\rho^{-1})/9`$ to the inverse weight of the matching error count. Now average the eligibility indicators, independent on this matching with probability $`(1/4)^2`$ each. This yields $`(1-(1-\rho^{-1})/144)^m=(431/432)^m`$. The $m$ cyclic matchings partition the pairs, so their average error count is $`(F+M)/m`$. The geometric mean of the inverse weights is at most their arithmetic mean, proving the bound.

## The outside estimate without the mask

Fix $T$. For $`i\in L\setminus T`$ and $`j\in R\setminus T`$ put

```math
 W_{ij}=\sum_{B'\subseteq T}Y_{B'\cup\{i,j\}},\qquad W_i=\sum_{j\in R\setminus T} W_{ij}.
```

Let $P$ sum all $`W_{ij}`$ touched by $A$ at either endpoint. Then $`P\subseteq S_A`$ since the associated columns have one or two hits. Each marked outside pair has $`W_{ij}\not\subseteq S_A`$, since $`C\subseteq T`$. Hence $`F\le G`$, where $G$ counts outside pairs with $`W_{ij}\not\subseteq P`$. Crucially $G$ depends only on $`T,A`$.

After revealing the left bits let $`P_*`$ be the sum of the selected $`W_i`$. Put $`c_i=\min\{m,g(P_*,W_i)\}`$. For $`i\in L\cap T`$ set $`c_i=0`$. The dimension estimate with initial zero space, the whole ambient space, cap $m$ and base $`\rho^{1/m}`$ gives

```math
 \mathbb E[\rho^{\sum_i c_i/m}\mid T]\le \rho^{d/m}.
```

For a fixed outside $i$, sum $`P_*`$ and just its incident $`W_{ij}`$ at selected right endpoints. This is contained in $P$. Apply the estimate with initial $`P_*`$, ambient $`P_*+W_i`$, cap one and base $`\rho`$ to the list of incident spaces. The contribution $`G_i`$ to $G$ is at most the number of residual noncontainments for this list, and always at most $m$. Therefore

```math
 \mathbb E[\rho^{G_i-c_i}\mid T,A\cap L]\le1.
```

This also holds on inside labels with $`G_i=c_i=0`$. The right bits are the same for all rows. Take the geometric mean of these $m$ random weights, bounded pointwise by their arithmetic mean. Taking conditional expectations and then using the left estimate gives $`\mathbb E\rho^{G/m}\le\rho^{d/m}`$. No independence across rows was used.

## The inside estimate and the joint moment

Fix $`T,A,H,B\setminus H`$. Among completions on $H$ that satisfy $K$, let $Z$ count cross pairs in $H$ never jointly present. Use $`Z=0`$ if there is no successful completion. A cyclic matching contains at least $`Z/m`$ such pairs. It can be chosen from this revealed information alone. Independent hidden bits must avoid a double one on each of those edges, giving conditional success probability at most $`(5/9)^{Z/m}`$. Since $`\rho\le9/5`$ and $G$ is fixed by this reveal, it follows that

```math
 \mathbb E[\mathbf1_E \rho^{(G+Z)/m}]\le\mathbb E\rho^{G/m}\le\rho^{d/m}.
```

To compare $M$ and $Z$, fix a successful $`T,A,B`$. For each missed pair $e$ at $H$, use the mask $`H\cup e`$ with tag $e$. The old mask omitted both endpoints. A successful completion containing them at this enlarged mask would have all its remaining labels in $`B\cup H`$, so it would give the old mark. The original word still succeeds. Removing the tag recovers the old mask, and masks are equiprobable under this conditioning. Thus $`\mathbb E[\mathbf1_E M]\le\mathbb E[\mathbf1_E Z]`$.

This comparison only holds in the mean in general. For example, take $`T=[2m]`$, $`A=B=H=\varnothing`$ and $`Y_\varnothing`$ the only nonzero space. Here $`M=m^2`$ and $`Z=0`$. [The finite checks](adverse.py) test this distinction and the two-hit requirement.

## Aggregation and list size

For $`p\gt0`$ condition on $E$ only now. Put $`c=\ln(\rho)/m`$. By the two moments, Jensen and the mean comparison,

```math
\begin{aligned}
 \ln p+c\,\mathbb E[G+Z\mid E]&\le c d,\\[0pt]
 \ln p-c\,\mathbb E[F+M\mid E]&\le m\ln(431/432),\\[0pt]
 2\ln p&\le c d+m\ln(431/432).
\end{aligned}
```

Since $`\ln(431/432)\le-1/432\le-\ln(\rho)/288`$ and $`\ln2\le2\ln\rho`$, multiplying by $`m/\ln\rho`$ and rearranging gives the announced bound. [Moments.lean](Moments.lean) verifies this implication for finite nonnegative weights of mass $p$, with the two moment and mean bounds as hypotheses. This covers $`p=1`$. If $`d=0`$ then $`p=0`$.

For any real function space $V$ take $`Y_B`$ to be the line spanned by evaluation at $B$ in $`V^*`$, allowing the zero space. Noncontainment is equivalent to existence of a separating $`f\in V`$ by the finite-dimensional double dual. This tests all choices of $f$ in a space at once, with no sign or magnitude restriction. For $`d\le m^2/576`$ the requested estimate gives

```math
 5m\log_2(1/p)\ge m^2/576,\qquad p\le 2^{-m/2880}
```

when $`p\gt0`$, and the probability bound is automatic at zero. For any fixed list of size at most $`2^{m/5760}`$ a union bound gives covered fraction at most $`2^{-m/5760}`$. The space and function may both be chosen after seeing the cell. This finite union calculation is `TwoHits.list_bound`, with total cell count $`3^{2m}`$. No rounding of real thresholds is required.
