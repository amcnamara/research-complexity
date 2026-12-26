# Charging the trees using sparse probes

Use the [exact K3 face, score, prefix and wrapper](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/result.md#family-pins-and-cost). Let $`s=\lceil k/2\rceil`$. Permit **arbitrary** jointly polynomial positive data, including every tree position, and keep the same outside cost. The following sufficient condition will replace the whole-word assumption. It is tested before fixing any source. All statements about an isolated input set only one word nonzero.

## A sufficient condition on the tree data

Choose a fixed $`0\lt\lambda\lt1`$ and a fixed finite $`C_0`$. Apart from $`o(D)`$ exceptional physical leaves, each leaf $l$ has one of these two forms.

* Its answer and threshold score on every isolation are their base values at the all-zero input. This includes any constant word.
* Its base score is zero. Give it at most one designated source, with arbitrary positive processing on that isolation. For each other source $i$ give nonnegative weights $`w_{lix}`$ on its positions satisfying

```math
\sum_x w_{lix}\le (1-\lambda)m,\qquad
\sum_{x\in y} w_{lix}\le (1-\lambda/4)s
\quad\Longrightarrow\quad
|\pi_l(0_{-i},y)|\lt s . \qquad (6)
```

The second condition is required for all $y$. Here $`\pi_l`$ is the actual physical word and the first inequality is unconditional. Require $`\sum_{l,i,x}w_{lix}\le C_0 Dm`$ over these rows. No model of a paid threshold gate is being introduced. The weights are only upper bounds used in the proof. In particular the circuit need never test whether (6) applies. There is no restriction on joint activations beyond positivity and the original cost.

For projections with repetitions, let $`a_l`$ be the number of fixed ones and $`v_{lix}`$ the multiplicity of one input position. For any fixed $`\delta\in(0,1/2)`$ a nonconstant leaf with $`a_l\le(1/2-\delta)s`$ satisfies (6) after designating a word supplying more than $`m/2`$ slots if there is one. Use

```math
w_{lix}=\frac{v_{lix}}{1-a_l/s},
\qquad \lambda=1-\frac1{1+2\delta}.
```

Indeed $`\sum_x v_{lix}\le m/2`$ off the designation, and a weighted sum below $s$ prevents the threshold. All rows together have weight at most $`8Dm`$. This covers **every assignment by repeated projections and zeros**, including unrestricted mixing, with any additional constant leaves. It also permits the stated fixed ones in variable leaves. The test extends to positive gates wherever the same bound works. For example, replace projected slots by conjunctions or disjunctions of a fixed bounded number of positions, charging all listed positions for an upper bound and retaining the row and total limits. A gate requiring two distinct sources vanishes on every isolation and needs no weight. There can be arbitrary positive circuits on designated isolations with base score zero.

## Separating exceptional leaves

Fix an integer $`h_0\ge1`$ independent of $n$. Partition each of the two trees into full subtrees of height $`h_0`$ from the bottom, with $`2^{h_0}`$ bottoms per subtree. The upper part contains

```math
L=2(D/2^{h_0}-1)
```

majority nodes and the same number of fresh physical leaves. Call the bottom subtrees containing any exceptional leaf dirty. Together they have at most $`(2^{h_0+1}-1)o(D)=o(D)`$ leaves at this fixed height. Treat **all** $m$ input positions of each dirty leaf and every fresh leaf of the upper part as further positive output bits to preserve on a negative. Their count is at most $`(L+o(D))m`$. These are actual wires that can be computed by arbitrary shared circuits. We will not require these leaves to freeze.

On a clean subtree, for an isolated source $i$ build an upper test. For leaves designating $i$ use their true **threshold scores**. At other leaves use the constant base answer. Keep the actual internal majorities. This test agrees at zero with the actual base answer. It dominates the actual subtree on any isolated word satisfying all its rows (6), since undesignated variable leaves have answer zero there. It has polynomial positive size, as the true thresholds can be implemented by unary tables on the original positive data. The test does not have to dominate elsewhere.

Write $`L_i(y)`$ for the OR of all these tests at clean subtree roots of base answer zero. Let $`I_0`$ consist of the $i$ for which some losing $`y_i`$ has $`L_i(y_i)=1`$, fixing one such word per index. No row condition is needed on the $`y_i`$. For every other index $`L_i\le h`$ on its **entire** isolated cube by definition. Here $h$ denotes the seed.

## A lower bound on the score on losing installations

Write $`S_0`$ for the sum of the two full base scores. Install $`y_i`$ for any subset $`J\subseteq I_0`$, with the remaining sources zero. Then

```math
S\ge S_0+|J|-L . \qquad (7)
```

For a clean subtree count at each node the sources from $J$ causing an isolated test rise at that node. The leaf count is at most one because only the designated source can affect the test there. The actual score increment dominates this count, by persistence of its threshold on the joint installation. At an internal node a test rise requires a child rise. If the base child scores sum to a positive number, all score increments pass through the subtraction. If the sum is zero, all base answers are false, so each of $t$ rising sources needs at least two child rises. For $`t\gt0`$ the resulting score increase is at least $`2t-1\ge t`$. Monotonicity suffices for zero count. This is [the earlier local charge](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/tree.md#how-many-words-can-use-the-trees), applied only to the surrogate tests. It does not use domination on the losing installations. Summing gives at least $`|J|`$ units at clean roots. Dirty roots cannot decrease. Each upper majority can lose at most one unit of increment, which proves (7).

## An upper bound on the number charged

For correct recovery write $`f=|I_0|`$. We claim

```math
f\le D/2+2L+2U+o(D),\qquad U=\lceil\sqrt D\rceil . \qquad (8)
```

It suffices to consider $`f\gt D/2`$. Choose $`i\in I_0`$ with $`O(1)`$ designations in clean subtrees and total row weight $`O(m)`$, by averaging the sum of the designation count and its weight sum divided by $m$. Put source word $y$ on isolation in a low installation. Put the same variable $y$ together with the chosen losing words on $`I_0\setminus\{i\}`$ in a high installation. The two inputs are ordered and both targets are $`h(y)`$ for all $y$.

On the symmetric image in [the sampling estimate](sparse.md#one-weighted-word), with probability bounded below the evaluations are distinct and all rows satisfy (6). Indeed all but $`o(m)`$ possible first values are eligible for (2). On these samples only designated clean leaves can raise their scores, and the upper and dirty leaves together can add at most $`L+o(D)`$. A node's score increment is bounded by the sum of child increments. On the high installation (7) holds for every $y$ by monotonicity. Hence, writing $`Q=\binom w2`$ and $`W=QS+U|Z|`$ with graph $Z$,

```math
W_{\rm low}\le Q(S_0+L+U+o(D)),\qquad
W_{\rm high}\ge Q(S_0+f-1-L).
```

The low bound need only hold on the indicated positive-probability event. If (8) fails by a fixed fraction of $D$, these ranges are separated by at least $`P_0=Q(D/2+U)`$ for large lengths on that subsequence. Thus one common cut $`d\in\{1,2,3\}`$ of the legal input transcript $`V=\lfloor W/P_0\rfloor`$ has $`V_{\rm low}\lt d\le V_{\rm high}`$ there.

Replace the wrapped response by the positive test $`[2z+z'\ge4-d]`$ of the two actual proposed bits, an AND, wire or OR. Below the cut this dominates the response and at or above the cut it is dominated by the response, by [the proposal comparison](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/tree.md#what-the-reply-permits). The positive decoder with this substitution on the low installation therefore accepts the indicated positive samples. It rejects **every** losing $y$, since it rejects at the high installation and the modified expression is positive. This would be a polynomial positive function below $h$ accepting a constant fraction of the symmetric images.

That is impossible by [the multiplicative estimate (1)](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/density.md#an-estimate-with-a-multiplicative-constant). Its proof applies unchanged to the unconditioned symmetric image. A prescribed $t$-set has inclusion probability at most $`(s/m)^t`$ for $`t\le\lceil c/2\rceil`$ and we take the closure width parameter small enough that $`2a\le\lceil c/2\rceil-1`$. The product mask accepts $h$ with probability $`o(1)`$ at a sufficiently small fixed density. This proves (8), with no bound needed on an arbitrary low installation outside the sparse event.

## The remaining probes

Pin $`I_0`$ to zero. For any remaining $i$, $`L_i\le h`$ is cheap and positive, hence on an isolated selected support $`P_i\subseteq R'_p\cup Y'`$ in [the sparse experiment](sparse.md#combining-with-deletions-paid-for-by-a-reserve), the probability $`L_i(P_i)=1`$ is $`o(1)`$ uniformly. Apply the same estimate after fixing $`R'_p`$ and compare with an independent mask of density $p$, using $`m^c(2p)^s=o(1)`$. This is an unconditional probability bound.

Thus on a probe obeying the row caps, apart from this error, every clean root has its **base answer**. At the later negative those base answers can only be higher. If the extra output bits from dirty and upper leaves are preserved from the positive to the negative, the actual two tree answers are therefore preserved in that direction. They may both vary on negatives. This is the only tree implication needed.
