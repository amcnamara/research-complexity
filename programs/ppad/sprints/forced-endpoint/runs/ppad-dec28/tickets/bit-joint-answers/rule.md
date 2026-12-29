# How many jointly witnessed answers break a common reply rule?

**Result for [alternative](../../../../../../OBLIGATIONS.md).** With arbitrary functions into $q$ symbols, a single deterministic reply rule works across a family exactly when every subfamily of at most $q$ answer sets has a common vertex. Hence $k$ jointly witnessed Boolean *functions* test $`2^k`$-wise intersection. Reading $k$ actual *coordinates* of one vertex tests a different condition on projections. Giving an arbitrary symbol on disagreement tests only pairwise intersection, no matter how many symbols there are.

## Quantifiers

Extend the [Boolean model](https://github.com/amcnamara/research-complexity/blob/239b40ae67e14d37b9503d9173393baed1771451/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-selection/observations.md#which-queries-are-free). An unknown instance $i$ from a nonempty finite set $I$ has a nonempty answer set $`E_i\subseteq U`$ in a finite universe. The family and the vertex labels are public. Choose a function $`f:U\to A`$ with $`|A|=q\ge1`$. A **joint** answer must belong to $`f(E_i)`$, even on disagreement. The witness may change at each call. The decoder may choose functions adaptively, but has no uncharged access to $i$. The question is whether

```math
\exists R\ \forall f\ \forall i\ \exists x\in E_i:\quad f(x)=R(f).
```

The same rule must work across instances, with one value on repeated queries. This is stronger than choosing a separate oracle for each instance. It still permits different witnesses at different calls. Allowing fewer than $q$ outputs is captured by functions into $A$ with smaller images.

**Proof of the threshold.** If no symbol works for some $f$, choose for each $`a\in A`$ an index $`i_a`$ whose image omits $a$. A point in the intersection of the $`E_{i_a}`$ would have to avoid every symbol. Conversely, suppose a tuple $`(i_a)_{a\in A}`$ has empty intersection. Colour each $x$ by any $a$ with $`x\notin E_{i_a}`$. Every symbol is forbidden on its corresponding instance, so no common rule exists. Repeating indices permits subfamilies smaller than $q$. When common answers exist, fix the least allowed symbol for each function once. Adaptivity and repetitions cannot defeat it.

**One symbol short.** Suppose $`q\ge2`$ and every group of at most $q-1$ sets intersects. Any question with no common symbol must have at least $q-1$ available replies on **every** instance. If one instance missed two symbols, use it for both in the first argument and pick an instance missing each remaining symbol. The resulting tuple uses at most $q-1$ distinct instances, a contradiction. Consequently for any distribution on the indices some reply keeps at least a fraction $`(q-1)/q`$ of its weight. This also holds when a common reply exists.

## Which promise and which functions?

* **Joint functions with a support bound.** Suppose every question factors through a projection $p$ from a public collection, with *every* map of the projected values into $A$ available. Apply the theorem to $`p(E_i)`$ separately for each $p$. Every group of at most $q$ images must intersect for every allowed projection. The responding rule chooses one permitted factorization per function. If a factorization fails the criterion, its distinguishing function is allowed.
* **Literal blocks.** When the question simply returns the values on a chosen coordinate set $J$, the exact test is $`\bigcap_i\pi_J(E_i)\ne\varnothing`$ for every allowed $J$. Indeed these intersections are exactly the possible common replies to each query. If all $k$-bit functions are allowed with unlimited support, the first theorem instead applies with $`q=2^k`$.
* **Free mixed outputs.** Suppose a constant image forces its sole symbol and every nonconstant image permits *any* symbol. For $`q\ge2`$, pairwise intersection suffices since two forced constants cannot disagree. Two disjoint sets force opposite constants under an indicator. The same pairwise criterion holds for $k\ge1$ separately promised Boolean functions with free mixed bits, by applying the Boolean result to each. With three sets $`\{0,1\},\{1,2\},\{2,0\}`$, the identity has no common joint answer, while its free mixed version admits every symbol.

## Exact finite decoding cost

Consider deterministic trees that can ask any finite number of allowed questions, test membership of $v$ individual vertices in the hidden set, read $b$ arbitrary bits about the index, and finally give a list of size at most $`\ell\ge1`$. These are worst-case path budgets. A positive membership test may end the computation with that vertex. Each bit may be an arbitrary function of the index chosen at that node. Computation, question descriptions and tree size are free. Require success for every hidden index and every legal reply rule, with zero error.

For each subfamily $J$ supporting one common reply rule let $`\tau(J)`$ be the minimum number of vertices hitting all its answer sets. Put $`M=\max_J\tau(J)`$, taking nonempty subfamilies. Then success is possible precisely when

```math
2^b(v+\ell)\ge M.
```

For necessity, fix the common rule for $J$. At side bits keep both branches. At membership tests retain the candidate and continue only on rejection. At most $`2^b`$ paths remain. Their tested vertices and final lists hit $J$, since each index either accepts a retained vertex or reaches a successful list. Truncate impossible transcripts to respect the budgets.

For sufficiency ask every distinct available question once. Only finitely many functions occur here. The indices consistent with the replies form a subfamily with a common rule witnessed by that transcript. Split a minimum hitting set into at most $`2^b`$ groups of size $`v+\ell`$ or less. The side bits can specify a group containing a hit, with ties settled in advance. Test up to $v$ members and keep the remaining list on rejection. This argument is informational and can require a huge tree. It also works if repeated questions are allowed to give different answers. With $b=0$ it gives the exact tradeoff between checks and list size alone.

## Verification and dependency

[Joint.lean](Joint.lean) uses arbitrary types and a tuple indexed by the answer alphabet. It proves the common-rule equivalence, the projection version for one fixed map and the one-missing-symbol lemma. Lean 4.19.0 with `--trust=0` reports `propext`, `Classical.choice` and `Quot.sound` for all three. From the repository root run

```sh
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-answers/Joint.lean)
```

The weight estimate, promise comparisons and exact tree tradeoff are hand deductions. The Boolean case and negative-check argument extend my [previous result](https://github.com/amcnamara/research-complexity/blob/239b40ae67e14d37b9503d9173393baed1771451/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-selection/observations.md). I had already considered higher intersections before this assignment. This is a candidate with no independent review or priority claim. It concerns observations of unchanged answer sets. It does not lower-bound a separator with full access to a printed graph.
