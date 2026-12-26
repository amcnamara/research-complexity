# Replay, scope and prior comparisons

## Reproduction

Run from a repository checkout with Python 3.12 or later and Lean 4.19.0. The support compiler used for replay is [the transferred implementation](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/compiler.py). The script checks the installed source byte for byte against the pin before importing it. For reproduction at a later revision with changes to that dependency use the complete checkout at this handback.

```sh
export PATH="$HOME/.elan/bin:$PATH"
d=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-proof
for f in Cuts.lean Grid.lean Density.lean
do
  (cd lean && lean --trust=0 -DwarningAsError=true "../$d/$f") || exit 1
done
python3 -B "$d/replay.py"
python3 -B "$d/counts.py"
python3 -B "$d/reads.py"
```

## Circuit checks

[replay.py](replay.py) packs every input as a truth-table position. It builds the source with the shared NOT charged separately from the binary gates and compares the full positive answer. It then builds four producers on each pair of paths and checks equality with $D$. For each producer and both support languages it runs the pinned all-row compiler and checks $`A\lor J=f`$ and $`J=D`$ below the guard. For the three redesigned producers with the maximal sound language it also runs the all-column compiler without repairs. Both choices have $`w=1,t=0`$ in all twelve of those cases.

The table shows the all-row widths on the default language. The four columns in each tuple correspond to the direct cofactor, edge updates, two paths joined once and serial paths, in that order. The first path has natural order starting from zero.

| Second path | Raw bits | Source gates including NOT | Producer gate counts | Default widths | Maximal language widths |
|---|---:|---:|---|---|---|
| 2,0,3,1 | 8 | 28 | 7,67,67,68 | 2,2,4,4 | 2,1,1,1 |
| 1,3,0,4,2 | 10 | 36 | 9,105,104,105 | 3,3,3,3 | 3,1,1,1 |
| 2,5,1,3,0,4 | 12 | 44 | 11,121,119,120 | 4,4,5,5 | 4,1,1,1 |
| 3,0,5,2,6,1,4 | 14 | 52 | 13,145,142,143 | 4,4,4,4 | 4,1,1,1 |

[reads.py](reads.py) verifies the [tagged producer](reads.md) as a circuit, including essential-variable sets at every gate by truth-table differences. It checks selection of the two path branches, the alternative proof tags on the same support, the answer and the dual on all 21,760 words across these four instances. The answer gates are 37, 47, 57 and 67 with maximum formal multiplicity two. The dual gates are 53, 86, 97 and 116 with maximum multiplicity one. The pinned compiler handles support languages only. The proof-tag factorization is checked by hand.

## Counting checks

[counts.py](counts.py) uses paths and cycles on four through six vertices and one union of two paths on six vertices. It counts the preimages of every greedy extension and checks the avoidance and pattern estimates for all prescriptions. It checks 14,279 pairs of sets with sufficiently large closed neighborhoods in the directed grid argument. It checks 1,142,414 ordered pairs of balanced incidences passing coverage and splice soundness, including 7,146 with matching repetition marks and 510,976 with a collision and edge in the forward splice. Small graphs need not have a balanced occurrence in every proof. The four-cycle has none in this test and contributes only to the other checks.

The script also checks an explicit rate in [the exception theorem](exceptions.md). Use $`H_2(2^{-j})\le(j+2)2^{-j}`$ and $`17^{25}\gt 4\cdot16^{25}`$. For $`n\ge32`$ the four terms $`\alpha,\gamma,\eta,\beta^{-cn/8}`$ are each at most $`2^{-4\xi n}`$ with $`\xi=2^{-39}`$. For $`L=2^{\xi n}\ge8`$, if $`R,T\lt L`$, the left side of (5) exceeds $`1/(8L)`$ and the right side is at most $`3/L^4+1/L^3`$. The rational comparisons verify the contradiction, independent of any small graph's numerical expansion.

## Lean coverage

