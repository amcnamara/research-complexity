# The price of lifting one missed query

**Yes, as a candidate theorem.** Put $`D=(B+1)(w+1)^3`$ for the full one-output, one-miss class. There are absolute $`C,c\gt0`$ such that either $`S_0(f)\le CD`$ or one can build a source in the same class with a read-once pair and $`N_*=B_*+w_*+1=\Theta(D)`$, $`N_*\le CD`$. After tying this one pair, **every** exact one-NOT redesign satisfies

```math
S_0(f)\le CD+B_{\rm new}
\qquad\text{or}\qquad
r\ge2^{cN_*}.
```

Here $r$ bounds the all-one rectangles needed to cover each of the redesign's individual default matrices. Binary gates include the guard and are charged once across all uses. A single paid NOT is additional. The construction allows unrestricted fan-out, depth and nonuniform choices. No relation between the old and new guards or cofactors is assumed.

**Effect on [reuse](../../../../../../OBLIGATIONS.md).** The [earlier lift](https://github.com/amcnamara/research-complexity/blob/853d4be6a49018576e1a5166b0de816763069373/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-exterior/proof.md#cost) could spend $`O((B+1)^2w)`$ on separate probe guards in addition to mixed tables and exterior work. The [marked bank estimate (25)](https://github.com/amcnamara/research-complexity/blob/2cd15270232809382058eff4122183ca420b9e77/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-read-once/reports.md#the-bank-and-the-marked-exterior) saved markers at a cut but did not remove that term. The new bound is linear in $`B+1`$ for fixed $w$, with cubic width dependence uniform in both parameters. For example at $`w=\lceil\log_2^2(B+1)\rceil`$ it gives $`O((B+1)\log_2^6(B+1))`$ asymptotically. This is an upper bound on the cost of the transformation. It does not show the old cost was necessary.

## Proof map

1. [Compress a context, (1)–(2)](contexts.md). Too many essential fillings at one physical gate give too many distinguishable subsets on one side of an actual cut. Represent a column with $`O(w)`$ complete subproofs per node. Reassign uses while preserving the union of all exterior labels. In the resulting representation only $`O(B+1)`$ pairs require two varying inputs.
2. [Check all requests with one circuit, (3)–(4)](verifier.md). When $`w\gt\log_2(B+1)`$, a circuit of size $`O(D)`$ verifies compressed representatives of prime columns reached without passing through the exceptional gate. Complete siblings still may use that gate repeatedly. Replicate the wide transition tables only as often as the current word needs. Match small records to the copies and check all claimed replies. Isolate one successful certificate word per request, including the routing choices.
3. [Restore the columns and identify one pair, (5)–(8)](lift.md). A positive tree chooses raw rails for every certificate bit. On an accepted probe it has just one proof per request. This pays for the row width at every internal tree node. Columns through the exceptional gate come from at most $`2w`$ top probes on the shared child cones. For small $w$ the old tables can instead all use rows at the allowed enlarged width. The selector construction leaves at most one miss in either case. The bank count uses **all** conflicts. The [sparse control](https://github.com/amcnamara/research-complexity/blob/633b866a9e12577db1509874933d3230ea94a65c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-bank-errors/counterexample.md#the-missing-vertices-occur-in-actual-accepted-splices) shows why one selected pair per edge would not justify the inference.

The [review of the earlier one-pair equivalence](https://github.com/amcnamara/research-complexity/blob/f790b3669636793439510e1fcb79a71b67c9a7f4/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-one-pair/review.md) covers its earlier price and hypotheses. It does not cover this new construction. The universal positive-size and one-pair stability bounds remain open, as do unrestricted removal and separation for one NOT. No family with a large positive lower bound is presumed.

## External comparisons and priority

* [Carme, Gilleron, Lemay, Terlutte and Tommasi, Theorem 4](https://arxiv.org/pdf/cs/0609015#page=11) ([conference identifier](https://doi.org/10.1007/3-540-45007-6_13)) organize a canonical top-down residual tree automaton by prime residuals and product transitions under a recognition hypothesis. Here a product may fail, table directions can vary by physical gate, and costs include raw-label computation on a DAG. The charging argument in (2) concerns the combined requests of one context.
* [Pippenger's superconcentrators](https://doi.org/10.1137/0206022) give linear-size disjoint routing between equal-size terminal subsets. We need only halving with free output order for wide tables and prove that version by counting. [Ranade, Theorem 1 and proof](https://www.cse.iitb.ac.in/~ranade/606/benes.pdf) give the Beneš permutation construction used on the small records. We count the routing bits in the word as well as the gates.
* [Valiant and Vazirani, Theorems 2.3–2.5](https://ics.uci.edu/~vazirani/ValVaz.pdf#page=5) give the isolation comparison. [Calabro, Impagliazzo, Kabanets and Paturi, Lemma 3](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/CalabroImpagliazzoKabanetsPaturi_2008_jcss.pdf#page=4) use sparse parity conditions and separate distant words. We allow nonuniform wiring, first give the words constant relative distance by prefix parities and only require one fixed successful trial per request. This provides the row bound on the shared tree. There is no random error in the circuit.
* [Kardeş, version 1, Theorems 5.2 and 6.3](https://arxiv.org/pdf/2612.00464v1#page=10) give fixed savings from a logarithmic allowance for increasing families in $`\mathrm{P/poly}`$ and a separate conditional statement. The [Cslib transfer](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.html) can attach a nonmonotone function. These have different conclusions from the one-pair price here.

**Priority open.** I checked the programs index and semantic retrieval, including stale local vectors, and searched on prime residuals, circuit sharing, routing and isolation. The partial S2AG computer science snapshot dates to 2026-11-10 with citing years from 2020 and abstracts from 2018. Crossref mappings were from 2026-07 and arXiv metadata through 2026-12-25. I sampled incoming citations and checked for references with both identifiers of the residual paper, the superconcentrator DOI and a later preprint, the two isolation DOIs and the Kardeş preprint. The residual and superconcentrator records had no local S2AG reference lists. The isolation DOI lookups and Kardeş had no resolved S2AG ID. I used the online primary texts where available, the Pippenger abstract and Ranade's proof of the routing statement. I did not independently rebuild the external Lean library. The structural argument and its costs are offered for independent checking.

## Replay and limits

Run from the repository root with the pinned Lean 4.19.0 toolchain. The imported exterior, pair and common-wire Python files are pinned at `853d4be6a49018576e1a5166b0de816763069373`. The bank control is pinned at `633b866a9e12577db1509874933d3230ea94a65c`.

```sh
tickets=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets
here="$tickets/sn-lift-price"
for file in contexts profiles routing lift
do
  python3 -B -Werror "$here/$file.py" || exit 1
done
for file in sn-exterior/exterior sn-exterior/templates sn-bank-errors/check
do
  python3 -B -Werror "$tickets/$file.py" || exit 1
done
for file in sn-lift-price/Slots sn-lift-price/Profiles sn-lift-price/Lift \
    sn-exterior/Exterior sn-exterior/Columns sn-pairs/Modes \
    sn-read-once/Reports sn-read-once/Roles
do
  (cd lean && lean --trust=0 -DwarningAsError=true "../$tickets/$file.lean") || exit 1
done
node graph/github_math.cjs "$here"/*.md
```

The tests rebuilt 8,248 contexts and checked the combined construction on 414 DAGs both before and after projecting the two supply modes. The route tests cover 3,225 demand patterns. The small isolation test covers every nonempty set of four-bit words. The individual proofs give the data and limitations, including the two-bit stand-in for the verifier interface and the omission of the rejected private branch in the matrix audits. The separate bank replay reproduced the two passing splices with missing vertices. Fourteen new Lean declarations passed, with only the axioms specified in [the compression](contexts.md#checks), [the verifier](verifier.md#verification-boundaries) and [the lift](lift.md#checks-and-adverse-cases). These are local checks. The global asymptotic claims are hand proofs.

**Next decision.** Seek an independent review of the price, especially (2) and the simultaneous verification of varying demands. A useful adverse case has both children identical, many incoming uses of the same gate, and required probes reached both through and around the exceptional product. If the price holds, the first remaining implication is a cheap redesign with subexponential covers for the tied sources themselves. The present result supplies no such redesign.
