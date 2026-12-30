# Why a dependent backward row need not permit deletion

**Two adverse cases, signed scalar support.** One is a local failure under affine substitution. The other compares *optima* over all redesigns of a tractable binary family. It separates small joint correction rank from small physical gate count, even when every execution through zero is included.

## 1. A zero row that cannot be bypassed in place

On a line compute $`u=[x]_+`$ first. Return

```math
[-x]_+ + [x/3-u]_+ + [2x/3-u]_+ .
```

The last two gaps are strictly negative on both open rays. The output is the support of $`[-1,0]`$ and the passed coefficient at the first gate is identically zero on all open executions. Replacing just that first gate by an affine input $ax+c$ would require $`ax+c\ge\max(x/3,2x/3)`$ everywhere. The slopes required on the two rays are incompatible. Of course one may remove both guards and the controller together. The example only addresses a local rule.

## 2. Binary cubes with two selector indices

Take $s\ge2$ choices of row and of column, and $t\ge1$ bits. For each $i,j$ and $`x\in\{0,1\}^t`$ include the word

```math
(E,U,V)=(e_i e_j^\top,\ e_i x^\top,\ e_j x^\top).
```

Let $P$ be their convex hull. Each is a vertex by the unit box. Use a binary chart omitting $`E_{ss}`$ and $`V_{sk}`$ for each bit $k$, by $`\sum E_{ij}=1`$ and equality of the column sums of $U,V$. Its dimension is

```math
D=s^2-1+(2s-1)t .
```

Indeed a price constant on every word has constant pair entries, and varying one bit at each pair forces all row and column readings for that bit to agree, with the minus convention below. This proves there are no further equations.

