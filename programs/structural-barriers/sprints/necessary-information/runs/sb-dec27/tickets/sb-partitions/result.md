# An exact criterion for sharing a report across adjacent rows

**REUSE · candidate equivalence.** On arbitrary public simple graphs, $`Q(G_h)=h/2+o(h)`$ holds exactly when one can set aside a **fixed set** of $o(h)$ rows and then draw a partition of the remainder with both properties below.

1. Every block in every draw has size $o(h)$, with one uniform bound.
2. The largest separation probability over remaining edges is $o(1)$.

The [proof](proof.md) uses $h$ private supplier bits for an arbitrary word in $`[h]^h`$ before the ordered equal or adjacent rows are known. The reader learns both addressed entries and selects either table bit after the report. There is one arbitrary binary table and one common decoder. All messages are fixed length, computation is free and correctness is deterministic and exact. The exceptional rows remain legal requests. Their lists and the common decoder are charged in the upper bound.

This proves the converse left open by [sb-separators](https://github.com/amcnamara/research-complexity/blob/fc85fc04dd5717f04f7c34986c4560a976406f1c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-separators/result.md). It explains why linear treewidth in a powered cube can coexist with negligible extra cost. For bounded maximum degree the criterion recovers [sb-neighbors](https://github.com/amcnamara/research-complexity/blob/7f5b5f22e3b90c30f0d1876357830d02d11e1701/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-neighbors/proof.md). There are only $O(h)$ edges, so some draw splits $o(h)$ edges. Edges at the exceptional rows also number $o(h)$. In reverse, the components after any successful edge deletion give a fixed partition once both endpoints of every deleted edge are set aside.

## How one fixed set works

The [local estimate](proof.md#what-the-same-protocol-implies-on-each-large-subset) probes the **same** code with a distribution of words injective on a chosen part. One supplier cell then supplies many balanced cuts of this part. A different part may need a different cell. Draw a balanced cut at each split. The chance of cutting an internal edge there is bounded by twice the sum of the two row deficits, where the deficit is the report length minus the size of the row's list, divided by $h$.

The key step is [equations (3) and (4)](proof.md#random-splits-with-a-cost-at-each-endpoint). Each row receives twice its expected cumulative deficit. The charges have small total because there are few splits in every history. A given edge can first cross only once, so its separation probability is bounded by the sum of its two endpoint charges. Removing rows with large **expected** charges fixes the exception set before sampling. Restrict the sampled blocks to the other rows, keeping the original probabilities for surviving edges.

**Why one large cell can be misleading.** For even $h$ and only equal requests, record one of two fixed alphabet halves per row. Send the table restricted to that half and let the reader use the offset. This is optimal at $h/2$. Every cell has $`(h/2)^h`$ words, yet each has at most two distinct row lists. Even a cell reached by a permutation word, in which every column is perfectly balanced globally, leaves a class of at least $h/2$ rows indistinguishable by all its membership cuts. This rules out obtaining the required block sizes by repeatedly testing membership in that single cell. The proof requires no distribution over supplier cells common to all parts.

**Why a fixed exception is useful.** On a star the expected size of the block containing the center is at least $`1+(h-1)(1-\eta)`$ if every edge splits with probability at most $`\eta`$. Setting aside just the center allows singleton blocks. The [upper bound](proof.md#reverse-direction-and-one-common-decoder) still answers every incident edge.

## A vanishing fraction of cut edges can still cost linearly many bits

Take $`n=t^2`$ and $`h=2n^2`$, with $t$ tending to infinity through the integers. Half the vertices form the rook graph on an $`n\times n`$ board, adjacent when distinct squares share a row or column. The rest form $t$ disjoint cliques of size $`t^3`$. Keeping each clique intact and splitting the board into singletons has maximum block size $`t^3=o(h)`$ and cuts a fraction

```math
\frac{n^2(n-1)}{n^2(n-1)+t\binom{t^3}{2}}\lt \frac2t
```

of all edges. Yet the optimum report has a linear excess.

To see this, consider any proposed exceptional set of size $z$ and distribution with block cap $b$ and maximum surviving separation probability $`\eta`$. We may assume $`z\lt h`$, hence $`b\ge1`$. Extend the partition by singleton exceptions. Independently of the partition take independent uniform board squares $X,Y$. The probability of a common block is at most $`b/n^2`$. Join them through $`(X_1,Y_2)`$, using two steps that are edges or equalities. Each endpoint of either step is marginally uniform, so the chance of hitting an exception on it is at most $`2z/n^2`$. Given any ordinary step, its separation probability is at most $`\eta`$. Separation of $X,Y$ requires separation on at least one step. Consequently

```math
1\le b/n^2+2\eta+4z/n^2
\le12\max\{z/h,b/h,\eta\}.
```

Thus the minimum $`\rho(G)`$ of that maximum is at least $1/12$, also immediate if $z=h$. By the [quantitative necessity bound](proof.md), $`L/h\ge\min\{1/(512\cdot12^2),1/(16\cdot12^3)\}=1/73728`$. Using $`\ln(2Q/h)\le2Q/h-1`$ gives

```math
Q(G)\ge\frac h2+\frac{h}{147456}-\frac72(1+\ln h).
```

The obstruction can also be expressed with edge weights. For a fixed exceptional set and block cap, the desired distribution exists at tolerance $`\eta`$ if and only if for **every** nonnegative weighting of the remaining edges some admissible partition cuts at most an $`\eta`$ fraction of the total weight. This is the thin-distribution duality of [Romero, Wrochna and Živný, v4, 17 September 2023, Lemma 4.3](https://arxiv.org/pdf/1911.03204v4#page=19), applied to the family of crossing sets. Weight concentrated on the board detects the obstruction that uniform weight on all edges misses.

## Verification

Run `python3 -B check.py` here. The [exact replay](check.py) includes the following separate tests.

* On six rows the equal-only control checks all $64$ cells and all $720$ permutations. Exactly $20$ cells are visited by permutations.
* A finite test of (2) through (4) uses sixteen rows, a hub and seven additional matched edges. It supplies local lists with union cap eight, varies the lists with the current part, and splits parts of size at least eight. All $742$ histories give $122$ distinct terminal partitions. For each of $14$ possible split nodes the test checks the joint probability of visiting it and using each letter against the product of reach and local probabilities. All $22$ edge probabilities agree with direct counting on the terminal partitions. At charge cutoff $1/4$ only the hub is removed and the maximum surviving separation probability is $6/49$. These are synthetic local inputs for the recursion. No exact eight-bit protocol or asymptotic threshold at this small size is asserted.
* For board side lengths two and three, the two-step inequality is checked for all $`116{,}027`$ choices of marked set and partition of the rest. The script also checks the dilution fraction at three scales.

[Charges.lean](Charges.lean) verifies the membership count in (2) and the finite averaging argument. In `from_histories` use $`t=T/h=\lambda`$. The function `visit` indicates the nodes reached in each history, `crossing` indicates the first separation at each node, and `apart` indicates distinct final blocks. The theorem produces a single exceptional set and the simultaneous upper bounds given the visit count, nonnegative losses and their local bound, the first-crossing and reach factorization hypotheses, and (2). The proof that the recursive experiment meets those hypotheses, the injection estimate and the construction of a decoder are hand arguments. All seven `#print axioms` checks use only `propext`, `Classical.choice` and `Quot.sound` in Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Replay from this directory with the pinned sibling packages.

```sh
file="$PWD/Charges.lean"
root="$(git rev-parse --show-toplevel)"
packages="$root/../math/.lake/packages"
(cd "$root/lean" && LEAN_PATH="$(printf '%s:' "$packages"/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$file")
```

## Prior work and decision

* [Romero, Wrochna and Živný, v4, Definitions 4.1 and 4.2 and Lemmas 4.3 and 4.4](https://arxiv.org/pdf/1911.03204v4#page=19) supply the distribution and weight terminology. Taking deletion sets to be crossing edges gives components of at most the block cap. Conversely taking components of a deletion only reduces the crossing probabilities. Their class property uses a cap depending on the tolerance, uniform across graphs. Here the cap can grow sublinearly with the graph order, and one fixed exceptional set is allowed. For instance, growing disjoint cliques of sublinear size need no cuts here. A fixed cap $K$ can keep at most $K-1$ partners of a vertex with it in a clique, forcing some edge's separation probability toward one as clique size grows.
* [Radhakrishnan, JCTA 77, 1997, pp. 161–164](https://doi.org/10.1006/jcta.1996.2727) supplies the entropy proof of the permanent inequality. The earlier injection estimate uses it on the alphabet visited by the chosen part. The additional step here identifies a distribution on row partitions by adding the expected losses at vertices over the recursive splits.
* [Harangi, Niu and Bai, v3, 18 August 2023, Theorems 2.10 and 2.15](https://arxiv.org/pdf/2208.14899v3#page=9) compare inclusion probabilities with product covers for given set systems at positive allowed exceptional probability. This criterion charges exact coverage of every word as the alphabet grows, with a separate union constraint for each legal row pair.

The 27 December 2026 literature check used the published program index, historical search, semantic paper search, local full texts and the academic graph. Queries covered fractional edge fragility, weighted hyperfiniteness, random partitions, graph entropy, side information, report covers and the permanent bound. The academic snapshot included arXiv changes through 25 December and S2AG CS v2 from 10 November, with CS endpoints and citing years from 2020. Reference and citation queries included both journal and arXiv identifiers for the distribution and graph entropy papers and the journal identifier for the permanent proof. Some reference lists were empty and historical vectors were stale. The comparison uses the linked versions. Priority and independent verification are open.

**Decision.** Retain the partition criterion for the exact deterministic model. A review should first test (1) at small relative part size and (4) when histories leading to the same part differ. A separate quantitative question is whether the dependence on $`\rho(G)`$ in the necessary and sufficient bounds can be matched. There is no conclusion about noisy answers, the time to compute the code or unrestricted computation.