* [Cuts.lean](Cuts.lean) checks the clean splice under equality of repetition marks, existence of a supplying side, absence of cross edges and the anchor cut implication. It assumes the selected traces, their coverage and the applicable edge or soundness conditions.
* [Grid.lean](Grid.lean) checks the implications from ownership to joint coverage, from a cross edge to a witnessed pair, and from deletion to neighborhood exclusion and crossing coverage. It checks the capacity arithmetic and the forced bit at a collision.
* [Density.lean](Density.lean) proves the grid probability inequality after clearing denominators. For lists of lengths $`a,b`$ with a zero-one relation having $h$ hits, let $g$ count all-one ordered grids with replacement of side $`l=2^j`$. Then $`h^{l^2}\le (ab)^{l(l-1)}g`$. Use $`j=13`$ and list every independent set once, mapped to its greedy extension with multiplicity. The proof uses finite sum identities adapted from [the earlier count](https://github.com/amcnamara/research-complexity/blob/40f2423b3444e9b5de3f23cfab2ae0ed60952778/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-distance/Count.lean).

The printed declarations use at most `propext`, `Classical.choice` and `Quot.sound`. The density inequality uses just `propext` and `Quot.sound`. DAG and language semantics, the passage to these hypotheses, graph existence, the remaining probability estimates, the gate accounting and asymptotics are hand arguments.

## Prior evidence and attribution

The [receiving report](https://github.com/amcnamara/research-complexity/blob/fc6cb3d241e44843ce4e99409f71c15058569e6d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-082058-hour-04.md#receiving-verdict-on-the-representation-transfer) already adopts the transfer for sufficiency and obstructs every single reassociation using a grid cut. The report also points out the freedom to insert an existing cheap answer. The [earlier path product](https://github.com/amcnamara/research-complexity/blob/e1ae57ba1ad497694c730e8904b5d725a23d5742/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/reports/2026-12-26-045058-alignment.md) supplies the graph and the product idea. Its approximation metric concerns globally normalized sums of squares. Here the sampling arguments count descriptions of deterministic exact computations.

* [Carme et al., Definition 2 and Theorem 2](https://arxiv.org/pdf/cs/0609015#page=7) give the prime bottom-up residuals. [The transferred proof](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md) specifies physical gate contexts, mixed tables and costs. The present lower bound needs only a rectangle cover of each individual matrix.
* [Bova, Capelli, Mengel and Slivovsky, v3, Lemmas 1–3, Corollary 2 and Theorem 4](https://arxiv.org/pdf/1411.1995v3#page=8) use balanced certificates and forced cover vertices on expanders. The independent-set avoidance estimate is their counting idea under complementation. Their [communication comparison, Theorems 1 and 6](https://florent.capelli.me/publi/kc_meets_cc.pdf#page=3) covers a function computed by a decomposable negation normal form by balanced rectangles across varying partitions. A proof-context rectangle initially has no disjoint input partition. Identifying opposite ports as complements could also introduce a shared variable at an AND.
* [Korhonen, ICALP 2021, Lemmas 10 and 14–16](https://drops.dagstuhl.de/storage/00lipics/lipics-vol198-icalp2021/LIPIcs.ICALP.2021.87/LIPIcs.ICALP.2021.87.pdf#page=6) uses support separation at a product in a tropical maximum-weight independent-set circuit. Repeated factors there give an inadmissible square. Here a vertex can belong to both sides. Balancing closed neighborhoods of individual maximal orientations supplies the cut, and acceptance can even allow edge violations on collision words. For a graph of treewidth at least $4k$, that paper's Lemma 14 also supplies $X$ with $`\sigma_X\ge k`$, since deleting any crossing vertex cover gives a balanced separation. This applies to (1) and (2) when $`|X|\gt 3(\Delta+1)`$.
* [Jukna, author revision, §8](https://web.vu.lt/mif/s.jukna/ftp/readk-rev.pdf#page=24), [arXiv version](https://arxiv.org/pdf/2207.08701#page=24) and [journal record](https://doi.org/10.1016/j.dam.2024.09.023) give the closest read comparison. See [the exact differences](reads.md#a-consequence-for-the-answer-itself). The producer and the answer are different objects in the table problem.

**Priority is open.** I used semantic and lexical queries in the program and historical indexes on decomposable normal forms, expanders, maximal independent sets and rectangles. Some collections fell back to lexical search because of stale vectors. I checked the local Lean sources and the pinned transfer implementation. External discovery included graph CNFs, overlapping scopes, tropical independent sets and monotone read restrictions. I sampled references and citing work in the local academic graph under arXiv and available publication identifiers, including [Carme et al.](https://doi.org/10.1007/3-540-45007-6_13), [Korhonen](https://doi.org/10.4230/LIPIcs.ICALP.2021.87), both Jukna records and the Bova papers. S2AG CS v2 is dated 2026-11-10 with citing years from 2020, Crossref to arXiv through 2026-07 and arXiv metadata through 2026-12-25. Some S2AG records have no outgoing edges on this snapshot. The publisher copy for Jukna and the conference URL for the communication paper were inaccessible in the browser. I checked author copies. This is a partial comparison.
