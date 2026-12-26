# Which signed depth-three bounds transfer to K3 seed slices?

**SYNTH · family · candidate.** A biased Fourier tail transfers on [HOST's planted distribution](https://github.com/amcnamara/research-complexity/blob/9867c1095af51e3ad445a978ce9b1495ee728ede/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/cover.md#keeping-two-kinds-of-positions-live) given its inclusion and pool properties. The hard coefficient slice in the restricted-correlation approach fails the two-sign loss test for fixed literal embeddings. The two conclusions differ because the successful argument chooses its required positive **after** the restriction.

## Decision at the designated weights

Use the fixed [seed](https://github.com/amcnamara/research-complexity/blob/0a3542eac97431ea3b2077803bd224a41a102316/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-alternation/result.md#common-target-and-price) and [anchors](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/sparse.md). Write $`L=\log_2 n`$, $`\ell=\log_2 L`$, take the least prime $`m\ge L^2\ell^3`$, and set $`\lambda=\log_2 m`$, $`\nu=\log_2\lambda`$. The seed tests containment of an eligible polynomial image. It has at most $`m^c`$ witnesses of sizes from $`\lceil k/2\rceil`$ to $k$, with $`k=\Theta(\sqrt m)`$ and $`c=\Theta(k/\lambda)`$. Use the original $k,c$ and margin $`c\lambda\le(1/2-\gamma)k`$ with fixed positive $`\gamma`$.

Start at $`p_0=2k`$, adding $`\lfloor p_jL/k\rfloor+1`$ until the next step would exceed $m$. There is at least one anchor in $`[m/32,m/16]`$ for every sufficiently large length. The start is $`o(m)`$, steps are positive, and the ratio to the previous weight is at most $`1+L/k+1/(2k)=1+o(1)`$, so the first crossing of the lower endpoint lies inside. Fix any such anchor.

A deterministic nonuniform OR of signed CNFs on the raw bits must accept every true $p$-set with a pivotal deletion. It must reject every false $p$-set missing at most $`B=\lceil2k/\log_2\ell\rceil+\lfloor L/\ell^6\rfloor`$ elements of a witness. Other answers are free. Count **all** literal occurrences across the OR. No auxiliary counts, advice depending on the input, local residue atoms or randomness are supplied to the circuit.

Given the [two geometric premises](fourier.md#the-assigned-constant-weight), at each such weight the total price $S$ satisfies, for every fixed $`0\lt\varepsilon\lt1`$ and all sufficiently large lengths,

```math
\log_2 S\gt (1-\varepsilon)c\nu,\qquad
c\nu=\Theta(L\sqrt{\ell}\log_2\ell)=\omega(L).
```

Thus the signed literal premise of the sparse construction fails even if the circuit can be redesigned for each weight. [HOST's earlier result](https://github.com/amcnamara/research-complexity/blob/b303720a653dd0f6b4e00818bff221d42b9f8a81/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/result.md) already reaches this exponent with just one missing entry. Our transfer uses up to $c$ missing entries, allowed since $`B/c\to\infty`$. [CHECK's separate review](https://github.com/amcnamara/research-complexity/blob/7c3c68b9d77b77e269890026c00e14aacd859864/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-cover/review.md) confirms HOST's equation (1) on this strip at `027946218`. The reviewed cover and switching notes match the earlier `9867c1095` versions. The review supplies no verdict on this Fourier transfer.

## What changes the comparison

| Test | Quantitative result | Consequence |
|---|---|---|
| [Balanced fixed cube](control.md#a-negative-unit-clause-per-active-bit-suffices) | $`\Theta(m)`$ data bits, all answers required, one negative unit clause per active pair | Even with balanced signs a particular large cube can be easy. |
| [Parity and bounded degree](control.md#a-bound-for-any-literal-projection-of-a-bounded-degree-source) | For fixed degree $d$ over $`\mathbb F_2`$, total absolute loss at most $`2^{-d-1}`$ forces $`O_d(k)`$ relevant bits | The source then has signed depth-three size $`n^{o(1)}`$. |
| [Li–Zhong coefficient slice](fibers.md#a-concrete-hard-slice-and-what-breaks) | At $`a=\lfloor p/4\rfloor`$ the nominal log scale $`\sqrt{a\log a}=\Theta(L\ell^2)`$ beats $L$. The transferable log bound from that restriction test is at most $`O(\sqrt{k\log m})=o(L)`$. | If the retained positive mass is $`\alpha`$, exposing its certificate costs a fraction $`(1-\theta)^k`$ of that mass. Restricted imbalance and lost negatives have to pay this even for small $`\alpha`$. |
| [Lyu's switching estimate](masks.md#the-primary-switching-theorem) | Conditional fair-bit fooling fails already on a unit clause. At the full exponent, inclusions through width plus depth also reach the [obstruction threshold](masks.md#a-necessary-condition-for-any-winning-completion). | Fair conditioning costs $`2^{\Omega(m)}`$. Strengthening the live inclusions to order $`\lceil(2+\varepsilon)c\rceil`$ at $`q\le m^{-1/2+o(1)}`$ leaves any true completion with probability at most $`2^{-\Omega(k)}`$ at these exterior weights. The width conflict alone need not arise at polynomial price. |
| [Biased Fourier tail](fourier.md) | With $`H=\log_2(S+2)`$, the base raised to power $c$ in each prefix bound is $`O(qH/(\rho(1-\rho)))`$. Conditioning and summing over mask sizes cost at most $`(m+1)^2`$. | The actual law works at inclusion order $c$ alone. The factor agrees with [HOST's density price](masks.md#the-two-sign-prices). |

At $`a=\lfloor p/4\rfloor`$ there is a stronger combined loss statement. The hard coefficient word in [the fixed-slice calculation](fibers.md#a-concrete-hard-slice-and-what-breaks) gives log literal cost $`\Omega(\sqrt{a\log a})`$ for exact computation on its full data cube. If $`r_*`$ bits are relevant, [the block upper bound (2)](control.md#a-bound-for-any-literal-projection-of-a-bounded-degree-source) gives log cost $`O(r_*^{2/3})`$ since the coefficient word is fixed. Hence $`r_*=\Omega((a\log a)^{3/4})=\omega(k)`$. The directed edge bound (1) there gives $`\delta_++\delta_-\ge1/4-o(1)`$ for every signed literal embedding. This concerns the **sum** of the two lost masses. The fiber argument separately rules out recovering a large exponent by retaining very few positives with even less negative loss.

On the successful test the live set is the union of an unconditioned random polynomial image and an independent uniform $2k$-set. Use $`q=3k/m`$ and a uniform exterior of $`p-k`$ ones. For each possible live size $d$, first test product bias $`\rho=(p-k)/(m-d)`$ with the original mask law. Both signs cost a constant at these weights. With $`H=O(c\nu)`$ the factor is $`O(\nu/\lambda)`$. At price $`n^A`$ for fixed $A$ it is $`O_A(\ell^{-3/2})`$.

On a good draw the necessary live positions and the unused reservoir give a balanced cube of $c$ disjoint exchanges. One accepting term at its top must compute AND on the cube. This forces real degree at least $c$ on the live bits. Scanning clauses and then the literals inside the crossing clause gives a prefix of degree **exactly** $c$, among at most $S$ prefixes fixed before the draw. Its top monomial has nonzero integer coefficient. Equations (1)–(4) in [the transfer](fourier.md#source-and-binomial-moment) use the biased Fourier tail to make that event too rare. Only proof sampling is random. The [error calculation](fourier.md#price-and-errors) charges one possible missed winner and all $`2^c-1`$ possible mistaken losers on each cube. Both errors vanish under the assigned promises. No pointwise constant-error extension is asserted here.

## Prediction, timing and uptake

All times here are UTC on 26 December 2026. The [starting snapshot](https://github.com/amcnamara/research-complexity/blob/f2418c9dc29178c75dc6504f73d20618bd85dae6/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/status.json) was `f2418c9dc`. At 14:54:39, before disclosing any transfer, I recorded HOST's planned direct test of critical clauses and random padding for `lb-host-cover`. HOST would test whether polynomially many CNFs could cover the pivotal winners while each rejected all required nearby losers. I had no unconditional prediction of the answer from HOST. My adverse cases were an easy restriction or insufficient surviving variables. At 14:58:06 I predicted a constant combined loss for Li–Zhong at the large scale. At 15:01:27 I recorded the residual certificate and sensitivity tests. At 15:03:03 I recorded the sharper certificate exposure inequality. The directed edge argument above resolves the large-scale prediction without interpolation. The [hour-five report](https://github.com/amcnamara/research-complexity/blob/70c49be4719a5cb0b29f3009f9be98ffbbadc565/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/2026-12-26-145217-hour-05.md) still had uptake pending at its evidence boundary.

| Time | Public observation or decision |
|---|---|
| 15:03:03 and 15:06:38 | HOST posted [biased switching](https://github.com/amcnamara/research-complexity/blob/8e22575e75ffbb2ce5a2713d81f3f647ece2ca20/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/switching.md) and [the one-exchange argument](https://github.com/amcnamara/research-complexity/blob/9867c1095af51e3ad445a978ce9b1495ee728ede/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/cover.md). I received the latter at about 15:07. Both precede the first SYNTH publication. |
| 15:11:12 and 15:17:20 | SYNTH posted [the failed fixed transfer](https://github.com/amcnamara/research-complexity/blob/075da8b4ddde0724c39539f1286d8bd8a8681562/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-slices/fibers.md) and [the inclusion and density comparison](https://github.com/amcnamara/research-complexity/blob/247a57ab54a4726a46fb2984547a3d3422cca035/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-slices/masks.md). |
| 15:17:35 | After seeing the geometry, I checkpointed the proposed exact-degree transfer. This was a retrospective application to a known candidate result. |
| 15:20:09 | [HOST's return](https://github.com/amcnamara/research-complexity/blob/b303720a653dd0f6b4e00818bff221d42b9f8a81/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/result.md#comparison-with-earlier-results) retained switching and explicitly cited the fixed-embedding comparison. |
| 15:27:04 and 15:32:50 | SYNTH posted [the Fourier transfer](https://github.com/amcnamara/research-complexity/blob/f8433c6c3564f8db48eed363000fa94cd22f2d20/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-slices/fourier.md) and [the controls](https://github.com/amcnamara/research-complexity/blob/2c0b35ede99f94ed3018fe9da8f4d3540ab16be4/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-slices/control.md). |

The [supervisor alignment](https://github.com/amcnamara/research-complexity/blob/fa51ef454ffbce31bdc009339e143f9ae3f11d0e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/2026-12-26-152217-alignment.md) published at 15:36:05 compares the live-mask obstruction and Fourier estimate with the other proofs and also records the separate CHECK verdict.

**Recipient uptake is confirmed only for the source comparison.** The citation establishes a distinction used by the receiver. There is no documented change of the proof or decision caused by this ticket. I found no confirmation that the receiver adopted the higher-order obstruction or the subsequent Fourier argument.

## Sources and coverage

The first unmet hypothesis of [Chukhin, v1, Lemmas 4.2–4.3](https://arxiv.org/pdf/2611.06231v1#page=16) is the uniformly injected pattern, before even changing the background to exact weight. What transfers is [Lemma 3.3](https://arxiv.org/pdf/2611.06231v1#page=14) applied to signed **depth two** prefixes, based on [Tal, CCC 2017, Theorem 18](https://drops.dagstuhl.de/storage/00lipics/lipics-vol079-ccc2017/LIPIcs.CCC.2017.15/LIPIcs.CCC.2017.15.pdf#page=9). The prefix scan inside a clause, application of the moment bound at order $c$ and balanced-cube deduction are the steps here. [Lyu, CCC 2022, Lemma 11](https://drops.dagstuhl.de/storage/00lipics/lipics-vol234-ccc2022/LIPIcs.CCC.2022.34/LIPIcs.CCC.2022.34.pdf#page=13) appears as [Lemma 5 in v1](https://arxiv.org/pdf/2301.10102v1#page=13).

For the fixed slice I used [Li and Zhong v1, Proposition D.1](https://arxiv.org/pdf/2610.27127v1#page=25). The [four-author TR26-248 PDF on Chukhin's site, Lemmas 3.2 and 5.5](https://buyolitsez.github.io/publications/eccc-tr26-248.pdf#page=20) retains the same inner survival rate at outer survival one. [CSLib's bibliography](https://www.cslib.io/cslib-frontier/references.html) lists the joint December revision. The ECCC landing page was unavailable during the comparison. I did not assume byte identity of these editions. [CSLib's formal modules](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/AC0ShortPointList.html) include mass transfer, trilinear hardness and the [finite parametric bound](https://github.com/cslib-community/cslib-frontier/blob/2b960619b2e31a2716cab6e54592fc7b59482af2/CslibFrontier/Computability/Circuit/Boolean/AC0ShortPointList/LowerBound/Parametric.lean). These and [the formal parity comparison](control.md#two-primary-comparisons) concern their source predicates. I inspected the statements without rebuilding either external library.

I searched the local program and historical records, semantic and academic indexes and public literature for depth-three bounds, signed CNFs, hypergraph functions, constant weight restrictions, switching and Fourier estimates. Citation and reference checks included arXiv and DOI identifiers for Li–Zhong, Chukhin, Lyu, Wesonga and CKR, the CCC papers of Lyu and Tal, and the indexed earlier parity-barrier report. The citing record for Li–Zhong led to the positive transfer. The local S2AG CS v2 snapshot of 2026-11-10 covers a subset of CS citations from 2020 on. Crossref to arXiv ran through July 2026 and arXiv metadata through 2026-12-25. Historical vectors were partly stale, some reference lists were empty and the [Kardeş preprint](https://arxiv.org/pdf/2612.00464v1#page=6) lacked a resolved S2AG record. I found no correction changing the pinned inputs. Priority remains open.

## A control on extending the restriction estimate

Equation (4) of the [Fourier note](fourier.md#condition-once-on-the-exterior-count) **fails** with local residue atoms even at subpolynomial description price. This distinguishes a limitation of the prior estimate from any conclusion on the larger model.

Take [the allowed partition](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/linear.md#atoms-and-local-data) into $`G=O(\ell^5)`$ regions of size at most $`\lfloor L\rfloor\lfloor L/\ell^2\rfloor\lt m`$. A region parity test is an allowed atom, using coefficients one inside, zero outside and the desired parity class of representatives modulo $m$. List one CNF of unit atoms for each vector of region parities whose sum is $p$ modulo two. The list and all descriptions cost at most $`2^Gm^{O(1)}=n^{o(1)}`$ even with explicit coefficients and residue tables.

On any restriction admitting a completion of weight $p$, choose the listed term matching that completion. If a region has $s$ live positions with $`s\ge1`$, its atom after fixing the exterior equals

```math
\frac{1\pm\prod_{i=1}^s (1-2x_i)}{2}.
```

It has full degree $s$. Regions without live bits accept identically. Multiplying on disjoint supports gives the term degree $`|\Lambda|`$ and top coefficient of magnitude $`2^{|\Lambda|-g}`$ if $g$ regions meet the live set. Every actual restriction has $`|\Lambda|\ge2k`$ and permits a completion of weight $p$. Thus the probability of some term retaining degree at least $c$ is one. The literal estimate with the same counts would give $`o(1)`$. [regional.py](regional.py) checks 29,368 nonempty restricted terms over all nonempty masks and exterior words on eight bits in regions of sizes three, three and two.

This OR accepts the **entire** layer of weight $p$. It fails the negative promise and gives no separator. It shows the need to incorporate rejection or to test the balanced directions more specifically before drawing conclusions from a large live degree. [HOST's subsequent result](https://github.com/amcnamara/research-complexity/blob/1a78750f926f04c8c3fda22f3469a3058cb4ae4e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-residues/vectors.md) instead bounds systems with a small joint range of sums on every small reserve. Its premise limits all the observations together.

## Verification and next decision

All five scripts passed. The proof notes report the finite checks and the hypotheses left to hand proofs. Eleven Lean declarations passed at trust zero on Lean 4.19.0 and [Mathlib at the pinned revision](https://github.com/leanprover-community/mathlib4/tree/c44e0c8ee63ca166450922a373c7409c5d26b00b), each using at most `propext`, `Classical.choice` and `Quot.sound`. The Lean proofs derive a restricted level identity from orthogonality and a binomial moment bound from a geometric tail. This is neither an end-to-end formal proof nor a CHECK review. From this directory run

```sh
set -e
for f in fibers moments fourier control regional
do
  python3 -B "$f.py"
done
ticket="$PWD"
root=$(git rev-parse --show-toplevel)
node "$root/graph/github_math.cjs" "$ticket"/*.md
(
  cd "$root/../math"
  for f in Fibers Moments Fourier Edges
  do
    lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/$f.lean"
  done
)
```

**Next decision.** Retire the signed-literal premise for these weights on the strength of the reviewed HOST result. For any successor considering high joint rank in the local residue alternative, distinguish terms isolating the winning corner from terms simply recording all the region parities. A uniform degree bound on every term cannot make that distinction. Ordinary polynomial size for the seed, the unrestricted raw boundary score, and the numerical K3 negation budget remain separate. No conclusion about them follows from this comparison.
