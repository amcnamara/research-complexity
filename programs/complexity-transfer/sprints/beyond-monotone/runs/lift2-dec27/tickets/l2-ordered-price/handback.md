# What a supplied ordered-law witness can cost

**SYNTH · circuit · candidate hand proof.** The factor $`PM^2`$ multiplying the individual test size can be necessary even for **one** comparison after reweighting. Sharing gates, changing all the split tests, and following only the reached branch do not in general remove this factor under the decision restrictions below. On a family of examples with the same supplied lists, admitting one AND of two listed bits as a feature before reweighting drops the full cost to $`O(P^4)`$. The unrestricted gap between the fifth and eighth test powers remains open.

## Fixed experiment and direction of the claim

Use [the fixed labelled construction](decision.md#assumptions-and-conclusion) from [the parent experiment](https://github.com/amcnamara/research-complexity/blob/5219a27e2db614cd4cc92c3671e4c28d5094e50a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-dependence/conversion.md#fixed-experiment). Fix the admissible constants, $`J_0=1000\Delta`$, ordered cycles and requests, first valid labelled realization at each large order $v$, and the single charge on its first core vertex before all budgets. The argument works for every such choice. This simple four-regular graph has $P=16v$ ports. Let $U$ be the set of all supersets of coherent address rows and $V$ the set of all subsets of columns from shared two-entry edge tables, with selected entries summing to the charge at each vertex modulo two. Require one on $U$, zero on $V$, arbitrary answers elsewhere. Count physical binary AND and OR gates and unary NOT gates once each, including input negations and every shared producer. Inputs, constants, wires, depth and fan-out are free. All choices are nonuniform. Randomness is used only in existence proofs. Execution is deterministic.

For probability laws on $U,V$ respectively write $`\Delta(T)=\mathbb E_\mu T-\mathbb E_\nu T`$. The quantity $`\eta_s`$ is the minimum of the maximum such gap over all raw monotone tests of binary size at most $s$, minimizing only over pairs of laws giving **every** such test a nonnegative gap. Write $`C_k,A_q`$ for minimum separator sizes with at most $k$ general or $q$ parallel NOTs respectively. Parallel forbids any path through two NOTs. With $`M=2^k`$, [the earlier comparison (11)](https://github.com/amcnamara/research-complexity/blob/5219a27e2db614cd4cc92c3671e4c28d5094e50a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-dependence/evidence.md#a-quantitative-test-using-distributions-without-fixing-the-rank) gives

```math
\begin{aligned}
C_k\le s &\ \Longrightarrow\ \eta_s\ge 1/M,\\[0pt]
\eta_s\ge 1/M &\ \Longrightarrow\ \max\{A_{2M-1},C_{k+1}\}\le O(PM^2(s+\log^2(PM+2))).
\end{aligned}
```

The first direction sweeps fixed NOT transcripts without increasing individual cost. The second passes through a signed minimax witness, samples, sorts both counts once and uses one first-score threshold at the bin selected by the second count.

**Quantifiers of the new result.** Fix $`b\gt3`$, $`s=\lfloor P^b\rfloor`$, and any power of two $`2^{16}\le M\le2P`$ with $`\eta_s\ge1/M`$. For every sufficiently large such order there **exist** two lists of $`O(PM^2)`$ monotone tests each of size at most $`s+O(P^2)`$. On the full closures the first uniform mean minus the second has the required signs, with magnitude at least $`1/(524288M)`$. This constant works even for [the enlarged lists](feature.md). No optimality in the minimax game is required. For individual cap $S$ exactly, start with the premise at $`s=S-c_0P^2=\Theta(P^b)`$ for a sufficiently large fixed $`c_0`$. The hard middle entries fit $s$ directly. The extra room pays for clipping outside entries. No continuity of $`\eta_s`$ at the exact cap is assumed.

## What one shared implementation must do

Fix those lists, then allow **arbitrary independent convex weights**, including zeros, within the two lists. Let $`p'`$ be the first reweighted score. Require every positive calibration word to have higher $`p'`$ than every negative calibration word. This is automatic for strict signed separation at any threshold with any positive margin, however small, since the second vector is constant there. It is also automatic for a correct threshold decision on $`p'`$ at a leaf chosen from the second vector alone. All such threshold decisions are nondecreasing in the first score.

For a single pair of supplied lists, each task below costs $`\Omega_b(PM^2s)`$ under its stated conditions. All claims charge the whole DAG once. They are alternatives, so their prices are never added.

* **Expose the retained outputs.** Compute just the positive-weight first tests correctly on legal words. This also forces $`\Omega_b(PM^2)`$ distinct retained tests, even with arbitrary real weights.
* **Change every split test.** At leaf $j$ use any nondecreasing Boolean decision $`d_j(p')`$. Under the [endpoint and adjacent requirements](decision.md#why-changing-just-the-tests-fails) one split alone costs the full amount. Its test may read raw ports and need only be ordered on paired copies. No nesting of the decisions is required.
* **Choose only the actual index.** Give the decisions for free. A correct index with polynomially many leaves that is ordered on paired copies incurs the same cost if the decisions at the constructed pivot are nonincreasing in the index. This covers adaptive search by monotone tests at reached prefixes. If the index depends only on the second vector, arbitrary processing of that vector and **any** pivot order work for $O(P)$ leaves. A recoverable branch string suffices. If the answer alone is returned without any such index or adjacent requirements, the inference needs a further argument.

Uniform weights and midpoint binning at the guaranteed margin give the matching $`O_b(PM^2s)`$ order with $O(M)$ parallel or $`\log_2 M+O(1)`$ general NOTs. The thresholds here operate on lists of generally nonlinear monotone tests. They do not impose a weighted threshold representation on the raw ports.

## Evidence and the escape

1. [Packing](packing.md) embeds many pairwise conflicting midpoint comparisons on legal words differing in just one port between signs. One common row of a sign matrix and independent block orientations keep the encoding linear in $P$. Counting unrestricted physical circuits gives the price for a single partial output. The count also permits real reweighting of newly chosen outputs when approximating a supplied mean.
2. [The full witness](decision.md) glues the construction to the other legal words. A falling decision at a pivot forces one expensive adjacent separation. This first version permits small score error. A common summand cancels, warning against charging both scores in a free redesign.
3. [Calibration](weights.md) removes the need to preserve numerical scores. Balanced patterns on the middle layer force constraints on all successful weights. An average over the common row keeps the two-table conflict even for weights chosen separately for each table. The argument counts the union of the allowed implementations.
4. [A raw bit](escape.md) makes the hard middle part dispensable. [Five additional entries per list](feature.md) preserve the lower bound yet allow a cheap alternative with just one AND of two listed entries available as a new first feature. Both models already allow AND internally. The change concerns which score can specify the decision. For either escape, with joint outside cost $g$, the cost is $`g+O(P^3+PM^2\log^2 P)`$ including producers, and $`32M-1`$ parallel or $`\log_2 M+5`$ general NOTs.
5. [Reversing just the middle thresholds](reached.md) keeps the original uniform score and the multiset of all decisions. One rise in the pivot sequence allows a cheap ordered search when the cuts also read the first list. It works with either adaptive or parallel NOTs and the same total size estimate as the other escapes. It computes only the reached answer. The proof identifies the precise adjacent obligations that fail. No inexpensive simultaneous realization of the unused decisions is asserted.

At $`M=2^{\lceil\log_2(P+1)\rceil}`$, the [clipped total span decisions](escape.md#a-concrete-cost-separation-at-the-eighth-power) give the premise and $`g=O(P^4)`$ at every sufficiently large order, without using the lower premises below. At this scale the restricted price can be $`\Omega_b(P^{b+3})`$. The cheap alternative fits literal $P^8$ and uses a linear parallel count or logarithmic general count up to constants. It shows no growing saving.

## What happens at the literal cap

Retain the [three inputs to the checked implication](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md#inputs-to-the-implication).

1. One simple bounded-degree graph at every large order $n$ admits, for each integer $`\lceil\log_2 n\rceil\le t\le n`$, disjoint induced expanders of order $t$ covering at least $`\rho n`$ vertices, with uniform positive coverage and expansion.
2. McGuire's full-product odd-charge Index lift at fixed alphabet $`2^{32784}`$ sends a binary rectangle DAG of size $S$ to a rational polynomial-calculus derivation of one of degree at most $`d=256\lceil\log_2(2S)\rceil`$. Count all physical vertices including sinks. Children cover their parent, with arbitrary enlargement, overlap and reuse.
3. Connected rational Tseitin degree excludes that derivation for simple connected sources of order at least four with odd charge and every inclusive middle-third shore having more than $3d$ boundary edges.

The [simultaneous bound](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md) then gives $`\log_2(2C_j+1)\ge c(\log_2 v+v/2^j)`$. Apply it to $`j=\log_2 M+1`$ in the old upper bound, where $`C_j\le P^{b+4}`$ for large orders. Thus

```math
\frac{cv}{2M}\le (b+4)\log_2 P+2,\qquad
M=\Omega_b(P/\log P),\qquad
PM^2s=\Omega_b(P^{b+3}/\log^2 P).
```

Consequently for **each fixed** $`b\gt5`$ the restricted worst-case price exceeds literal $P^8$ eventually on the qualifying orders. This applies even if $`\eta_s=\omega(1/P)`$ there. Choose the least power of two at least $`\max(2^{16},1/\eta_s)`$, which gives $M=o(P)$. More generally the obstruction exceeds $P^a$ for fixed $`a\lt b+3`$. At $`a=b+3`$ with $M=o(P)$ the old upper bound is $`o(P^a)`$ and fits the literal cap. The example at $`M=\Theta(P)`$ alone yields no strict comparison at equality of exponents.

In particular the earlier sufficiency at $P^5$ and necessity at $P^8$ for a diverging saving at eight remain distinct. For the constructed escapes, $M=o(P)$ and $`g\le(1-c')P^8`$ for fixed $`c'\gt0`$ would suffice at eight. The ordered-law premise alone supplies no such estimate here. All asymptotic deductions hold on any unbounded subsequence satisfying their hypotheses. To obtain growing savings at every large order one needs the corresponding all-orders hypotheses.

**First missing implication.** The game asks for the existence of an affordable witness or separator. The obstruction concerns some supplied witnesses with a constant loss in gap. It does not require those witnesses to be optimal or to be generated by a particular implementation of minimax. It gives no obstruction to choosing a different witness, moving features across lists, or redesigning the final decision using raw ports. Optimize those choices before drawing any conclusion about $`C_k`$. The [circuit obligation](../../../../../../OBLIGATIONS.md) stays open.

## Prior work and transfer

The supervisor's [earlier serial comparison](https://github.com/amcnamara/research-complexity/blob/598f7b1fdf216aa9998e4e83838e3c3e425174c7/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-184842-hour-four.md#L77) predicted the cost of independent discretization. The recorded receiving test, before disclosure, was to price one combination before amplification, then allow one shared DAG or just adjacent separations. The evidence above meets that test with the stated restrictions. The intermediate results were queued to the supervisor. A decision on incorporating this transfer is pending. The earlier use of actual prefixes by ESCAPE concerns a different comparison.

* [Artsemyeu's signed-margin converse](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SignedMargin.lean#L213-L245) and [the local serial comparison](https://github.com/amcnamara/research-complexity/blob/a008163babec2de9964666206a30ca70b4a580f5/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-serial/margin.md#why-one-direction-of-comparison-suffices) precede the ordered-law formulation used here. The source declaration is pinned directly. No external Lean build is claimed.
* [Lipton and Young, Theorem 2](https://arxiv.org/pdf/cs/0205035v1#page=3) gives the logarithmic dependence on the number of responses and inverse square dependence on error in small-support strategies. [Klein and Young, Theorem 8](https://www.cs.ucr.edu/~neal/Klein15Number.pdf#page=11) already forces support of order $`PM^2`$ in abstract binary games. Take exponentially many rows in $P$, a sufficiently large constant times $`PM^2`$ columns, fixed density strictly between zero and a half, and relative error $1/M$. With their fixed parameter strictly between zero and a half, their minimum in the definition of the error cutoff is eventually the column term. Increasing the column constant puts this error in range.
* [Mathiasen, Green Larsen and Grønlund, Theorems 2.2 and 3.1](https://proceedings.mlr.press/v97/mathiasen19a/mathiasen19a.pdf#page=7) give the related vector sparsification estimate and a worst-case margin loss of order $`\sqrt{\log(n/T)/T}`$ in the range $`\ln n\le T\le n/C`$ for an abstract sign matrix. Here $n,T$ refer to their dimension and sparsity. A support count alone gives no shared gate lower bound. The additional steps here are the conflict on legal paired words, individual monotone implementation, calibration for arbitrary successful weights and physical pricing of a single forced comparison.

The search included local history, indexed signed-margin and sparse-strategy terms, primary statements and citation checks. Coverage is limited by the [local academic graph](https://github.com/amcnamara/research-complexity/blob/598f7b1fdf216aa9998e4e83838e3c3e425174c7/graph/knowledge/README.md#academic-graph), including the 10 November 2026 CS subset with citing years from 2020, July 2026 Crossref-to-arXiv matches and the December arXiv snapshot with selective additions. Older citations, variant editions and recent work can be missing. Priority and independent verification are open.

## Replay and boundaries of verification

From the checkout root use the pinned Lean 4.19.0 toolchain.

```sh
t="$PWD/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-ordered-price"
python3 -B "$t/checks.py"
node graph/github_math.cjs "$t"/*.md
node --test graph/test_markdown_math.cjs
(
  cd lean || exit 1
  for f in Split Escape Feature Reached
  do
    "$HOME/.elan/bin/lean" -j 2 --trust=0 -DwarningAsError=true --root="$t" "$t/$f.lean" || exit 1
  done
)
```

* [Finite arithmetic](checks.py) passed on 65,536 paired encodings of the five-vertex control, 192 midpoint comparisons with clearance, 30 calibration patterns with 1,457 accepted and 5,104 rejected weights, 2,516 independence and 625 moment checks, 3,168 bin obligations, 144 falling splits and 2,035 ordered leaf cases. The score change passed 93,112 cases. The five-feature check uses all eight control pairs and 32 bit patterns. Reordering passed 413,280 reached cases. Both failure formulas matched the 1,449,900 adjacent violations. Parameters are reduced for the finite tests.
* [Split.lean](Split.lean) proves `fall`, `adjacent` and `chosen` for the local ordered implications with no axioms. [Escape.lean](Escape.lean) checks the three integer score regions and both monotonicities. Its `lower`, `upper` and `monotoneFirst` print `propext` and `Quot.sound`. The other two also print `Classical.choice`. [Feature.lean](Feature.lean) checks `localDecision` with no axioms and `adverse` and `mass` with `propext` and `Quot.sound` after clearing denominators. [Reached.lean](Reached.lean) checks the scaled endpoint inequalities with the same three axioms as the middle region and the gated answer with `propext` alone.
* All nine Markdown tests passed. The ticket math audit checked 629 expressions across seven Markdown files. The source and anchor check covered 35 distinct local and revision-pinned repository targets.
* These checks cover local comparisons. The counting argument, embedding on the full closures, concentration, real weight argument, asymptotic gate costs and exponent implications are hand proofs. The checked host theorem is imported under its three premises. No conclusion about unrestricted separation follows from the restricted lower bound.
