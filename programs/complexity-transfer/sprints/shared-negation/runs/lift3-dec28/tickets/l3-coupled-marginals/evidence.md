# Coupled residual decisions and the limit of a rank cover

**PREFIX · circuit · candidate.** A connected set of unreleased links, even with **linearly many independent cut conditions**, can admit a decision suppressing every growing short-prefix gain on a substantial family. The hard row law still survives. Conversely, a menu of the unfiltered dimension ranges used in that decision cannot cover even the positive disagreement at any growing saving in its prescribed index. **Neither statement changes the full optimum.**

## Scope and implications

Use [SPRINT](../../../../SPRINT.md) and [CONTROL](../../../../CONTROL.md), with the ordered split comparison fixed at `c060812c806717c8acbca153a2de1d39121b3dfc`. Keep the labelled four-regular graphs, requests, matching, split trees and first-core singleton charge, with $P=16v$. Accept all supersets of a coherent binary edge row and reject all subsets of a common two-entry edge table word satisfying the charged tests. Count each physical binary AND, binary OR and unary NOT once, including input complements and shared producers. Inputs, constants, wires, fan-out and depth are free. All implementations are deterministic nonuniform circuits with zero error on the indicated domain. Use induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree for the hard comparisons. No extra lower premise is used.

Start from [the previous residual law and release test](../l3-row-mass/evidence.md) at `67c65048fed2cfd182a1e30068242c379554c600`. Inside the reviewed pair's disagreement $Z$, the stronger pair also tests local feasibility and independent adjustment of link marginals. Its disagreement is $Z'$. The point of this return is an **actual shared component** in $Z'$ where joint adjustment need not be possible. Individual marginal choices can all project onto their full domains and still violate a common parity.

With $`\ell=\log_2 P`$, $`L=\log_2\ell`$, the targets at $`P^8`$ are $`\ell-L/2`$ up to constants, separately from the upper endpoint $`\ell-L+O(1)`$ and lower endpoint $`\ell-O(1)`$. On one descending sequence of distinct actual NOT-input labels a nonnegative score with uniform word mean $W$ and sequence average $`\alpha`$ forces $`2^k\ge\alpha(m+1)/W`$. A uniform existence result at $`P/\sqrt\ell`$ or $P$ would therefore imply the respective lower claim. A gain by any $`g\to\infty`$ over $`P/\ell`$ would add $`\log_2 g`$ to the lower bound. The evidence below excludes several sufficient explanations for such concentration. The local decisions reach the respective upper counts on their **restricted** domains.

## Two obstructions in opposite directions

* [Certified transfers](quotient.md) at `a217144a5224359b86a7fb4fa0b8ae38ec45f811` add all homogeneous changes at the same owner before applying them. A common parity remains even when no link releases independently. [The first hard installation](giant.md) couples the attainable parities of many hard pieces to a single linear region. A slack contact produces a product only for the path experiment.
* [Moving components](moving.md) and [layouts](layouts.md) handle joint site tables. One circuit precedes $`2^{\Omega(P)}`$ distinct unions of hard interiors, with no assumption that individual site choices coexist. Equality on a path between two contacts gives the false unary verdict. A middle-cut calculation avoids assuming that a damaged trial remains expanding at all scales.
* [Component counts](counts.md) at `1631fe88810a38c16a81ea86709c49c8d0876a29` remove the fixed site tree. A minimum of positive costs recovers the actual classes of contributing sites. Two pieces of the same rounded size are distinguished by the size of their union. Strictly higher costs mask their own inconsistent answers. [The boundary test](landmarks.md) at `d2e95b17c9f8d5e6a7d4f42be3d474ce47603855` charges a represented component once, even with a linear total number of uncertain site positions. The boundary condition prevents an incomplete piece from contributing to the wrong projected sum.
* [Dimension intervals](images.md) price the variation of the dimension of each homogeneous boundary image. Clipped rank cuts are available **before** selection. After selection, the dimensions of a prefix projection and its kernel give both signs of a pivot test. This recovers a basis for the projected equations at fixed polynomial degree. The [connected two-digit example](cycles.md) has cut codimension $`\Omega(P)`$ on its indicated partition, even allowing all local changes. A further $`\Theta(P/t)`$ long cycles hide independent offsets from the old catalogue. The rank above the forced part varies by at most two per hard block. The old small-quotient explanation fails here.
* [Limit of the unfiltered method](limit.md). One distribution of positive words in $Z'$ defeats every entry of any menu with $`T=P^{o(1)}`$ maximum block size, $`w=O(\ell)`$ and prescribed index range $`J_{\max}=o(P)`$. Each entry covers mass at most $`2^{-P^{1-o(1)}}`$. This holds both for the original physical images and for logical images on the coupled installation. Even $`2^{P^{1-\epsilon}}`$ entries for fixed $`\epsilon\gt0`$ cannot cover this domain. A complete strategy selecting the declared levels of its worst entry needs $`\ell-O(1)`$ NOTs at any degree. These directions can be irrelevant to a decision on the test cube. The result does not force an arbitrary circuit to expose them.

