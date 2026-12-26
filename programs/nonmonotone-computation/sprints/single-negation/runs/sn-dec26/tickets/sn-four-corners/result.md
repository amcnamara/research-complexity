# One negation for every pair in a rectangle

**[Extraction](../../../../../../OBLIGATIONS.md) · SEPARATION · candidate.** The four-pairing question is equivalent to the unrestricted last-NOT question. This remains true with equal block lengths, a symmetric two-block answer and a guard depending on only the two left blocks. The reduction uses all crossed pairings. Neither a polynomial simulation nor a superpolynomial separation is proved.

For a seed $`f(z)=H(z,\neg G(z))`$ with positive $H,G$ and increasing $f$, take

```math
h(x,y)=H(x\lor y,0)\lor f(x\land y).
```

Tying $x=y$ recovers $f$ by wires. For the OR of all four pairings, use the single complemented signal $`\neg(G(x_0)\lor G(x_1))`$. When it is zero, any accepting meet lies below a tested join with high guard. That join already accepts with the NOT output fixed to zero. Otherwise both left guards are low and every meet sees its true NOT output. [The full calculation](corners.md#a-source-with-a-single-shared-guard) includes the right-only option and the cost of each guard. A common positive circuit for the fixed slices uses one advice bit per slice. A uniform polynomial bound for putting those slices together in this setting would also settle the unrestricted question.

Write $W(s)$ for the largest positive size of an increasing bit of one-NOT cost at most $s$, and $C(s)$ for the largest positive size of $h$ when its input length **plus** the one-NOT cost of its four pairings is at most $s$. Count each physical binary AND, OR and unary NOT once in exact nonuniform DAGs. Then [inequality (4)](corners.md#quantitative-comparison-under-full-redesign) is

```math
C(s)\le W(s)\le C(18s+22).
```

This comparison is specific to how overlapping copies reuse one NOT. It uses no reduction from general adjacent budgets.

## Which overlaps change the answer?

[Pairing patterns](patterns.md) gives a more general threshold. Use a nonempty fixed bipartite graph $E$ and one independent block per vertex. Let $`T_E h`$ OR the selected pairings, let $r$ be the maximum induced matching size, and put $`q=\lceil\log_2(r+1)\rceil`$.

| Pattern | $r$ | What one NOT on the OR implies for $h$ |
|---|---|---|
| Two disjoint edges | $2$ | A positive circuit with no size increase |
| Add one crossed edge | $1$ | A universal polynomial extraction is equivalent to removing the last NOT in general |
| All four edges | $1$ | The same equivalence, even with a guard on just one side |
| Any graph containing two apart edges | At least $2$ | A positive circuit with no size increase |

For every $h$, $`S_{q-1}(T_E h)\ge S_0(h)`$. For the particular $h$ above, $`S_q(T_E h)=O_E(m+S_1(f)+1)`$ using an optimal seed on $m$ bits. The construction marks edges at which the meet has high guard. Compare the largest induced matching on marked edges with the largest one after adding edges accepted by $`H(\cdot,1)`$. Crosses are always tested in the original graph. The entire OR needs exactly $r+1$ different words of inputs to NOT gates at any cap between [the construction cost (8)](patterns.md#a-common-rank-for-overlapping-edges) and the seed's positive cost, excluding the latter. The upper bound enumerates induced matchings and is polynomial for fixed $r$. It does not give a uniform polynomial in every growing pattern.

## Realizing the threshold with a polynomial source

Fix the graph $E$ without isolated vertices and a real $`a\gt1`$. At infinitely many total lengths $N$ there are nonuniform examples with **every input essential** such that

```math
S_q(T_E h)\le N^a,\qquad
S_{q-1}(T_E h)\ge S_0(h)\ge N^{a\beta-o(1)}.                      \qquad (10)
```

Here $`\beta=2^{1/6}`$ follows from the published dense matching bound. The stronger $`\beta=2`$ uses the external sparse matching premise. In either case the exact minimum word count at cap $`N^a`$ is $r+1$ by (9). For the complete four corners the source can use the left-only guard. Thus a linear extraction fails on these patterns, while the exponents in (10) stay bounded.

**Inputs and derivation.** Start with a polynomial ordinary-size increasing predicate on $u$ bits of monotone size at least $`2^{u^{\gamma-o(1)}}`$.

* For $`\gamma=1/6`$ take dense bipartite perfect matching on $u$ adjacency bits, $u$ a power of four. [Cavalar, Göös, Riazanov, Sofronova and Sokolov, Theorem 1, v2, pp. 1, 6](https://arxiv.org/pdf/2507.16105v2#page=1), [STOC 2026](https://doi.org/10.1145/3798129.3800824), gives the exponent $`1/3-o(1)`$ in the **side**. Polynomial ordinary circuits follow from bipartite matching in P.
* For $`\gamma=1`$ use [Cslib Frontier at the December 25 pin](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L94-L107) through the [reviewed slot encoding](https://github.com/amcnamara/research-complexity/blob/05f3ab61e48a1b7f2d13c730c6dfb838bf67d134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md#where-the-exponent-comes-from). Hardwire a selected degree-three host of side $`\lfloor u/3\rfloor`$ and use three slots per row. All inputs describe subgraphs. Free constants and input conventions change the monotone lower estimate by at most linear overhead. I rely on the [previous targeted build](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md).

Use [Fathi's weight split, Lemma 29 and Theorem 30](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=21) with the [level comparison](https://github.com/amcnamara/research-complexity/blob/05f3ab61e48a1b7f2d13c730c6dfb838bf67d134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md#an-independent-level-comparison). Here are the details for both inputs. Pad the weight range to $`2^l`$ positions with $`l=\lceil\log_2(u+1)\rceil`$. On each dyadic interval keep the given answer there, output zero below and one above. This also defines the empty tails. All such bits are increasing. At singleton weights $w$ the positive size is polynomial in $u$. Propagate both signs of every gate and use the test for at least $w$ ones elsewhere for a negative input literal. This test is correct on weight $w$. Gate the result by weight at least $w$ and OR with weight above $w$. Positive threshold tables suffice.

Let $`L_i`$ be the base-two logarithm of the maximum of $`2^{l^2}`$ and the positive costs at intervals of length $`2^i`$. For large $u$ we have $`L_0=l^2`$ and $`L_l\ge u^{\gamma-o(1)}`$. The product of the ratios $`L_{i+1}/L_i`$ telescopes, so some ratio is at least $`(L_l/L_0)^{1/l}\ge 2^{\gamma-o(1)}`$. Set $`K=2^{L_i}`$. An actual parent $f$ has positive cost at least $`K^{\beta-o(1)}`$, $`\beta=2^\gamma`$, and the two children cost at most $K$ each. Use the OR of the upper child with the conjunction of the lower child and the complemented split threshold. This computes $f$ with one NOT and $`O(K)`$ gates since $`u=K^{o(1)}`$. The choice of the parent uses exact minima nonuniformly.

**Essential padding.** Discard irrelevant seed variables by fixing them to zero. Replace an essential variable by the OR of itself and enough fresh inputs to reach block length $`m=\lceil(cK)^{1/a}\rceil`$. This costs at most $m$ gates. Each repeated input inherits a witness by setting the other repetitions low, and every old witness lifts. The seed is recovered by restriction, so its positive lower bound persists. Now use (2) on these blocks. Symmetry and the diagonal make each of the $2m$ ballot inputs essential. Every graph vertex lies on an edge, and fixing all other vertices low recovers that edge's ballot. Thus all $`N=(L+R)m`$ inputs are essential.

For fixed $E$, (8) is bounded by $`c_E(K+m+1)`$ for a constant independent of $c$. Choose $c$ sufficiently large and fixed, so this is at most $`N^a`$ eventually since $`m=o(K)`$. Include the one-sided gate bound for complete rectangles in the choice of $c$. Since $`N^a=\Theta_E(K)`$ for these fixed choices, (5) gives (10) and the cap is strictly below $`S_0(f)`$. No explicit polynomial-time identification of the hard scale is asserted.

## Controls and priority

* [Cruz, ECCC TR26-361, Lemma 1 and Theorem 2, p. 2](https://eccc.weizmann.ac.il/report/2026/361/download/#page=2) gives the disjoint extraction used in [the earlier last-NOT test](https://github.com/amcnamara/research-complexity/blob/44f132c6f902884f8996470037ebf15b0f01abe0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-success/deletion.md). Here fixing a block gives cheap positive slices. The [selection cost](corners.md#what-the-fixed-slices-give) matters. The [two-bit example](corners.md#a-source-with-a-single-shared-guard) shows exactly where a missing cross breaks the shared-guard identity. It tests the proposed formula only.
* [Fathi, Theorems 9–10 and Proposition 11, pp. 9–11](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=9) charges independent votes, gives a repeated-input example and supplies an upper bound by adding ranks even on shared inputs. Counting all votes can overcharge the OR here. The [one-coordinate comparison](https://github.com/amcnamara/research-complexity/blob/3bd24dae54e81d9dff424f6fbf8015ee86c00fbb/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual/ballots.md) uses opposite hard settings of one shared bit. The new construction uses identical symmetric ballots on arbitrary block pairs. In a full rectangle **all** fixed rows and columns are cheap and the crossed joins decide when a common complemented signal suffices.
* The [overlapping matching panels](https://github.com/amcnamara/research-complexity/blob/f76d184eec6928933f44b22107b8ba3c430d2a8a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual/matching.md) keep a fixed matching rule and count literal square restrictions. The [adaptive overlap control](https://github.com/amcnamara/research-complexity/blob/2f5d4b1f1599d7f6e02602ea31b8f6bed7ba940a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-overlap/result.md) bounds what can be forced by exposing polynomially many points. Here the claim concerns a single rank on the full cube and the positive size of every redesigned decision. [Thompson, Section 4.2](https://zenodo.org/records/25165298/files/Negation_Bounds_for_CLIQUE_via_Edge_Packing.pdf#page=9) uses induced matchings to place independent tests. In (7) their maximum size on marked edges also **computes** the rank for a constructed family.

I searched the program, historical and paper indexes for disjoint OR, overlapping inputs, repeated ballots, limited negations, induced matchings and inversion complexity. Some local vectors were stale. The academic graph covered S2AG CS v2 through November 10, 2026, arXiv updates through December 25 and Crossref to July 2026. I checked references and citations under the matching preprint and published identifiers, Markov's DOI, Kardeş's arXiv ID and both Fathi DOI records. Links for recent reports were sparse. The live ECCC endpoint returned a maintenance page. The indexed PDF exposed Cruz's Lemma 1 and Theorem 2, also compared with [Xie, Lemma 17](https://zenodo.org/records/25224353/files/monotone_span_programs.pdf#page=11). I used the [indexed version of Fathi](https://github.com/amcnamara/research-complexity/blob/a0c085a892990f78055937572ae33cc6a1eea0d3/metrics/2026-12-25-circuits/documents.tsv) after the direct PDF failed. Priority and independent review remain open.

## Verification scope

[Lean 4.19.0](Corners.lean) uses a stock of reusable signals and separate counts for binary and unary gates. `decompose` cuts at the one NOT and replays the two positive cofactors. `rectangle` checks (3) on arbitrary index sets. `fourCorners` proves monotonicity, the $`8m+8b+11`$ binary gate bound with one NOT, and recovery of the original seed at the exact gate counts of **any** redesigned ballot. `buildLeft` supplies the positive prefix of $`8m+10b+7`$ gates, the specified left-only guard and the two binary gates after its complement. [The rank checks](Patterns.lean) prove enlargement, the odd-cut formula and the forcing step on disjoint blocks given their order, crossing and hardness hypotheses. All printed declarations used only subsets of `propext`, `Classical.choice` and `Quot.sound`. The interpretation of the model, the general graph construction, lower-bound premises, padding, selection cost and asymptotic comparisons include hand arguments.

The [four-block checks](corners.md#finite-checks) and [pattern checks](patterns.py) are finite. On all 511 nonempty labelled bipartite patterns of side three, 229 had induced matching number one, 276 had two and six had three. The tests cover 262,143 edge labellings there, 621,972 odd cuts, every rank pair up to maximum 64, all 391,680 instances with two-bit seeds on side two, and 2,093,056 assignments of the specified control on side three. For the three-partite extension, all 255 nonempty patterns with two vertices per part gave 65,535 labellings. Four patterns had packing size two. These tests supply no decision lower bound by themselves.

```sh
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-four-corners
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Corners.lean")
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Patterns.lean")
python3 -B "$d/corners.py"
python3 -B "$d/patterns.py"
```

The remaining decision is whether a one-NOT source for the full rectangle always lets one combine the two families of cheap slices at polynomial positive cost. Even for (2), a successful method must work for arbitrary positive guards and unrestricted sharing. For separation one needs unbounded exponents on a single family. The fixed exponents in (10) leave that step open.
