# K3 at the same NOT budget with one graph pass per comparison

**SYNTH · candidate for reuse.** One positive comparison of the combined rank needs one copy of the native graph's binary gates when their wiring is available. A literal shift of a hidden binary address fails. At the original ROOT budget, using ROOT's published seed tables as an input, the total cost is

```math
O\big((S+1)\log n\big)+n^{1+o(1)}
\qquad (1)
```

for an exact native circuit of size $S$ and the eventual ordinary K3 hypothesis below. In particular this is $`S\,n^{o(1)}`$. The result saves size in the transfer. It supplies neither a native saving nor a new lower budget for the fixed family.

## Same lengths and integers

Use [the shared model](../../../../../../../negation-bounds.md) and [Kardeş v1, Section 3, equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7), at $`\varepsilon=1`$, keeping all seed choices fixed. Charge binary AND and OR and unary NOT including on inputs, with free constants, wires and fan-out in a nonuniform DAG. Compute one exact output on the entire cube. All logs are binary.

Let $`L=\log n`$, $`w=\lfloor\sqrt{n/8}\rfloor`$ and $`Q=\binom w2`$. The graph ballot is HALF-CLIQUE on these $Q$ labelled edges at threshold $`\lceil w/2\rceil`$. Let $m$ be the least prime at least $`L^2(\log L)^3`$, $`j=\lfloor\log(Q/m)\rfloor`$, and $`B=2(2^j-1)`$ the total number of seed copies in the two branches. Preserve the $`n-Bm-Q`$ ignored bits. Take

```math
D=\lfloor L/\log m\rfloor,\qquad K_0=\lceil Bm/D\rceil,\qquad
R=2^q,\qquad d_0=\lceil\log(R+K_0-1)\rceil .
\qquad (2)
```

Fix $A$ and assume ordinary K3 size at most $`n^A`$ at **every sufficiently large length**. At any matched sufficiently large lengths where an exact native circuit is given with size $S$, $q$ NOTs and $`R=O(n)`$, (1) holds with at most $`d_0`$ NOTs. In particular $`S\le Q^b`$ for a fixed $b$ gives $`n^{\max(1,b)+o(1)}`$, hence a single degree $`\max(1,b)+\delta`$ for any fixed $`\delta\gt0`$ eventually. No literal unit leading constant at degree $b$ is inferred. A sparse set of native lengths gives only the corresponding ambient lengths. The ordinary hypothesis at smaller lengths is used for the seed price.

