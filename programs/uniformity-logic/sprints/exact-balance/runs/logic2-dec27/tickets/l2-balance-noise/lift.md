# Exact restriction with a small probability of a missing answer

Consider any hereditary system of finite answer sets $`\Omega_S`$ for $`S\subseteq[n]`$, $`|S|\le k`$. Forgetting names induces maps $`\pi_{V,U}`$ from answers on $V$ to answers on $`U\subseteq V`$ that compose and are identities for $U=V$. Use the same notation for pushing measures forward. A single empty answer suffices. Include all structurally legal answers, even ones of zero designated mass.

Suppose the $`q_S`$ are probability measures with

```math
 \|\pi_{S+x,S}q_{S+x}-q_S\|_{\rm TV}\le\epsilon
 \qquad (x\notin S,\ |S|\lt k).
```

Total variation is the supremum over events, or half the sum of absolute differences. Write $`S+x=S\cup\{x\}`$. The bound is for each pair of tables.

**Lemma.** On $S$ allow an active set $`U\subseteq S`$ and an answer in $`\Omega_U`$. Erase the other centres. Under restriction the active set is intersected with the retained names and its answer is restricted accordingly. There are nonnegative normalized laws $`p_S`$ on these enlarged spaces with exact restriction. Viewing $`q_S`$ in the sector with all names active, we have

```math
 p_S\ge\frac{q_S}{1+R_0},\qquad
 \|p_S-q_S\|_{\rm TV}\le\alpha=\frac{R_0}{1+R_0},
 \qquad 0\le R_0\le\frac{\epsilon}{2}\sum_{i=1}^k\binom ni(3^i-1)
 \le\frac{4^n\epsilon}{2}. \qquad (1)
```

In particular the probability of even one missing answer is at most $`\alpha`$ on **each** fixed set. The active observation at any positive atom is a restriction of an input observation. It can have zero mass in its own designated table.

## Proof

First allow signed laws. In sector $U$ of table $S$ put

```math
 \lambda_{S,U}
   =\sum_{V\subseteq S\setminus U}(-1)^{|V|}\pi_{U\cup V,U}q_{U\cup V}.
```

The sector $U=S$ gives $`q_S`$. All other sectors have total mass zero. Exact restriction across one deletion reads

```math
 \lambda_{S,U}=\lambda_{S+x,U}+
 \pi_{U+x,U}\lambda_{S+x,U+x}.
```

Indeed, in the first term the summands containing $x$ cancel against the second term by composition of restrictions. The others give precisely the left side.

For $`U\subsetneq S`$ let $E$ be the entire negative support in that sector and fix $`x\in S\setminus U`$. Pair subsets omitting $x$ with the corresponding subsets containing $x$. Each pair evaluated on $E$ is bounded in absolute value by $`\epsilon`$, by applying the given deletion bound to the inverse image of $E$ on $`U\cup V`$. Therefore

```math
 \sum_{y\in\Omega_U}\max(0,-\lambda_{S,U}(y))
 =-\lambda_{S,U}(E)\le 2^{|S\setminus U|-1}\epsilon .
```

For **every** negative entry add its absolute weight of the following deterministic partial record on the whole name set. Activate exactly $U$, give it that entry's answer $y$, and erase everything else. This is possible even for relational answers. Each table receives the projection of every record. This includes the whole required weight at that negative entry and contributes nonnegatively everywhere else. Thus the sum is consistent and entrywise nonnegative. The added measures alone are consistent with common mass $`R_0`$. Summing the bound over $U$ and $S$ gives (1), using $`\sum_{U\subseteq S}2^{|S\setminus U|}=3^{|S|}`$. Divide by $`1+R_0`$. The fully active sector still contains the indicated multiple of its input. The residual positive measure has mass $`\alpha`$, proving the TV bound. Finally each original positive summand or correction witnessing an active answer came from a projection of input support. This proves the lemma.

