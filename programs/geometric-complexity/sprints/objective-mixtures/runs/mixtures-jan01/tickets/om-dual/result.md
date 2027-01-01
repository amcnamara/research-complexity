# What a single signed witness can force

**DUAL · [slack](../../../../../../OBLIGATIONS.md) · author handback.** The answer is positive below the order count, for an arbitrary completed dictionary. Reaching a larger order after full redesign remains open. The strongest contrary evidence concerns **how the dictionary can be repaired**. Even with every tested vertex uniquely exposed nearby, exponentially many separate factors can fail where one joint factor works.

## Decision

In [the supplied family](../../../../MODEL.md) every mixture has the same known maximizing target word. Fix all nonnegative column vectors of the dictionary $F$ **before** choosing the mixture $`\lambda`$ and signed column combination $z$. For a true row $`S_\lambda`$, including all losing translations, the simultaneous test is

```math
                   Fz\ge0,\qquad S_\lambda^\top z\lt0 .
```

It rules out every nonnegative representation of that row on $F$, regardless of signed kernel corrections. It is also necessary for a failed row by separation. The issue is forcing it against every inexpensive design. The [direct model check](prefix.md#checking-the-model) covers the transfer, the old fixed-order comparison and the prior active-rank and trimming conditions. The findings use only the indicated mask mixtures.

* For every $Q$ the positive width is $`\Omega(D\log D)`$. Below the explicit [order threshold](prefix.md) a mass-one signed witness uses one negative column. The [sparse variant](support.md) needs only $`O(n^{1+\delta})`$ masks and columns for any fixed $`0\lt\delta\lt1`$, at a smaller constant in the threshold. The individual label frequencies can stay fixed.
* With polynomial positive width, [the face test](tags.md) forces both the lift cost of $Q$ and the nonnegative rank of its translation losses alone to be $`\Omega(D\log D)`$. With lift cost $`O(D)`$ it forces a witness at a single maximizing vertex below a width exponential in $`\sqrt n`$. These bounds hold after redesign, without summing overlapping ranks.
* [The centered test](center.md) retains the actual vertex dependencies but removes the sizes of the translation losses up to a factor two in the minimum cost. A centered variation has zero mass and zero translation moment. Only factors vanishing on the zero word throughout the winning face need be tested against it. A common small step from the face centroid then passes every factor. Conversely, absence of these variations permits a common dilation and at most the negative lift cost in extra factors.
* The logarithm of the number of target zero sets is [exactly of order](levels.md) $`D\log D`$. At this lift cost, counting all translation faces as well cannot give a larger order. A related structural consequence is $`2^{\Theta(h^2\log h)}`$ maximal binary matrices of real rank $h$ modulo row and column permutations. This compares to [Fiorini, Macchia and Pashkovich, Corollary 16 and Theorem 19](https://arxiv.org/pdf/1806.06011v1#page=7) for configurations. The saturation argument gives no such lower bound for two-level polytopes.

## Which stronger claims fail

Each row below starts from **any** successful input at cost $`a+b`$, and can use a minimizing input. Each failing dictionary costs at most $`a+b+O(D)`$ in the stated versions. The examples are different. In particular, the column requirements for a tie and the two-mask failures need not hold together.

| Test | Actual failure after the indicated additions | What repairs it |
|---|---|---|
| [Large tie](tie.md) and [both signs](balanced.md) | At $`d=\binom k2`$ tied vertices a dictionary can require $`d-1`$ negative and $d$ positive columns, and at least $d$ [masks](support.md#both-support-requirements-can-be-tight-at-once). It can pass any prescribed finite grid. The best entrywise relative error can be arbitrarily small. | Deleting any of the required columns, or adding one indicator, suffices. |
| [Two cubes](corners.md) | Even exact winner payments at every word can need $`2^{\Theta(D)}`$ translation-only additions. The obstruction uses a signed average of losing columns with a winning translation moment. It holds simultaneously against the final dictionary at almost all corners of a prescribed set. | The translation-only order is attainable. One joint factor also suffices. |
| [Separate additions](separate.md) | At a permanently losing vertex, arbitrary translation-only additions plus fewer than $`\mathrm{rank}_+(G)`$ word-only additions still fail. Here $G$ is the pure target table. | That many word-only rows with translations suffice. One joint row also works. |
| [Uniquely exposed vertices](exposed.md) | With $`u=r-2`$, even arbitrary added factors sharing fewer than $`R_u=\mathrm{rank}_+[g(\lvert I\cap J\rvert)]_{I,J\subseteq[u]}\ge(3/2)^u`$ nonnegative word functions on the marked rectangle still fail, with unlimited translation-only additions. One signed witness at a two-mask mixture uses a vertex that wins uniquely nearby. | One joint row of word width $`R_u`$ suffices. Purely word-dependent repairs cost between $`R_u`$ and the full target rank with translations free. |

The last three examples pay every pure row and every word at every winning translation exactly, and allow arbitrarily high relative precision on the whole table. The last two failures have positive translation loss at the witness. A dilation can matter there. The earlier [prescribed completion](../../reports/2027-01-01-completion.md) and [subtraction](../../reports/2027-01-01-residual.md) tests fix other data. Their conclusions and these conditional repair costs do not imply each other.

## Why the dual attack stops here

The cost in the model counts joint factors. The size of a common word representation is a separate quantity. Indeed in **any** exact factorization choose a maximizing vertex $`q_A`$ for each pure mask $A$. If the rows $`F_i(x,q)`$ all admit a common nonnegative word representation of width $w$, then

```math
     G_A(x)=\sum_i c_{Ai}F_i(x,q_A)
           =\sum_{\ell=1}^w\left(\sum_i c_{Ai}a_{i\ell}(q_A)\right)W_\ell(x),
```

so $`w\ge\mathrm{rank}_+(G)`$. This deduction alone says nothing about the number of factors $i$. In the exposed example even the original perturbed function already has word width at least $`R_u`$ by the neighborhood argument. A single replacement by its unperturbed version suffices. Thus finding a factor of large word width, requiring many separate additions, or distinguishing more target zero sets cannot by itself yield the stronger conclusion.

The clean counterexamples decide the proposed sparse, winner-only and separate-repair tests. Reopen the unrestricted attack with evidence that **multiple** genuinely joint contributions are incompatible across mixtures after all coefficients have been refitted. A distinct next test would couple the centered affine correction to two prescribed losing-column lists and check whether the *same* joint payment can supply both lists on their intersection. Any charge must survive replacing the whole dictionary. No claim above settles the larger-order or polynomial question.

## Verification and source scope

The linked arguments give local replay commands, exact finite tests, formal coverage, repository revisions, primary comparisons and gaps. Ten Lean files check 55 local statements at trust zero. Nine Python checks use only the stated family and small structural controls. General geometric placement, counting, compactness and asymptotics remain hand arguments. No independent verdict or priority is claimed. The related positive counts in [OUTER](../om-outer/orders.md), [SPLIT](../om-split/orders.md) and [SWITCH](../om-switch/orders.md) are credited separately from the signed tests. The restricted bounds do not assert any further objective transfer.

For the earlier transfer and rectangle comparisons I checked both arXiv and journal identifiers of [Braun et al.](https://doi.org/10.1287/moor.2014.0694) and [Kaibel and Weltge](https://doi.org/10.1007/s00454-014-9655-9), including the corrected valid-set condition. The S2AG CS v2 snapshot of 2026-11-10 (citing years from 2020, abstracts from 2018) returned 17 and 13 incoming matches respectively and no outgoing references. The cached OpenAlex citation lists of 2026-12-30 had 66 and 68 entries respectively. Other data included arXiv 316 with metadata through 2026-12-29 and Crossref to arXiv from 2026-07. The [disjunctness comparison](https://arxiv.org/pdf/1902.06002#page=24) uses the definition in the linked preprint. The offline match associates it with the [later edition](https://doi.org/10.1108/FTCIT-11-2025-0150), with 262 incoming S2AG matches and no outgoing S2AG references. The [2019 DOI](https://doi.org/10.1561/0100000099) was missed as a local identifier. Editions were not compared line by line. Local semantic results included stale material, so the direct proofs and cited versions govern these comparisons.
