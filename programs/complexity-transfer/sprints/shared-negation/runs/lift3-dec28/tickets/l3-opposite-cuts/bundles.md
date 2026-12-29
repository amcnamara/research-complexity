# A full decision with logarithmic interfaces

The small change bound from [the first construction](branches.md) survives cyclic regions connected by bundles of edges whose width grows with $P$. It also survives arbitrary menus on the active vertices, subject to the zero conditions below. This strengthens the class of tests where neither many ordered changes nor a large designated consistency query is necessary. Use the same fixed host, both full closures and physical gates.

## Layout condition used only for the proof

Keep any fixed catalogue of $`O(P^{5/4})`$ vertex sets, each incident with at most $`C\ell`$ ports, for fixed $C$. Include the original catalogue and all singletons. Fix $`w=\lfloor c\ell\rfloor`$ for a sufficiently small constant $`c\gt0`$ depending only on $C$. At a tested input require the existence of the following description.

* Partition some active vertices into disjoint nonempty blocks, indexed by the vertices of a rooted tree. Select links among active physical edges. Each link joins two different blocks that are neighbors in the tree. There can be many links joining the same neighbors. Each block has at most $w$ such edges leaving it. All incidences leaving a block other than its links are pinned to zero on the block side. Internal edges are unrestricted.
* For every block $B$ there is a catalogue set $`S_B`$ containing it with all its links on the boundary of $`S_B`$. The root block may have arbitrary lists. Every vertex outside the root block offers zero. In particular the extra vertices of $`S_B`$ offer zero when $B$ is the root. In the difference test for a nonroot block, extra vertices could even belong to the root block and need only supply the zero difference.

