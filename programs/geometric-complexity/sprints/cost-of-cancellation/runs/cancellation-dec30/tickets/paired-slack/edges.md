# One split suffices for a cubic charge at low defect

**Author theorem.** Use $t\ge1$ selectors, $m\ge2$ payload labels and $N=\binom m2$. There is a test on one split with the following tradeoff for every real summand $Q$. Pair each word with an arbitrary point of $Q$, kept fixed across all rows. If $r$ is the nonnegative rank of the paired table and $\delta$ the mean extra deficit on just the original zero entries in the distribution below, then for an absolute constant $C$,

```math
 \frac{C r}{tN}+\frac{27}{40}\delta\ \ge\ \frac1{40}.               \qquad (11)
```

Thus $\delta\le1/54$ forces $\Omega(tm^2)$, cubic for a balanced split, even with unbounded extra entries elsewhere. The ordinary table on the specified columns has matching order. With an addition having only $2tm$ inequalities the entire test admits width $O(tm+m^2)$, even on all original words and all points of the addition. We give both proofs. The unrestricted consequence for a positive lift is the **tradeoff**, not the cubic inequality count alone.

## The numerical test

For a payload edge $`e=\{a,b\}`$ choose one endpoint $\sigma_i$ independently per selector. The row prices the word $(y,x)$ by

```math
 2(1-(u-1)^2)+x_a x_b-\sum_i y_i x_{\sigma_i},
 \qquad u=\sum_i y_i .
```

This is linear on correlation coordinates. The support is two. If $u\ne1$ the score is at most one. For our columns take one selector $i$ active and a payload subset $S$. The target slack is

```math
 V(e,\sigma;i,S)=\mathbf1\{\sigma_i\in S,\ e\not\subseteq S\}.
```

