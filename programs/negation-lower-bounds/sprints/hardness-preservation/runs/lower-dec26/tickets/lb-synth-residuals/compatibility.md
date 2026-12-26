# Exactly which accepting inputs can share one entry?

SYNTH · transfer for [family](../../../../../../OBLIGATIONS.md). This criterion needs no independence or separation of supports. Use the prescribed split in [the question](address.md) and the law $`\pi=\mu(\cdot\mid F)`$ conditional on acceptance.

## One entry and one independent set

Take the accepting inputs on the slice as vertices. Each has two disjoint sets of indices
```math
A(x)=\{i:r_i(x)=0\},\qquad B(x)=\{i:p_i(x)=0\}.
```
Join $x$ to $y$ when $`A(x)\cap B(y)`$ or $`A(y)\cap B(x)`$ is nonempty. Call the graph $Q$. A collection of vertices is coverable by one entry **if and only if** it is independent in $Q$.

* If one $G$ covers the collection, every index in the union of its sets $`B(x)`$ must have $`G\Rightarrow r_i`$ on the full slice. Thus it cannot be in any of its sets $`A(y)`$. This even allows an arbitrary predicate $G$.
* For an independent collection choose any set $I$ containing the union of the $`B(x)`$ and avoiding the union of the $`A(x)`$. The conjunction of the $`r_i`$ for $`i\in I`$ is a permitted entry. It holds on the collection and implies every needed raw clause. Additional implications on the slice are harmless.

