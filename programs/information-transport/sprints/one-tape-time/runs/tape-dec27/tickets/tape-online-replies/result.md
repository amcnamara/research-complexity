# One verdict with adaptive, erased queries

ONLINE · [Online obligation](../../../../../../OBLIGATIONS.md) · Candidate hand proof · Independent review and priority open

**Yes.** Polynomial query lengths and polynomial factorization norms for the two reply indicators on every split still force $`\Omega(n^2/(\log n)^{3/2})`$ unit work moves through one verdict, outside joint mass $`2^{-\Omega(n/\sqrt{\log n})}`$. This includes adaptive equality and disequality queries on polynomially long words. Neither the number of rounds nor the use of NO answers is restricted.

## What is charged

The input presents independent fair pairs $`(x_i,z_i)`$ in order. Require the exact bit

```math
\bigoplus_{0\le i\lt n} z_i
\left(\bigoplus_{j\ge0,\ 2^j\le i} x_{i-2^j}\right)
```

on **every** input, only at halt. The [fixed deterministic machine](visits.md#computation) has one pausable one-way input, one work head on a blank two-way tape, and one invisible append-only word erased by each stateless Boolean reply. Count all work displacements from preparation through pauses and post-marker computation. A free table for the reply is permitted. A table that can change the work head's position, read unfinished bits, or update other storage in one step is outside this model.

Let $Q$ bound submitted lengths on the paths being counted and $G$ bound both indicator norms for those lengths on all partitions of the query positions. Put $`p=\lfloor\log_2 n\rfloor`$ and $`L=\log_2(p+2)+\log_2(Q+1)+\log_2 G`$. With $`G\ge1`$ and $`L=o(n/\sqrt p)`$, the general lower bound is

```math
\Omega\!\left(\frac{n^2}{\sqrt p\,L}\right).
```

The exception bounds the probability of satisfying the cap **and** making too few moves, under the original input law. For the constants and all finite prices see [(9)–(11)](movement.md#finite-bound-and-price). The method charges actual movement without adding costs from overlapping time intervals. It neither imposes earlier answers nor simulates a sequence of online outputs.

## Proof and limits

1. [Exact records](visits.md#exact-form-of-a-class). Use one cheap boundary through halt, or two through a prefix stop with one strip snapshot. Each handover carries a cursor, final length and reply for a live word, with flags for continuation, emptiness or permanent abandonment. Fixing the record makes the emitted fragments functions of the two projections separately. A mixture realizes that record exactly when it passes the indicated tests on the assembled words. All internal calls use their actual predicates. This proves both directions even when a negative answer changes on an excluded mixture.
2. [Signed mass](factors.md#charging-true-answers). Charge a submitted word with a nonempty prefix crossing a handover once, whatever the number of visits it spans. Tensor the pulled-back indicator factors. The mixed rank $r$ gives an upper bound $`2^{-r/2}\prod_i G_i`$ on the mass of one exact record. The canonical movement logs allow [summation across different cuts](movement.md). A signed version allows fresh independent draws, with an error-dependent tail conclusion. [Hidden existential choices](prices.md#where-hidden-guesses-break-the-charge) destroy the local uniqueness argument, even for equality.
3. [Prices](prices.md). Paired local checks and separated labels give equality price one and complement price at most two. Exact prices include the mixed cases. A catalogue of $K$ positives buys at most $`K^{1/4}`$ for YES and $`1+K^{1/4}`$ for NO. The order is sharp for cardinality alone. For the [earlier single explicit output](../tape-online-mask/tables.md#head-moves-for-an-explicit-encoder) it sufficed to charge one attained good word. Here every named submission can impose a distinct condition, including on NO paths.
4. [Actual write costs](scale.md#length-movement-and-time-on-the-same-input). If the oracle tests truth tables of length $m$ against $`\lfloor m^\nu\rfloor`$ gates for fixed $`0\lt\nu\lt1`$, then even with unit-cost replies the maximum of moves and total submitted length is typically $`\Omega(n^{2-\nu}/(\log n)^{3/2})`$ without a length cap. This deduction uses the positive count and the sum of lengths on one run.
5. [SCALE obstruction](scale.md#first-missing-implication-for-scale). The receiver's fixed-prefix evaluation donors lie on a binary affine support consisting of YES inputs under its circuit premise. The support indicator has price one on every split. It pairs with all the donor mass against any genuine NO distribution. Thus a universal small signed bound for such tests fails there. Cheap prices also fail to imply full packet compatibility. There is no new raw-table lower bound here.

## Attribution and comparison

The supervisor proposed retaining each crossing predicate and tensoring its factors. The proof obligation addressed here was to justify that operation for selected tape histories and bound its price. The [preceding ONLINE proof](../tape-online-mask/movement.md) at `1bf3bfb56edb6797f34d62b24c02155bc8231bd6` supplied the two quantiles, signed rank and coin coupling. The [SCALE queries](../tape-scale-queries/queries.md), [polarity analysis](../tape-scale-queries/polarity.md) and [row source](../tape-scale-stream/travel.md) are read at `e5c3c1fbbb425c9c9680c17c0b348546336f9c27`. The projection method there preserves legal simultaneous packet combinations. Here a single record may exclude many mixtures and still have small signed mass on the independent pair law.

* [Cheung, Hatami, Hosseini and Shirley, 22 November 2022 text, pp. 7–8, (7)](https://morganfshirley.com/papers/gamma-2-separation.pdf#page=7) already multiply actual equality or complementary indicators down a communication protocol path and bound the factorization norm. This is the closest precedent for composing replies. Their parties and protocol tree are given. Here the split can depend on the path, a submitted word can be written in scattered fragments and a pending word can straddle the change of owner at the prefix stop. Only the named submissions enter the price. The [journal edition](https://doi.org/10.1007/s00037-025-00278-3) is indexed separately. The equation locator refers to the linked author text.
* [Lee, Shraibman and Špalek, Theorem 9](https://www.cs.columbia.edu/~tl2383/dpt.pdf#page=7) supplies the weighted trace formula used for sharp prices. The [basic spectral proof](factors.md) and the elementary constant-factor sparse estimate are independent of that formula. The same proof record locates the dyadic kernel in Clifford, Jalsenius and Sach §4.2, the induction in Cam et al. v2 Theorem 3, and the bilinear precedent in Beame et al. Lemma 6.1.
* [Cheraghchi, Hirahara, Myrisiotis and Yoshida, STACS 2021, Theorem 16](https://d-nb.info/1366627113/34#page=11) treat bounded-error one-tape time on raw tables of length $N$ at threshold $`N^\mu`$ for fixed $`1/2\lt\mu\lt1`$, with arbitrary oracles on query strings of length $`N^{o(1)}`$. See also [Remark 19](https://d-nb.info/1366627113/34#page=12). Here polynomial-length erased words can be admissible by their factorization norm, the input and decision problem change, and the primary charge is work displacement.

Shared program and historical searches included factorization norms, masks, splicing, polarity and oracle transcripts. The historical semantic index was incomplete. The offline academic graph used S2AG CS v2 dated 10 November 2026, citations restricted to citing years from 2020, July Crossref links and arXiv updates through 25 December. Reference and citation checks included the direct product and bilinear papers, the factorization preprint and the equality protocol paper. The equality conference DOI missed locally but its journal DOI resolved by title. The STACS and factorization journal identifiers had incomplete local coverage. Primary texts were checked separately. Neither these checks nor the derivations establish priority.

## Verification and next decision

[Factors.lean](Factors.lean) checks the tensor and vector pairing inequalities with the [reported toolchain and axioms](factors.md#formal-coverage). [The history audit](visits.md#finite-audit) tested 19,056 mixtures in 156 classes and found 4,408 false inclusions if only negative constraints were dropped. [The price audit](prices.md#finite-checks) covered 1,365 equality splits. The earlier finite geometry audit also passed. The two-sided replay, binary rank, source comparison and asymptotics are hand arguments. No independent review is claimed.

The recommended next decision is independent review of [(7)](visits.md#exact-form-of-a-class) and [(9)](movement.md#finite-bound-and-price). Adverse cases include erasure on a step that both crosses and ends the prefix, or erasure and later replacement within the visit ending at the stop. A separate transfer to SCALE would need a bound restricted to actual test families or different donors surviving all permitted cheap tests. The result leaves the registered obligation open for the original target order.
