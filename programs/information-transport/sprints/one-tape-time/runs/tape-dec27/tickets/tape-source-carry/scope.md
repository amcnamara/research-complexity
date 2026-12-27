# A carried state changes the fixed-word error

**Decision for [source](../../../../../../OBLIGATIONS.md).** Yes. Even one fresh fair coin per observed bit allows superpolynomially small false acceptance on each fixed NO word. With common schedules the optimal exponent is determined up to absolute factors. The obstruction to local scores therefore needs its local description of the acceptance event. Small state count alone cannot replace it.

## Assumptions and result

Use one law per length and threshold, before the hidden transformation or the word. Observe each bit once, in the December order with all $n$ lanes, and give one answer at the end. The layer number and deterministic tables are free, with at most $N$ carried states at any cut. Assume $n$ is a sufficiently large power of two and

```math
N=2^n,\qquad 2^{21}n^3\le S\le N/(64n),\qquad
d=n-\log_2 n,\qquad f=\lfloor\log_2 S\rfloor,\qquad H=(2f+6)S+f+2 .
```

Completeness at least $`1/2`$ is required for every padded identity table $`y_i=\iota(Au_i)`$ with undisclosed invertible binary $A$ acting on the $d$ row bits. Only this family is required. The error $`\rho`$ is the largest acceptance probability among all **fixed** words outside the original catalogue $Y$ of all circuits with at most $S$ gates, viewed as tables.

* [Shared schedules](shared.md) can reuse random coefficients in distant layers. The minimum possible error $`\rho_*`$ satisfies $`\log_2(1/\rho_*)=\Theta(H/\log_2(N/H))`$. The upper bound on error even has perfect completeness. The converse fixes a family of shears and the segment boundaries before drawing the schedule. It applies also to fresh coins.
* [Fresh independent transitions](fresh.md) give perfect completeness and $`\rho\le\exp(-\Omega(Sf/n^2))\le N^{-\Omega(\log n)}`$, including the storage for unfinished coin draws. The optimal exponent for this variant is unresolved here.
* [The common statistic](changes.md) has minimum $`\Theta(Sf/n)`$ outside $Y$. Its exact expansion uses the Gray bit of the **ordinary** address and an ordinal phase. The observed order never changes. The schedule proof uses independent projections of comparisons in the most frequent groups. With fresh coins, the issue is contention among overlapping comparisons. A sufficient rejection event depends on marks in only two adjacent blocks of a band, even if earlier occupancy has a long history.

These are structural existence and lower bounds on distributions and cut partitions. The converse finds a fixed false word by counting. It gives no efficient way to find that word.

## First failure for the polynomial family

Use [the original padded power basis and gate proof](../tape-source-orbit/orbit.md) at `1d7b9ceaeadb3200f067cf95050aed8131ea33c1`. In characteristic two every polynomial of degree at most two is affine over the binary field. For each fixed row change its increments in a group agree. Take instead $`P(X)=X^3`$, of allowed degree because $`K=r\lfloor\log_2 r\rfloor\gt3`$ for $`r=\lfloor S/(64n^2)\rfloor`$ in the window. This is a YES word under every allowed transformation.

In group $h$ let $a$ be the padded image under $A$ of the vector of ones in bits zero through $h$ and zeros elsewhere. It is nonzero. Each comparison has two earlier arguments $`x,y`$ from the rows immediately preceding distinct occurrences. Their low $`h+1`$ address bits before the transformation agree, since both indices have the form $`(2k+1)2^h-1`$. Therefore $`x-y`$ is nonzero and different from $a$, by injectivity. The difference between the two cubic increments is

```math
((x+a)^3-x^3)-((y+a)^3-y^3)=a(x-y)(x-y-a)\ne0.
```

Thus **every** comparison changes, giving $`b=M-1-d`$ for $`M=N/n`$. Both laws have acceptance below $`1/2`$ for this valid donor at large lengths, by their estimates in terms of the changes alone. The first failed implication is completeness, before any fixed-word estimate or motion argument. [Cubic.lean](Cubic.lean) checks the field identities and nonvanishing from the three inequalities.

