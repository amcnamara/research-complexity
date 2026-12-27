# One delayed parity with partially predictable selectors

**REUSE · candidate · yes.** In the [assigned grid format](forecast.md), put $`p=k^2`$. There are $`k`$ blocks, each with five source ports per vertex and one target array. All $`6kp`$ bits are independent and fair. After the data, the $`k`$ selector bits choose the identity and one of two pairs of shear ports in each block. Return one XOR of all selected source times target products. The pair of selector vector $`b`$ and preparation $`P`$ is independent of the data, with arbitrary dependence within the pair.

Fix a finite machine with one local work head, pausable forward input, permanent marker, fresh independent coins, almost sure halting and one final answer $`A`$. Count work displacements $`M`$ from the prepared cut through halt. Write $`Z=(-1)^{A+Q}`$ for target $`Q`$. If $`\mathbb E_P\max_v\Pr[b=v\mid P]\le2^{-\epsilon k}`$ for fixed $`0\lt\epsilon\lt1`$, there are positive constants $`a,c`$ depending only on the machine and $`\epsilon`$ such that eventually

```math
\left|\mathbb E[Z\mathbf 1_{\{M\le a kp^2\}}]\right|\le 2^{-ck}.
```

In particular success $`1/2+\eta`$ for fixed $`\eta\gt0`$ implies $`\Pr[M\gt a kp^2]\ge 2\eta-2^{-ck}`$ and $`\mathbb E M=\Omega_{M,\epsilon,\eta}(kp^2)`$. This bounds the signed mass of fast executions before normalization. A rare fast event can have perfect conditional accuracy.

## Stronger statement and proof route

For $`0\le r\lt k`$, set $`d=r+1`$, $`L=\log_2(2k/d)`$ and let $`G_r`$ be the expected maximum conditional mass of any Hamming ball of radius $`r`$ given $`P`$. [The distance argument, (5)](distance.md) at `0c1312456149dab2f56a0837faec04423aca00a1` gives, for machine constants $`a_0,\beta\gt0`$ and **every** real weight $`|w(P,b,M,A)|\le1`$,

```math
\left|\mathbb E[Z w\mathbf 1_{\{M\le a_0dp^2/L\}}]\right|\le G_r+2^{-\beta dp}.
```

Taking $`r=\lfloor\delta k\rfloor`$ with $`0\lt\delta\lt1/2`$ and $`H_2(\delta)\le\epsilon/2`$ makes $`G_r\le 2^{-\epsilon k/2}`$ by Hamming volume. The general bound also controls a final prediction based on $`P,b,M,A`$ alone, since the weight can flip the answer sign.

