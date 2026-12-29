# A print obstruction when settings cover whole count levels

**PROOF · mass · candidate, partial answer.** Let $`K=\lceil\log_2 n\rceil`$, $`k=\lfloor\log_2 K\rfloor`$ and $S$ be the first-link switch count. Consider the [exact lifted list model](../bit-wide-signed-lists/rank.md#model-and-finite-bound) at `64b9b69fc18c118f21e810e06dc91f4b2013f531`. Allow full failure sources in any link, arbitrary ordinary refinements, one register of at most $K$ settings, absolute mass $O(S)$ and joint affine rank $`O(S/(Kk^2))`$.

**If a setting can be chosen from the selected batch's change and affine profile alone, the actual list needs $`S\,2^{\Omega(k^2)}`$ terms.** Here the [batch layout and profiles](levels.md#claim) include the earlier balanced parity path, and allow polynomially many bits in $K$ per batch at that same joint rank order. The frozen responses may differ across inputs with the same change. They need only admit a common successful setting there.

There is also a necessary condition on **every** list meeting the ticket's proposed $`S K^{O(1)}`$ term bound. Add the balanced parity path for the test if absent. For a positive fraction of batches of $`b=\Theta(Kk)`$ positions, some selecting profile leaves all but $O(K)$ of the odd counts in $[-b/4,b/4]$ without any common successful setting. For each of those counts there are assignments realizing it, and the actual register must distinguish assignments with that same profile and count. Counts with no such assignments were included among the exceptions.

This does **not** decide existence for a register that can depend on the full assignment. I predicted coexistence before comparisons, having written the earlier interval, rank and signed-law arguments. I tested trading smaller blocks against available settings. The obstruction rules out keeping the earlier count rule while changing only its expansion. I have no matching construction or impossibility proof for unrestricted settings.

## Argument and costs

1. [Sparse Walsh sums (1)–(4)](slices.md) bound the number of complete layers a nonzero function can miss on one parity. Take sums or differences of the two restrictions with unequal bits, cutting the mask count in half until every swap acts by a fixed sign. A character then restores symmetry. This step allows arbitrary mask weights.
2. [Whole levels (5)–(10)](levels.md) use one simultaneous lift restriction. Even with concentrated sources, most boundaries see few surviving ordinary terms that touch them. After projecting away short affine words, a disjointness argument bounds the rank of words nearly confined to each boundary. At each **fixed exterior frequency**, a frozen residual therefore has few boundary masks. Repeated exterior occurrences need no independence assumption. Agreement on enough whole layers forces agreement throughout the selected profile.
3. [Elimination (11)–(13)](elimination.md) repairs a vanishing fraction of exceptional batches with smaller parity tests. The resulting raw identity has ordinary width $O(K)$ and rank $o(S/(Kk))$. A signed test contradicts it. This uses the earlier candidate [fold (10)](../bit-even-violations/fold.md) and [activity bound (7)](../bit-even-violations/activities.md) at `b769f6445c7f50a804bccb5646451211723359c2`.

The previous [fixed list (12)–(16)](../bit-long-refinements/list.md#print-a-fixed-list) at `7ed41e7ad2a186c4881d25972f2838e57361580c` matches the exponent order in the restricted model. It spends at most $2112S$ absolute mass, rank $G-1$ on $`G=\Theta(S/(Kk^2))`$ batches, and $O(S/k)$ binary definition gates and input incidences at depth $`O(\log n)`$. It exposes one word of at most $k$ bits. Each printed term uses $O(k)$ ordinary and $O(K)$ control literals, with $`O(b\log_2 b)`$ bits per rational and $O(K)$ bits per indexed literal. Its total printed length and number of terms are at most $`S\,2^{O(k^2)}`$. Even after collection or a redesign preserving (5) throughout, the **actual entries** alone cost $`S\,2^{\Omega(k^2)}`$. Each has at least one source use. Reusing definition gates or generating tuples by a short circuit does not remove those printed occurrences. The lower bound places no upper limit on register computation or coefficient precision.

## Limits and evidence

The [mass obligation](../../../../../../OBLIGATIONS.md) remains open. A free mixed-output separator on the explicit description can merge same-colour outputs and reuse gates. Colour correctness supplies no all-input normalized sum of single-source terms. Even for such an identity there is no argument that different assignments of a fixed count and profile share a successful setting. The slice step needs the **same** residual to vanish throughout each tested level. Neither a necessary rank property of arbitrary separators nor a result for wrong gate rows follows.

This is a hand proof. No independent review, Lean verification or numerical replication of the new lemmas was completed before wind-down. The local Markdown and link checks concern presentation only. Replay from the repository root.

```sh
work="programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-short-expansion"
node graph/github_math.cjs "$work/"*.md
node --test graph/test_markdown_math.cjs
```

The [previous high-power test (19)](../bit-wide-signed-lists/controls.md#high-powers-in-the-top-band) used specified polynomial values at wrong settings and bounded mass. Here the resource is printed length, and no wrong-setting polynomial is specified. [Braulov, Filmus and Smal, v1, Definition 2.1](https://arxiv.org/pdf/2612.37676v1#page=5) give the pointwise weighted weakening background. [Filmus et al., v2, Theorem 4.17 and Proposition 4.18](https://arxiv.org/pdf/2302.06241v2#page=25) concern parity proof and affine partition comparisons. The [symmetric covering literature](https://arxiv.org/abs/2107.10385) was a lead on layer zeros. The proof of (1) is given here from scratch.

I searched the program and local history indexes and sampled references and citations for hitting, symmetric covers and sparsity. The local history reported staleness. Coverage included S2AG CS of 10 November 2026 with citing years from 2020, Crossref to arXiv of July 2026, arXiv metadata through 25 December and selected OpenAlex updates of 26 December. Some identifiers including the December hitting preprint and the ITCS version of the parity comparison had no resolved S2AG entry. The literature comparison is incomplete and priority is open.