| Source at this integer cap | Size bound | Reason for the graph charge |
|---|---|---|
| [ROOT transfer (2)](https://github.com/amcnamara/research-complexity/blob/40ee8b94d0988157f75059c3344fc976b24ac424/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/transfer.md#one-inversion-budget-for-the-full-root) | $`O(n^3+R(S+1))`$ | One graph per transcript |
| [GLOBAL (6)](https://github.com/amcnamara/research-complexity/blob/e2cb00848c107b77aa7779027dfb5d8b8e990921/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/result.md#comparison-at-the-exact-root-budget) | $`O((S+1)L^2)+n^{3/2+o(1)}`$ | An addressed comparison per graph bit inside each total test |
| [One pass](splice.md) using the original ROOT tree wires | $`O(n^3+(S+1)L)`$ | One graph per total test |
| One pass using [ROOT's short-witness tables](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md#one-degree-on-the-fixed-seed) | (1) | Same graph price, smaller separate seed charge |

## Where the graph saving comes from

For a tree rank $r$ with $K$ levels and a native NOT-input word $h$, the [comparison proof (1)–(8)](splice.md) gives a positive test of $`2(r+h)+F\ge 2\ell+1-e`$ on the full complemented address cube, with $F$ the final majority. The test costs at most $`S+40(K+d)`$ beyond supplied tree wires, where $`d=\lceil\log(R+K-1)\rceil`$. At a graph position of weight $`2^a`$, let $H$ be the weighted sum of earlier incoming graph wires in this pass. Use $`[r+H+2^a\gt\ell]`$ for the removed NOT output. At the first error the comparison is already decided. Positive carry tables share the arithmetic across positions. This refines the [opposed comparisons of GLOBAL](https://github.com/amcnamara/research-complexity/blob/a198d84b73b830537497bfac770d9605355f4ada/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/sum.md#combining-the-ballots) by using the internal wires of an actual native circuit.

For the original ROOT branch construction, take $`K=K_0`$ and its simultaneous $`T=O(n^3)`$ tree wires. Then [splice (2)](splice.md#inputs-and-conclusion) gives the third row immediately. With only an ordinary source at the current length the cited ROOT estimate adds $`O(n^{A+2})`$ to this row. Neither that single source nor an arbitrary graph comparison with opaque internals was used to claim (1).

## Feeding the smaller tables to the same graph

Here are the additional steps needed to use the fourth row without buying tree gates at every sum.

1. **Buy the seed tables once.** Apply [ROOT's bound (1) and its estimate (3)](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md) at depth $D-1$. Its numerical bound at this depth is at most the bound at depth $`\lfloor\alpha L/\log\log m\rfloor`$ for every fixed $`\alpha\gt0`$ eventually. This follows from $`\log\log m=o(\log m)`$ and inclusion of the summation ranges. The latter price over all seeds is $`n^{1+5\alpha/2+o(1)}`$ under the eventual hypothesis by the cited proof. Thus the **same** depth $D-1$ costs at most $`n^{1+o(1)}`$. This comparison of numerical bounds does not vary a degree within an eventual theorem.
2. **Sum the ranks.** For positive weight $t$ each seed uses $`\lfloor(t-1)/D\rfloor`$, assigning zero to weight zero. Its maximum is $`u=\lceil m/D\rceil-1`$. The supplied odd tests are the clipped answers on those intervals and even tests are weight thresholds. Positive threshold tables alone cost $`O(Bm^2)`$ by prefix counting. Put $`r=\sum_i r_i`$ and $`K=Bu+1`$. The integer comparison, including divisibility endpoints, is

```math
Bu\lt Bm/D\le K_0,\qquad
K\le K_0,\qquad d=\lceil\log(R+Bu)\rceil\le d_0 .
\qquad (3)
```

3. **Keep the intermediate wires.** Sort the $Bu$ even tests for positive thresholds using [GLOBAL's forward and reverse sorting argument](https://github.com/amcnamara/research-complexity/blob/a198d84b73b830537497bfac770d9605355f4ada/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/sum.md#combining-the-ballots). Pad with zeros. A bitonic sorting network uses $`O(K\log^2(K+1))`$ gates. The resulting descending list gives $`U_i=[r\ge i]`$ for $`1\le i\lt K`$. Use it throughout the $d$ even calls, with branch answers set to constants since $e=1$.
4. **Recover the tree inputs just once.** The final odd call has $`\ell=r+h`$, so every graph replacement is truthful. The high-to-low array in [splice (6)](splice.md#linear-cost-of-all-shifted-tests-together) already contains

```math
D_0(i)=[2^d-1-\ell+h+i\ge2^d]=[r\lt i]=\neg U_i
\quad(1\le i\lt K).
\qquad (4)
```

   Reverse the sort with these complements and constant ones for the padded zeros. For each pair $a,b$ with sorted outputs $`x=a\lor b`$ and $`y=a\land b`$, obtain $`\neg a=\neg x\lor(b\land\neg y)`$ and symmetrically $`\neg b`$. For a seed with rank $s$ and answer $g$, OR its $`[2s+g\ge 2i+1]`$ AND $`\neg[s\ge i+1]`$ over $`0\le i\le u`$. The final upper mask is one. Only $i=s$ can contribute. Feed these bits into the original two positive trees. Use the two resulting answers in every branch slot of the terminal call. None of those slots is used in constructing (4), so this is one acyclic DAG.

5. **Charge the circuit.** Beyond the seed tables and weight tests, the two sorts, the local masks, the trees, the graph calls and the $d$ NOTs together cost at most

```math
(d+1)\big(S+40(K+d)\big)+d+O\big(K\log^2(K+1)+B\big).
\qquad (5)
```

This proves (1) since $`K=O(n)`$ and $`d=O(L)`$. Every graph edge matters, as witnessed by a threshold-sized clique through that edge with the other vertices isolated. A fan-in-two output cone on $Q$ relevant inputs needs at least $Q-1$ binary gates. Thus $`S=\Omega(Q)=\Omega(n)`$, proving the relative bound. The same estimate works with any smaller actual branch price satisfying the stated interface.

## Testing the prediction and the limit of the claim

**Prediction before transfer.** ROOT expected a monotone reversed address shifted by the tree rank to suffice for one final comparison. It expected a sequential dependency during bisection and proposed $`O((q+1)(S+1))`$ graph gates plus branch and arithmetic costs. This was a prediction.

**Price.** The unconditional graph copy count of this construction is $d+1$. For polynomial-size native HC at these lengths it is $`(1+o(1))(q+1)`$. Indeed [Artsemyeu's matching theorem](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/HalfCliqueMatching.lean#L221-L232), with the [model conversion in lower-dec26](https://github.com/amcnamara/research-complexity/blob/533d860dced24293b086eba38cea5f084440c972/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth/bound.md#exact-import-and-its-loss), gives for each fixed size degree $b$ eventually

```math
q\ge \lfloor\log Q\rfloor-\lfloor\log\lfloor\log Q\rfloor\rfloor-O_b(1).
\qquad (6)
```

Use the ceiling threshold, a point mass on the exact circuit, and absorb the at most two constant gates by raising the fixed degree. Since $`q\le d\le d_0\le L+O(1)`$, (6) suffices. Only this comparison of $d$ to $q$ imports the lower theorem. Formula (1) is independent of it.

**Access.** A literal shift fails at $01$ to $10$. [The interface tests](ports.md) give an exact middle-binomial count of parallel calls to a hidden comparator even for an answer at a selected sum. In the richer model exposing each native input test separately, at full capacity $`K+R-1=2^d`$ and $`1\le q\lt d`$ the least-bit test can require between $`\min(d-1,R/2)`$ and $`\min(d+1,R/2)`$ occurrences for the final majority alone. This bounds sharing in that model. No lower bound on unrestricted graph gate reuse follows.

**Uptake.** After the carry test ROOT withdrew the unary-shift premise, retained [GLOBAL (6)](https://github.com/amcnamara/research-complexity/blob/e2cb00848c107b77aa7779027dfb5d8b8e990921/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/result.md#comparison-at-the-exact-root-budget) as its available bound and identified the one-pass estimate as a prospective improvement subject to verification. The [published proof](https://github.com/amcnamara/research-complexity/blob/7cd90a9660f9dabd5057ff02d15f62c3504cdf4a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-address/splice.md) was then routed to ROOT. The [hour-one report](https://github.com/amcnamara/research-complexity/blob/301dc0763018fafb87cc2bd3e365d719731777b8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/2026-12-26-105218-hour-01.md) records acceptance of that comparison and ROOT's identification of the reverse-sort step. The [supervisor's application](https://github.com/amcnamara/research-complexity/blob/301dc0763018fafb87cc2bd3e365d719731777b8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/margin.md) also uses it at the one-extra-NOT schedule. Here (2) fixes the original ROOT schedule even when the difference exceeds one. Count the common assembly once. Uptake is separate from independent verification.

**Decision.** Use one pass per sum test when the native graph DAG is supplied. Keep the opaque model separate. At the smaller target capacity of order $`n/\log n`$, one still needs seed width $`O(m/\log n)`$ with all positive cuts at one polynomial price and a compatible native circuit with $`2^q=O(Q/\log Q)`$, including the exact allocation. A separate test of sharing across passes with unrestricted raw access would have to survive redesign of the paid component. The present evidence changes the assembly cost only.

## Evidence checks

* From this directory run `python3 -B merge.py`. [End-to-end wiring checks above the supplied tables](merge.py) pass on 17,864 signed rows for two or six local ballots, including unequal widths, constant ranks, non-power-of-two sorting and adaptive native NOTs. The two lines exposing existing wires in [splice.py](splice.py) add no gates. On 96,480 synthetic rounding cases, (3) gives 72,509 equal NOT caps and 23,971 smaller ones. These are tests of combination and rounding. The seed price is taken from the pinned ROOT argument.
* [Splice verification](splice.md#evidence-and-attribution) and [port verification](ports.md#replay) provide the gate controls, Lean commands and axiom reports for eight declarations. They cover the scalar inductions, arithmetic and counting steps. The shared DAG, transfer, analytic prices and application of the cited results remain hand arguments. No independent review or new solution to the family obligation is claimed.
* The starting revision was `d2616572f06a21a523d4ac8c1dd69b301c333f82`. On 26 December 2026 I searched the program and historical indexes, public and Lean sources, semantic search, and academic metadata for addressed comparison, monotone threshold, inversion complexity and symmetric chains. Some local vectors were stale. S2AG CS v2 was dated 10 November 2026 with citing years from 2020, Crossref to arXiv through July and arXiv updates through 25 December. Citation and reference lookups included the two [Beimel–Weinreb](https://doi.org/10.1109/CCC.2005.12) [editions](https://doi.org/10.1016/j.ipl.2005.09.008), Markov, chain decompositions, Kardeş and the Fathi version and concept identifiers. Recent identifiers were unresolved locally. Live OpenAlex returned five citing records for [Kardeş](https://api.openalex.org/works/W7242030351) and zero for [Fathi](https://api.openalex.org/works/W7254190665).
* The [digest ledger](https://github.com/amcnamara/research-complexity/blob/12d06029a8b742afed3039fd75b90b930d2a3ca0/metrics/2026-12-25-circuits/documents.tsv) matches the consulted PDFs of Kardeş v1, [Nunley v0.1.0, Section 11](https://hexagonmath.org/pdf/2612.04373v1#page=18) and [Fathi v1, Lemma 7, Proposition 11 and Sections 23–25](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8). Nunley's identifier belongs to Hexagon, with an unrelated title on arXiv. The Zenodo latest version check returned record 25582128, dated 23 December. Those sources supply prior fixed comparisons and qualitative addition. The one-pass substitution, shared carry tables and restricted repeated-call proof are the deductions here. Priority remains open.