1. Before seeing any selector, count targets with a selected source far away in work position under each possible orientation. Predict the cheaper orientation in each block. A coarse tiling and [the four-shear estimate](../tape-check-order/derivation.md) at `6966ce399a53c9731153b4da869d6fde832e0ff5` imply that at **every** fine offset, few separated targets and little movement force this one forecast to be near. A tile handling a fixed fraction of a block can be split at the bundle cut. Its saved contents are paid for by separated identity pairs.
2. Use [the complete record and sign estimate](forecast.md#the-complete-record-and-fresh-coins) at `9ca73456a1d0da8f6247a43b51d711c25e7983ba`. Monotone cursor counts, visit-indexed coins and exposed symbols allow whole classes of data to be combined by tile labels. Keep one separated source per distinct target. After separating a matching across two sides, freeze all other bits. Products sharing a free target now contribute only local signs. Orthogonality bounds the signed mass of a record, including incorrect paths.
3. For the fast-run bound select a cheap offset by bisecting the offsets and taking a child of smaller mean crossing count. Save the subtotal of each child's crossings on **each side** and both sides' movement totals. This preserves a rectangle and certifies every choice and the cap in $`O(\log^2 p)`$ bits. A cheap offset selected without its selection event could bias the signed sum. The [first proof](forecast.md#averaging-without-selecting-favorable-offsets) gives a separate bound using sampled offsets and earlier failure counts.

## Controls and receiving decision

* [Grid controls](controls.md) · `e5da0303f588d310cf959c39d30d8ff097eec194`. Early selectors from blank, or $`k`$ checked guesses, give $`O(p^2)`$ total time on the specified format. With just one fair independent selector controlling all blocks, success $`3/4`$ on every word is cheap and any fixed excess costs $`\Omega(kp^2)`$ expected movement. For one block the latter scale is $`\Omega(p^2)`$.
* Rare full revelation shows why the exponential error for the assigned law is on the selector scale. Revealing all but $`h=o(k)`$ selectors allows exact answers in $`O((1+h)p^2)`$ time. Separate independence of each of $`P,b`$ from the data fails even at exponentially small conditional guessing probability. Their combination can disclose every parity correction.
* [SYNTH transfer](slots.md) · `43a0ecc958a151843df25f3ba7ae993473e05d17`. Conditionally accept [the ordered slot graph and paid traversal](../tape-synth-layout/result.md) at `df549707aa6185660fb5533e25d6086a2b90ee46`. This distinct example uses the ordered expansion theorem as an external input. Repeating the slot parity for $`\lceil\log_2 p\rceil`$ blocks amortizes the two sets of masks. Early time on prescribed words is linear in length $`N`$, late expected movement is $`\Omega(N^2/\log N)`$ under the exponential guessing cap and fixed advantage. A separate padded format makes the early time linear over malformed strings too. The single-block uniform upper bound from blank remains $`O(p\log p)`$ here.

## Prior evidence and limits

The [budget result](../tape-reuse-budget/prediction.md) at `29149a4b945ab7e52f966b12ce6f75df042bd7f0` prices a path on exact common positives. The [one-bit error proof](../tape-reuse-bit/error.md) at `bfc15c7227a835e79cdadb4de12f96718a9d9bff` supplies visit coupling and signed estimates for one selector, with no movement filter inside records. Here one full computation must account for all blocks, arbitrary posterior dependence among selectors, shared targets and the actual filter. Counting sound accepting paths alone cannot treat the wrong answers.

[Krause, Savický and Wegener, TR99-011, Lemma 5 and Corollary 1](https://eccc.weizmann.ac.il/report/1999/011/download/#page=8) use inner-product signs and singletons in a fixed variable order. [Viola, manuscript of 14 October 2022, Theorem 6 and proof](https://www.khoury.northeastern.edu/home/viola/papers/tm.pdf#page=4) already verifies canonical low-crossing boundaries for a branching-program simulation. That proof uses the least-crossed boundary per range, with a tie rule. Here the work to certify a common offset is split by rectangle side, while only movement is capped and the predictor sees no selector. The [journal record](https://doi.org/10.4086/toc.2022.v018a010) and [ordered expansion preprint](https://arxiv.org/pdf/1108.2555v1#page=4) are separate sources. No claim of priority for boundary selection, sign cancellation or Hamming volume is intended.

Searches covered the shared index, ordered and shifted inner products, work-tape crossings, advice and ordered expansion. The local S2AG CS v2 of 10 November 2026, arXiv release 316 through 25 December and July 2026 Crossref-to-arXiv linkage are partial. Some vectors were stale. A broad local search exceeded temporary storage. The targeted title and citation queries recovered the Viola record with sparse incoming and empty outgoing lists. Priority for the combination remains open.

## Verification and next decision

Run here with the sibling mathlib build specified in [the first proof](forecast.md#verification-scope).

```sh
python3 -B formal.py
python3 -B filters.py
python3 -B grid.py
python3 -B slots.py
```

Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` checks the orthogonal rectangle bound, sampled aggregation and distance implication from the per-block inequalities. Axioms are `propext`, `Classical.choice` and `Quot.sound`. Python checks finite combinatorics and layouts. The global tape product, conditioning, geometric hypotheses and asymptotic costs are hand arguments. Independent review is pending.

**Decision.** Retain the signed bound for structural comparison. For review, try to violate the selection certificate with visits of unequal duration and a held input symbol, then check whether a small separated count forces the same prediction at every offset. For a transfer beyond this test the first gap is retaining cancellation under a different data law while giving a cheap early verification strategy on that same law. No circuit-table or complexity-class consequence follows.
