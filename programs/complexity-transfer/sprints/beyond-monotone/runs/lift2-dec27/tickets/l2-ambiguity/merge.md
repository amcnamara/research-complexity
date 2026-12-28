# Removing covered words with one serial computation left

Use the [original physical model](price.md). An arbitrary residual circuit need not supply its cuts. The following asymmetric comparison saves on replaying it. It also gives a way to use the [independently checked unique-witness lower](https://github.com/amcnamara/research-complexity/blob/1a7b346e5cdf2dd963bf4648e2371cca677893b6/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-unique/review.md) even **after excluding the whole translated family**.

## Add a joint rank to a serial transcript

Let a monotone DAG of size $g$ expose the cuts $`[q\ge i]`$ of an integer $`0\le q\lt m`$ and the $m$ increasing decisions $`D_i`$. Let a second circuit have arbitrary size $s$ with $k$ NOTs at arbitrary depths, answer $F$, and transcript $p$ consisting of the inputs to the NOTs in topological order, high bit first. Put

```math
N=2^k,\qquad D=N+m-1,\qquad L=\lceil\log_2 D\rceil .
```

One circuit returns both $F$ and $`D_q`$ exactly on the whole cube with at most $L$ NOTs and total size

```math
 g+(L+1)(s-k)+O\big(D(1+L)^2\big). \qquad (1)
```

Any desired final AND or OR costs one more gate. All constants are absolute. In particular no assumption restricts which earlier inputs, producers and unary outputs the serial circuit uses. Compare [adding two exposed ranks and the block tradeoff for arbitrary circuits](https://github.com/amcnamara/research-complexity/blob/17a9fb58ded087884bb27097a467809a4fcc1828/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/combine.md). Here only the first computation must have an exposed rank.

### One query

Suppose there is one active flag in a list indicating $`a\in[0,D-1]`$. Compute $`[p+q\ge a]`$ by **one** traversal of the second circuit with all NOTs cut. Set $w=a-q$ as an integer for analysis. Have available the bits

```math
 X_r=[q\ge a-r]=[w\le r]\qquad(0\le r\lt N).
```

Thus $`X_0`$ forces a yes when true, and $`X_{N-1}`$ forces a no when false. It remains to compare $p$ with an in-range $w$. Let $`c_j`$ be the wire arriving at cut $j$ in the traversal. We will supply a wire $`b_j`$ in place of its NOT output. Through and including the first disagreement of the two strings, we need $`c_j=p_j`$ and $`b_j=1-w_j`$. Make no demand on the suffix after disagreement.

Start with the empty prefix flag set. At step $j$, use the flags $`E_z`$ of length $j-1$, intending the common prefix, and supply

```math
 b_j=\bigvee_{0\le z\lt 2^{j-1}}
       \left(E_z\land X_{(2z+1)2^{k-j}-1}\right).
```

Continue to the next prefix with flags $`E_z\land b_j`$ for a zero and $`E_z\land c_j`$ for a one. These are gates in the new DAG, with no implicit complement. As long as the prefixes agree, exactly their flag is set. In their common interval $`w_j=0`$ exactly when $w$ is below the midpoint. Thus the supply has the intended value. The actual producer is also correct since all earlier supplied outputs were correct. This proves the requirement inductively, including the case of a complete tie.

Finish backwards with $`G_{k+1}=1`$ and

```math
 G_j=(c_j\land b_j)\lor\big((c_j\lor b_j)\land G_{j+1}\big).
```

A matching position passes the tail. At a first mismatch the pair is either two ones for a win or two zeros for a loss. Consequently $`X_0\lor(X_{N-1}\land G_1)`$ answers the query even when later flags duplicate or vanish. There is no search over guesses of the earlier NOT outputs.

### Shared selection and size

Find $t=p+q$ by balanced search over the $D$ consecutive values. Split each remaining interval into two parts as equal as possible at the first value in the upper part. At each depth take as $a$ the split point indicated by the active node. For a singleton carry it forward unsplit and use a dummy query. Make **one** NOT of the shared answer at that depth. The two rails of the answer and the current flags give the new flags by AND. All values of $a$ at the same depth use the same traversal. After $L$ depths we have the exact flag for $t$.

Query once more at $a=t$, without negating the answer. Now $w=p$, so every cut is exact and the last traversal supplies $F$ and the one true final prefix flag $`E_p`$. Return $`D_q`$ by ORing $`E_z\land D_{t-z}`$ over $`0\le z\lt N`$, with out-of-range decisions padded by zero. The rule includes $k=0$ with only the empty prefix and $D=1$ with no search.

Here are details of the variable subscripts. At each depth OR the node flags by their split points. For each binary digit of $a$ form **both** rails as ORs of the applicable flags, costing $O(D(1+L))$ in total. In an array of $O(D)$ entries, start at indices $i$ from $1-N$ to $`2^L-1`$ with $`[q\ge i]`$ using constant padding. For digit $j$ counting from zero, select at every position $i$ between its value and that at $`i+2^j`$ in the previous array. Use two ANDs and one OR with the digit rails. Off-array values can be zero since the needed final entries at $-r$ only read up to $a-r$. They give exactly $`X_r`$. On the last pass the same shifts on the padded decision array give $`D_{t-z}`$. All auxiliary uses of nominally negative digits come from the positive ORs of flags.

This costs $O(D(1+L))$ extra gates per traversal, including the $O(N)$ prefix gates, the reverse fold and selectors. Every traversal uses one copy of the original $s-k$ binary gates. The first network is computed only once. This proves (1), including the physical cost of the new unary gates. [The fold lemma](Merge.lean) isolates why an arbitrary incorrect tail cannot spoil the test.

## The remaining words at cap eight

Use $K(S;b)$ for the minimum NOTs at total size at most $b$ with all $U$ positive and negative set $S$, infinity if infeasible. Let $E$ be the part of $Y$ covered by [the joint tests](price.md#at-the-literal-cap) together with [a fixed affordable family of projected tests](quotients.md#claim-at-the-literal-cap) of total size $`o(P^8)`$ and [the switched examples](adaptive.md). Use the stated sufficient conditions on the input itself. The catalogue and circuit are fixed before the input. Write $`R=Y\setminus E`$. Then for all sufficiently large orders,

```math
\begin{aligned}
 \max\{K(R;P^8),\,\ell-\log_2\ell-O(1)\}
 &\le K(Y;P^8)\\[0pt]
 &\le \max\{K(R;P^8/(4\ell)),\,\ell-\log_2\ell\}+O(1). \qquad (2)
\end{aligned}
```

The lower uses inclusion and the three premises in [the price comparison](price.md#at-the-literal-cap). For the upper, take the joint DAG on $E$ with $`m=O(P/\ell)`$ and $`g=o(P^8)`$. If a residual separator meets the smaller cap with $`k\le\lceil\ell\rceil`$, apply (1) and AND. The two answers are simultaneously one on $U$. At least one is zero on every required negative. Here $D=O(P)$, $`L\le\ell+O(1)`$ and even all $L+1$ copies together cost less than half the literal cap eventually. If $k$ is larger, the [full-closure upper](https://github.com/amcnamara/research-complexity/blob/0a2da9124592e0ddc1f568b36a2af4256162a328/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md#same-graph-same-degree-both-closures) already suffices. Thus the logarithmic **size** slack on the right of (2) is explicit. There is no inference that an optimum using all $`P^8`$ gates leaves this slack. For a residual **joint** DAG with $O(P)$ ranks it suffices to leave the additive $`o(P^8)`$ cost of $E$ and combining the ranks by [addition](https://github.com/amcnamara/research-complexity/blob/17a9fb58ded087884bb27097a467809a4fcc1828/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/combine.md#joint-ranks-add).

For the full downward closure the very same proof works with $`V\setminus E`$ in place of $R$. The extra words are exactly

```math
 V\setminus Y
 =\{x\in V\setminus Z_G:3v-d(x)\ge 2+\lfloor\ell\rfloor\},
```

by the [true count](price.md#at-the-literal-cap), with $d(x)$ the enabled column rank. One can delete from these extra words any also covered by the same tests. Even before dealing with that higher-nullity part, the unrestricted upper on $R$ in (2) remains open.

## A lower bound after excluding the translated family

Here use the **separate** assumptions of the [unique-witness comparison](https://github.com/amcnamara/research-complexity/blob/1a7b346e5cdf2dd963bf4648e2371cca677893b6/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-unique/sizes.md), including the quantitative rank inequality used there, the specified simultaneous packing of the first skeleton and the bounded-degree expander minor theorem there. Put

```math
 H=\frac{P}{\ell^3(\log_2\ell)^{10}} .
```

Let $A$ consist of the genuine one-pair negatives with nonempty affine lists of size at least four everywhere. Let $I$ be **any fixed** set of $o(H)$ host vertices including the start of the transmitting tree. Write $`A_I`$ for those words of $A$ with full lists at every vertex in $I$. For any fixed $`a\gt0`$,

```math
 A_I\subseteq Y\setminus Z_G,\qquad K(A_I;P^a)\ge\log_2 H-O_a(1). \qquad (3)
```

For the inclusion, in every common address translation the full start list sets the first mark in the [fixed decoder](https://github.com/amcnamara/research-complexity/blob/ded5c640b9b81e1f0e050a75ca735938c3a088cb/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-remote/decoder.md#what-to-compute). It propagates along every path, so the source word is full. It has a coherent row and cannot be in the source negative family. This rules out *all* translates together.

For the bound, take the $`\Omega(H)`$ vertex-disjoint subdivisions from [the packed case](https://github.com/amcnamara/research-complexity/blob/1a7b346e5cdf2dd963bf4648e2371cca677893b6/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-unique/sizes.md#why-the-two-losses-differ). Discard every subdivision hitting $I$, costing at most $`|I|`$ copies. All remaining vertices outside the retained test copies use the [idle rule](https://github.com/amcnamara/research-complexity/blob/1a7b346e5cdf2dd963bf4648e2371cca677893b6/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-unique/pairs.md#test-the-primal-and-the-dual-separately), including any unused sites of discarded copies. They have full lists and admit only zero local slopes and zero right side. In particular, no extra odd or even pair is introduced. In the [successive replacement argument](https://github.com/amcnamara/research-complexity/blob/1a7b346e5cdf2dd963bf4648e2371cca677893b6/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-unique/review.md#account-for-every-shared-gate) all saved blocks are full rank. Every required failure in the fresh block has rank one below full with the chosen coordinate missing from its span. The product therefore belongs to $`A_I`$ on the very word tested. The success cases still belong to $U$. The same comparison excludes $`2^k`$ fitting among the remaining copies at size $`P^a`$, proving (3).

### Removing additional cheap tests

Let $B$ be any family of negatives admitting a polynomial size joint separator with $m=o(H)$ ranks against all $U$. This can include a polynomial list of ordinary circuits against $U$ for separate families, of polynomial **total** size with $`\sum_i 2^{k_i}=o(H)`$, by [opening their settings](https://github.com/amcnamara/research-complexity/blob/17a9fb58ded087884bb27097a467809a4fcc1828/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/rank.md#open-an-arbitrary-circuit) and adding the ranks for AND. Then

```math
 K(A_I\setminus B;P^8)\ge\log_2 H-O(1).
 \qquad (4)
```

Indeed, for a residual separator with $`2^k\le H`$ combine by (1) and AND. Its size stays polynomial of a fixed exponent, so by (3) we need $`2^k+m-1=\Omega(H)`$, allowing the ceiling factor two. This forces $`2^k=\Omega(H)`$. A residual joint separator of size $`P^8`$ likewise needs $`\Omega(H)`$ ranks by the ordinary selector. For tests of size at most $`P^8`$ at the outset, the combined size in (1) even fits $`P^9`$ eventually.

In particular take both local charges with cutoff $`\lfloor H/\log_2\ell\rfloor`$, the one-NOT projected tests and the entire switched family. A lower of this order remains on unique negatives missed by all of them and by the translated family. The corresponding lower bound for the full residual $R$ of (2) is open. There the allowed charges reach $`CP/\ell`$ and the extra regional coverage need not come from $o(H)$ ranks. Nor does (4) exclude the proposed packed upper on $Y$.
