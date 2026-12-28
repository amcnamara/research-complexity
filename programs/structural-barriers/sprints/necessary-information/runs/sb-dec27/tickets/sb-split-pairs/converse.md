# A first design chosen with partial information

Let $`m=2nB`$, $`L=\log_3(1/\eta)`$ and use the [assigned timing](prediction.md). Write $`a_V,a_I`$ for the [two crossing thresholds](https://github.com/amcnamara/research-complexity/blob/193ea2470b0ab15b91404410618a68988a428335/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partial-pairs/charges.md) with a visible partner and an independent hint respectively, and $`d=a_I-a_V\gt0`$. A column cut on one ladder is a crossing. Both horizontal edges contribute to its count. Put

```math
v=a_V/2,\qquad i=a_I/2,\qquad
c_{\rm joint}=\frac{v+i}{2},\qquad
c_{\rm dir}=v+\sqrt{3/8}\,(i-v). \qquad (6)
```

All error terms below are for sufficiently small slack and all sufficiently large multiples of eight at that slack. The first list can depend on the first label and independent tape. The second menu can depend on the tape alone.

## Any two labels

Give the observer both labels before the first design. Their joint range is at most

```math
2^{2\lfloor(n/8)\log_2 n\rfloor}
\le 2^{\lfloor(n/4)\log_2 n\rfloor}. \qquad (7)
```

This is a channel of the matching alone. Independence between its outputs is unnecessary. The observer can ignore the second value until its usual time. This simulation preserves the paid paths, the menu, the report and every error probability. The [earlier-design lower bound (22)](https://github.com/amcnamara/research-complexity/blob/193ea2470b0ab15b91404410618a68988a428335/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partial-pairs/timing.md) therefore gives $`T/m\ge c_{\rm joint}L-O(\log L)`$. In that bound the revealed label is retained in the refinement, the first counts can depend on it, and each identified edge protects at most two ladders. The quantitative error follows from the same [choice of tolerance in (23)](https://github.com/amcnamara/research-complexity/blob/193ea2470b0ab15b91404410618a68988a428335/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partial-pairs/timing.md#precision-of-the-leading-comparison), without the incidence step.

## Fix only the first label to be direct

We prove the higher price $`c_{\rm dir}`$ even for **any second channel** within the late cap once the early information is exactly the direct first half. Equivalently, allow extra randomization of the first code with no dependence on the residual matching conditional on that half. The actual direct control is a special case.

Write $E$ for the $`h=n/8`$ first edges. They touch $`n/4`$ vertices. Condition on the early record and the independent design tape. The $`q=3n/4`$ remaining vertices support a uniform perfect matching by [the completion count](labels.md). The first list is now fixed. The late label may use all the early edges in choosing what to describe. Conditional on the early record it has at most

```math
\ln C\le h\ln n=\frac q6\ln q+\frac q6\ln(4/3)
\qquad\text{nats of log range}. \qquad (8)
```

### Refinement after the first design

Apply [the matching refinement (1)–(7)](https://github.com/amcnamara/research-complexity/blob/193ea2470b0ab15b91404410618a68988a428335/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partial-pairs/refinement.md) to this residual matching and its conditional late label with tolerance $`\xi=\eta^2`$. Here is the change from a quarter to a sixth. In a label cell, generate synthetic pair flips and add a small independent binary noise to each copy. A test distinguishing a target flip from the other noisy bits changes on switching that flip only through the partner coordinate. Entropy and orthogonality enter separately.

* The [projection and switch identities (4)–(5)](https://github.com/amcnamara/research-complexity/blob/193ea2470b0ab15b91404410618a68988a428335/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partial-pairs/refinement.md#from-a-flip-predictor-to-short-candidate-lists) bound the size of each list of influential partner coordinates. Sending a synthetic string and bounded partner ranks takes $`O_\eta(q)`$ bits. If the mean distinguishing advantage remains above the chosen tolerance, the expected number of new identified edges is a positive fraction of $q$. Iterate for a bounded number of stages at fixed slack. This argument works inside every early record. The tolerances and stage bound are uniform in the channel.
* Stop when the mean advantage is sufficiently small for [the entropy estimate (6)](https://github.com/amcnamara/research-complexity/blob/193ea2470b0ab15b91404410618a68988a428335/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partial-pairs/refinement.md#residual-entropy). The refined cell $W$ includes the late label. It specifies $K$ true residual edges. Let $V$ consist of their endpoints together with the endpoints of $E$, and $R$ be the vertices outside $V$. The log range of the refinement **conditional on the early record** is bounded by (8) plus $`O_\eta(q)`$. For a fixed set of $j$ edges the uniform residual prior gives probability at most $`q^{-j}\exp(O(q))`$. A union bound at $`j=\lceil(1/6+\xi/2)q\rceil`$ makes the probability of $`K\ge j`$ vanish. Each $W$ names definite edges even when sampled stochastically.

Thus, writing $F$ for actual flips and $`p=\eta^{1/10}/2`$, conditional on the same early data,

```math
\mathbb E(K-q/6)_+\le \xi q,\qquad
\mathbb E_W D\!\left(\mathcal L(F_R\mid W)\,\middle\Vert\,
{\rm Bern}(p)^{\otimes R}\right)\le \xi q. \qquad (9)
```

For the actual direct second label one can take exactly its $h$ edges. Conditional on them the remaining matching is uniform, and [the unlabelled divergence bound (1)](https://github.com/amcnamara/research-complexity/blob/9c6e5b058b8c3514369c24f59424483899d0f05a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-hidden-pairs/transport.md) is below $`3/2`$ nats for that entire remainder. This also implies (9) eventually.

### Conditional replay and one common report

Take a uniform word for the converse. Sample the early record and run the original first list. For the lower test sample the refinement from the matching channel independently of words and paid noise, revealing it at selection. On $V$ keep true paired flips. On $R$ give independent flips of the same crossover. The auxiliary experiment need not provide a physical residual matching after selection. Instead the observer will generate one for the original protocol. The marked edges and their flips are kept separate throughout. The actual flips there are independent of residual flips conditional on the refined cell because the refinement used only synthetic data.

At fixed tape, early record and $W$, use [conditional transport (3)–(4)](https://github.com/amcnamara/research-complexity/blob/9c6e5b058b8c3514369c24f59424483899d0f05a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-hidden-pairs/transport.md) on $R$. First sample virtual first records conditional on the auxiliary records. Give the original selector its original two labels in order and those virtual records. Buy the **entire** chosen list on the auxiliary word. Only then infer real flips from the exact top parities. Given both first vectors and the real flips, sample virtual flips by the second coupling. Its one-sided conditional marginals are correct given both first vectors. Generate the virtual matching from its posterior given the early record, $W$ and virtual flips. Paid data and words add no information once these are fixed. This posterior need not be uniform for a general late channel.

Keep all observations where records and flips agree. Else draw the local word and regenerate late observations using [the product posterior (6)](https://github.com/amcnamara/research-complexity/blob/9c6e5b058b8c3514369c24f59424483899d0f05a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-hidden-pairs/simulation.md#why-the-observer-can-supply-the-rest-of-the-virtual-data). This is the [simulation in (8)](https://github.com/amcnamara/research-complexity/blob/193ea2470b0ab15b91404410618a68988a428335/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partial-pairs/refinement.md#using-1-without-changing-the-first-design), now with the first list fixed by the early record. It preserves every path cap, keeps the tape menu and sends just the virtual report. The expected number of changed ladders is at most $`q\sqrt{\xi}`$ by (9) and Cauchy–Schwarz. Each can change at most $`2B`$ answers. The resulting mean bit error under the uniform word is at most $`1/3+(q/n)\sqrt{\xi}\le1/3+\eta`$. This uses the original guarantee averaged across early records. We impose no small-error requirement conditional on any particular label.

### The price of a first shortfall

Use a uniform crossing, all tapes, words, cells and observations. Let $c$ and $J$ be its first and second counts, and $`\Delta=(a_I L-c)_+`$. [The two-row charge (9)](https://github.com/amcnamara/research-complexity/blob/193ea2470b0ab15b91404410618a68988a428335/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partial-pairs/charges.md) gives

```math
\mathbb E J\ge
\mathbb E\left[
\mathbf 1_V(a_V L-c)_+
+\mathbf 1_R\big(\Delta+\min(\Delta,dL)\big)
\right]-O(\log L). \qquad (10)
```

Here the indicators refer to the tested ladder. On marked ladders one may supply the top parity exactly at selection and simulate the pair flip. Given the tape, early record and cell, marked status and first counts are fixed before words and paid noise. Those are the conditioning hypotheses of (9) there. The disagreement vector of the *one* report for all late sites has divergence at most $`2m\eta\ln 2`$ from independent Bernoulli errors of rate $`1/3`$, by the unconditional mean error and report cap. The long-interval test is averaged over all ladders, including the early ones. The sum of information about independent first-score hits available through the selected list is bounded by $`m\sqrt\eta\ln 2`$ even conditional on these designs. The [opposing second-score test](https://github.com/amcnamara/research-complexity/blob/193ea2470b0ab15b91404410618a68988a428335/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partial-pairs/charges.md#why-the-extra-second-reads-still-leave-uncertainty) retains the extra minimum in (10). The [quantitative tolerance](https://github.com/amcnamara/research-complexity/blob/193ea2470b0ab15b91404410618a68988a428335/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partial-pairs/timing.md#precision-of-the-leading-comparison) applies to these global classes. No report or menu budget is allocated separately to the residual vertices.

## How much of the first list can be protected?

Set $`z=\min(1,\Delta/(dL))`$ and average this over the crossings of each ladder to give $`u_j\in[0,1]`$. By [the clipping identity (16)](https://github.com/amcnamara/research-complexity/blob/193ea2470b0ab15b91404410618a68988a428335/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partial-pairs/optimum.md#arbitrary-labels), adding $c$ to the integrand in (10) gives at least $`a_I L-dL(z-2z\mathbf 1_R)`$. The weights are fixed given only the early record and tape. The early endpoints contribute at most $`n/4`$ to the total saving in these units.

For a fixed set $H$ of $`sq`$ residual vertices, the number of incident edges is the vertex count minus the number of internal pairs. Its conditional expectation is $`sq-sq(sq-1)/(2(q-1))\ge q(s-s^2/2)`$. Each incident edge outside the $K$ marked ones leaves at least one missed vertex. Also at most $`2K`$ vertices are covered. Hence by (9)

```math
r=\frac{\mathbb E|H\cap R|}{q}
\ge\max\{0,s-s^2/2-1/6,s-1/3\}-2\xi . \qquad (11)
```

Put $`\gamma=1-\sqrt{2/3}`$. For $`s\le\gamma`$ we have $`s-2r\le\gamma`$. For $`\gamma\le s\le2/3`$, use

```math
s-2r\le s^2-s+1/3+4\xi
=\gamma+(s-\gamma)(s+\gamma-1)+4\xi\le\gamma+4\xi . \qquad (12)
```

The last step uses $`\gamma\lt1/3`$. For $`s\ge2/3`$ the bound is $`2/3-s+4\xi\le4\xi`$. Apply this conditionally to every set of residual vertices with $`u_j\ge t`$ and integrate over $`0\le t\le1`$. Restoring all early endpoints gives

```math
\frac1n\mathbb E\sum_j u_j(1-2\mathbf 1_{\{j\in R\}})
\le\frac14+\frac34(\gamma+4\xi)
=1-\sqrt{3/8}+3\xi. \qquad (13)
```

Averaging (10) and adding the first counts, multiply by the $`n(B-1)`$ crossings. Every paid horizontal read is counted once and the other costs are nonnegative. The worst joint path dominates the mean. Since $`L/B+\xi L=o(1)`$, (6) and (13) give $`T/m\ge c_{\rm dir}L-O(\log L)`$. This bound uses the uniform residual matching **given the early record**. Conditioning on an arbitrary early label that tells the design the later endpoint set would invalidate precisely that step.