In particular the empty payload attains the support. This is the contribution of a single pair to an ordered-prefix loss, up to scale. One may independently make either endpoint later at each selector. Flipping one choice changes the slack at that selector by the difference of the two membership bits and leaves the other target columns unchanged. The row family changes the **weights** of the prefix experiment. These are not the centers in [the sign control](prefix.md). Compare the weighted identity in [BRIDGE's overlapping orders](../scalar-records/blocks.md) at `9f502ec53`. No claim that the recursive prices there include these edge rows is needed.

Use uniform independent $e,\sigma,i,S$. Each positive entry has value one, with probability $1/4$. Write $X=V+E$ for any nonnegative error $E$, including the actual added deficit at the fixed column. Take $\delta=\mathbb E[E\mid V=0]$. The proof uses no other property of $E$.

## One order of all rows

Fix any ordering of the $N 2^t$ rows. For a prefix $I$, write

```math
 x_e=2^{-t}|\{\sigma:(e,\sigma)\in I\}|,\quad
 W=\sum_e x_e,\quad
 Y_i(S)=2^{-t}\sum_{(e,\sigma)\in I} V(e,\sigma;i,S).
```

All these quantities depend on $I$. We show

```math
 \sum_i\mathbb E_S\max_I\left(Y_i(S)-\tfrac9{10} W\right)\le C.        \qquad (12)
```

Include the empty prefix and use one order for every column. We first bound the positive part at a **fixed** prefix with $W\gt0$.

For each $e$ with $x_e\gt0$, mark $i$ if either endpoint occurs at $i$ in more than $5/8$ of its retained orientations. There are at most $`16\sqrt3/\sqrt{x_e}`$ marks. Indeed with $h$ marks, choose signs on their independent fair bits so that each signed bit has conditional mean above $1/4$ in the retained set. Their sum $G$ under all orientations has fourth moment at most $3h^2$ by expansion. Hölder gives $`h x_e/4\le x_e^{3/4}(3h^2)^{1/4}`$, yielding the bound (trivial for $h=0$). Do not mark zero-mass edges.

For selector $i$ let $J_i$ be its marked edges. Unmarked edges contribute at most $5x_e/8$ each. A marked edge contributes at most $x_e$ times its cut indicator in $S$. Therefore

```math
 Y_i\le\tfrac58 W+Z_i,\qquad
 Z_i=-\tfrac12\sum_{e=\{a,b\}\in J_i}x_e\,\xi_a\xi_b,\qquad
 H_i=\sum_{e\in J_i}x_e^2,
```

where the independent signs $\xi_a$ record membership in $S$. We have $\mathbb E Z_i^2=H_i/4$ and $\mathbb E Z_i^4\le81(H_i/4)^2$. For the latter, any multilinear sign polynomial with coefficients $a_T$ satisfies $`\|f\|_4^2\le\sum_T 3^{|T|}a_T^2`$. Induct on the number of signs, writing $f=g+\xi h$. Averaging the fourth power over $\xi$ gives $g^4+6g^2 h^2+h^4$. Cauchy–Schwarz on the middle term gives $`\|f\|_4^2\le\|g\|_4^2+3\|h\|_4^2`$. The constant case starts the induction. This is the standard degree-two hypercontractive estimate.

By the mark count,

```math
 \sum_i H_i\le 16\sqrt3\sum_e x_e^{3/2}
 \le 16\sqrt3\, W\min(1,\sqrt W),\qquad H_i\le W .
```

Bound $(Y_i-3W/4)_+$ by $(Z_i-W/8)_+$. For any real $z$ and $u\gt0$, $(z-u)_+\le z^2/u$ and $(z-u)_+\le z^4/u^3$. Use the second moment for $W\le1$ and the fourth moment with $\sum_i H_i^2\le W\sum_i H_i$ for $W\gt1$. This gives

```math
 \sum_i\mathbb E_S (Y_i-3W/4)_+
 \le C_0\min(\sqrt W,1/W).
```

Group the nonempty prefixes by $`(6/5)^j\le W\lt (6/5)^{j+1}`$ for integer $j$. In a nonempty group let $I'$ be the last prefix. Since $Y_i$ is nondecreasing and $3W'/4\le9W/10$, the excess of every prefix in the group is at most $(Y'_i-3W'/4)_+$. Sum the fixed-prefix bound for these last prefixes. Both geometric tails converge with absolute sum independent of $t,m$, proving (12).

## All factors

For each product of a nonnegative factorization, sort its row coefficients in decreasing order once. At any column and any positive threshold, the superlevel set of the product is a prefix of precisely that order. Integrating thresholds from zero to one as in [the sunflower comparison](sunflowers.md#capping-a-product-without-bounding-its-largest-entry), (12) bounds the uniform mean of the capped product multiplied by $V-9/10$ by $C/(tN)$. The normalization divides the sum over selectors and edges by $tN$.

Sum over the $r$ products. On $V=1$ their caps sum to at least one, since $X\ge1$ there. On $V=0$ their caps sum to at most $E$. Consequently the mean is at least $1/40-27\delta/40$, giving (11). The ordinary upper bound uses two factors per edge and selector, one per orientation. Its row indicator tests that edge and orientation at that selector. Its column indicator tests the selector and the oriented cut.

For an actual positive lift with $b$ inequalities use $r\le b$. Since the bound holds for **all** choices of the column points, we can minimize the average error separately for each column. Conditional on $V=0$ the smallest possible $\delta$ is the conditional column average of

```math
 \mathbb E[h_Q(w)\mid i,S,V=0]
   -h_Q\big(\mathbb E[w\mid i,S,V=0]\big).
```

The conditional event always has positive probability given a column. This is a necessary convexity gap on the supplied summand when $b=o(tm^2)$. No lift or circuit for $Q$ is assumed in (11). A designer changing the summand must meet the same inequality for the new gap.

## Why the test still needs more prices

Write $\lambda$ for the sum of payload pair prices, $\gamma_e$ for the individual payload pair prices and $`b_{ij}`$ for minus the cross prices. Use $\lambda\ge0$, $\gamma\ge0$, selector prices implementing the scaled penalty above, bound $2\lambda$, and

```math
 0\le b_{ij}\le\sum_{e\ni j}\gamma_e,\qquad \sum_j b_{ij}=\lambda.
```

Apply [the binary test](conflict.md#a-binary-row-test) to $`b_{ij}`$ with readings $`2b_{ij}-\lambda`$. At exact height and positive scale each selector chooses a single endpoint. Every edge of positive weight must contain that endpoint, by the upper bound and the total weight. Thus for one active selector the cross loss covers **all** payload rewards. For other counts the penalty suffices. At zero scale all prices vanish. The test rows themselves satisfy every condition. This proves the $O(tm+m^2)$ ceiling by the cone criterion with $2tm$ negative inequalities, using shared incident sums. It works on all $q$ simultaneously and permits arbitrary extra positive slacks outside the tested rows.

The same argument includes mixtures in which each selector can keep one common endpoint on the entire support of the edge weights. It does not include arbitrary simultaneous mixtures with different endpoints at a selector. In particular, a triangle of positive edge weights has no common endpoint. For those prices the natural upper certificate sends each edge's weight independently to its endpoints for each selector, at cost $O(tm^2)$. A smaller certificate after redesign, or a proof that continuous mixtures limit the available extra deficit, remains a distinct test. All bounds in this note are author arguments. No new spanning-tree, circuit or unrestricted pair lower bound is inferred.
