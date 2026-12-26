# Evidence for the guard tree test

## Comparisons and source boundaries

The closest results for these particular interfaces are in this run.

* [Freezing one wire](https://github.com/amcnamara/research-complexity/blob/afe0a2195debf4deb4561b6d858189b0908a9134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign/proof.md) keeps all uses consistent. [SHARE's mask identities](https://github.com/amcnamara/research-complexity/blob/b324db8a895f2e73ae287de5ba46b7959a931809/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/masks.md) supply the pure DNF and CNF cases. [BAND's height price](https://github.com/amcnamara/research-complexity/blob/ab05faa20400f8c36cb2f7fc9d5e143bbebd20bb/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-distance/transfer.md) already permits optimizing over all increasing approximants. [CHAIN's sweep](https://github.com/amcnamara/research-complexity/blob/354acd5210b66ff782944a7cff762d7417c26a32/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-distance/sweep.md) works for arbitrary interleaving of the signed first-hit rules. The two-child patch and the [formal slot invariant](compose.md) allow whole child circuits inside AND and OR. [Equation (8)](lists.md) treats the length of those particular lists before circuit simplification.
* [SIGN's mixed lists](https://github.com/amcnamara/research-complexity/blob/c113d262ec3b2848ba59da2e69b7088e9d5d231a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-tribes/mixed.md) give the depth-three theorem when every bottom clause has two ports. [Weighted rows](rows.md) use log port counts to handle singleton clauses and arbitrary unequal multiplicities, including in the converse. The new example separates polynomial elimination by these lists from the first-hit and optimized boundary tests. [SIGN's projection decoder](https://github.com/amcnamara/research-complexity/blob/c113d262ec3b2848ba59da2e69b7088e9d5d231a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-tribes/transfer.md#when-can-the-guard-itself-be-recovered) and [essential-input construction](https://github.com/amcnamara/research-complexity/blob/c113d262ec3b2848ba59da2e69b7088e9d5d231a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-tribes/proof.md#it-suffices-to-handle-linear-sources-and-essential-square-guards) are the transfer ingredients for the alternating test. [SIGN's depth and formula result](https://github.com/amcnamara/research-complexity/blob/c113d262ec3b2848ba59da2e69b7088e9d5d231a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-tribes/linear.md) constrains even output-specific designs in those resources. The size question with unrestricted DAG sharing stays open.
* The first differing answer argument in [SIGN's paired case](https://github.com/amcnamara/research-complexity/blob/77c773cf3b3473c8a9b6161e58d933cd1cc54521/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-pairs/calls.md#the-first-drop) compares two targets. [BAND's earlier menu experiment](https://github.com/amcnamara/research-complexity/blob/5888e8c6d51177bf7457a840a38a8c72f14f206c/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-advice/product.md) treats signed substitutions on middle layers. Here the common experiment is extended to full-cube one-NOT menus by the two roles at each address. [The mark record](menus.md) allows different tests to query each other's addresses. [The information argument](information.md) also allows arbitrary random selection. The cost of positive combining gates is waived in those lower bounds. All constructive elimination bounds count such gates.

### Public literature

* [Dunne's criterion as recorded in Jukna's supplement, Lemma 1](https://web.vu.lt/mif/s.jukna/boolean/ceilings.html) sandwiches a replacement for a complemented input variable between restrictions of the target. [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) gives a size bound with a width-dependent exponent on an interval of Hamming weights. [Cruz, TR26-361, abstract](https://eccc.weizmann.ac.il/report/2026/361/) uses disjoint copies in the output to remove negations. The present closure changes the guard of a single arbitrary increasing output on the whole cube. Copies of variables in a guard formula do not furnish disjoint output copies.
* [Rivest, 1987, p. 234](https://people.csail.mit.edu/rivest/pubs/Riv87b.pdf#page=6) gives the general first-match representation with labeled terms. [Guijarro, Lavín and Raghavan, 2001, abstract](https://www.sciencedirect.com/science/article/pii/S0304397500000438) study representation and learning with monotone terms. The price in (8) is specific to accepts on present sets and rejections on absent sets. [Kozachinskiy v2, Theorems 1–3](https://arxiv.org/pdf/1802.03815v2#page=2) treats recognizing read-once functions and quotes Gurvich's minterm and maxterm characterization. Our bounds start with a supplied tree and distinguish occurrences before identifying inputs.
* Monotone formula balancing is classical. See [Jukna, Chapter 6, Lemma 6.1](https://doi.org/10.1007/978-3-642-24508-4) and [the monotone balancing statement in Cslib](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Monotone/Spira.html). The argument in [the reduction](balanced.md) proves the needed depth estimate directly. [Valiant, 1984](https://www.sciencedirect.com/science/article/abs/pii/0196677484900166) gives short monotone majority formulas by probabilistic construction. Here a gap between sparse and dense words suffices. The projection labels in (17) are chosen for the exact fixed guard shape. For the square compare [Amano, ISAAC 2023, `4.1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol283-isaac2023/LIPIcs.ISAAC.2023.7/LIPIcs.ISAAC.2023.7.pdf#page=7) on monotone row covers.
* [Ambainis, Nayak, Ta-Shma and Vazirani, JACM 2002, Theorem 5.2](https://people.eecs.berkeley.edu/~vazirani/pubs/qc.pdf#page=10) give the classical random access code used for the upper rate. Their construction already uses a small list of permutations and shifts. Equation (19) accounts for the extra information available through positive oracle calls, using recovery on each correctly answered bit. No novelty is claimed for binary entropy bounds, coding, balancing or probability amplification.

**Priority is unresolved.** Searched the local program and historical index, academic titles and full text for read-once monotone formulas, minterms and maxterms, signed decision lists, guard elimination, formula balancing and random access coding. Also checked primary statements and public search results. Local discovery used S2AG CS v2 dated 2026-11-10 with limited citing years from 2020, partial Crossref links from 2026-07 and arXiv metadata through 2026-12-25. Some vectors were stale. Checked available citation and reference links including the read-once paper under arXiv and journal DOI, the random access paper under preprint, conference and journal identifiers, and the Rivest, Guijarro and Valiant DOIs. Several entries lacked outgoing references. The Kardeş preprint lacked a resolved citation ID. A local full-text search for the recent Cruz report hit a database resource limit. The public abstract was available, the download endpoint was unavailable on recheck. The published monotone-term abstract and balancing sources do not amount to a review of all older editions or related terminology.

## Replay from the repository root

```sh
set -e
d=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-readonce
python3 -B "$d/check.py"
python3 -B "$d/menu_check.py"
for f in Compose Menu
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$f.lean")
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
python3 -B -m unittest discover -s research -t .
```

### Formal coverage

Both Lean files use only `Std`. Lean 4.19.0 passed with the indicated flags.

| File | Theorem | Scope | Reported axioms |
|---|---|---|---|
| [Compose](Compose.lean) | `eitherGood`, `bothGood` | The two implications survive the actual sum and product wiring of mask slots. | None |
| [Compose](Compose.lean) | `applyRoot` | Global increasing output and ordered increasing frozen branches give equivalence at the root. | `propext`, `Classical.choice`, `Quot.sound` |
| [Compose](Compose.lean) | `Shape.good` | The covered row test has the required implications for arbitrary replies and port types. | Same three |
| [Menu](Menu.lean) | `oneSite`, `recoverBit` | Agreement of marked roles keeps both replies ordered and hence prevents different correct bits on two ordered local tests. | Same three |

The latter file abstracts the positive network as causality. Ordered earlier answers must imply ordered queries and, at the end, ordered outputs. Applying the implication in the direction with the one bit below the zero bit suffices. No formal claim is made for the occurrence counts, row covers, law estimates, list bounds, projections, information bounds, positivity-to-causality translation, source transformations or gate counts. These are hand proofs pending independent review.

### Finite controls

[check.py](check.py) passed the following tests.

* All increasing functions on three bits in the two guard and two branch positions give 92,744 ordered, globally increasing instances across both operations. The naive partial switch fails on 10,014. The patched switch passes on every instance.
* The 275 ordered binary trees through five leaves with both gate labels give 7,882 colored networks with 48,138 binary gates in total. For each one, direct cube boundaries agree with the masks and the gate count satisfies (10). Packed truth tables check both extreme reply vectors for every raw word. Since the netlist is positive, these extremes suffice for all replies.
* The three rows with port sizes $`(1,2,3),(2,2),(1,1)`$ use product caps $`3,2,1`$ and all nine eligible deletion patterns. The two implications pass on all 4,096 words with distinct labels and 256 words after reusing labels modulo eight. These tests check coverage and semantics on small lists.
* Three four-port blocks give 512 equally likely ordered pairs. Exact conditioning across all nonconstant increasing three-bit outer functions checks 42,240 inequalities from (13).

[menu_check.py](menu_check.py) passed 746,496 ordered comparisons across all two-address worlds on the four-port guard. All 2,048 drops force a mark at a differing role. Adaptive two-site controls include 10,744 runs correct on just one of the two test inputs, 4,360 marks at the other address on the first probe, and 21,112 successful bit predictions with no conflicting tag. The matching probability agrees with enumeration in 27 parameter cases through twelve variables. The small independent-port decoder passes all 4,096 words, all single-bit increases and the projection checks. These counts are finite controls only.

The scoped workflow suite passed 29 tests and the Markdown suite passed eight. Relative and pinned repository links were checked against files and revisions. No external proof build or separate review is included.
