# Evidence for the surplus comparison

[Construction and order of growth](proof.md) · [Sharp loss under fixed projections](loss.md) · [Proof register](../../../../../../OBLIGATIONS.md)

**Claim for review.** For $n+2$ pigeons and $n$ holes, all real identities in the twin-literal model cost at least $`(1/2-o(1))n2^n`$ in total coefficient size in either convention. With functionality the order is sharp. A separate extremal statement concerns the optimal loss under prescribed projections on maps. A direct test for review is to try to change the full interaction while keeping every deleted-row marginal, then compare the two complementary boxes in (4). Check the pinned estimates on indicators with highly unequal sizes. The norm bound (5) concerns **only the unpinned form**.

## What was known

* [Potechin and Zhang, ICALP 2024, 2 July](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), peer-reviewed proceedings, Theorems 1–2, Definition 15, Lemmas 16 and 19, Corollary 21 and §4 question 1. Their lower estimate is $`\Omega(n^{3/4}(2/\sqrt e)^n)`$ on $n+1$ rows. For indexing the earlier [arXiv v1](https://arxiv.org/abs/2205.03577v1), 7 May 2022, uses the pigeon count as its size parameter. We use hole count throughout.
* [Tripodo, Hexagon v1](https://hexagonmath.org/2611.01187v1), 27 November 2026, external preprint. Its Definition 1 and Corollary 6 match the two column families here. Proposition 14 and Lemma 15 already sandwich functional mass within a polynomial factor. Theorems 1–3, 7 and Corollary 16 study much wider ranges. In particular neither exponential growth at two surplus pigeons nor the functional upper certificate is claimed as new. The deposit reports a Lean companion and no human review. We did not audit that companion. The upper identity used here is derived explicitly and the lower proof does not invoke the preprint.
* [Carlen, Lieb and Loss, Theorem 1.1](https://arxiv.org/abs/math/0508096v1), published March 2006, and the symmetric case of [Friedland, Theorem 1](https://arxiv.org/abs/1110.5689v3), version of 25 November 2012, give established tools on permanents and symmetric forms. Both special arguments are included. Our proposed improvement consists of the compatible centered extension, the resulting polynomial-factor gain in the lower estimate and the sharp loss under the projection constraint.

**Priority remains unresolved.** The starting snapshot was `bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1`. See `metrics/2026-12-25-circuits/documents.tsv` and `citations.tsv` there, seed `W4280585395`. Searches included pigeonhole total coefficient, functional pigeonhole coefficient mass Nullstellensatz, permanent and projection terms. The local search with semantic retrieval used paper vectors and lexical fallback on stale shards. Offline scholar searches used S2AG CS of 10 November 2026, July 2026 Crossref links and arXiv metadata through 23 December. The arXiv citation query resolved one citing work on unary Sherali–Adams, the proceedings DOI lacked a resolved corpus ID, and the local seed listed two citing works. Public searches including [the aiXiv question index](https://aixiv.online/problems/potechin-zhang-question-on-nullstellensatz-coefficient-size-for-pigeonhole-princ) led to Tripodo's primary text. These are partial snapshots. No independent replication is asserted.

## Replay and coverage

From the repository root, with the local Mathlib package build at revision `c44e0c8ee63ca166450922a373c7409c5d26b00b` and the pinned Lean 4.19.0 toolchain,

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus
python3 "$d/check.py"
python3 "$d/upper.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Surplus.lean")
```

* [Direct sums](check.py) compare all representative boxes through four holes with the permutation expression. They test (4) even after adding a nonzero multiple of a tensor power of the difference of two point masses, which has zero projection on every deletion. The centered variance identity and mean inequality are checked for every possible set size and membership of the distinguished hole from two through 64 holes.
* [Upper expansion](upper.py) builds the actual signed cubes, merges, checks each source and evaluates the identity on every board for one and two surplus rows through three holes. At two surplus rows, exact costs after merging are $7/2$, $41/3$ and $44$ respectively. These are upper certificates only.
* [Lean](Surplus.lean) checks `Surplus.collision`, `Surplus.collisionBound`, `Surplus.cost` and `Surplus.complement`. The printed axioms for each are `propext`, `Classical.choice` and `Quot.sound`. In the first two take $u,v$ to be $n$ times the two singleton indicators, $I$ the $n$ other pigeons and $w$ the signed weights. The set $J$ indexes **omitted** rows. The hypothesis `Cutoff` follows on paper from (2), using injectivity through $n$ rows and zero centered moments above $n$. The free and pinned moment hypotheses with $`b=2^{-n}`$ are supplied by the permanent estimates. Use `cost` with $`s=n^2`$ and $`B=(1+10n)b`$. The complement theorem uses only vanishing with at least two omissions. Construction of the weights, identification of Boolean columns, the analytic estimates, sharp asymptotics and upper construction remain hand arguments.

**Next decision.** Independent review of the finite lower bound and complementary obstruction is warranted. The next distinct comparison is whether the plain axioms alone admit a comparable upper bound at $n+2$. A proof must account for rows occupying several holes even when no hole collides. Restricting input boards to maps would leave that question unanswered.
