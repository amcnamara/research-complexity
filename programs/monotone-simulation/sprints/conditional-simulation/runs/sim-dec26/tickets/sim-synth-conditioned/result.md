# Testing conditioned success at one small rejection gap

**SYNTH · [reuse](../../../../../../OBLIGATIONS.md) · candidate for independent review.** The ordinary list of [TABLE (28)–(30)](https://github.com/amcnamara/research-complexity/blob/4b62f57a1deddde82c4d9176ae9e5afc1ef2cecb/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/matching.md) fails the conditioned test even including **all proofs and exact fallbacks**. There is one explicit, large, relabelling-invariant family of low true inputs on which every fully rejecting list has superpolynomially small success. Ordinary polynomial size alone has neither supplied nor ruled out a redesigned list that only rejects on the prescribed upper layer.

The test can be weakened. Only one central old weight and large invariant subfamilies need be considered. Even a different expensive proof for every sampled mask suffices. Such coverage at fixed exponents is **equivalent under redesign** to polynomial positive native circuits on every square-root-logarithmic interval. Below, one and the same uniform population tests the full-rejection failure, the required false hits of a redesign, and its proof structure after masking.

## Scope and evidence

Use native HALF-CLIQUE (HC), with all labelled edge bits and ceiling half the order as clique threshold. The ordinary premise is eventual polynomial unrestricted Boolean circuit size for HC. Work nonuniformly with shared binary AND and OR, unary NOT charged including at inputs, free wiring, fan-out and constants. Signed entries use positive gates on the two input rails. The tests of representations and the equivalent condition do not assume that the ordinary premise delivers a particular circuit.

Use [the model and laws](prefix.md#model-and-law) at old order $v$, $`r=\binom v2`$, enlarged order $`V=\lceil r^{8/\epsilon}\rceil`$, $`N=\binom V2`$. Require every entry to reject all false graphs at $`w+g`$, with integral central $w$ and $`g=\lceil\sqrt{\log_2 N}\rceil`$. A winner on a true graph at $w$ has a proof using at most $`t_j=\lfloor m_jN^{-\gamma}\rfloor`$ distinct negatives in its own matching of size $`m_j\ge N^\beta`$. The sampled menu determines disjoint pools for designated slots. Choices of menu and wiring precede the old input within the tested family. Count failure of placement as zero success. A winning proof may depend on the entire resulting graph.

| Evidence | What it tests |
|---|---|
| [Paid histories (1)–(4)](prefix.md) | On **each** true old word a history paying for its negative reads and naming polynomially many final support choices has success at most $`2^{-D+o(D)}`$ per entry, $`D=\binom{\lceil v/2\rceil}2 b_j`$. Here $`b_j`$ is its designated block size per group. Earlier stopping and adaptive probes are included. |
| [All proofs (5)–(9)](spill.md) | One common pair of laws compares the true mass with a single proof event persisting along an increasing sequence of false inputs. Rejecting even one of those later layers per entry forces small true mass. The full-rejection loss also holds on uniform minimal old cliques. |
| [Individual proofs (10)–(16)](cuts.md) | At the assigned gap alone, a positive circuit filters proofs admitting a partition with small gate cuts and little reuse of the specified positive labels. The partition can change on every input. This excludes a class of representations even when a history can be bypassed. |
| [Mask test (17)–(28)](masks.md) | For any fixed $`0\lt\eta\lt1`$, test uniform invariant subfamilies of relative size at least $`2^{-v^{1+\eta}}`$ among old central true graphs. A fresh signed entry per family with inverse-polynomial acceptance after masking suffices. A harmless threshold guard can force one separate proof per successful mask in a given representation. |

## A single explicit family for the last three tests

Fix $`0\lt\eta\lt1`$. For every sufficiently large $v$ let
```math
 t=\lfloor v^\eta/16\rfloor,\quad l=\lceil t/2\rceil,\quad
 k=\lceil v/2\rceil,\quad a=\lfloor r/2\rfloor,\quad
 m=\binom t2,\quad h=\binom l2 .
 \qquad (29)
```
Take the following class $U$ of graphs at weight $a$. Allow every labelling.

* A core contains $`k-l`$ padding vertices joined to one another and to all $t$ panel vertices. The panel is a clique of order $l$ and $`t-l`$ isolated vertices.
* Edges meeting exterior vertices are arbitrary subject to the total weight and each exterior vertex having degree at most $`\lfloor3v/8\rfloor`$.

Every such graph is true. Its core consists exactly of the vertices of degree above $`3v/8`$, since $`k-l\gt3v/8`$. The padding vertices are universal within the core. Within that core the panel clique consists exactly of vertices of internal degree $`k-1`$. Thus those roles are **intrinsic**, even before selecting any circuit.

Generate the graph by picking a uniform minimal true HC word on the panel, drawing the exterior fill uniformly subject to the constraints, then permuting vertices uniformly. This gives the uniform law on $U$. Indeed every admissible core with its indicated classes has the same number of role permutations, and the exterior fill count is identical. The exterior density before applying the degree cap tends to $`1/3\lt3/8`$, so the [argument of (25)](masks.md#count-and-extract-a-uniform-population) retains at least half the fills. Each panel setting therefore gives
```math
 |U|/|\Omega_v|\ \ge\ 2^{-1-2vt-v}\ \ge\ 2^{-v^{1+\eta}}
 \qquad (30)
```
where $`\Omega_v`$ denotes all true words at $a$. This instance needs no dyadic loss.

Use the positive size lower bound $`2^\Lambda`$ for HC on this $t$-vertex panel. [The embeddings](spill.md#two-concrete-old-graphs) at order $t$ allow $`\Lambda=\Omega(t)`$ subject to the sparse host input, or $`\Lambda=\Omega(t^{1/4}\log t)`$ from the published clique theorem alone. Apply [minimax (5)](spill.md#a-pair-fixed-before-the-list) to panel HC itself. Average both laws over panel permutations. The inequality holds for every permuted test at the same gate cost. Its true law is now exactly uniform on the minimal words, by transitivity. Its false law is common to all tests.

### The same proof on the false side

Draw the exterior fill and permutation before setting panel flags. A panel word $z$ always maps to an old word of weight $`a-h+|z|`$ and the same answer. To extend a false word, reserve $`\lfloor v/10\rfloor`$ missing edges from each exterior vertex to the padding. This is feasible since $`k-l-\lfloor3v/8\rfloor\ge\lfloor v/10\rfloor`$ eventually. Even adding them all keeps exterior degrees below $`k-1`$. Their total exceeds $`h+\lfloor r/12\rfloor`$ eventually, by the leading coefficients $`1/20\gt1/24`$ and $`h=o(r)`$. In a fixed order add the first $`h+d-|z|`$ of them to reach every weight $`a+d`$ for $`m-h\le d\le\lfloor r/12\rfloor`$.

Fix any allowed menu and member. Write $`W=\mathbb E_U\sigma_j`$, including the reference placement and random masks of [test (18)](masks.md#what-is-tested). For the false panel law just constructed and the same random map, let $J$ be the probability of one proof surviving from the initial false input through the whole chain under a single actual wiring. Let $`A_d`$ measure any genuine hit at that displacement on [the shifted reference](spill.md#one-fixed-wiring-compared-with-several-final-histograms). At any fixed polynomial entry size there exist $`\xi=O(r^{-2})`$ and $`e=\exp(-\Omega(r^8))`$ such that
```math
 (1-\xi)(W-e)\ \le\ J+2^{-\Lambda/8}
 \ \le\ (1+\xi) A_d+e+2^{-\Lambda/8}.
 \qquad (31)
```
This is [the proof of (8)](spill.md#the-mass-that-must-survive-on-a-false-chain) applied after averaging the fixed maps. The low mass here is already measured **after** masking. Conditional on a good placement the lost true leaves have precisely that law, so no proof-survival estimate is needed for (31). Every original winner before masking still contributes at least $`1-O(r^{-15})`$ conditionally on a good placement.

For full rejection $`J=0`$. Thus even the sum over a polynomial menu is $`2^{-\Omega(\Lambda)}`$. This holds for each fixed menu, hence under an independent menu law. For upper-layer rejection alone, an appreciable $W$ forces essentially that same probability of later false hits. The comparison is per entry, and sums compare expected counts. The first possible displacement here is $`m-h`$. For smaller starting displacements down to a sufficiently large constant times $`\log N`$ under the sparse assumption, use the **different** population of [the earlier test](spill.md#consequences-for-proposed-transfers).

### Any proof on the masked true side

On the same uniform $U$ and placement, choose the mask first. Now look for **any** accepting proof, with no matching price restriction, admitting a split as in [the cut test (15)](cuts.md#back-to-a-proof-on-the-labelled-graph). The special slots are the designated highs in the groups for the $h$ edges of the intrinsic panel clique. Put $S$ equal to the fixed polynomial price cap including the output copy, and take, for a sufficiently small fixed $`\alpha\gt0`$,

```math
 w_0=\left\lfloor\frac{\alpha\Lambda}{\log_2(S+m+2)}\right\rfloor,
 \qquad d_0=\left\lfloor\frac{\alpha\Lambda}{\log_2(m+2)}\right\rfloor .
 \qquad (32)
```

Use $`w_0`$ for each gate boundary and $`d_0 b_j/64`$ for the special labels shared at each cut or read in each atom. The probability of finding such a proof is at most $`(1+o(1))2^{-\Lambda/8}+e`$.

Indeed, after fixing the exterior map, compose the positive wiring with the panel substitution. A false panel word of weight at most $`h+g`$ must be rejected. The filter (10)–(14) therefore rejects every false panel word, by taking subwords. Its price (11) is at most $`2^{\Lambda/8}`$ by bounding the two sums by $`(S+1)^{w_0}`$ and $`(m+1)^{d_0}`$. In the inverse draw, after exposing **all suppressed negatives** on old zero and reserve groups, the high marks are still independent uniform designated highs. The proof chosen at this stage survives automatically because these remaining marks do not change any rail values. The probability of more than $`d_0`$ hits at one specified boundary or atom is at most $`(3\mathrm e/64)^{d_0}`$. A union over fewer than $`4S`$ sets on the chosen partition costs $o(1)$ since $`d_0\gg\log N`$. The filter accepts in the remaining cases, exactly as in (16). Apply (5) and (7). No polynomial factor is lost to choosing a proof after masking.

Hence any entry realizing (18) on this explicit family must pass **both** tests. It accepts many later false graphs and almost all its masked success mass requires a large boundary in every partition into small-support atoms. The general existence test still requires **all** families in (17). Neither conclusion forbids large boundaries or later false hits.

## Matched upper and lower budgets

Suppose (17)–(18) hold eventually at fixed exponents. For native edge length $n$ take the panel order $t$ with $`n=\binom t2`$. For K3 at every large padded length $n$ take $`t=\lfloor\sqrt{n/8}\rfloor`$, $`n_0=\binom t2\sim n/16`$. Use [the covering construction (22)–(27)](masks.md#pay-for-all-words-and-all-weights) separately at these $t$. Thus $`N=\Theta(n^{16/(\epsilon\eta)})`$ and the one-weight positive answers cost $`T\le R(N^C+2)`$, with $R$ from (27). They reject all false words up through the tested weight plus $g$. This actual $g$ covers the desired span at the **full** K3 length. Using [the shared placement, outside counts and selector (23)–(26)](https://github.com/amcnamara/research-complexity/blob/2d4a5a7b536b5a3bb3cad27734ca9a41fb0683cc/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-profiles/reuse.md#total-charge-and-matched-lengths) gives an exact circuit for either target with
```math
 d_n=1+\lceil\sqrt{\log_2 n}\rceil,\qquad
 \text{size}\le 2nT+O(n^2),\qquad
 \text{NOTs}\le\left\lceil\log_2\left\lceil n/d_n\right\rceil\right\rceil.
 \qquad (33)
```
All draws are fixed before evaluation. The degree can depend on the fixed exponents, including $\eta$, independently of length. Only HC needs the extra assumption. No growing saving has been obtained here from ordinary polynomial size alone.

At these same lengths, [the lower comparison at cb81afcc8](https://github.com/amcnamara/research-complexity/blob/cb81afcc872430d0a835501ca88f14bc3c6a1bc9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/2026-12-26-155217-hour-06.md#comparison-at-the-same-lengths), using the three-slot lower input, excludes every fixed polynomial degree with at most $`J-z(n)`$ NOTs, where $`p=\lfloor\log_2 n\rfloor`$, $`J=p-\lfloor\log_2 p\rfloor`$ and $`z(n)\to\infty`$ is integer, at most $J$ eventually. Equation (33) still lies $`\tfrac12\log_2\log_2 n+O(1)`$ above $J$. For each fixed positive integer $c$ the ordinary premise for the corresponding target gives $`\lceil\log_2 n\rceil-c`$ eventually by [Kardeş v1, Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10). Its polynomial degree may depend on $c$.

## A transfer back to the fixed layout

[TABLE at 5943d9955, (32)–(38)](https://github.com/amcnamara/research-complexity/blob/5943d99554780325ea0c3dfc0109466bebfe4468/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/challenge.md#turning-the-witnesses-into-gates) gives a distinct sufficient condition. Its proof can change with each short challenge to the zero groups. Taking its **positive output guarantee** as a premise, that condition need only be supplied for the uniform families in (17), at the central $a$. This is a new application of (26). It does not require transferring a signed entry between layouts.

Indeed write $`N_T=\binom{v^p}2`$ for TABLE's physical length at its fixed permitted exponent $p$, and $`g_T=\lceil\sqrt{\log_2 N_T}\rceil`$. On a tested family $U$ at old order $v$, TABLE's stated output covers at least $`\rho/4`$ of $U$, $`\rho\ge N_T^{-L_0}`$, and rejects every old false word through $`a+g_T`$. With (22) and (26) this covers mass at least $`N_T^{-L_0}/(16(r+1))`$ on the spread law. Fix the fill and permutation by averaging. Equation (24) turns the guarantee into rejection through $`u+g_T`$ on the original panel layer $u$. Thus
```math
 R_T=\left\lceil16(r+1)(n_0+1)N_T^{L_0}\right\rceil
 \qquad (34)
```
copies per panel weight suffice, by the same greedy coverage as (27). If the guaranteed circuit has price $`S_T`$, use $`T=R_T(S_T+1)`$ in (33). Since $`N_T=\Theta(n^{p/\eta})`$, the span and polynomial requirements both hold. Conversely positive bands at every large physical length give the challenge condition directly using an all-positive entry, empty zero set and any high group, as TABLE observes. The test with fewer families still needs a supply of such entries. I have not independently checked TABLE's challenge compiler.

## Transfer, attribution and checks

Before the forecast, the recorded receiving baseline was [TABLE's fixed outside test (19)–(22)](https://github.com/amcnamara/research-complexity/blob/09cc567bc1357a7ca59983b40f09c85052048c43/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-terminal/fiber.md#the-test), requiring a paid proof on an inverse-polynomial fraction for each uniform subfamily. [TABLE's later correction](https://github.com/amcnamara/research-complexity/blob/609420ca1f4677e205d6451dab5fbe5a19251dc8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/reserve.md#correction-to-the-earlier-reserve-estimate) replaces an insufficient reserve at small exponents by a weight guard. Here $`b_j\gg r+g`$. [The earlier forest analysis](https://github.com/amcnamara/research-complexity/blob/5d4f7863ce58f98825ebe91c7fd48d45dbc98e54/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-forest/history.md#simultaneous-prefix-bound) distinguished explicit reads from arbitrary proofs. I predicted loss for the paid history and for the full-rejection list, then tested the distinct upper-layer-only case. [The supervisor comparison at 509cf9b04](https://github.com/amcnamara/research-complexity/blob/509cf9b04df36de287eb736d5304d68072f01f50/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/2026-12-26-162218-alignment.md#other-decisions-and-verification) records the explicit-history scope. It supplies no receiving-owner verdict on (31)–(32). I have no independent verification or subsequent TABLE decision on those claims.

[Amarilli, Capelli, Monet and Senellart v2, Theorem 4.2](https://arxiv.org/pdf/1811.02944v2#page=18) compile a circuit with a supplied tree decomposition to an equivalent structured circuit. The [correction](https://doi.org/10.1007/s00224-020-09971-y) concerns the title. Compare [TABLE's supplied bags](https://github.com/amcnamara/research-complexity/blob/be4a0946f74eabec37c5389c3c8f9fdd5d38fe98/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-implicit/implicit.md) and the [earlier shared-label cut obstruction](https://github.com/amcnamara/research-complexity/blob/7710d3e45e8eecee16f9a6a161c39abf3d8958f8/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-proof/cut.md). Here a positive filter covers individual accepting proofs with *any* suitable partition and certifies a subword size bound. It need not compute the original function. [Jukna and Lingas, STACS 2019, Lemma 2.3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.41/LIPIcs.STACS.2019.41.pdf#page=6) give random positive preservation for prime implicants. The common false chain and the conditioned masks here are additional arguments.

The positive lower inputs are separate. The [published clique route](https://arxiv.org/pdf/2012.03883v2#page=20) uses Cavalar, Kumar and Rossman v2, Theorem 3.23. The stronger rate uses the [pinned degree-three declaration](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L102-L107) as an external premise. I did not rebuild it. I checked related local evidence and program search, academic title and citation records under preprint and journal identifiers where available, primary statements and current online records including OpenAlex on 26 December 2026. The shared graph had program vectors and stale local vectors, arXiv metadata through 25 December, S2AG CS v2 dated 10 November with only partial citations from 2020, and Crossref to arXiv through July 2026. Recent references and alternate editions have gaps. I did not establish identity of the preprint statements with all journal editions or resolve priority.

[Orbit.lean](Orbit.lean) checks exterior capacity and the number to add in (31). [orbit.py](orbit.py) tests 1,362 role arrangements and 38,880 false extensions. Each evidence note records its own checks. For replay in this directory with the [pinned sibling checkout](prefix.md#verification) use
```sh
for file in prefix spill cuts masks orbit; do python3 -B "$file.py" || exit 1; done
for file in Prefix Spill Cuts Masks Orbit; do
  sourceFile="$PWD/$file.lean"
  (cd ../../../../../../../../../math && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$sourceFile") || exit 1
done
```
All five files reported only axioms from `propext`, `Classical.choice` and `Quot.sound`. The graph distributions, size deductions, interpretation of proofs and asymptotic arguments remain hand proofs.

**Next decision.** Test a genuinely one-gap redesign against (31) and (32) on the explicit family before trying uniform coverage in (17). The first missing implication is from ordinary HC size to (18) for all required families. Another guarantee on unconditional true inputs or a fully rejecting fallback cannot give it by this route.