For each input the choices of $I$ form a Boolean subcube specified by $`B(x)\subseteq I`$ and $`I\cap A(x)=\varnothing`$. Pairwise compatibility suffices by the elementary Helly property of subcubes, compare [Johnson and Markström, v1, p. 2](https://arxiv.org/pdf/1110.4283v1#page=2). Conversely, for any given entry take $I$ to be its full implication set. Thus we can use these subcube tests in place of the entries, at the very same optimum
```math
M(F)=\min_{\pi(W)\ge1/2}\chi(Q[W]) . \qquad (24)
```
Here $`\chi`$ denotes chromatic number. Assign each covered vertex to any one of its covering entries, or use one entry per color class. This is a statement about a single draw.

## Unequal failure counts

For any distribution on index sets $I$ define
```math
s(x)=\Pr[B(x)\subseteq I,\ I\cap A(x)=\varnothing],\qquad
d(x)=-\log_2 s(x),
```
taking infinite cost for zero probability. With $M$ independent draws of $I$ some list covers at least
```math
\mathbb E_\pi[1-(1-s(x))^M]
\ge (1-e^{-1})\Pr_\pi[d(x)\le\log_2 M]. \qquad (25)
```
Conversely any list of $M$ entries gives a distribution by using their full implication sets uniformly. Every vertex it covers has cost at most $`\log_2 M`$. A set of mass at least three quarters with cost at most $D$ gives a half-mass list of size at most $`\lceil 2\cdot 2^D\rceil`$, since $`(3/4)(1-e^{-2})\gt1/2`$.

If the bounds $`|A(x)|\le u`$ and $`|B(x)|\le v`$ hold together on this much mass, include each index in $I$ independently with probability $`v/(u+v)`$. Take the deterministic choice if one count bound is zero. We can use
```math
D=(u+v)H_2\left(\frac{v}{u+v}\right) . \qquad (26)
```
Use zero for $`u=v=0`$. This is at most $`v\log_2(\mathrm e(1+u/v))`$ for positive $v$, and the symmetric bound with counts exchanged also applies.

For instance at price at most $`n^A`$, if on three quarters of the accepting mass the number of false regional tests is at most $`(1-\epsilon)2^{-19}c\nu/(A L)`$ for a fixed $`0\lt\epsilon\lt1`$, take $`u\le n^A`$ and round that latter count down for $v$. The log list price is then at most $`(1-\epsilon+o(1))2^{-19}c\nu`$. This uses the number of false tests on the same input, with no restriction on the number of regions involved.

The estimate already matches [the one-literal example](address.md#lower-example-by-blocked-disjointness) to leading order. With $s$ groups of alphabet size $`D_0`$ there, take $`u=sD_0`$ and $`v=s`$ on all acceptances. The cost is at most $`s\log_2 D_0+O(s)`$. In [the rare-failure example](count.md#matching-lower-bound-by-blocked-disjointness) of (15), $`v=s`$ and the product raw failure count is binomial with mean at most $s$. On the actual accepting law $`u=64s`$ suffices. Indeed the product upper tail is bounded by $`(\mathrm e/64)^{64s}`$ by the binomial union bound. Use the small-set form of (17) and divide by the density $`\ge2^{-4s/B}`$, with $`s=\Omega(L)`$ and $B$ denoting the alphabet size. Thus (26) gives $`O(s)`$, matching (18) in order. Neither calculation counts distinct canonical residuals.

## Consequence under HOST's rejection estimates

Write $`M_0=\lfloor2^{2^{-19}c\nu}\rfloor`$. Use the fixed [HOST proof](https://github.com/amcnamara/research-complexity/blob/6910cf8f0f4a908bd0282d2a1e5496a3cbc398e5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/raw.md) with its cover size, draw and loser rejection assumptions. We spell out the use of that proof because “possible functions” could be read as requiring that a listed entry arise canonically at a winner.

For a preselected index set $I$, impose just the conjunction of $`r_i`$ for $`i\in I`$ and the separate regional filters $`p_i`$ for $`i\notin I`$. These tests imply the original term on every input and give exactly the hit event of (25) on accepting inputs. In [HOST's switching estimate](https://github.com/amcnamara/research-complexity/blob/6910cf8f0f4a908bd0282d2a1e5496a3cbc398e5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/raw.md#raw-clauses-become-short-trees) this uses one fixed conjunction of original raw clauses. The number of original clauses in the first union bound is unchanged, and the second union bound already allows $`n^A M_0`$ conjunctions. In [the enlargement step](https://github.com/amcnamara/research-complexity/blob/6910cf8f0f4a908bd0282d2a1e5496a3cbc398e5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/raw.md#only-record-path-queries-in-the-enlargement) the filters are fixed before drawing the winner. The inside filters can be imposed on the candidate columns and the outside filters persist unchanged. A different retained column is a required loser passing the original term. These steps use no realization of $I$ as a canonical activation set. They avoid any assumption that the expanded cover would cost polynomial size. This is a deduction from the estimates in the pinned proof, with the same verification status. The [reported HOST decision](result.md#prior-and-uptake) confirms the fixed-conjunction interpretation. It supplies no independent review.

Consequently if the term in a correct cover accepts at least $`n^{-A}`$ mass, every preselected list of length $`M_0`$ hits at most $`2^{-\omega(L)}`$ conditional mass. The division by $`\mu(F)`$ is absorbed. By (25) for **every** distribution on index sets fixed before the draw, including one chosen using the entire law,
```math
\Pr_\pi[d(x)\le\log_2 M_0]\le 2^{-\omega(L)} . \qquad (27)
```
This is a separate bound for each distribution. The exceptional set can depend on the distribution.

There is a convenient numerical consequence. Let $`a_i=\Pr_\pi[i\in A(x)]`$ and $`b_i=\Pr_\pi[i\in B(x)]`$. Include index $i$ with probability $`b_i/(a_i+b_i)`$ independently, ignoring unused indices. The average cost is the sum below. In fact
```math
(1-o(1))\,2^{-19}c\nu
\le H(Q,\pi)
\le\sum_{i:\ a_i+b_i\gt0}(a_i+b_i)
H_2\left(\frac{b_i}{a_i+b_i}\right) . \qquad (28)
```
Here $`H(Q,\pi)`$ is Körner graph entropy, in the vertex-packing form of [Csiszár, Körner, Lovász, Marton and Simonyi, Lemma 8](https://www.renyi.hu/~simonyi/csklms.pdf#page=7). This form minimizes the expected log reciprocal inclusion probability over distributions on independent sets. The first section shows we may minimize over index sets instead, since enlarging an independent set to the hit set of an index set can only decrease that cost. The lower bound follows by averaging (27) and the upper by the indicated independent choices. Equivalently each index contributes a complete bipartite conflict graph plus isolated vertices, as in graph-entropy subadditivity. Zero probabilities contribute zero where the corresponding event has zero mass.

To make the list argument decisive it would suffice to derive a uniform $`o(c\nu)`$ upper bound on the sum in (28) from additional structure of prospective dense terms in a correct cover. Indeed the nonnegative cost would then lie below $`\log_2 M_0`$ on most of the accepting mass, contradicting (27). Density alone cannot supply this, by [the one-literal example](address.md) and (25). An arbitrary lower bound on the mean alone would not replace the quantile test.

[Compatibility.lean](Compatibility.lean) checks pairwise compatibility, the common index set and conversion from an arbitrary predicate to one allowed subcollection. At trust zero `hitToCover` and `singleIdentifier` report no axioms. `orient` and `coveredIffCompatible` use only `propext`, `Classical.choice` and `Quot.sound`. The probabilistic and graph-entropy consequences are on paper.