## Which premise changed

* **Exchange of periods.** The [one-threshold obstruction](../tape-source-orbit/trade.md#finite-bound) at `1d7b9ceaeadb3200f067cf95050aed8131ea33c1` needs only identity donors. With the earlier window size and $`nS^2\le N`$ it forces a fixed NO probability at least $`1/12`$ for one branch under the stated completeness. This contradicts both small error guarantees above if such a representation is imposed. A two-endpoint parity already explains the failure. At a comparison with endpoints far enough apart, two parents can have projected increments $`(0,0)`$ and $`(1,1)`$. Exchanging one endpoint gives $`(0,1)`$ and $`(1,0)`$, failing in both directions. Preserving the sum of observations across the two words cannot preserve that equality. The cut state may carry the first projected value until the other arrives. No local certificate for its entire preimage is assumed.
* **Preliminary identification.** The [prefix and transcript bounds](../tape-source-orbit/identification.md) at the same revision condition on locally certifying a later decision. Here no transformation is identified. Even the shear subfamily in [the converse](shared.md#shears-and-segment-lengths) has $`L\gt N`$ members. A single cut state cannot identify them all for a fixed schedule. The state can still certify partial agreement without naming any parent.
* **Earlier repeated comparisons.** The [published control](../tape-source-repeat/scope.md#a-stronger-completeness-test) at `9cb6ebaf7bc2d657cb167f1d7cff7fbd2084be4b` has a physical clock for the original untransformed source. Its adjacent pieces disagree on the hidden shear that toggles a low target bit in alternate blocks. The first differences used here stay constant within each group under *every* shear. The cubic calculation shows the cost in donor coverage. Neither guarantee supplies the missing one in the other model.
* **Random pairs.** The [three-block counterexample](../tape-synth-error/transfer.md#a-reversible-pairing-with-one-predetermined-interval) at `c1a7629ccba807b8c168d8277e5c0c3e452518a9` keeps the two donor marginals uniform while changing their pairing with the coins. Here the product of shear choices and the map to words are fixed across all schedules. The product count bounds the fraction of this **same** space accepted in each favorable schedule. No probability of a coin-dependent word is transferred to a fixed word.

## Physical scope and next decision

The layers are indexed by the bit position without keeping that position in the state. The common law additionally pays external schedule bits that several nonadjacent layers can read. The fresh law has no such access, but retains the free layer index and fixed layer-dependent transition maps. A table of maps with $N$ layers and width $N$ can have order $`N^2`$ entries. Compiling the layer and carried label into a finite control by taking their product gives only an $`N^2`$ state bound. Charging the index on a tape instead would require proving access to it and to the live labels with actual one-head motion, including any stalls. These proofs do not supply such access or a physical linear running time. In the reverse direction a tape cut can have many more configurations than the finite width here.

A [nondeterministic circuit guess](../../../../../../LITERATURE.md#what-the-recent-preprints-already-claim) can depend on the desired accepting path. Sampling a description independently and verifying its table exactly assigns mass to at most one word per description, so the sum of completeness probabilities on $L$ distinct parents is at most one. The existence of accepting guesses on all parents does not ensure the average completeness used by the cut count. Conversely the present laws tolerate positive false acceptance. Neither one is a zero-error decision or a lower bound on the time of guessed paths.

**Recommendation.** Retain the local-score theorem with its original hypotheses. A distinct continuation would test whether including the cubic orbit already enforces a larger error when width counts all cross-position state at a fixed observation order. A tape implication would separately require a bound that charges head motion or explains why position-specific updates can be supplied. The source obligation remains open for the full model.

## Prior art and limits of the search

The assigned proposal supplied the trailing-zero grouping, changes, correction question and common projections. The contribution tested here is their quantitative combination with shared address chunks, the converse from many segments and the contention analysis for fresh coins.

* [Khanukov v1.0.1](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Distribution.lean#L15-L42) supplies the order and polynomial source. [The gate description bound](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Circuit.lean#L135-L148) counts the entire catalogue. The present claim restricts only the completeness promise and allows a probability of false acceptance.
* [Ibrahimov et al., arXiv 1703.07184v2, pp. 2–3](https://arxiv.org/pdf/1703.07184v2#page=2) specify stochastic transitions separately for each level and observed bit. The fresh model here takes the identity order, a deterministic initial state and a fair bit per layer. A distribution on complete deterministic schedules can additionally correlate distant layer choices.
* [Roughgarden, lecture notes, public equality example](https://theory.stanford.edu/~tim/w15/l/w15.pdf#page=98) gives the binary inner-product comparison. [Lalonde, Mande and de Wolf, FSTTCS 2023, Claim 16](https://pure.uva.nl/ws/files/180321373/LIPIcs.FSTTCS.2023.32.pdf#page=10) use random binary linear codes and distance concentration. The present constant-distance list needs only a direct first-moment estimate. [Communication Complexity of Equality and Error-Correcting Codes, FSTTCS 2025, Theorem 35](https://drops.dagstuhl.de/storage/00lipics/lipics-vol360-fsttcs2025/LIPIcs.FSTTCS.2025.37/LIPIcs.FSTTCS.2025.37.pdf#page=11) treats the public randomness and communication costs of equality. A single cut here need not separate all off-diagonal pairs into NO words. Many spliced words can remain in the catalogue.
* [Tight Ordered Width for Exponential-Threshold MCSP, rStation v3, 8 November 2026, Sections 1 and 5](https://rstation.ai/problems/computer_science/papers/2) states a tight logarithmic width bound for exact ordered computation at fixed exponential thresholds. Its proof uses injective restriction on both sides of a cut and an identity submatrix. Its scope excludes bounded-error programs. Here completeness covers only the identity orbit, and the proof multiplies alternatives from many segments without assuming any particular off-diagonal word is forbidden. This is a comparison to the posted argument, with no independent certification of that result.

The 27 December UTC search checked the program index for donor schedules and one-tape comparisons and the shared history for randomized tests, ordered programs and equality. Local semantic vectors were stale. The academic index used CS S2AG v2 dated 10 November 2026, the July Crossref links and arXiv metadata through 25 December. Searching probabilistic OBDDs recovered the 2017 preprint and a 2018 conference record under [a different title](https://doi.org/10.1007/978-3-319-94631-3_15), with one and ten incoming S2AG records respectively. Their equivalence was not assumed. The 2023 equality DOI missed in that index, but arXiv `2107.11806` returned three citing and nineteen cited records, including the later 2025 comparison among the citing records. A title search missed the rStation item found on the web. Coverage of older and recent material is incomplete. Priority remains open.

## Reproduction and standing

This is candidate evidence for independent review. See the [change proof](changes.md#formal-coverage), [shared result](shared.md#what-lean-checks) and [independent-coin result](fresh.md#formal-scope) for the split between hand and machine verification. In a clean scratch directory with the stated mathlib and Lean 4.19.0, copy the nine Lean modules and include that directory on `LEAN_PATH`. Compile GrayRows, GateBudget, Capacity, Periods, FixedWord, Thresholds, Crowd, Bands and Cubic in order with the [given flags](changes.md#formal-coverage). All 34 axiom reports were subsets of `propext`, `Classical.choice` and `Quot.sound`. No tape simulation or end-to-end formalization is claimed.

Run `python3 -B controls.py` in this directory. The [finite checks](controls.py) cover identities and counts only.

* 17,410 one-group binary row expansions, including both Gray phase counterexamples.
* 392,308 interval incidence and band checks through thirteen row bits.
* 1,048,576 partition and size checks on nine abstract parents with two binary boundary labels.
* 31,434 threshold checks at both ends of every nonempty integer-log interval for $`8\le p\le13`$, counting singleton endpoints once.
* 4,057 checks of the label, buffer and interference inequalities for $`40\le p\le4096`$.
