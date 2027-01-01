# A zonotope and a parallelotope with an expensive set of translations

**OUTER · [faces](../../../../../../OBLIGATIONS.md) · author argument.** In [direct pair space](incidence.md#1-which-supports-are-charged), there are a full-dimensional zonotope $P$ and a parallelotope $`Q\subset P`$, each with $`O(d)`$ generating segments, with the following properties. Write $`r\ge 3`$, $`k=3r`$, $`d=\binom k2`$, $`c=\binom r2`$, $`W=\mathrm{cone}\{w_A:|A|=r\}`$ and $`W^*=\{b:\forall A,\ w_A^\top b\ge0\}`$. Put

```math
       T=\{b:Q-b\subseteq P\},\qquad H=[-4,4]^d .
```

1. Support agrees **exactly** on the pure rays, including zero. Moreover $`T\cap H=W^*\cap H`$. In particular all direct word slopes belong to $T$.
2. Every lift of $T$ needs at least $`(3/2)^r-1`$ inequalities. The same proof works for any polyhedron between the word slopes and $`W^*`$.
3. Even every polyhedron containing the word slopes and contained in $`\{b:Q-b\subseteq P+[-1/(2c),1/(2c)]^d\}`$ needs $`2^{\Omega(r)}`$ inequalities. This last assertion uses a shifted rectangle inequality.

Thus charging the exact translation set separately can be exponentially excessive even at the first contact test. Up to reflection, $T$ is the Pontryagin difference. The support gap need not be the support function of a Minkowski summand.

## 1. The two bodies

Use mass $m$, singleton readings $`p_i`$ and pairs $`w_e`$ from [incidence](incidence.md). On the ambient normal space consider

```math
\begin{aligned}
 L&=\sum_e \left(|w_e|+|m-w_e|-m\right),\\[0pt]
 J&=\sum_i \left(2|p_i|+2|m-p_i|-m-|2p_i-m|\right),\\[0pt]
 g&=L+J .
\end{aligned}                                                        \qquad (1)
```

Every term of $L$ is nonnegative. Each summand of $J$ equals $`2\min(|p_i|,|m-p_i|)+|m|-m`$, since $`|m|+|2p_i-m|=2\max(|p_i|,|m-p_i|)`$.

Realize the positive absolute values by symmetric segments in $`P_0`$, with translation giving the linear part $`-(d+k)m`$. Use the $k$ absolute values with negative sign for $`Q_0`$. The supports differ by $g$, so $`Q_0\subseteq P_0`$. The $k$ forms $`2p_i-m`$ are independent. The singletons are independent by their coefficients on pairs, and $`\sum_i p_i=rm`$ gives eigenvalues $2$ and $`2-k/r=-1`$ for the change. Complete this list to a basis by adding the same $`d-k`$ segments to both zonotopes. Denote the results by $`P_1,Q_1`$. They have at most $`3d+k`$ and $d$ segments respectively. Pair segments already give full dimension to the first body.

For $`m\le0`$ one has $`g\ge\sum_e|w_e|`$. For $`m\gt0`$, vanishing requires all pairs in $`[0,m]`$ and every singleton in $`\{0,m\}`$. Exactly $r$ singletons are positive. All pairs outside those labels vanish by their incident sums, and the remaining $c$ entries sum to $`cm`$. Thus $`w=m w_A`$. Conversely each such price gives equality in (1). This proves the claimed contact set and shows why the pair **box** suffices alongside binary singletons.

## 2. Explicit margin on the entire word box

For $`m\gt0`$ choose a nearest endpoint in $`\{0,m\}`$ at each singleton. The sum of absolute errors is $`J/2`$. If the number of positive endpoints is $a$, then $`|a-r|m\le J/2`$ by summation. Changing $`|a-r|`$ endpoint choices gives an $r$-set $A$ with total singleton error at most $J$. For pairs write $`e\not\subseteq A`$ when at least one endpoint is outside. Then

```math
 \begin{aligned}
 U=\sum_{e\not\subseteq A}|w_e|
  &\le (r-1)\sum_{i\notin A}p_i+4\sum_e(-w_e)_+
     \le (r-1)J+2L,\\[0pt]
 \sum_{e\subseteq A}|w_e-m|
  &=\sum_{e\not\subseteq A}w_e+2\sum_{e\subseteq A}(w_e-m)_+
     \le U+L .
 \end{aligned}                                                        \qquad (2)
```

The first inequality counts incident absolute values at outside labels. The second line uses the prescribed mass. Thus $`\|w-mw_A\|_1\le 2(r-1)J+5L\le(2r+3)g`$. For nonpositive mass take the zero price instead.

Set $`P=4(2r+3)P_1`$, $`Q=4(2r+3)Q_1`$. If $`b\in W^*\cap H`$, the bound just proved gives $`-w^\top b\le 4(2r+3)g(w)`$ for every normal, so $`Q-b\subseteq P`$. Conversely the pure contacts imply $`T\subseteq W^*`$. The known zero winner gives $`a_x\in W^*`$ for every direct word. Each coefficient has magnitude at most $`1+2/(r-1)+1/c\le4`$ by the word formula. This proves the box assertion.

## 3. Lift cost and robustness

Take $r$ test labels and a disjoint pad of $r$ more labels. For $`B,V\subseteq[r]`$ use the pure mask on $B$ padded to size $r$, and the mode $01$ word selecting $V$. Their pairing is

```math
               G_{BV}=(|B\cap V|-1)(|B\cap V|-2)/2 .
```

For any polyhedron between the word slopes and $`W^*`$, duality on a lift of size $h$ at each such mask and fixed preimages of the words give $`\mathrm{rank}_+G\le h+1`$, with one constant. Each positive rectangle avoids all single hits, hence covers at most $`2^r`$ disjoint pairs by the [last-bit proof](conditional.md#3-proof-by-allowing-the-step-length-to-vary). There are $`3^r`$ disjoint pairs. This proof uses no external estimate.

For the enlarged body every pure pairing is at least $`-1/2`$, since each pure price has $c$ ones. The same duality argument applies to $`G+\tfrac12\mathbf1\mathbf1^\top`$. Restrict both test subsets to size $`l=\lfloor r/4\rfloor`$ on $`4l-1`$ test labels. On zero and one hits the entries are respectively $`3/2`$ and $`1/2`$, so every product is bounded by $`3/2`$ on these two layers. Apply [Braun, Fiorini, Pokutta and Steurer, v3, Lemma 4 (5)](https://arxiv.org/pdf/1204.0957v3#page=10) with parameter $`1/2`$ to each product, extending the functions by zero off the layer of $l$-sets. On summing, $`(1/2)(3/2)-1/2=1/4`$ is bounded by $`(h+1)(3/2)2^{-\Omega(l)}`$. This proves the stated robustness. All lift bounds permit free equations and unbounded fibers.

## 4. What is being charged

On the pure contacts the pair gives a joint table at cost $`O(d)`$. For each negative vertex $q$ and word take a preimage of $`q-a_x`$ in the positive lift. Pair the slacks with any support certificate at the pure row. This pays $`w^\top a_x+h_Q(w)-w^\top q`$ including all ties, zeros and losing columns. Only the **common** translation body costs exponentially much. A nontrivial blend already has positive gap in (1), so this pair gives no conclusion on whole-simplex admissibility or the full indicator price.

For comparison, [Althoff, v3, Theorem 3](https://arxiv.org/pdf/1512.02794v3#page=8) describes the exact halfspaces using the minuend normals and adjusted offsets. [Vinod, Weiss and Di Cairano, v2, Theorem 1](https://arxiv.org/pdf/2403.13730v2#page=7) gives an inner approximation with a constrained zonotope under symmetry conditions. Here the lower bound quantifies over all lifted polyhedra with the indicated inclusions, even ones lacking zonotopal structure. The distinction from a separate [direction cover](../om-switch-outer/menu.md) is that $T$ is intrinsic to two explicit bodies. Same [comparison pin](incidence.md#scope-and-comparison) and fixed-order scope. No priority or independent verdict is claimed.