The signed tables need only exist through level $k$. Only the added records are defined globally. For the [ordered laws](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/result.md#common-data), an active answer keeps the **entire** ball of every active centre. A name visible on its rim remains visible even if that name as a queried centre was erased. Restrict only the joint preorder of queried checked roots, keeping every comparison among surviving ones. Structural legality is hereditary by the same ball extension and by deletion from the order. In particular, a forbidden intermediate class cannot appear by deletion. Erasure is an auxiliary way of keeping track of failures of exact restriction. We make no claim of repair within the original legal alphabet.

## How to use the lemma

Use $`[T]_E`$ for the unnormalized integral of a test with an observation $E$ retained, evaluated termwise on the union of its names with the test's names. Repeated names cost one position. Integrate out all unspecified comparisons. Always work in the **same** family $p$ after (1).

* Insertions of questions and projections, including summing over new comparisons, now cost zero. A deterministic adaptive query partitions its incoming mass exactly, including outputs with erasure. At each node this is the restriction identity for the currently specified set and one next name. If the desired property needs an active next answer, charge at most $`\alpha`$ for that node. For a fixed union one may charge the entire event of any erasure just once. An identity between bounded expressions on active readings holds up to the sum of their bounds times $`\alpha`$ per specified union, also under $E$. This follows by splitting that integral. We never apply a lemma about live centres to a missing centre.
* Extend indicators of roots, flags, successes, failures and moves by zero when required data are missing. Stop a path at the first missing answer, separately from actual terminal states. A complement or a constant can count missing answers, so apply identities involving them on live terms and pay for the rest. This convention applies to signed sums, diagonal terms and inverse incidences in either direction.
* If $E$ has zero designated mass, it can acquire at most $`\alpha`$ under $p$. Any one of its refinements projects with mass at most $p(E)$. Sums of refinements on the **same** partition have the same bound. Incompatible questions on different sets get separate bounds unless a common partition was exhibited. Revisiting that parent does not restart the construction. When visiting it $r$ times in a sum we allow $r$ charges. For a sequence of replacements use the [absolute rank recurrence](https://github.com/amcnamara/research-complexity/blob/5f91cedb0dbcab58defffded0b2f141f24a4c0e6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-bits/loss.md#a-bound-for-improving-a-retained-list) with the actual mass under $p$ at each retained object. No variation bound for normalized conditional distributions follows or is used.
* Restricting to a corner and applying the nonnegative weight $`s+\sum_x X_x`$ termwise preserves exact projection when the needed positions fit. Each erasure charge then costs at most $`(s+n)\alpha`$ per fixed union by summing the $n$ extra tests separately. This estimate is absolute even if the corner itself has much smaller mass.

## Tests and provenance

[Lift.lean](Lift.lean) verifies the signed deletion identity at an arbitrary event, the sector bound, its application to a sum over answers, compensation of one entry and the normalized event inequality. The choice of the event, pushforwards, common deterministic repair and counting sectors are hand arguments.

[lift.py](lift.py) uses exact fractions with $`\epsilon=2^{-200}`$. It checks all signed and repaired deletions, normalization, support domination, TV, erasure and correction costs at $`(n,k)=(8,5),(6,6)`$. In one input each extension of a null order event by a different extra name forces a different answer at a shared third name. The test projects these competing extensions back to the same parent 100 times each. It also checks ten decreasing triples of extra names. After replacing the old key with a smaller one the fixed parent payload survives but the designated intermediate list has zero mass. Every further refinement testing the next smaller key must pay for an erasure. The test verifies that the whole intermediate mass is paid in each of the ten cases. In a second input the rare strict order occurs with probability $`\epsilon`$ on odd supersets of the tied pair and zero on even ones. All 20 top sets containing that pair at the first size and the full set at the second attain the bound on the sector's negative mass. These are abstract preorder and payload tests.

[Holden and Kalai, v3, step 2(b), (38)–(40)](https://arxiv.org/pdf/1910.02590v3#page=23) use a related missing symbol and alternating sums with subset-dependent scaling. Here the fully active sector starts at its designated law. We bound only negative entries by deletion TV, then add their projections everywhere to retain almost all the original mass. [Lancien and Winter, Lemma 11](https://arxiv.org/pdf/1506.07002#page=11) obtain a sub-no-signalling approximation under marginal conditions, with the normalized no-signalling conclusion for two players. The lemma here covers arbitrary finite hereditary answers with a single error bound for each prescribed table. No priority claim is made.
