# Even all sound relabelled copies can miss every common law

Use [the two prices and the list realization (1)–(4)](alternatives.md). This is a transformation **conditional on any weak witness at the assigned gap**, in addition to the eventual ordinary HC size premise. It does not assume a positive answer on that growing band. If no weak witness exists the stronger condition fails immediately.

Suppose an answer $H$ of size $s$ has $`W_m(H)\le\varepsilon`$ at $w$ and $q$. Take an integer $`1\le l\le m`$ with $`l=o(V)`$. There is another signed answer $J$ of size $`O(V(s+1)+N^A+N^3)`$, exact on both layers, satisfying

```math
W_l(J)\le\varepsilon+48l/V.
\qquad (5)
```

Yet every complete, upper-sound OR $G$ formed by taking any number of copies of $J$, permuting **edge positions** separately in each copy and independently suppressing any of its negative inputs, has

```math
\max_Y\min_{T\in\mathcal T_Y(G)}\mu(T)\ge 1/5
\qquad\text{for every edge law }\mu .
\qquad (6)
```

This includes $J$ itself. The inequality holds even without an atom cap. It allows a different winning copy and proof on every low yes. Sharing identical subcomputations that preserves the positive two-rail function is immaterial. No new positive branch bypassing the copies, change of positive inputs other than permutations, or arbitrary manipulation of the intermediate gates is asserted to obey (6).

## Keep the weak witness

Let $`F_w,F_q`$ be positive answers for the **individual** layers. They cost $`O(N^A+N^3)`$ gates in total. On layer $t$ the negative of position $e$ is computed positively by $`[|Y\setminus\{e\}|\ge t]`$. Tabulate all such counts by binary AND and OR and use De Morgan duals for the ordinary computation. More generally, this implements any polynomial-size Boolean decoder positively on a fixed layer, with a linear factor for the duals in addition to the threshold tables.

Let $R$ be the paid OR of the $V$ cyclic vertex rotations of $H$, acting on both rails. Its set law is obtained by thinning as in (4) and then applying the same uniform random rotation to the set as to the copy. Here rotation on a circuit means that the old wire for $e$ now reads the wire for the rotated label. For each $Y$ the corresponding inverse-rotated graph is still a low yes. Consequently the average cost of a selected proof is at most $`\varepsilon`$. Sampling a uniform member of this random $l$-set, the expected number of its endpoints at any one vertex is exactly $`2/V`$.

For a low graph $Y$, let $`B(Y)`$ be all isolated vertices if there are at most $`24l`$ of them, and the empty set otherwise. Let $`U(Y)`$ contain every edge touching $`B(Y)`$. All members of $`U(Y)`$ are absent. Compute $`P_e=[e\notin U(Y)]`$ positively on the low layer by the same decoder trick. With $`L_e=x_e\lor z_e`$, form

```math
\begin{aligned}
C&=\left[\sum_e L_e\ge N-l\right]
       \land\bigwedge_e(P_e\lor z_e),\\[0pt]
J&=\left(R\land F_w\land C\right)
       \lor\left([|x|\ge q]\land F_q\right).
\end{aligned}
\qquad (7)
```

All thresholds on the displayed signals take at most quadratic size each, and the isolated vertex tests and all shared output flags fit the stated bound. On genuine low inputs $C$ is true. The second branch is off there. At $q$ every false graph is rejected by $R$ and by the second branch. Every true graph at $q$ is accepted **using only positive inputs**, even after any negative mask.

On a low yes, use the proof of $R$ described above. For the first threshold in $C$, keep all $N-l$ labels outside the sampled set. Use only $x_e$ at present positions and $z_e$ at absent ones. The usual positive threshold recurrence accepts whenever these signals are high, so such a proof exists. For the second conjunct use the positive indicators except on $`U(Y)`$. The additional fractional price in the set is at most its overlap fraction with $`U(Y)`$, of expectation at most $`2|B(Y)|/V`$. This proves (5). The constructed policy can depend on the sampled set and on the sampled rotation.

## Why sound edge permutations must preserve stars

