# A limit on choosing prefix cones by comparison signs

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · author obstruction for one approach to the [fixed outer question](gates.md). Use [the common-winner model](menu.md#model-and-first-adverse-tests) and [the residual comparison premise](prefixes.md#1-what-must-be-certified-on-a-prefix) at `e9ff5e8c031554319fbde7f3814c1784cfe371fa`. The obstruction itself uses only boundedly many data fields at each fixed size, the integer identity, contraction and termination specified below. The use of those properties at contacts with the supplied $H$ is conditional on V4.

## 1. The restricted proof method

Take $`b_x=L a_x`$, $`L=r(r-1)`$, $`\|b_x\|_1\le H_0`$ and $`C=16H_0+2`$. Give a true mixture $w$ any one of finitely many successful residual chains, allowing its choice to vary arbitrarily. Require

```math
 R_0=w,\quad A_j=\|R_{j-1}\|_\infty,\quad R_j=q_j R_{j-1}-A_jv_j,
 \qquad C\|R_j\|_\infty\le A_j ,
```

with positive integer $`q_j`$ and integer vectors $`v_j`$. Chain labels specify the integers. The chain terminates at zero. Call a prefix live when its last incoming scale is positive.

Allow a fresh list of polyhedra $R$ in pair space at each live prefix $j$. Allow polynomially many systems, copy indices, lengths and alternatives at this prefix. The list may depend on a subdivision as in [the comparison result](walls.md), with this rule for reading signs. For an integer form $f$ of one-norm less than $C$, use the first nonzero sign among $`f(v_1),\ldots,f(v_j)`$, or zero if they all vanish. Take the subdivisions in parallel over all prefixes and system indices, including every candidate copy and length. Bound the **combined** list of comparisons per stage and part by $`r^a`$ and the number of stages by $h$ as there. The list of polyhedra at $j$ uses only the first-nonzero signs evaluated on the entire prefix of length $j$ and its system indices. It cannot use the times at which these signs became nonzero. In particular later signs read at longer prefixes, or the values of arbitrary individual digits, cannot choose it. Width and precision **inside** a polyhedron are unrestricted. Require throughout each $R$ that

```math
                           b_x^\top y\ge-1
                  \qquad(y\in R,\ \text{every word }x).             \qquad (1)
```

A successful certificate has at each live prefix some $R$ in its allowed list with

```math
 y\in R,\qquad
       \left\|y-v_j-\sum_{i\lt j}t_i v_i\right\|_\infty\le1/C .       \qquad (2)
```

Allow arbitrary real $`t_i`$, even signed. Equation (1) deliberately allows more error than needed for the positive proof. The claim below is a necessary cost even for this relaxation.

**Obstruction.** To accept every mixture, some list must have summed lift cost plus list length $`2^{\Omega(m)}`$, where $`m\ge r/(8b)^h`$ and $`b=4a+8`$ as in [section 1](walls.md#1-statement). This includes a cost $`2^{\Omega(r)}`$ at any fixed stage count and $`2^{\Omega(r^{7/8})}`$ for all $`h\le c\log_2 r`$ there. All bounds allow entirely new lifted variables, unbounded fibers and free equations. One may sum the costs over the polynomially many prefix and system indices for the same final sign pattern without changing the conclusion.

In particular, adding polynomially many [moving-core cones](hidden.md) chosen by polynomially many prefix orders, even with the small remainder and arbitrary earlier corrections, cannot extend that argument to every open winner. Indeed the comparisons there become integer after multiplication by $r-1$ and have one-norm below $C$ at large sizes. All the cones used together with the remainder in (1) of that proof form one eligible $R$ for each fixed set of signs. The [unconditional split by one threshold](cone.md#3-paying-for-the-label-split) uses the first digit alone, which can give zero before the true first nonzero sign. The present claim applies directly to **prefix orders**. It places no restriction on a system making arbitrary additional use of the earlier digits.

To see why acceptance is necessary for this use, suppose a hull of the [prefix systems](cone.md#1-a-cone-of-valid-signs-can-be-used-at-every-residual-scale) contains all open winners. It has the full support of $H$ at every actual mixture. At a maximizing point some nonempty piece attains that support. The endpoint, guard and terminal zero constraints at that contact force a live chain satisfying the displayed identity through termination. This implication holds even if the piece has extra tied preimages. The proof only uses (2) there.

## 2. A short rational background

Use [the common background and small perturbations (1)–(2)](walls.md) on the full comparison families. The signs there refer to the true linear readings. In choosing the subdivision for that argument run each system's comparison choices on those signs, in parallel, one complete pattern per system. It will suffice that the signs read at **one particular live prefix** agree with this calculation. For the finite family of masks $`x_I`$ set

```math
                w_I(\delta)=(1-\delta)w_0+\delta x_I .
```

Fix $I$ and take arbitrarily small positive $`\delta`$. If all these rows are accepted, pass to a sequence decreasing to zero with the same integer chain, copy and system index. Finiteness at this size suffices. For these fixed integers the residuals and incoming scales are continuous, so the weak inequalities and termination hold at $`w_0`$ too. Let $p$ be the first index with $`R_p(w_0)=0`$. It may depend on $I$ and the chosen chain.

Every residual and scale there is on the grid of denominator $N$ of [the background](walls.md#3-successive-restrictions-and-rational-size), since norms pick an absolute coordinate. Thus

```math
      1/N\le A_p(w_0)\le C^{1-p},\qquad
               p\le1+(a+6)h,\qquad 2^p\le2r^{1/8}.                 \qquad (3)
```

For any integer form $f$ with one-norm below $C$ vanishing at $`w_0`$, every $`f(v_i)`$ through $p$ vanishes. Indeed if the incoming value is zero, then $`A_i|f(v_i)|=|f(R_i)|\lt A_i`$. Conversely if all these digit values are zero then termination gives $`f(w_0)=0`$. At a first nonzero digit its sign gives the true sign by the same strict residual estimate.

For $`f(w_0)\ne0`$, the sign is therefore fixed by prefix $p$. For $`f(w_0)=0`$ among the comparisons encountered, [the sign property (1)](walls.md#1-statement) gives $`f(w_I(\delta))=0`$ as well. Then all its live digits vanish on these rows. By induction over comparison stages, at any subsequent live prefix the prescribed signs for that prefix's system are exactly those on the common background. No claim about earlier transient signs is used. Every $`b_W`$ for the selected words also vanishes on the first $p$ digits, by tightness.

## 3. The first additional live prefix

Write $`P_j=\prod_{i\le j}q_i`$. For fixed data through $p$ we have $`\|v_i\|_\infty\le q_i`$ by the weak inequality at a live scale and integrality. A residual step expands distances in infinity norm by at most $`2q_i`$. The change of the incoming norm is bounded by the change of its input. Hence

```math
                  A_{p+1}(w_I(\delta))\le 2^p P_p\delta.             \qquad (4)
```

This scale is positive. For the empty index $W$ the spike has no hits, so the pairing of its integer word with $`R_p(w_I(\delta))`$ is $`P_p\delta L\gt0`$. Thus an additional live step $`j=p+1`$ is compulsory.

Take any successful $y$ in (2) there. All earlier terms vanish against each selected word, including when their coefficients are signed and unbounded. Unrolling at that step gives, with $`A_j=A_j(w_I(\delta))`$,

```math
 \left| b_W^\top y-\sigma_I\, g(|I\cap W|)\right|
             \le 2H_0/C,\qquad
       \sigma_I=\frac{P_j\delta L}{A_j}\ge\frac L{2^p}.             \qquad (5)
```

One error is the residual divided by the incoming scale, the other is (2). The lower estimate uses (4). Only this one additional prefix is needed, even if there are many later live digits.

## 4. Charging the common signs

For each $I$ take one such witness and form the matrix

```math
                      T_{IW}=(1+b_W^\top y_I)/\sigma_I .
```

It is nonnegative by (1). Every entry differs from the subset loss by at most $`(1+2H_0/C)2^p/L=o(1)`$ uniformly by (3). Its nonnegative rank is at most the sum over available polyhedra at these common signs of their lift costs plus one per polyhedron. For each nonempty polyhedron take a fixed preimage of each assigned row. Each valid inequality is a nonnegative combination of the lift inequalities plus a nonnegative constant, by duality. The row scales are positive. Extend the row factors by zero off their own row group. This works even for an unbounded image.

For sufficiently large $m$ restrict to $`l=\lfloor(m+1)/4\rfloor`$ element sets in $4l-1$ positions on both sides. On disjoint pairs $T$ is at least $7/8$, and at one hit at most $1/8$. All entries are bounded by $`O(m^2)`$. Apply [Braun, Fiorini, Pokutta and Steurer, v3, Lemma 4](https://arxiv.org/pdf/1204.0957v3#page=10) with $`\epsilon=1/2`$ to each nonnegative product of a factorization, as in [the direction obstruction](menu.md#charging-the-common-lift). Each product is bounded by the table. Summing yields

```math
 \frac5{16}\le \frac12\mathbb E[T\mid0]-\mathbb E[T\mid1]
     \le \mathrm{rank}_+(T)\,O(m^2)\,2^{-l/(64\ln2)+O(\log l)} .
```

This proves the claimed bound.

## Verification and remaining implication

[Exact checks](walls.py) use two copies per side and two to four bits. They verify tightness on 14,644 masks, connectivity of the exchanges for 67 pairs of labels, 8,575 group-count inequalities, and 336 entries and residual computations for perturbations of tight averages. The fixtures have a common maximizing pair and use explicit two-step chains. They do not implement the supplied preprint. [Lean](Walls.lean) checks scalar exchange, integer preservation, grid, distance, vanishing, rescaling and corruption-gap steps. The seven trust-zero reports used only `propext`, `Classical.choice` and `Quot.sound`. The combinatorics, geometry, limiting chains, list accounting and external lemma remain hand arguments. The [previous academic checks](checks.md#related-work) apply. Semantic comparison again pointed to [DENSE's restriction](../om-dense-triples/walls.md) and the historical index reported staleness. Neither independent verification nor priority is claimed.

[DUAL's obstruction](../om-dual-losers/prefix.md) allows the full values of many rounds but withholds a suffix on the **other** body assignment. Here every round is available, and the restriction is the particular use of comparisons to choose the polyhedra in (2). [CHECK](../om-check-clearance/review.md) treats [the earlier full-list upper](all.md) under its stated premises. A new intermediate lift may avoid (2) entirely, use the magnitudes or transient signs, or retain winners without any such local certificates. A bound on [the unrestricted gate choice problem](gates.md#1-exact-cost-on-gate-choices) is still missing.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer
python3 -B "$d/walls.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Walls.lean")
```
