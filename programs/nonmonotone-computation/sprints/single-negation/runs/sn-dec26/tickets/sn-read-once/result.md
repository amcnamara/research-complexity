# Identifying one pair with reuse below both wires

**REDESIGN · candidate for [reuse](../../../../../../OBLIGATIONS.md).** The universal stability bound remains open. There is an obstruction to preserving the errors of the two cofactors, even if the redesign may replace the guard and every gate. On a family with a single wire reaching the guard there is a matching criterion for which errors can be kept. An explicit repair works for every seed in that family, including one missed product with an essential AND above it.

## Main comparison

Use the [sprint model](../../../../SPRINT.md#opening-independent-review). One total increasing answer, $B$ binary gates including the guard, at most one NOT, consistent prime choices of width $w$, at most one miss in total, and $`N=B+w+1`$. Identify one raw pair, each with one outgoing wire. For a redesign let $`B'`$ be its binary count and $`w'\ge1`$ bound the all-one rectangle count per **new** default matrix. Write $`A',D'`$ for its answers with the NOT output held at zero and one. All circuits are nonuniform and reuse is unrestricted. No table choice or product condition is required of the redesign.

In [the switch (4)](cuts.md#a-read-once-pair-and-a-matching-upper-bound) any one-miss seed $`h=H(X,\neg G(X))`$ with $`G(0)=0`$ and $`H(X,0)\ne h(X)`$ is controlled by two selectors. The tied answer is

```math
U h(X)\lor V r\lor VQ(U\lor c),\qquad
U=tsP,\qquad V=ts .
```

The graph has bounded degree. $P$ requires one or more ports at each vertex. $Q$ detects a forbidden pair. A conflict-free orientation has one specified port per vertex. At $`t=s=1,r=c=0`$ on such an orientation the answer is the entire seed. Let $`\alpha`$ be the fraction of orientations where $`A'`$ misses a true point. At each isolated conflict pair with only $t,s$ also present, the answer is zero and the inherited high cofactor is one. Choose any of these false positives to keep. Put an edge in $C$ when at least one requested pair joins its endpoints.

**Exact threshold on this family.** Polynomial binary size, $`2^{o(N)}`$ covers and $`\alpha\ge2^{-o(N)}`$ are achievable with those errors exactly when $`\mathrm{cw}(C)=o(N)`$. With polynomial covers and inverse-polynomial $`\alpha`$, the threshold is $`O(\log N)`$. Carving width minimizes the maximum number of crossing edges over all cuts of one binary tree with the vertices as leaves. This is a statement about families with common bounds and a fixed degree cap.

* [Simple ports (1)–(9)](cuts.md) use uniform independent sets. [Edge reports (20)–(22)](reports.md) use uniform independent edge bits and allow individual errors among many tests per edge. Necessity in both cases gives $`\mathrm{cw}(C)\le O_\Delta(1+\log_2((1+B'w')/\alpha))`$. The proof groups **occurrences** by physical gate and rectangle. Occupancy on every passing splice is what makes the sparse test work.
* The converse changes the guard, routes corrected conflicts directly to a positive branch and builds the occupancy tree for the remaining graph. It preserves the **entire** low cofactor, so $`\alpha=1`$. Keeping no conflicts gives linear size and $`O(w)`$ covers, with no positive simulation of the seed assumed.
* [The tagged exterior (10)](exterior.md) rules out the earlier bounded-gap test on these tables. For width $`w=2k`$ and gap $`o(k)`$, even arbitrary classifiers require $`2^{2k-o(k)}`$ tests. This is exponential in the list parameter. It is a lower bound on that local criterion only.

## What survives on the earlier lifts

[The bank (11)–(19)](bank.md) has a different answer when a conflict occurs. A conflict can excuse missing vertices. The lower test charges just those bank coordinates needed by the conflicting words. Conversely a marker block that keeps every passing seed proof below the guard when all other labels are added can be attached to the zero-port choices of one edge. With a disjoint block per edge the repair preserves **both** cofactors and the guard at linear size and $`O(w)`$ covers. Example (19) needs exponentially many rectangles in the inherited syntax, yet has a width-one repair this way. All seed data are essential.

[The edge count (23)–(25)](reports.md#the-bank-and-the-marked-exterior) gives $`S_0(h_T)\le B'`$ or $`B'w'\ge2^{\mathrm{cw}(L)-|T|}`$ for every face obtained by setting the seed outside $T$ to zero, when carving width exceeds the degree cap. In the marked exterior the probes can be left out of $T$. [The quantitative test (26)–(29)](marked.md) strengthens the extraction on the two-path graphs. At the proposed costs either the high cofactor already computes the whole seed on linearly many distinct conflict restrictions, or the low cofactor computes it on all but an exponentially small fraction of orientations. On the tagged example even two fixed data words obstruct preserving these errors. The same example has a direct positive circuit.

**First gap.** A general redesign can correct the high errors or supply the seed through a positive cofactor. The sparse lower bound uses occupancy of all the switch splices and does not extend that argument to every bank. There is no proof that all seeds afford enough protective marker blocks, nor that an arbitrary source after a tie decomposes into switches. A useful next test is to characterize the cost on banks with only partial conflict errors when a splice can drop vertices. The last two rows of [the local audit](reports.md#local-verification) separate two assumptions needed by the present proof.

## Scope of checks and prior work

* The [disjoint-pair equivalence through (23)](https://github.com/amcnamara/research-complexity/blob/89c7b5c21b038e656f417e72c55e2bb2dc55deec/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/pairs.md) was [confirmed separately](https://github.com/amcnamara/research-complexity/blob/487f76adf6a6fb9d90fecf3d851e7018315adca3/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-pairs/review.md) with the original one-miss premise and arbitrary redesigned guards. That review does not cover [the local repair](https://github.com/amcnamara/research-complexity/blob/120c207521b6591a0dfd3e54930f3770cd7effab/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/repair.md) or [the single-pair selectors](https://github.com/amcnamara/research-complexity/blob/d4687ded166fb4ac22dbffe3cad2b37fc140ddb2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/modes.md).
* During this investigation a [distinct check](https://github.com/amcnamara/research-complexity/blob/f790b3669636793439510e1fcb79a71b67c9a7f4/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-one-pair/review.md) confirmed the [marked-exterior equivalence](https://github.com/amcnamara/research-complexity/blob/853d4be6a49018576e1a5166b0de816763069373/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-exterior/result.md) for one single-use pair with a common subexponential rate. Neither review establishes either universal bound or verifies this ticket's new estimates. The earlier [one-pair obstruction](https://github.com/amcnamara/research-complexity/blob/8f4115a3c7de6f23e9b4f8620d0d51b7949c5822/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/onepair.md) fixed the guard. The present lower bounds allow guard changes and quantify the cofactor tests that survive.
* For carving width see [Jakes-Schauer, Anekstein and Wocjan, Definition 12](https://arxiv.org/pdf/1908.11034#page=8) with unit weights. [Bova, Capelli, Mengel and Slivovsky, Lemma 3 and Corollary 2](https://arxiv.org/pdf/1411.1995v3#page=9) use forced vertices and avoidance on bounded-degree graphs. Their [IJCAI paper, Theorems 1 and 6](https://ijcai.org/proceedings/2016/147) bounds balanced assignment rectangles using decomposability. [Amarilli, Capelli, Monet and Senellart, Theorem 8.3 and Lemma 8.4](https://arxiv.org/pdf/1811.02944#page=39) give a treewidth bound for complete DNNFs of bounded-arity, bounded-degree monotone CNFs and the cost of completion. Here raw labels can occur on both sides of an AND, and the rectangle sides consist of proofs and contexts. We derive the cut bounds directly.
* [Cslib, NegationTransfer](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.html) allows a nonmonotone attached output. [Kardeş v1, Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) gives fixed savings from a logarithmic budget, with a separate class premise in Theorem 6.3. Neither supplies the one-miss stability premise.
* **Priority open.** Compared published project records, semantic search and the academic graph under proof contexts, identification, guard changes, decomposition, graph cuts and rectangle covers. Some semantic shards were stale. Local sources include partial S2AG CS v2 of 10 November 2026 with citing years from 2020 and abstracts from 2018, Crossref to arXiv through July 2026, and arXiv metadata through 25 December 2026. Both citation directions were queried, including the [journal record](https://doi.org/10.1007/s00224-019-09930-2) and [correction](https://doi.org/10.1007/s00224-020-09971-y). The correction text and all edition differences were not verified. The comparisons use the linked primary statements. Missing local links cannot rule out prior work.

## Replay and verification boundary

From the checkout root use Python 3 and the pinned Lean 4.19.0 toolchain.

```sh
set -e
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-read-once
for script in seed graphs bank reports marked; do
  python3 -B "$d/$script.py"
done
(
  cd lean
  for src in Switch Roles Bank Reports; do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$src.lean"
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

* [seed.py](seed.py) and [graphs.py](graphs.py) reuse [the earlier threshold and profile imports](https://github.com/amcnamara/research-complexity/blob/cd903bc313005e0f04fed9c24720b74d6f6834fd/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/checks.py) and [the underlying table code](https://github.com/amcnamara/research-complexity/tree/cd903bc313005e0f04fed9c24720b74d6f6834fd/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire). The switch audit on four vertices checks 1,572,864 abstract cases including 390,144 with both kinds of conflict, 2,304 edge tests, 20,897 port replies and 29,848 partitions. At threshold two the switch has 1,351 distinct high supports in the tested branches, 769 passing and one forced miss. These profile checks omit always rejected private branches. [bank.py](bank.py), [reports.py](reports.py) and [marked.py](marked.py) have their counts and limitations in the respective notes.
* [Switch.lean](Switch.lean) checks five Boolean identities using `propext`. In [Roles.lean](Roles.lean) four splice and side lemmas use no axioms and `tree_step` uses `propext` and `Quot.sound`. In [Bank.lean](Bank.lean) `noConflict` uses none, `cofactor` uses `propext`, and `placement` and `pass` use `propext`, `Classical.choice` and `Quot.sound`. In [Reports.lean](Reports.lean) `agree`, `both` and `glued` use none, and `owner` uses those same three. These are the results of `#print axioms` under strict checking. The matrix accounting, quantitative counting, coverage of the example by the normalization and asymptotic statements are hand proofs. No independent review of this ticket is claimed.