Suppose an OR as in (6) is sound at $q$. Each permuted copy's positive upper branch is individually sound. Thus its edge bijection maps the family of true graphs of weight $q$ into that same family, hence onto it by cardinality. Here it matters that suppressing negatives cannot turn off the upper branch.

Put $`h=\binom K2`$. For large $V$ we have

```math
h\le q\le N-\binom{V-K+2}2,
\qquad\text{since } q\le 2N/3+o(N).
\qquad (8)
```

Among sets of exactly $h$ edges the ones whose **every** extension to $q$ is true are exactly the cliques of order $K$ with isolates elsewhere. To prove this, an $h$-edge graph without such a clique can be colored with at most $`K-1`$ colors. Otherwise a vertex-minimal subgraph requiring at least $K$ colors has minimum degree at least $`K-1`$ by adding a deleted vertex back. It has at least $K$ vertices, and the edge count permits at most $K$, forcing a clique. Split color classes if necessary to have $`K-1`$ nonempty classes. The complete multipartite graph on those classes avoids HC and has at least $`N-\binom{V-K+2}2`$ edges, since concentrating all class excess in one class maximizes internal pairs. Extend to $q$ inside that graph.

Thus the bijection also preserves all the $K$-cliques. The number containing a given pair of edges is $`\binom{V-3}{K-3}`$ for incident edges and $`\binom{V-4}{K-4}`$ for disjoint ones. These differ for $`4\le K\lt V`$. Therefore incidence is preserved. A pairwise incident family with at least four edges is contained in a star, since three edges not through one vertex form a triangle with no possible fourth. Stars of size $`V-1`$ map to stars. Their pairwise intersections determine all edges. The bijection comes from a vertex permutation.

## A single graph defeats the whole list for each law

On a low genuine yes, every proof of every contributing copy must use at least $`N-w-l`$ distinct negative labels, by the threshold in (7). In fact each absent position whose negative is omitted contributes zero to the threshold when evaluated on the proof rails. Moreover **all** positions of $`U(Y)`$ are required. The isolated set rule commutes with vertex permutations, so this holds in the original coordinates in every copy. A suppressed required label can only disqualify that copy.

Given any law $`\mu`$, isolate the endpoints $S$ of its $`12l`$ heaviest edges. There are at most $`24l=o(V)`$ such vertices. On the rest put a graph of weight $w$ with a clique of size $K$ and no isolates, then permute those remaining vertices uniformly. Such a graph exists since $`\binom K2+V\lt w\lt\binom{V-|S|}2`$ eventually. Join each remaining outside vertex to a clique vertex before filling to weight. Some permutation gives

```math
\mu(\bar Y)\ge1-w/\binom{V-|S|}2\ge 1/3-o(1).
```

Every proof includes the heaviest $`12l`$ labels. It can omit at most $l$ absent positions, each of mass at most $`1/(12l)`$. Its price is at least $`1/3-1/12-o(1)\gt1/5`$. This proves (6), including for mixed replies by averaging.

## Implication for polynomial alternatives

For $`m\ge N^\beta`$ and $`\varepsilon\le N^{-\gamma}`$, take $`l=\lfloor N^\alpha\rfloor`$ with $`0\lt\alpha\lt\min(\beta,\gamma,1/4)`$. Write $`\delta=N^{\alpha-\gamma}+48N^{2\alpha}/V`$. By (5) and (4), drawing a set of size $l$ and suppressing all negatives there has failure at most $`\delta`$ per low yes. Use $`\lceil4(N+1)/\delta\rceil`$ fixed copies to obtain failure fraction at most $`2\delta`$ everywhere. This is an inverse power, and the price of the list including its OR is polynomial. Even **this** list and every further sound OR of permuted, negatively masked copies of its members satisfy (6). Composing the substitutions still gives just a permutation and suppression. The cheapest-position test in (1) fails for every size, even if its exponent may change.

Thus whenever the proposed weak power premise is populated at the requested gap, its representation class contains hard examples for this rule. The implication is nonvacuous at fixed two-layer width under ordinary size by [Kardeş, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10). At the assigned gap, ordinary size alone is **not** used to assume that the class is populated. Removing the conjunction in (7) is permitted for unrestricted redesign. This obstruction says nothing against that operation.