For $t=1$, flipping the sign of the column coordinates identifies the configuration with the Lawrence lifting of the oriented incidence matrix of the complete bipartite graph. See [Santos and Sturmfels, v2, pp. 1 and 5](https://arxiv.org/pdf/math/0202104#page=5), [journal](https://doi.org/10.1515/advg.2003.012), for this construction and the cocircuit facet count attributed there to Björner et al. For several bits the same selector pair is retained while choices of bits are independent. The elementary face calculation below uses no general classification. The scalar comparison builds on the [union of cubes control](../permutation-masks/local.md) at `afd67fedbbd6468ca39437bf49dc89e11bb2c117`.

At prices $`(A,L,-R)`$ the support is

```math
B_{ij}=A_{ij}+\sum_k [L_{ik}-R_{jk}]_+,\qquad h=\max_{i,j}B_{ij} .                  \qquad (1)
```

This costs $`ts^2+s^2-1`$ physical comparisons. Set deleted prices to zero on the chart. Conversely arbitrary ambient prices restrict to chart prices plus a constant. All inputs are real and all faces are retained.

## 3. The cost after redesign

For every $`2\le q\le s`$ the number of faces of codimension $`c=(q-1)t`$ is at least

```math
q^{2(s-q)t}.                                                                \qquad (2)
```

For each bit assign the $s$ rows and $s$ columns to $q$ ordered levels so that each level contains at least one of each kind. Set both types of readings equal to their levels. Choose pair prices so all $`B_{ij}`$ agree. At each pair a bit can take both values exactly for equality, and otherwise is fixed by the strict comparison. Thus the face gives back every level assignment. For each bit the equalities form $q$ connected complete bipartite blocks. The cross-block signs recover their order. Even assigning the first $q$ members of each kind to prescribed different levels gives (2).

Any price constant on this face must have the corresponding equalities within blocks from varying the tied bits. Conversely after choosing any common reading per block one can adjust the pair prices to be constant on all the designated vertices, since any bit still free there has zero price difference. The pair prices are then determined up to one additive constant. Modulo the ambient equations there are precisely $q-1$ degrees of freedom per bit, proving the codimension. With just one bit using two levels and every other bit tied, choosing the nonempty proper low groups on both sides gives at least $`t(2^s-2)^2`$ distinct facets.

Apply [the joint face bound (1)](joint.md#1-face-bound-from-all-incident-executions) at `276901fd1ba97248bca4a3ee77a43f2ca5226cac`. If $G$ is the number of maxima and $r$ the optimal all-execution correction rank of the graph,

```math
q^{2(s-q)t}\le\sum_{l=1}^{(q-1)t+r}2^l\binom Gl\le 3^G,\qquad
r=0\ \Longrightarrow\ G\ge t(2^s-2)^2/2 .                                \qquad (3)
```

In particular take $`q=\lfloor s/\log s\rfloor`$ as $`s\to\infty`$. For $`t\ge s`$, every graph costs $`\Omega(D\log s)`$. For $`t/s\to\infty`$ the logarithm of the left side is $`(1-o(1))D\log s`$. Here are two rank consequences in this latter regime.

* At $`G=O(ts^2)`$, including minimum size, $`r\ge(1-o(1))D`$. If $`r\le(1-\epsilon)D`$ infinitely often, the sum has log at most $`(1-\epsilon+o(1))D\log s`$ by bounding it by the binomial sum over $2G$ labels through $`(1-\epsilon)D+o(D)`$. This contradicts (3).
* At $`G=O(D\log s)`$, $`r=\Omega(D\log s)`$ if such a graph exists. For $`r=o(D\log s)`$ along a subsequence the sum has log $`o(D\log s)`$ by the binomial tail bound as in [the joint count](joint.md#3-consequences-at-the-original-prices).

## 4. A matching price for rank zero

There is a graph of size $`O(t4^s)`$ with $r=0$. We give the full construction to ensure the rank is taken over all genuine open executions. It uses the multiplier masking in [the readout](readout.md#3-give-the-switches-zero-input-on-purpose).

For each bit $k$ and each nonempty proper subset $S$ of the disjoint union of row and column labels let $I,J$ denote its row and column parts. Define a slack

```math
F_{kS}=\sum_{i\in I,j\notin J}E_{ij}-\sum_{i\in I}U_{ik}+\sum_{j\in J}V_{jk}.
```

At the word $(i,j,x)$ this is $`1-x_k`$ when just the row belongs, $`x_k`$ when just the column belongs, zero otherwise. Also use the slacks $`E_{ij}`$. For that bit write $w$ for the list of the $2s$ readings in $L,R$, both with their displayed positive convention. Use multipliers

```math
\lambda_{kS}=\left[\min_{a\in S}w_a-\max_{a\notin S}w_a\right]_+,\qquad \mu_{ij}=h-B_{ij}.
```

The first multiplier is the length of levels at which the strict upper set is $S$ between the smallest and largest readings. Endpoint conventions do not affect these lengths. Hence the sum over subsets containing a given label is its reading minus the minimum. The sum over those containing row $i$ and excluding column $j$ is $`[L_{ik}-R_{jk}]_+`$. Summing at each word gives

```math
h-\langle (A,L,-R),(E,U,V)\rangle=\sum_{ij}\mu_{ij}E_{ij}+\sum_{k,S}\lambda_{kS}F_{kS}.                       \qquad (4)
```

Since the words affinely span the chart, (4) holds as an affine identity there. All subset minima and maxima can be computed once per subset per bit by removing a prescribed element and combining with its reading. This costs $`O(t4^s)`$ maxima.

For strict tags put $`d_{ijk}=L_{ik}-R_{jk}`$ and form

```math
\eta_{ij}=\left[\min\left(B_{ij}-\max_{(a,c)\ne(i,j)}B_{ac},\ \min_k |d_{ijk}|\right)\right]_+,\qquad \tau=\sum_{ij}\eta_{ij}.
```

At a unique winning vertex $v$, exactly its pair has positive margin. Form $`\widehat E=\eta`$ and use the row and column sums of $`\min(\eta_{ij},[d_{ijk}]_+)`$ for $`\widehat U,\widehat V`$. In the chart this is $`\hat v=\tau v`$ on that dense open set. All operations are affine and binary maxima, with $`O(ts^2)`$ extra comparisons by prefix and suffix maxima for the excluded pairs. For each slack $`F_l(v)=b_l+n_l\cdot v`$ use $`p_l=\tau b_l+n_l\cdot\hat v`$. Thus $`p_l\gt0`$ exactly for a positive winner slack.

Denote the multipliers of (4) collectively by $`m_l`$ and the chart price by $y$. Form

```math
M_l=[m_l-p_l]_+,\qquad u=y+\sum_l n_l M_l,\qquad g_i=2\hat v_i-\tau
```

with $i$ now a chart coordinate. Return

```math
\sum_l b_l M_l+\sum_{i=1}^D\big([u_i+g_i]_+-[g_i]_+\big).
```

On the dense set we have $`M_l=m_l`$ by complementarity, and $u=0$ by (4), so the result is $h$. The value extends everywhere. In any open execution choose a point in the dense set. Each strict switch passes $`v_i,-v_i`$, giving zero to its shared sign control. Its input coefficient is $`v_i`$. Thus the incoming coefficient to the mask is $`F_l(v)`$. When positive the mask is strictly off, and when zero it passes zero at any tie. Every helper receives zero, independently of persistent choices. The entire passed vector is linear in $v$. By [the fixed graph formula](readout.md#1-which-choices-count) this is rank zero.

Combined with (3), the **minimum** gate budget at rank zero is $`\Theta(t4^s)`$. The construction uses at most $`O(ts^2 4^s)`$ wires by direct summation, comparison depth $`O(s+\log t)`$ and small integer coefficients. With $`s=\lfloor\log_2 t\rfloor`$ the rank-zero graph has polynomial size. Its backward affine dimension is exactly $D$ while **every** graph computing this same scalar needs $`\Omega(D\log\log D)`$ gates. Thus even arbitrary redesign cannot universally compress a supplied graph to a constant times its backward dimension. With $t=s^2$ the unrestricted lower bound is $`\Omega(D\log D)`$, but the rank-zero graph then has exponential cost in $s$.

## Checks

[Cubes.lean](Cubes.lean) verifies the affine bypass obstruction, strict inactivity, the two-valued cut slack, its level sum and cancellation of a residual switch. All report `propext`, `Classical.choice` and `Quot.sound`. [cubes.py](cubes.py) imports [readout.py](readout.py). It verifies the dimensions of 88 ordered faces over three tests, checks the cut facets, and tests (4) and the tags on 972 grid prices and forced prices for all 34 vertices of two small examples. The count at general sizes, common section and complexity comparisons are hand proofs.