## One circuit per comparison, one fixed product per path

Use [the full score derivation](scores.md) at `20f5cb6650cd32d8a9a2e5aef6f8aea81d0cd086`. Write $`X\ge1`$, $`G=1+\log_2 X=o(\ell)`$, $`t=\lceil C X\ell\rceil`$ for large fixed $C$ and $`M=\Theta(P/t)`$ hard trials. Use the original fixed $`q=2^{32784}`$. Take $`w_0=\lfloor c\ell/G\rfloor`$ with sufficiently small fixed $`c\gt0`$. The known [width-seven full source](../l3-review-windows/review.md) at `1f42985a23d9f3b842688c7f2759ab1c7040c197` has enough gate room unconditionally. The following notation distinguishes the source with $k$ NOTs from the actual routed circuit.

For width $`2\le w\le w_0`$ write $`p_w`$ for the computed local selector length. It is $`k_w`$ of [the mobile selector](scores.md#two-actual-implementations-on-one-product), $`k_w^*`$ of [the counted version](counts.md#selecting-the-least-cost-at-no-additional-levels), or $`k_0`$ of [the large-rank version](cycles.md#same-law-and-two-widths), including the filler contribution in each case. In these examples $`2^{p_w}=\Theta(P/w)`$. Let $`j_*=2+\lceil\log_2(2^{p_w}/M)\rceil`$. Use the true negative maximum with probe-only failures allowed. At each selected step the batch positive is the highest available positive label strictly below that maximum. A single bin is fixed before the run.

| One specified implementation | Drops | Prefix depth | Actual NOT count | $W$ | $`\alpha`$ | Effective count |
|---|---|---|---|---|---|---|
| Arbitrary separator, chosen winning vector | $m=M$ | $0$ | $k$ | $1$ | $1$ | $M+1$ |
| Batch selector, one prefix | $`m=\Theta(P/t)`$ | $`j\le j_*`$ | $`2+\max(k,p_w)`$ | $`2^{-j}`$ | $1$ | $`(m+1)2^j`$ |
| Same path at the selected depth | $`m=\Theta(P/t)`$ | $`j_*`$ | $`2+\max(k,p_w)`$ | $`2^{-j_*}`$ | $1$ | $`\Theta(P/w)`$ |

All entries have **zero further conditioning loss** after the single law for the order is chosen. The initial log density over the whole skeleton is at most $`d_*=|E_*|\log_2 q\le a`$ for a small linear $a$. This includes all selected trial symbols, the parity correction, probes and reserves. Untouched edges remain uniform. Above $`2^{-3a}`$ surviving mass the clipped comparison still costs more than $`2^{2a}`$ monotone gates. For a law fixed before the order the list version pays at most $`\log_2\lceil(\log_2(M!)+2)/(3\ell)\rceil=O(\ell)`$ additional bits. The guard on losing internal rows costs no extra circuit budget on the actual run. Its exceptional probability is at most $`P^{-4}`$ per fresh trial. The auxiliary enumeration of the old local tests is confined to the hardness proof.

On the **identical** product, using $`w_0`$ instead bounds every eligible positive sequence on the branch and every nonnegative prefix score of maximum depth $j$ by

```math
 \alpha(m+1)/W\le 2^j+4\cdot 2^{p_{w_0}}=O(2^j+PG/\ell).
```

This is simultaneous over laws and tie rules chosen after seeing the implementation. Negative witnesses need not take the same branch. The two circuits give different comparisons. There is no transfer of a large score in one to an arbitrary source.

* At bounded $X$ and $`2^j=O(P/\ell)`$ the second circuit excludes **any** growing prefix gain. More generally it excludes $`gP/\ell`$ for $G=o(g)$ and $`2^j=o(gP/\ell)`$. The midpoint fails in particular at $`G=o(\sqrt\ell)`$ and $`2^j=o(P/\sqrt\ell)`$. The endpoint fails at $`G=o(\ell)`$ and $`2^j=o(P)`$.
* With the known full source, $w=3$ gives the linear count and shortening the prefix as in [the score proof](scores.md#two-actual-implementations-on-one-product) gives the midpoint on the very same path. This fixed width tests the growing mechanism $P/w$. If a source with $`2^k=o(P)`$ and the stated slack exists, both routes still have sublinear word budget for growing $w$. At bounded $X$ take $`w=\lfloor\sqrt\ell\rfloor`$ for the midpoint or $`w\to\infty`$ with $`w=o(\ell)`$ for an unbounded factor $`\Theta(\ell/w)`$. A linear count would contradict a sublinear word budget. There is no claim of an unrestricted saving, even along a subsequence.
* The local decision at $`w_0`$ uses $`\ell-L+\log_2 G+O(1)`$ NOTs. Bounded $X$ gives the upper endpoint and $`X=2^{\sqrt\ell}`$ gives the upper midpoint under the indicated restrictions. All estimates hold for all sufficiently large orders, or along any subsequence where the respective source and scale hypotheses hold.

## Gate slack for a full separator

For a source size $s$ with $`k=O(\ell)`$, the routed cost is $`s+O(P^b+k)`$ as below. The last column is sufficient for literal $`P^8`$ eventually. The smaller listed powers refer to their own constructions.

| Local decision | $b$ | Sufficient bound on $s$ |
|---|---|---|
| Fixed quotient | $4$ | $`P^8-P^5`$ |
| Moving disjoint bags or the single-color landmark example | $9/2$ | $`P^8-P^5`$ |
| General site tree | $21/4$ | $`P^8-P^6`$ |
| Up to $`\lfloor\sqrt P\rfloor`$ counted choices | $23/4$ | $`P^8-P^6`$ |
| Certified dimension intervals | $3$ | $`P^8-P^4`$ |

A saturated source gives only $`P^8+O(P^b)`$, within every fixed degree above eight eventually. No exponent depends on the intended saving. The shared suffix charges gates once, using no assignment output, reference-coverage flag or complete input sign list. The first open implication is whether a cheap full decision must encounter a **different** product escaping these tests with enough actual label concentration. On the upper side a covering test would have to remove irrelevant directions or account for changing dimensions without paying for all fixed intervals.

## Prior comparison

The [reviewed regional pair](../l3-review-projections/review.md), [hard product](../l3-product/product.md), [scale estimate](../l3-projected-budget/scales.md), [selected-run comparison](../l3-selected-runs/comparison.md) and the parent above supply the model, initial law and comparison arguments. The [earlier projection test](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-ambiguity/quotients.md) uses a fixed map kernel and lifts of a forest of projected lists. Here the ranks depend on permissions and the final linear system joins all blocks. [MERGE's dependent clipping](../l3-dependent-clipping/decision.md) at `6cbfe08c3dcf101e28241dd102d534c6184c0579` charges overlap across stages. Its simultaneous scalar selection is related. The present tests instead use variation of actual projected dimensions and an explicit minimum over costs. These are candidate deductions in this checkout.

* [Kardeş v1, Lemma 5.1, p. 10](https://arxiv.org/pdf/2612.00464v1#page=10) supplies the clipped monotone window. We charge cleared sets, projection thresholds and fixed-parameter uses explicitly. The [single-output reduction, TR26-361, abstract](https://eccc.weizmann.ac.il/report/2026/361/) treats disjunctions of disjoint copies. It does not give a prefix concentration assertion for the coupled component.
* The elementary path calculation has the incidence interpretation used in [Fomin and coauthors, ICALP 2019, pp. 4–5](https://sites.cs.ucsb.edu/~daniello/papers/spanningSetICALP19.pdf#page=4). The additive changes here also have to preserve socket totals and all other link entries.
* The subtree fact is in [Wood and Telle, p. 6](https://arxiv.org/pdf/math/0604467#page=6). The join-tree comparison is [Beeri, Fagin, Maier and Yannakakis, Theorem 3.4, conditions 9 and 10](https://s3.us.cloud-object-storage.appdomain.cloud/res-files/500-jacm83a.pdf#page=10). The moving proof additionally requires simultaneous transfer after summing the actual charges. The boundary projection and interval obstruction do not assume a tree of sites.

I searched current program evidence and cumulative history by projection, affine rank, local spaces, coupled syndromes, tree consistency and counting. I checked the published paths separately because the local semantic index reported staleness. The offline graph used S2AG CS v2 of November 10, 2026 with citing years from 2020, arXiv snapshot 316 through December 25 and Crossref links through July 2026. Incoming and outgoing queries gave 126 incoming S2 records for the join-tree paper and 19 for Wood and Telle under the preprint and conference identifiers, with no outgoing S2 records in this coverage. The Fomin preprint gave three incoming records and no outgoing S2 records. Its conference DOI did not resolve in that lookup. Kardeş had a five-entry OpenAlex list dated December 26 and no resolved S2 corpus record. I sampled citations and checked primary statements, including the recent preprints. Unmatched versions, outgoing references and recent citations remain gaps. **Priority is open.**

## Verification and reproduction

The constructions, asymptotic budgets, physical embeddings and coverage bound are hand arguments. No independent review is claimed. From the checkout root let `ticket` be this directory.

```sh
sprint=programs/complexity-transfer/sprints/shared-negation
ticket=$sprint/runs/lift3-dec28/tickets/l3-coupled-marginals
python3 -B "$sprint/control.py"
python3 -B "$ticket/../l3-row-mass/links.py"
for test in check counts images limit
do
  python3 -B "$ticket/$test.py"
done
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

* [Transfer and labels](check.py) checked 1,024 elementary graphs, 394,554 supported cancellations, 4,096 overlapping tables, 7,152 ring restrictions and 29,319 prefix selections.
* [Counts and boundaries](counts.py) checked 53,248 masked partitions, 163,840 single refinements, 4,000 boundary cases and 14,000 masking and decoding cases. It found 336 instances where only the boundary rule blocks a foreign contribution.
* [Image tests](images.py) checked all 374 subspaces of the five-dimensional binary space, 5,395 strict inclusions, 620,250 clipped cuts, 256 offsets and 20,160 locally hidden failures. [Coverage controls](limit.py) checked 32,256 boundary images, 673 coloring cases and 80,200 binomial widths. These are small structural checks.

With Lean 4.19.0, Mathlib and the checkout toolchain, run the following from the root with the preceding variable set.

```sh
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for proof in Transfer Score Counts Images Limit
do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$ticket/$proof.lean")
done
```

[Transfer](Transfer.lean) covers telescoping and combined changes, the deepest-bag implication and patching. [Score](Score.lean) checks the residue, maximum and spacing arithmetic. [Counts](Counts.lean) checks the grade, cost, masking, boundary and unrepresented-vector implications. [Images](Images.lean) checks the clipped rank index and prefix kernel identities. [Limit](Limit.lean) checks the tail, discard and coloring inequalities given the moment and averaging inputs. The 21 printed declarations use at most `propext`, `Classical.choice` and `Quot.sound`. These formal steps leave the physical constructions, probability laws and circuit synthesis to the hand proofs.
