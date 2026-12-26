# Comparing a small planted clique with independent edge additions

This is a variant of the classical Razborov approximation argument. We need a bound uniform in the existing graph, with two vertices already selected, and a comparison in both directions. The circuit has **unrestricted depth**.

## Parameters and comparison

For an integer $`A\ge1`$ fixed before taking the limit, use

```math
\ell=4(A+8),\quad a=\frac{1}{16\ell},\quad
\lambda=\frac{a}{4(\ell+2)^2},\quad
\beta=\frac{\lambda}{16},\quad \delta=V^{-\lambda}. \qquad (1)
```

Take $`b=\lfloor V/4\rfloor`$ pool vertices. Fix an edge $e$ and call its endpoints the anchors. Remove the coordinate $e$ throughout the comparison. For a set $S$ of $v$ vertices containing both anchors let $`K(S)`$ consist of the pairs inside $S$ other than $e$. Choose $S$ uniformly among such sets, with $`2\le v\le V^\beta`$. Let $Z$ consist of independent edges of bias $`\delta`$ on the coordinates other than $e$.

For every positive binary circuit $C$ on these coordinates of size at most $`V^A`$ and every fixed background $x$,

```math
\begin{aligned}
\mathbb E_S C(x\cup K(S)) &\le \mathbb E_Z C(x\cup Z)+V^{-1/2},\\[0pt]
\mathbb E_S C(x\setminus K(S)) &\ge \mathbb E_Z C(x\setminus Z)-V^{-1/2}.
\end{aligned} \qquad (2)
```

The estimate is eventual uniformly in the circuit, anchors and background. The second line follows from the first for the positive dual $`1-C(1-\cdot)`$, obtained by interchanging AND and OR and complementing constants. For the first, hardwire the existing ones into the circuit, reducing to the empty background. Neither operation increases binary gate count. In particular the choice of $x$ can be made before the circuit is selected, provided $S$ and $Z$ are fresh.

## Approximation on the two tests

For a subset $B$ of nonanchor vertices, let $`P_B`$ require all edges among $B$ and all edges from $B$ to **both** anchors. Thus $`P_\varnothing=1`$ and on a pure input $`K(S)`$ we have $`P_B=1`$ exactly when $`B\subseteq S`$. The latter remains true for a singleton. Edge $e$ has no part in any term.

Approximate each gate by an OR of such terms with at most $`\ell`$ vertices apiece. Maintain no repetitions. Put $`r=\lceil V^a\rceil`$. Compress any family of $r$ distinct sets of one cardinality with common pairwise intersection $D$ by replacing those sets with $D$. Iterate until none remain. For each cardinality $`i\ge1`$, at most $`i!(r-1)^i`$ sets then remain by the ordinary sunflower lemma. Indeed a maximal disjoint family has size at most $`r-1`$ and its union meets every set. For each vertex of the union, delete that vertex from the sets containing it and apply induction to the resulting $`(i-1)`$-sets. The base size for zero is one. Thus a final family has at most

```math
B_0=\sum_{i=0}^{\ell}i!(r-1)^i\le V^{1/10}
```

terms eventually, since $`a\ell=1/16`$.

Use the empty family for zero and the empty term for one. Each input edge is represented by the term of its nonanchor endpoints. This agrees on pure inputs and can only decrease the answer on other graphs. Process gates in circuit order.

* For OR concatenate the child families.
* For AND use the unions of pairs of child sets, dropping those of size above $`\ell`$. Before dropping, the union operation realizes the conjunction exactly on pure inputs. On other graphs it can only decrease the answer, since the union imposes all cross-edges too.
* Compress after each gate. Each replacement only increases its Boolean value and reduces the number of sets. There are at most $`2(B_0+1)^2`$ replacements at a gate.

On the pure test the only local losses come from dropping large sets. The probability of containing any fixed set of at least $`\ell+1`$ nonanchors is at most $`((v-2)/(b-2))^{\ell+1}`$. A union bound over pairs and gates gives

```math
\Pr_S(C=1,\ \widehat C=0)
\le V^A B_0^2\left(\frac{v-2}{b-2}\right)^{\ell+1}\le V^{-2},
```

where $`\widehat C`$ is the final approximant. On the independent test any local excess comes from compression. Given the edges of $`P_D`$, the additional edge requirements of the $r$ terms are disjoint across petals, even for edges incident with the anchors. Each requires at most $`(\ell+2)^2`$ additional edges. Thus the probability of a spurious acceptance in this replacement is at most

```math
(1-\delta^{(\ell+2)^2})^r
\le \exp(-V^{3a/4}).
```

Even after $`2V^A(B_0+1)^2`$ replacements the probability is below $`V^{-2}`$ eventually. Both error bounds propagate through a DAG by induction in gate order on the event that none of the indicated local errors occur. There is no factor counting circuit paths.

If the final family contains the empty term, the independent test is accepted by the circuit with probability at least $`1-V^{-2}`$. Otherwise the probability of pure acceptance by the circuit is at most $`V^{-2}+B_0(v-2)/(b-2)`$. This proves (2).

## Comparison and checks

[Rossman, Theorem 1.4](https://www.math.toronto.edu/rossman/monokclq.pdf#page=3) compares high acceptance on pure fixed-size cliques with high acceptance on a random graph. [Cavalar, Kumar and Rossman v2, Section 3](https://arxiv.org/pdf/2012.03883v2#page=14) develop the clique-sunflower and approximation method for stronger parameter ranges. We need only the elementary compression above, with a small power determined by the fixed size exponent. The important uses here are conditioning on an arbitrary background, retaining two specified vertices and then applying the dual. No priority claim is made for the approximation method.

[Anchor.lean](Anchor.lean) checks exactness on pure inputs, one-sided containment, common edges of petals, the merge identity and the final probability dichotomy. All five axiom reports lie within propext, Classical.choice and Quot.sound under Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero and warnings as errors. [anchor.py](anchor.py) checks 256 pure containments, 4,096 merges and 108 exact petal probabilities on four nonanchor vertices. The full induction on gates, independence, parameters and probability bounds are hand proofs.
