# Arbitrary-depth formulas at the first negations

CERT · circuit · candidate handback

**Yes.** With $`P=16v`$ and $`\ell=\log_2 P`$, take $`j=\lceil\log_2\ell\rceil`$. If in one topological order each of the first $j$ actual NOT inputs, after every assignment of the previous NOT outputs, has a positive AND/OR formula with at most $`P^{2-\epsilon}`$ variable leaves for fixed $`\epsilon\gt0`$, then $`k\ge\ell-O(1)`$. The coefficient of $`\log_2\ell`$ in the required prefix length is one.

Use the [brief](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. The ordered split host, matching and first-core singleton charge are fixed first. Require zero error on both full closures and count physical binary AND, OR and unary NOT gates once at the literal $`P^8`$ cap. Input complements count, and wires, constants, fan-out and depth are free. The three [lower premises](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) are induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree exclusion. The larger $`P^{14}`$ exclusion is for an auxiliary monotone test on slightly larger logarithmic blocks. It uses those same premises. There is no extra size allowance for the proposed separator.

## What can be charged

* [Whole blocks](proof.md) at `69abc1771c4cc9967053ec15ec55f2b5eab2b547` give (1). One random coherent row per block supplies the two positive choices of row and top. The reviewed comparison at the maximum negative transcript, followed by translations and an OR, bounds the chance of a missed drop in each fixed exterior. A union bound selects the rows **before** a face is chosen.
* [Sockets](sockets.md) at `893d29e39f70d80513b86acdc3233872f70acc88` give the stronger (5)–(8). There is a switch per socket between that coherent tuple and all permissions. When a face fixes some switches, the untouched component in a lightly pinned block has fresh uniform internal labels even after revealing the crossings. Thus all but a charged number of steps still drop. Counting all pin patterns accounts for adaptation.
* [Two controls](boundary.md) at `a990d4b0e9ccdfe1c8e1cc215169ac260e5bd828` give a correct implementation with linear-size descriptions outside every fixed depth and a quadratic leaf requirement for the reviewed rank selector by its second producer. There is no charge for unfolding the real circuit.

For clarity the size dependence can be stated even on **reached positive histories**. For each prefix $h$ of NOT inputs reached on some positive, give a monotone formula describing the next NOT input just on positives with that history. Earlier NOT outputs are the complements of $h$. Denote its number of variable leaves by $L(h)$. Let $`p_{\lt i}(x)`$ be the prefix before NOT $i$ on positive $x$. For $`0\le u\le j`$ put

```math
 C_u=\max_{x\text{ positive}}\sum_{i=1}^u
       \left\lfloor\sqrt{L(p_{\lt i}(x))}\right\rfloor.
 \qquad (9)
```

Use $`\delta\gt0`$ from (5) and the largest $u$ with $`C_u\le\delta P`$. Then

```math
 k\ \ge\ \ell-\log_2\ell+u-O(1).
 \qquad (10)
```

Indeed, on a fixed switch cube of (7), suppose earlier inputs are constant on the current face. The formula for that one history agrees everywhere on the face. Substitute the pins, apply (4) and impose the cheaper certificate by setting new switches. The face stays nonempty and all previous answers persist. Any final point witnesses the entire path in (9). Only distinct new switches are needed. The cap counts no gates for these descriptions or for selecting the sample. Apply (7) with $`C=C_u`$ and $w=1$. [Reached.lean](Reached.lean) checks the adaptive restriction argument.

For a common bound $`L\ge1`$, the gain $u$ can be taken at least $`\min\{j,\lfloor\delta P/\sqrt L\rfloor\}`$. Thus **any** $`L=o(P^2)`$ yields an unbounded improvement if the number of described initial producers tends to infinity. At the assigned $j$ even $`L\le(\delta P/j)^2`$ suffices for the full conclusion. Sharpness of this sufficient hypothesis for correct separators remains open.

**Exact face cost on one cube.** For an integer $w\ge1$ write $`p_u`$ for the integer prefix of length $u$ on the switch cube. The fewest socket pins forcing a range of at most $w$ consecutive values is

```math
 \min_{\substack{x\le y\\ p_u(y)-p_u(x)\lt w}}
 \#\{a:x_a=y_a\}.
 \qquad (11)
```

Indeed the comparable endpoints define exactly the face fixing their common coordinates. First-difference monotonicity puts the whole face between the two prefix values. Conversely use the endpoints of any successful face. The exact lost-block charge for the recovery rule replaces the objective by the number of blocks with at least $Q$ such equalities. Use (7) with the actual pins and the number of available patterns there. Equation (11) makes no formula assumption. A small unconstrained zero certificate on the original permissions can erase a whole socket and destroy feasibility. Both choices for every switch in (11) include the same row tuple.

## Overlap, verification and open decision

The [reviewed shallow theorem](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/review.md) at the brief's revision uses fixed depth $H$ and polynomial total size, with $`j=\lceil H\log_2\ell\rceil`$. This proof reuses its [guard and counting](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md). It uses [PRODUCT's pins](../l3-product/pins.md) and [CERT's union charge](../l3-cert/result.md) as at `40cdfd0e51d172679391ac8538b1ddabe8a2018e`. The additional step is selecting a row cube simultaneously for the possible faces. This gives certified changes on a chain chosen on that cube. It does not force all positives of the full surviving hard product to share one prefix. [PREFIX's reviewed obstruction](../l3-review-scores/review.md) concerns fresh minima on its specified circuit. [Changing positive choices](../l3-prefix/switch.md) was already proposed there. The present selection works for any correct implementation, with the small-face hypothesis needed to obtain the extra NOT count.

