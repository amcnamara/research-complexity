# Does a published length bound cover the supplied proof?

**Specific obstruction.** None of the independent negative statements checked covers a supplied fixed-depth threshold-Frege proof of a Resolution size lower bound. The [closest theorem on a refutation statement](resolution.md) requires an outer Resolution refutation. The recent Frege results below change the allowed lines, proof shape or formula family. No correction resolving those differences surfaced.

The comparison uses the proof-system distinctions in the [brief](../../../../SPRINT.md) at `bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699`. It excludes the three opening papers and geometry. I checked the outer proof alphabet and resource first. A failed comparison stops at that premise. Further details below describe the cited statements in their own settings.

## A control with matching Resolution syntax

[De Rezende, Fleming, Janett, Nordström and Pang, STOC 2025, Theorem 2.10, p. 1377](https://jakobnordstrom.se/docs/publications/TrulySupercriticalTrade-offs_STOC.pdf#page=7) passes the clause-alphabet test for ordinary Resolution. The first difference is the resource. On the theorem’s $8$-CNF family, for integer parameters with $`3\le c\le k-1\lt n/(2\ln n)`$, size at most $`((m+1)/2)^{k+c}`$ forces depth $`\Omega(n^k)`$. The same implication appears in [v1, Theorem 2.8, 21 November 2024](https://arxiv.org/pdf/2411.14267v1#page=11). The [proceedings](https://doi.org/10.1145/3717823.3718271) are from June 2025.

To test whether the depth inequality alone excludes all proofs under the cap, set $`m=n`$, $`k=4`$ and $`c=3`$. These parameters are eligible for all sufficiently large $n$. The cap grows as $`\Theta(n^7)`$. A numerical pair of size $`n^6`$ and depth $`n^5`$ lies below that cap, respects depth at most size and exceeds any fixed constant times $`n^4`$ in depth for sufficiently large $n$. This checks compatibility of the inequalities only. It asserts no proof with those parameters.

## Four controls for threshold Frege

| Published statement | What it bounds | First limit on applicability |
|---|---|---|
| [Lu, Santhanam and Tzameret, ITCS 2026, Theorem 1, p. 99:6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol362-itcs2026/LIPIcs.ITCS.2026.99/LIPIcs.ITCS.2026.99.pdf#page=6), 23 January 2026 | For each prime $p$, an explicit DNF sequence of **unknown validity** has no polynomial-size $`\mathrm{AC}^0[p]`$-Frege proofs. | Modular Frege lines. This statement gives no threshold-Frege bound. The sequence may depend on $p$, and its validity is not a conclusion. |
| [Håstad and Risse, SIAM Journal on Computing, Theorems 4.1 and 4.3](https://people.kth.se/~johanh/KilianTseitin.pdf#page=15), 16 October 2025 | Ordinary bounded-depth Frege on grid Tseitin formulas with an odd charge at every node. The two resources are detailed below. | Ordinary Frege lines without threshold gates. Even in the ordinary Frege comparison, the statement concerns the grid family. It does not identify a formula expressing a Resolution length bound. |
| [de Rezende, Engström, Ghannane and Risse, ECCC TR26-078, Corollary 4.8](https://eccc.weizmann.ac.il/report/2026/078/download/#page=15), 17 May 2026 | Tree-like Frege with line size $`n^{2-\epsilon}`$. In the stated parameter range the length lower bound $`n^{\Omega(D)}`$ holds asymptotically almost surely for the specified random graph family. | The quantified proofs are tree-like with a per-line bound. The comparison supplies no such tree restriction or matching line cap. The probability concerns the formula distribution, with the lower bound applying to every qualifying refutation. |
| [Itsykson, Podolskii and Shekhovtsov, CCC 2026, Theorem 6.4, p. 13:23](https://drops.dagstuhl.de/storage/00lipics/lipics-vol383-ccc2026/LIPIcs.CCC.2026.13/LIPIcs.CCC.2026.13.pdf#page=23), 23 July 2026 | On a particular family, every $`\mathrm{Res}(\oplus)`$ refutation of size $S$ has depth $`\Omega(n^2/(\log^2 n\log S))`$. | The proof system is Resolution over parities. The depth bound concerns the refutation. It gives no bound on the depth of formulas allowed in a Frege line. |

### A size check within one paper

For the same $`n\times n`$ grid, [Theorem 4.1](https://people.kth.se/~johanh/KilianTseitin.pdf#page=15) bounds **total size** below by $`\exp(\Omega(n^{1/d}/\log^4 n))`$ at depth $`d=O(\log n/\log\log n)`$. [Theorem 4.3](https://people.kth.se/~johanh/KilianTseitin.pdf#page=17) bounds **line count** below by

```math
\exp\left(\Omega\left(\frac{n}{((\log n)^{O(1)}\log M)^d}\right)\right)
```

when the lines have size $M$ and depth $d$. An upper bound on line count alone supplies no value for $M$. Reading the first theorem’s total size as a line count would lose this condition.

### What the quantifiers allow

A length lower bound for every proof of a specified formula rules out individual proofs below that bound, regardless of uniformity. It says nothing about the existence of longer proofs. A statement excluding a polynomial size bound for a sequence need not exclude small proofs at each index. Neither assertion by itself concerns a uniform operation on a given proof. No shared formula, outer proof system and conflicting length cap were identified here.

## Evidence and search limits

* The [ITCS publication](https://doi.org/10.4230/LIPIcs.ITCS.2026.99) agrees on the prime and validity qualifications with Theorem 1.1 in [TR25-134](https://eccc.weizmann.ac.il/report/2025/134/download/#page=6) and [arXiv v1](https://arxiv.org/pdf/2509.16824v1#page=6). The [SIAM version](https://doi.org/10.1137/22M153851X) controls the grid bounds. The [authors’ version history](https://arxiv.org/abs/2209.05839) records an improvement in v2 and a near-final v3 on 28 October 2025.
* For the tree-like result the source is the [published technical report](https://eccc.weizmann.ac.il/report/2026/078/). Its Corollary 4.8 matches the restrictions in [arXiv v1](https://arxiv.org/pdf/2604.28172v1#page=15). The [FOCS program](https://focs.computer.org/2026/main-program/) establishes the listing only. I did not verify a separate proceedings text. In the [CCC publication](https://doi.org/10.4230/LIPIcs.CCC.2026.13) the depth dependence agrees between Theorems 1.4 and 6.4. I could verify the [earlier report record](https://eccc.weizmann.ac.il/report/2026/018/) only.
* On 31 December 2026 I searched for refutation statements, Resolution lower bounds, threshold Frege, bounded-depth Frege, proof length and corrections. I checked primary records, web and paper searches, and relevant entries in the 2026 [ITCS](https://drops.dagstuhl.de/entities/volume/LIPIcs-volume-362), [CCC](https://drops.dagstuhl.de/entities/volume/LIPIcs-volume-383), [LICS](https://drops.dagstuhl.de/entities/volume/LIPIcs-volume-380), [STOC](https://acm-stoc.org/stoc2026/toc.html) and FOCS listings. Searches for errata, revisions and withdrawals did not identify an applicable correction. The recent [October](https://arxiv.org/abs/2610.40397) and [December](https://arxiv.org/abs/2612.22450) modular-Frege preprint records each listed v1 only. Neither was used as published evidence.
* Public semantic search and `scholar find` were supplemented by `scholar cite` on the arXiv and DOI records where available. The local sources reported S2AG CS dated 10 November 2026, Crossref-to-arXiv through July 2026 and arXiv updates through 29 December 2026. The local citation graph missed the MFCS DOI, gave nine citing records for its arXiv entry and had no references for either ITCS identifier. The local snapshot misses the last two days. Unindexed editions and incomplete citation links also limit coverage.

**Disposition.** The cited limitations stop at the listed differences. This bounded search cannot establish that no matching theorem exists. The missing evidence is a published limitation on the same outer proofs, statement encoding, depth, size measure and quantifiers. The assessment concerns theorem scope only. Proof correctness and priority remain unassessed. No formal verification or computational experiment was performed.