The decomposition, link identities, number of blocks and root can vary with each word, even on one chain. For example one can include **every** connected set of at most $`\alpha\ell`$ vertices for a small fixed $`\alpha\gt0`$. A doubled tree walk of length at most $`2\alpha\ell`$ from some start describes the set, giving at most $`O(v4^{2\alpha\ell})`$ candidates. Take $`\alpha`$ small enough for the catalogue bound and, if desired, shrink it again so $`4\alpha\ell\le w`$. No internal expander or acyclicity assumption is needed for these blocks. Larger logarithmic regions can use the [previous net](branches.md#exactness-without-the-layout) when containment and exposed links hold. Keeping the previous tests in parallel always retains their coverage.

## A fixed list of projections

Let $`\mathcal D`$ be the union, over catalogue sets $S$, of all subsets of at most $w$ edges in their boundaries. Include the empty domain. Use the same name for an edge everywhere. Precompute the following Boolean values for all applicable arguments.

1. $T(S,D,z)$ asks for consistent local affine hulls in $S$ realizing the bit string $z$ on the edges of $D$, leaving the remaining boundary free.
2. $J(S,D)$ asks for consistent local difference spaces in $S$ realizing the indicator of $D$ on its entire boundary.
3. $A(S,D)$ asks the second question using the local affine hulls in place of the difference spaces.

Every question is increasing. The assumption of internal consistency means agreement on every internal edge of $S$. Each test has an ordinary signed implementation in $`O((1+C\ell)^3)`$ gates by [the local elimination argument](https://github.com/amcnamara/research-complexity/blob/4d6eeef6a17b2bd96ff9665e43daf4701bfc5e5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#physical-circuit-cost). Thus a single [weight index](branches.md#trees-with-small-attached-regions) works for all of them.

## Lower test

Identify $D$ with its incidence vector on all physical edges. Mark $D$ if $J(S,D)$ passes for some $S$. Repeatedly mark the symmetric difference of any two marked domains when that difference is listed. Accept if any marked $D$ has $A(S,D)$ true for some $S$ with zero offered at **every** vertex outside $S$.

Every marked vector belongs to the span of all embedded local differences. This follows first by cancellation at the internal edges of $S$, then by closure under binary addition. An accepting test gives one point of the product of all affine hulls by using zero outside $S$. Its edge discrepancy equals a marked vector. Add a representation of that vector in local differences. This removes all discrepancies and remains in the same hulls, impossible on a negative. An empty row can be rejected first.

## Upper test

Start with a flag for every $`D\in\mathcal D`$ and assignment $z$ there. Require $T(S,D,z)$ for every $S$ exposing $D$, meaning $D$ is contained in its boundary. In each simultaneous round retain a flag only if, for **every** listed $`D'\supseteq D`$, at least one extending flag on $D'$ is present. At the same time require every restriction to a listed subset of $D$ to have been present in the previous round. Intersect with the previous value. The restriction check is necessary for this proof since a smaller domain may be exposed by additional catalogue sets. Accept when the empty flag survives to stability. Every coherent assignment supplies surviving flags at every round, so this test accepts all positives. The same invariant holds for an assignment of the hulls.

For a small failure of the extension rule alone, take domains on subsets of two pairs of bits. At the root require one fixed nonzero value of the first pair. In the middle require equality of the two pairs. At the last block require zero on the second pair. Without restrictions, the first pair can extend to its equal copy and the second can separately extend to two zeros. More precisely, on subdomains of the first or second pair keep their forced values. On domains meeting both pairs keep all projections of the equality relation. Each retained assignment has every required extension, including from the empty domain. Nothing can realize all three constraints. With the restriction check the equality relation loses every value. The [finite tests](controls.py) include this case.

## Exactness

Suppose the upper test accepts on the stated class. Starting from the empty flag, extend to a surviving assignment on all root links. At a child, the assignment on links back to its parent survives by the restriction check on the parent domain. Thus the assignment back to the parent extends to all child links by the upward rule. Repeat throughout the tree. The respective tests on $`S_B`$ give local hull choices on $B$ agreeing with every assigned link. Ignoring the extra vertices is valid since other exits of $B$ are pinned on its side. These choices agree on all active edges and extend by zero elsewhere.

Use this assignment to prove the lower test accepts. For each nonroot block its hull choices are differences because every vertex there offers zero. Extend by zero **differences** on the extra vertices of $`S_B`$. Internal agreement holds by the pinning and exposed-link hypotheses. Thus the domain of all its one-valued links has a mark. Combining with already derived marks from its children removes exactly their links with ones. Every intermediate result is a subset of the original domain, hence listed. By induction the ones going back to the parent alone form a marked domain. At the root the union of the children's returned sets of ones can be built the same way starting from the marked empty domain. It satisfies the root test $`A(S_B,D)`$, since the extra rows offer zero. This proves agreement of both answers.

## Price

For each set the number of domains with assignments is at most
```math
             \sum_{i=0}^w \binom{\lceil C\ell\rceil}{i} 2^i
             \le P^{1/16}
```
eventually. Take $c$ small enough using $`c\log_2(2e(C+1)/c)\lt1/16`$. Thus the total number of tests and flags is $`M=O(P^{21/16})`$. The regional work fits the previous $`O(P^{7/2})`$ allowance. Each of the two closures takes at most $M$ rounds costing $`O(M^2)`$ gates apiece. For the upper test group all extensions by the smaller flag and the larger domain. Each ordered pair of flags contributes to at most one such disjunction. For the lower test each pair contributes to at most one target. Every operation uses just AND and OR. Thus the new price is $`O(P^{63/16})`$ after the local tests, plus $O(PM)$ for exterior guards, within $`O(P^4)`$ overall.

Take the OR of lower answers and AND of upper answers and retain the same [full fallback](branches.md#one-physical-search-and-a-full-fallback). A smaller positive coefficient in the raw weight shift, if needed, and then a sufficiently small multiplier for the fine search suffice. This proves the same $`O(P/\ell)`$ change bound on the enlarged union at $`O(P^6)`$ gates and $`\lceil\ell\rceil-17`$ NOTs, or $`O(P^7)`$ gates at every split. The optional query masking and [conditional transfer](scaling.md) still apply. Arbitrary networks with many links crossing each possible decomposition remain outside this sufficient condition.