**Comparison with primary statements.** [Amireddy, Jayasurya and Sarma v1, Theorem 4.3](https://arxiv.org/pdf/2301.00136v1#page=17) supply the monotone query viewpoint. [Cruz, TR26-361, Theorem 2](https://eccc.weizmann.ac.il/report/2026/361/download/#page=2) extracts a monotone circuit from an OR of at least $`2^k`$ disjoint copies. [Sheshadri v2, Theorem 17 and (35)](https://arxiv.org/pdf/2608.07611v2#page=30) charge a sequence with a common random prefix for an OR using directed discrimination and allowing error. Here the necessary ingredient is a small **conditional failure probability** strong enough to sum over the faces of one sampled cube. Each guard rejects every column. [Kardeş v1, Theorem 2.3](https://arxiv.org/pdf/2612.00464v1#page=5) gives a near-logarithmic lower bound for a different total family. For the depth control see [Håstad, STOC 1986, Theorem 1](https://johanhastad.se/largesmalldepth.pdf). The elementary certificate product and the covering method are used as standard arguments. Priority for the application remains open.

I checked program and historical text, semantic results, public papers and academic titles for certificate complexity, formula size, parity, restrictions and limited negations. I inspected the primary statements above and queried both reference and citation directions for `2301.00136` and its conference DOI, `2608.07611` and `2612.00464` with DOI aliases, `10.1145/12130.12132` and `10.1137/0222022`. The S2AG CS v2 snapshot is dated 10 November 2026, with citing years from 2020 and abstracts from 2018. The metadata window reaches 25 December 2026 for arXiv and July 2026 for Crossref associations. Historical and DOI vectors had stale entries. Recent papers, editions and citation links are incomplete. The S2AG title for `2608.07611` disagreed with the paper, so the comparison uses the v2 PDF.

Run from the checkout root with the pinned Mathlib available.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-formula-front
python3 -B "$d/replay.py"
node --test graph/test_markdown_math.cjs
```

[Replay](replay.py) checks [Formula.lean](Formula.lean), [Reached.lean](Reached.lean) and [Sampler.lean](Sampler.lean) with Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors. Printed axioms are contained in `propext`, `Classical.choice` and `Quot.sound`. They cover the certificate product, adaptive restriction and the simultaneous finite sampling deduction given the stated permutation bounds. The [face](faces.py), [socket](sockets.py) and [boundary](examples.py) replays are finite controls. Geometry, physical realizations, the translation argument, application of the formal lemmas and asymptotics are hand deductions. Any linked independent verdict applies only to its own pin.

**Next decision.** The formula hypothesis suffices for the restricted bound. The first missing premise for unrestricted $`K_8`$ is a way to obtain the needed agreement on these positive cubes without the description assumption. The rank example blocks automatic small descriptions. Test whether a circuit **promised a growing saving** must have a switch cube satisfying (7) and a face with boundedly many prefixes after at most $`\delta P`$ pins. The simultaneous estimate would then contradict that saving at $`u=\lceil\log_2\ell\rceil`$. No such guarantee or unrestricted bound follows here.
