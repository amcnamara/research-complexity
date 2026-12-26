# Moving the first K3 graph crossing

**SHARE · transfer · candidate.** Every putative two-half match must have **zero** rejections at the original first split. One increasing deterministic rule can make that change and still match all the early K3 pins and **every graph pivotal count** at every sufficiently large length. The rule fails the later raw pins. **Whether a different rule matches all K3 pins remains open, including on subsequences.**

Use [Kardeş v1, equation (6), p. 7](https://arxiv.org/pdf/2612.00464v1#page=7) with [the fixed parameters and seed convention](https://github.com/amcnamara/research-complexity/blob/2c4469009bb0772185ea562d9e1609c88fa8e7eb/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-fixed-output). The target takes majority of two disjoint tree votes and HALF-CLIQUE. The control has the whole tree word and the two graph counts of sizes $`\lfloor Q/2\rfloor,\lceil Q/2\rceil`$, with $`Q=\binom w2`$ and $`w=\lfloor\sqrt{n/8}\rfloor`$. Both functions ignore the original suffix. Count zeros and rejections, preserving order by duality. A pin specifies the number of rejections for a named bit, its fixed value and the remaining weight. A graph pivotal count is the difference of those two pin counts for an edge at the same remaining weight.

## What is forced and what can be moved

Write $t$ for the minimum branch loss in zeros, $`u=w/2+O(1)`$ for the first rejecting graph weight, $`J=t+u`$, and $M$ for the number of K3 rejections at that split. The [earlier entrywise obstruction](https://github.com/amcnamara/research-complexity/blob/d6b159bd218c4faa399ea174b7264a752c40b775/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-parts/entry.md) disallowed the literal conditional probabilities of a mixture. Here the first step allows **all** other contributions to the same total.

* [Equations (1)–(3)](first.md) use only pins through total $J$. Every additional first rejection has at most $`u-(1-\tfrac12\ln 2-o(1))w/\ln w`$ missing edges. The class orbit would otherwise exceed the entire graph incidence budget. On the tree with no missing edges, the rejection count at weight $J$ must drop from the original by at least $`(2-\ln 2-o(1))M/\ln w`$, with all earlier counts and incidences unchanged. This forces a large negative degree-$J$ coefficient. Any implication forcing **one** rejection at the original split would therefore prove nonexistence.
* [The ordered trade](trade.md) with [the all-length extension](halves.md) satisfies all the pins through **total** zero weight $`H=\lfloor .501w\rfloor`$ and all graph pivotal counts at **every remaining weight** simultaneously. This covers both values of all pins for remaining weights below $H$. The first version puts every first graph crossing at one missing edge. Its tree count drops by exactly $`(u-1)M`$ at $J$. The second moves some crossings to two missing edges and preserves both values of every pin at every weight **relative to the first version**. The construction works on the whole cube and uses no averaging in its final output.
* For another comparison, force rejection above active total $H$ in both K3 and the control. This gives two ordered functions agreeing exactly on all pins, with contributions $M$ and zero at the original split. This changes the later target data.
* [The persistence test (18)](survival.md) uses just the pins through total $100w$. At a common bias, for every specified graph edge, a typical pivotal input must keep that edge pivotal on a large tree subcube with the other graph positions fixed. This rules out an antichain even for each separate pivot pair. [Equation (22)](excess.md) gives a stronger diagnosis for the constructed versions. On a common interval of $`\Omega(w/(jm))`$ later ranks, both pin values of every graph edge overcount K3 rejections by a factor at least of order $`\sqrt w`$, including on the padded cube.

Thus the first equations, order, integrality and the full graph pivotal profile taken together **do not** force the original contribution. A proof from all the pins would need additional information from later ranks. The antichain construction cannot be completed by changing only its constant graph sections.

## How the joint integer construction works

1. [Balanced supports](supports.md) replace one input of each of many different tree witnesses by thresholds on the free positions. The sum with multiplicity preserves all named tree incidences at every rank. [Opening ties](ties.md) bounds the error of taking a union, reserves isolated changes of count and individual labels, and controls their distribution over every prefix of the permitted moves.
2. [The tree repair lemma](repair.md) realizes arbitrary sufficiently small integral changes consistent with the incidence sum, simultaneously through $H$. Each inclusion forces later supersets. Subtracting the mean incidence before charging their cost makes the induction (11) contract. This is the main step beyond the [earlier unordered realizations](https://github.com/amcnamara/research-complexity/blob/d663d5f3f4f107201ff0c71054ae9a4808260821/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-cutoffs/integers.md).
3. [The row allocation and division (14)](trade.md) convert the crossing requests into those tree changes. The graph incidence recurrence makes every resulting integer vector have the required sum. In the initial argument the full graph pivotal extension used a subsequence. [Equations (19)–(21)](halves.md) remove that restriction. At central indices, using the two halves separately gives a common pivotal polynomial with leading coefficient one. Even one fixed graph with a single edge missing from its only possible clique supplies enough target pivots among tree assignments to pay every later coefficient.

**Physical price.** Graph pivots alone have a polynomial positive circuit at all large lengths. For the two joint constructions $G$, [equation (15)](resources.md) gives $`n^{\omega(1)}\le S_j(G)\le S_0(G)\le n^{O(1)}2^m`$, using the seed bound and $`j=\lfloor\log_2(Q/m)\rfloor`$. Here $`S_q`$ charges every binary AND and OR and unary NOT once in a circuit with at most $q$ NOTs. Wires, constants and fan-out are free. Fixing the auxiliary seeds disables every changed support and every designated row, leaving an OR of $`2^j`$ leaf copies. The upper bound uses fixed choices of the tie tests and priorities. It needs no runtime randomness. The [supervisor's separate trace calculation](https://github.com/amcnamara/research-complexity/blob/26373e722b74f34e920b8ce4722bca6a746b8c46/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/trace-counts.md) applies (3) to diagrams with bounded arity, no constant or linear internal terms, at most two uses per internal gate and polylogarithmic bottom widths. Its constraint on reads and consecutive shared gates is representation-specific. No result here transfers coefficient mass to unrestricted physical gates or raises the K3 budget.

**Decision on the shift test.** I accept [the secant criterion](https://github.com/amcnamara/research-complexity/blob/18d8c05fefafedb20c7ec08f7974f14c60ccd76f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-shift/secant.md#the-two-costs). A contributing count whose conditional rejection cost exceeds its count cost would suffice for exclusion, even without a strict violation of the one-quarter comparison from the origin. [The first actual graph layer](first.md#decision-on-the-concentration-transfer) costs order $w$ conditionally and does not contribute on that polylogarithmic scale. The compared estimates do not establish the needed violation. The [one-count impossibility](https://github.com/amcnamara/research-complexity/blob/ea78850c61ca62736a3b668347292a2175d34f32/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-order/exclusion.md) also does not exclude two halves.

**Next decision.** Test whether the two-count table can match the unpinned totals and the graph pivots together through $100w$ while permitting long intervals of active rows. These data alone determine the sum of the tree pivotal counts by subtracting graph pivots from the total derivative. They remove the separate tree labels from that intermediate test. A contradiction there would exclude full matches. Success would still leave the named tree incidences and later ranks. An independent check of (5), (9)–(11), (14) and the central allocation is warranted first.

## Comparison with earlier mathematics

I searched the program and historical indexes, academic graph and current public sources under system signatures, subsignatures, component importance, prescribed degrees and face sizes, hinge flips, layer incidences, graph pivots and slice circuits.

* [D’Andrea and De Sanctis, v1, Theorem 2](https://arxiv.org/pdf/1208.4702v1#page=9) and the [journal article](https://doi.org/10.1239/jap/1437658612) characterize ordinary signature vectors via layer shadows. [Marichal, Theorem 1](https://arxiv.org/pdf/1211.4999v2#page=4) and the [journal version](https://doi.org/10.1016/j.jmva.2013.11.002) use weighted pivotal differences. The [subsequent computation](https://arxiv.org/pdf/1403.2247v2#page=1) and its [journal version](https://doi.org/10.1016/j.spl.2014.07.015) start from a reliability function. Here the inverse problem fixes separate labeled incidences at every rank and the two class symmetries.
* [Yen, pp. 1–2](https://arxiv.org/pdf/2106.00185#page=1) and the [journal version](https://doi.org/10.1103/PhysRevE.104.L042303) prescribe degrees and facet sizes. [Li and Miklós, before Lemma 2.1](https://arxiv.org/pdf/2312.00555#page=4) and the [journal version](https://doi.org/10.1016/j.disc.2025.114498) discuss hinge flips. A unit exchange in one layer has this familiar form. Here both directions require a supply of isolated swaps in one increasing family, and all later forced supersets need to fit.
* [Wegener, section 2](https://doi.org/10.1016/0304-3975%2885%2990209-9) is a comparison for the positive simulation on a slice. The construction rederives its sufficient bound. The external seed input is [Cavalar, Kumar and Rossman, Lemmas 2.17–2.18](https://arxiv.org/pdf/2012.03883v2#page=11), also [in Algorithmica](https://doi.org/10.1007/s00453-022-01000-3), with the inclusive tie handled as in the linked family record. The seed input is used only for the physical lower bound on these constructed controls.

The academic snapshot reports S2AG CS of 2026-11-10 with citing years from 2020 and abstracts from 2018, Crossref to arXiv of 2026-07 and arXiv metadata through 2026-12-25. I checked references and citations under located preprint and journal identifiers. The two Marichal records and Wegener each yielded one S2AG citing paper and no indexed references. Yen yielded five and 53, the Li and Miklós preprint four and 21, and the seed paper 24 and 24. The Li and Miklós journal identifier, the ordinary signature characterization and the Kardeş preprint lacked resolved S2AG coverage. Crossref had one citing record for the signature preprint. A local OpenAlex update listed five citing records for Kardeş. I did not resolve a journal edition for Kardeş or an arXiv edition for Wegener. The linked locators refer to the specified texts. Coverage is partial and priority remains open.

## Verification and replay

The starting revision was `2c4469009bb0772185ea562d9e1609c88fa8e7eb`. The proofs are hand arguments awaiting independent review. Ten local Lean lemmas passed with reported axioms contained in `propext`, `Classical.choice` and `Quot.sound`.

| File | Formal coverage |
|---|---|
| [First.lean](First.lean) | Minimality given no earlier extra rejection, the finite deficit from a cap, cancellation of affine means |
| [Ties.lean](Ties.lean) | The two internal edits and monotonicity across free-set ranks |
| [Cascade.lean](Cascade.lean) | The finite error induction and its sufficient growth condition |
| [Debits.lean](Debits.lean) | Existence of sequential demands paying all bounded earlier charges, the two-class polynomial factor |
| [Survival.lean](Survival.lean) | The weighted finite shift inequality for losing a pivot |

The asymptotics, probability bounds, support construction, realization as gates, application to K3 and selection of the intervals are outside those formalizations.

[examples.py](examples.py) checks a toy packet including a failed unbalanced control, four ordered exchange prefixes and the failure without upward closure. It checks the first graph counts and integer division on real graph ballots for $`w=5,6,7`$ with small identity-seed trees. The mock prescription produces negative tree counts at $`w=5,7`$. These examples do not have the asymptotic supply guarantees. Two synthetic ordered tables with 160 designated rows agree on all pins over 524,288 padded inputs while their signed changes are $`96,-192,96`$. [halves.py](halves.py) checks eight strict numerical bounds with rational enclosures, the unit contributions for 85 graph labels and 18 synthetic profiles spanning 20,628 ranks, including 42 central indices at or beyond the tree length. No finite sample proves the large-length claims.

Run in the research checkout with the existing sibling build.

```sh
set -e
ev="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-crossings"
python3 -B "$ev/examples.py"
python3 -B "$ev/halves.py"
node graph/github_math.cjs "$ev/"*.md
(
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  for f in First Ties Cascade Debits Survival
  do
    lean -t0 -DwarningAsError=true -j 2 --root="$ev" "$ev/$f.lean"
  done
)
node --test graph/test_markdown_math.cjs
```
