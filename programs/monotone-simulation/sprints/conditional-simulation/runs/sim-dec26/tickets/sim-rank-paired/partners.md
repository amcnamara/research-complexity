# Full labelled star pairs with a linear number of partners in total

**Theorem.** Fix constants $`b,d\ge1`$. On $`v`$ vertices write $`n=\binom v2`$, $`h=\lceil v/2\rceil`$ and $`u=v-h`$. Use the [directional model and the scheduled implication](degree.md#which-implication-fails), with the following more general type of test on a restricted set of pairs.

For each test $D$ choose a graph $`G_D`$ of at most $`dv`$ unordered vertex pairs. At each such pair take an arbitrary increasing real function of the **two whole labelled stars** together. The test is an arbitrary increasing Boolean function of these values. One pair may carry any number of contributions summed inside its value. There is no restriction on the degrees in $`G_D`$, and no joint restriction on the union over the polynomial pool. The values, pair sets and aggregation may vary with the test. One arbitrary single-star value per vertex can be included by attaching a partner and ignoring its row, increasing the linear bound by a constant factor. In particular a raw guard uses just one test, by counting its required edges in the stars.

Then $`K=\Omega_{b,d}(n)`$ for a global representation. The impossibility holds through arbitrary omission of whole pairs as in (2), with the new parameters below. The class includes arbitrary weights, threshold cutoffs, intersections and increasing interactions at every listed pair. A small *total* number of partners per test is important. A dense graph of partners can put a different value on every pair.

## A fixed supply of rows

Define

```math
\epsilon=\frac{1}{4096b},\qquad
R=\lceil 2d/\epsilon\rceil,\qquad
k=\lceil \epsilon v/R\rceil,\qquad
\theta=1/256,\qquad
\rho=\min\{\epsilon/6,\theta\epsilon/(8R),1/4096\}.
```

Use a large even constant $m$ depending only on $b,d$, specified below. Put

```math
\begin{aligned}
t&=\lfloor h/8\rfloor,\qquad s_0=\lfloor u/4\rfloor,\qquad
J=\left\lfloor(\lfloor u/2\rfloor-s_0)/m\right\rfloor,\qquad s_r=s_0+rm,\\[0pt]
W_0&=\binom h2+h s_0+2tm+\left\lfloor\frac{\binom u2}{2}\right\rfloor,\qquad
L=4m,\qquad 1\le K\le t(2J-1).
\end{aligned}
\qquad (3)
```

Choose the core $C$ uniformly among $h$-sets. Make it complete. Between outsiders take independent fair edge bits. For each $`a\in C`$ independently order the outsiders by a uniform permutation. Its row at level $r$ contains the other core vertices and the first $`s_r`$ outsiders, denoted together by $`S_{a,r}`$. These choices describe undirected graphs even when the levels differ.

In the maximum graph with all levels $J$, any other $h$-clique would need $j$ outsiders, $`1\le j\le h`$. For a fixed candidate, each of its $`h-j`$ core vertices needs those $j$ outsiders in its top set, of probability at most $`2^{-j}`$ independently. The remaining $`\binom j2`$ edges must also be present. The failure probability is at most $`\sum_{j=1}^h v^{2j}2^{-j(h-1)/2}`$. We will condition on exactly $`\lfloor\binom u2/2\rfloor`$ outside edges **after** proving the estimates. This costs at most $`\binom u2+1`$ by the binomial mode.

Use the [two-group schedule at the pinned revision](https://github.com/amcnamara/research-complexity/blob/870142e1df7268c6eafdf146e6c6f00eb2215fd3/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-stars/blocks.md#alternating-two-groups). Two disjoint groups of $`4t`$ core vertices alternate as active group in blocks of $t$ steps. Group zero starts at level zero, group one half at zero and half at one. The at most seven unused core vertices stay at zero. In block $q$ the active group starts uniformly at $`r=\lceil q/2\rceil`$, the other split evenly between $`\lfloor q/2\rfloor`$ and the next level. Each step advances two fresh active vertices and two remaining lower vertices of the other group, one level each. The rule gives the next starting state. At least $`2t+2`$ active vertices are available before every step, all at level $`r\lt J`$. Their availability may depend arbitrarily on the graph.

## An order that sees a second row

For a test $D$, an available center $a$ and its partner $z$, let $T$ be the current neighbor set at $z$. Freeze $T$. The pair function with first row $S$ and second row $T$ uses the OR of the two copies of the shared edge. Denote this extension by $`f(S,T)`$. It is increasing, agrees on consistent pairs and treats a single edge as a single bit.

Order $`S_{a,r+1}\setminus\{z\}`$ by increasing $`f(S_{a,r+1}\setminus\{e\},T)`$, breaking ties by label. Call a core neighbor $`e\ne z`$ bad for this orientation when

```math
f(S_{a,r+1}\setminus\{e\},T)\lt f(S_{a,r},T).
\qquad (4)
```

Every bad neighbor precedes every member other than $z$ of the last batch $`Z_a=S_{a,r+1}\setminus S_{a,r}`$. Indeed removing one newly added neighbor leaves a superset of the old row. In particular $k$ bad neighbors imply the first $k$ in this order miss $`Z_a`$. The reversed order of the arguments of an original pair function, when needed, is understood. This is [the earlier deletion comparison](https://github.com/amcnamara/research-complexity/blob/870142e1df7268c6eafdf146e6c6f00eb2215fd3/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-stars/rows.md#read-the-batch-backwards) with one more observed star.

**Prefix assertion.** Simultaneously for all these orders in all allowed states, the first $k$ contain at least $`\theta k/2`$ outsiders, except with probability smaller than every inverse polynomial.

To see this, first work with a reference row $`T_0`$ at $z$. For $`z\in C`$ allow any of its levels. Otherwise take its outside neighbors together with its core neighbors if **all** core vertices are at the synchronized level $`\lfloor q/2\rfloor`$. For an outside $z$ the actual row differs from this reference at at most $`7+\lceil(\ln v)^2\rceil`$ places simultaneously for all blocks, except with superpolynomially small failure. Indeed only the seven unused labels and rows whose next two batches touch $z$ can change it. Truncate at $J$ if necessary. Given $C$, the latter count is dominated by a binomial with $h$ trials and success probability $`2m/u`$. For $`l=\lceil(\ln v)^2\rceil`$ the tail is at most $`(2\mathrm e hm/(ul))^l`$. A union bound suffices.

Fix distinct $a,z$, condition on their core statuses with $`a\in C`$, then expose only $`S_{a,r+1}`$ and $`T_0`$. Partition $`S_{a,r+1}\setminus\{z\}`$ according to adjacency to $z$ in $`T_0`$. Within each of the two cells the core labels are uniform conditional on the two counts of core labels there, by invariance under permutations of the remaining labels preserving both exposed rows. The two uniform subsets are conditionally independent by the same product of permutation groups.

Except with exponentially small probability, **each nonempty cell** has outsider fraction at least $`\theta`$. For $`z\in C`$ the neighbor cell includes the intersection of independent outside prefixes of sizes at least $`u/5`$. Their mean overlap is at least $`u/25`$, and the chance of fewer than $`u/50`$ is exponentially small by sampling without replacement. The nonneighbor cell is entirely outside. For outside $z$, the outside labels in the first row except $z$ split by independent fair edge bits, so each cell contains at least $`u/50`$ outsiders with the same probability guarantee. Since $`u/50\ge\theta v`$ eventually, the fraction assertion follows.

Consider any fixed alteration of the reference partner row in at most $`7+l`$ places. This choice specifies the order given the observations, even if some alterations cannot actually occur. If $Y$ counts core labels in its first $k$, then $`\mathbb E[2^Y]\le(2-\theta)^k`$ given the two rows and the good counts. Expand the product of one plus the core indicators, using sampling without replacement within each cell. Thus fewer than $`\theta k/2`$ outsiders has probability at most $`\exp(-(1-\ln 2)\theta k/2)`$. Union over $`\exp(O((\ln v)^3))`$ possible alterations and polynomially many tests, labels, blocks and reference levels. This proves the prefix assertion. The random count of changed rows is used only to justify the family of alterations. It was not conditioned on in estimating any prefix.

## Exposing just the necessary intersections

Call an available center light for $D$ if its degree in $`G_D`$ is at most $R$. We claim that **fewer than $`\epsilon v`$ light available centers** can each have a partner giving at least $k$ bad neighbors in (4), simultaneously at every admissible state and for every test.

Suppose otherwise. Nominate one such partner $`z(a)`$ at each offending center. On those centers join each to its nominee if the latter is also such a center. This graph is three-colorable, since every induced subgraph has at most as many edges as vertices, so a vertex of degree at most two can be removed and colored last. Pick a subset $I$ of size $`l_0=\lfloor\rho v\rfloor`$ in one color. No nominee of $I$ belongs to $I$. The same nominee may serve arbitrarily many members.

Fix a test, block, current level assignment, subset $I$ and nominations. The assignment may be specified by a flag per vertex taking one of at most four values, since all levels at this block belong to $`\{0,\lfloor q/2\rfloor,\lfloor q/2\rfloor+1,\lfloor q/2\rfloor+2\}`$. Consider only $`I\subseteq C`$ at the common lower active level $r$. Reveal

1. the core, all exterior edges, all permutations of core vertices outside $I$, and just the final sets $`S_{a,r+1}`$ at $`a\in I`$,
2. then the intersections $`Z_a\cap W`$ for all $`a\in I`$, where $`W=\{z(a):a\in I\}\setminus C`$.

After the first reveal, each last batch is independently uniform of size $m$ in the $`s_{r+1}`$ outsiders of its final set. After the second, **every nominated partner's current row is known**. Core partners lie outside $I$. For an outside partner in $W$, an edge from $`a\in I`$ is present exactly when the partner is in its final set and outside its last batch. The remaining batch choices off $W$ stay conditionally independent, uniform of their remaining sizes. Revealing all current rows at the outset would invalidate this step.

At the first reveal the probability for each $a$ of an intersection of size at least $`m/2`$ is at most

```math
2^m(16\rho)^{m/2}.
```

Indeed $`s_{r+1}\ge v/16`$ and $`|W|\le\rho v`$. Sum over choices of $`m/2`$ sampled positions. The intersection events are independent across $I$.

After the second reveal, the orders and prefix counts for these nominations are determined. Consider the event that all these prefixes have the required outsider count and all these centers fail. Where a prefix falls short this event is impossible. Otherwise its first $k$ places contain at least $`\theta k/2-|W|\ge\theta k/4`$ outsiders off $W$. For a row with smaller intersection, the probability of missing them is at most

```math
\exp(-\theta km/(8v))\le\exp(-\theta\epsilon m/(8R)).
```

For a large intersection use the bound one. Multiply these bounds using independence of the residual samples. Average the resulting product over the independent intersections. The probability after just the first reveal is bounded above by

```math
\left(2^m(16\rho)^{m/2}+\exp(-\theta\epsilon m/(8R))\right)^{l_0}.
\qquad (5)
```

Only the sizes of the intersections enter that product bound. The orders themselves can depend jointly on **all** intersections. We have not conditioned on correctness of the prefixes in any other choices of the data.

There are polynomially many tests and blocks, and at most $`[8(R+1)]^v`$ possibilities for the flags, $I$ and its nominations, by lightness. Choose the even constant $m$ large enough that the parenthesis in (5) to the power $`\rho/2`$ is below $`1/(16(R+1))`$. This is possible since $`2\sqrt{16\rho}\lt1`$. The union bound tends to zero exponentially. Add the prefix failure bound, the clique failure bound and pay for the exterior count. This proves the claim on one graph simultaneously for all possible histories.

## One edge works for all the chosen comparisons

For any chosen test exclude

* all candidate edges incident to centers of degree above $R$ in $`G_D`$, fewer than or equal to $`\epsilon v^2`$ edges since $`2dv/R\le\epsilon v`$,
* all edges incident to the fewer than $`\epsilon v`$ offending light centers just bounded,
* all directions bad for any partner at a remaining center, at most $`vR(k-1)\lt\epsilon v^2`$,
* all pairs of $`G_D`$ themselves, at most $`dv`$.

This costs at most $`3\epsilon v^2+dv`$ per test. The $b$ tests together exclude fewer than $`v^2/1024`$ edges for all large $v$. There are more than $`2t^2\ge v^2/162`$ candidate edges on the fresh active vertices. Pick one remaining edge $`\{a,e\}`$.

Advance $a,e$ and the two finishing vertices as required. Then delete the chosen edge. A pair value with neither endpoint among its centers can only increase or tie. A pair with both endpoints as centers was excluded. In a pair with exactly one such center, (4) is false for its chosen direction. Its other row dominates the frozen row $T$, even if it is itself advanced in this step. Monotonicity of the OR extension therefore gives the required comparison of the actual pair values. This proves preservation of **every selected pair value**, even for tests with a shared hub and different partner sets.

At a retained equality the resulting heavier no must have strictly larger rank. Restore the edge. At any other step use arbitrary eligible advances. The weights and available rows follow (3), and the count of retained pairs strictly before the current pair is always a lower bound on rank. At the end the required rank reaches $p$, impossible.

The proof uses only the number of pairs at which preservation is required. It still works when a test has more pairs but admits a **fixed** list of at most $`dv`$ pairs whose values suffice for it. If a separate list is chosen after seeing the input, the number of possible lists must be charged in the union bound or a new argument supplied.
