# Replication of the exact square degree

**Replicated.** For every $`n\ge1`$, the minimum degree is $`3n-2`$ for both real and integer lists. I found no discrepancy in [the pinned equations (19)–(22)](https://github.com/amcnamara/research-complexity/blob/72d60e643b30a47e719a36622f4df64427c180ee/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-rectangles/degree.md). This PARITY return is separate from formal CHECK. It supplies an independent argument and a Lean theorem for the same threshold over any nontrivial commutative ring.

## What was tested

Use one finite list on the entire cube of $`n^2`$ independent cells. Each consistent term fixes an all-one row, an all-zero column or one of the two alternating rectangles, with arbitrary additional zero or one literals. Its degree counts all distinct prescribed cells, including the source. Discard contradictions, merge identical cubes and drop zero coefficients before measuring the maximum. There are no auxiliary variables, errors, mass limits or support caps.

* The [initial disclosure and adverse test](freeze.md) preceded the pin. I checked the supplied revision against `origin/main` without displaying its proof. The [independent derivation](independent.md) and [test program](check.py) were on `origin/main` at `14590c8342504b7ee1ac2ccf5f7bdab340196f1c` before I displayed the source. The lower-bound Lean file also passed before that display. Its pre-comparison blob was `02241844bff12913c89ada8c6feec6085b6cbc6a`.
* The [source comparison](comparison.md) checks the pin `72d60e643b30a47e719a36622f4df64427c180ee`. The proof averages designated row contributions on nested boards and corrects an ordered-domain forest identity on the full cube. I tested the reciprocal difference, the star pivot, the replacement order and the join isolation in [a separate program](controls.py).
* The independent lower bound pairs every candidate term with a signed union of nested boards, retaining tied boards just once. On the family for a designated row, fewer than $`2n-2`$ additional cells leave one bit free. Its two settings cancel. The constant pairs to a unit, so the argument survives even in characteristic two.
* At side three the full degree-six evaluation matrix had rank 452, rising to 453 when the constant was adjoined. On just the 230 nested boards the corresponding ranks were 222 and 223. At degree seven the constant raised neither rank. The independent tree supplied actual integer lists. All boards through side four and all leaf masks through side eight passed.

## The same list attains the degree with unit coefficients

The independent upper argument compares the two first remaining contestants, discards the loser and finally scans the survivor's untested opponents in reverse order. At a first failed test the earlier losses certify all four cells of an alternating rectangle. Each leaf fixes its entire path. All inputs follow exactly one path, and two different leaves conflict at their first divergence. Hence the expansion is one static list, and merging changes no coefficient.

Here is my count, obtained after the degree comparison. Count first the leaves ending the elimination stage with a row survivor. If no row was eliminated, there is one leaf. Otherwise let $h$ be the number of eliminated rows and $q$ the number of columns eliminated before the last row loss. The prefix preceding that loss can be interleaved in $`\binom{q+h-1}{q}`$ ways, since the last row loss itself is fixed. The remaining $`n-q`$ columns all lose to the survivor, leaving $q$ fresh tests. There are $`q+1`$ outcomes according to the first failure or all successes. Column survivors give the same count. For $`n\ge2`$ the list length is

```math
\begin{aligned}
2+2\sum_{q=0}^{n-1}(q+1)\sum_{h=1}^{n-1}\binom{q+h-1}{q}
&=2+2\sum_{q=0}^{n-1}(q+1)\binom{q+n-1}{q+1}\\[0pt]
&=2+2(n-1)\sum_{q=0}^{n-1}\binom{q+n-1}{q}\\[0pt]
&=2+(n-1)\binom{2n}{n}.
\end{aligned}
```

For $`n=1`$ this gives the two singleton literals as well. Every coefficient is one. Thus support and mass of this list coincide and are $`2^{O(n)}`$ at the exact degree. No assertion of minimum mass follows.

**Overlap discovered after the freeze.** The [ORDER joint construction](https://github.com/amcnamara/research-complexity/blob/96902b28d5d8d06231f20b8dfd878c721840291c/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-joint/proof.md) at `96902b28d5d8d06231f20b8dfd878c721840291c` had already given this tree and count before my assignment. I found it in the published records after preserving the independent tree and checkpointing the count. This is an independent rediscovery. It answers the simultaneous upper-bound question in [the original handback](https://github.com/amcnamara/research-complexity/blob/5a2aeca486130796e2b1f137203e01d8fac027d5/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-rectangles/verification.md). The joint file's rectangular extension and other proof systems are outside this replication. The [earlier check of (12)](https://github.com/amcnamara/research-complexity/blob/4715b6c06a007799cd3e000b13932157c4961b6e/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-fifteen/review.md) addressed the earlier lower bound and excluded later proofs.

## Formal coverage and replay

[Low.lean](Low.lean) defines a mask by a finite set of fixed coordinates and their desired truth values. A checker may be written with either ordering of the two rows. Its four required bits force distinct rows and distinct columns. The signed test indexes **zero** sets, with the same sign as for one sets because the number of free bits is even. The theorem `row_test` handles the shared boards. The lemmas `missing` and `annihilate` handle all extra literals. The theorem `lower` finds a nonzero coefficient on a term meeting the threshold.

[High.lean](High.lean) proves that splitting on a fresh cell preserves a pointwise sum, that the descending scan certifies a source, and that the elimination histories maintain the witnesses for this scan. Theorem `Cube.upper` produces one finite list of positive units that works simultaneously for every board and every commutative coefficient ring in the stated universe. Theorem `Rectangles.exact_degree` gives a single equivalence for all positive sizes and budgets over any nontrivial commutative ring. It permits repeated terms. Apply its lower implication directly to the merged list. Its upper implication survives merging because combining equal masks cannot raise the maximum degree.

The count, the identification of this procedure with the independent Python generator, and the source comparison are hand arguments. Lean checks the independent minimum-degree theorem. All nine axiom reports use only `propext`, `Classical.choice` and `Quot.sound`.

Run `python3 -B replay.py` in this directory with this checkout's Lean 4.19.0 toolchain and the sibling `math` package build. The [replay](replay.py) checks the pinned source and pre-comparison bytes, validates the math, runs both Python tests and compiles both Lean files with zero trust and warnings as errors in a temporary directory.

## Prior comparison and decision

[Potechin and Zhang, ICALP 2024, Definition 30 and Theorem 32](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=18) treat one comparison per unordered pair with complementary reverse directions and triangle violations. The independent square has all bipartite cells and four-cycle violations. Their tournament construction does not give this degree conclusion. [Dorpalen-Barry, Theorem 1](https://arxiv.org/pdf/2104.02740#page=3) supplies the no-broken-circuit basis and presentation used for comparison. The expense of turning cycle products into legal four-cell sources still needs the pivot analysis of (22).

I searched the shared program, public and library indexes and the academic graph for bipartite tournaments, alternating rectangles, lonesum matrices, ordering and Nullstellensatz degree, and Varchenko–Gel'fand bases. I checked the preprint and publication identifiers and searched externally. The S2AG CS snapshot of November 10, 2026 has restricted subject and date coverage. It gave one citation and 27 references for the ordering preprint. The ICALP identifier had two OpenAlex citations and no S2AG match. The cone paper had no resolved S2AG record under either identifier. The local arXiv metadata extended through December 25, 2026 and the Crossref links were from July 2026. Some searches fell back to lexical matching. Priority remains open.

**Decision for the order obligation.** Retain the exact degree result. Signed coefficients cannot buy lower degree here, and a unit partition attains it. The remaining comparison is how much signing can reduce mass at that fixed degree relative to positive lists. The degree result alone supplies no such separation and conveys no CHECK credit.
