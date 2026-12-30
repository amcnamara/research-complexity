# Shared products can force full panel rank at linear exceptional width

**Candidate for [faces](../../../../../../OBLIGATIONS.md), 30 December 2026.** A fixed fractional reduction of nonlinear rank cannot be deduced from the simultaneous panel readings below. One small containing polytope matches the exact numerical slacks on **every true sum** for all those readings. In its positive system, every reference order for a split with $t$ selectors and $m$ payloads forces rank $t(m-1)$ even after joint reassignment. The exceptional cost is $O(D)$ for $D=n(n+1)/2$. All orders, roles and child tests can lie in a single exceptional support class.

The distinction is between equality of the tested tables and equality of the two polytopes. [Three spare groups](control.md#6-an-extra-winner-and-a-missing-price) give an explicit extra optimizer, even at a mixed child. The proposed $`\Omega(D\log D)`$ exceptional bound for the true sum at subcubic good cost remains open.

## The test on the true sum

Use [the positive identity (6)](../exceptional-width/count.md) at `3c0690c317b1a7e9ba566b23ec31df4f82ff5cf1`. The target $`C_n`$ is the hull of actual binary singles and unordered products. Choose any nonempty polytope $H$ to add. Fix the price tests after seeing $H$ and before choosing the row coefficients and column representations. One column per visible sum must work for all prices. Count each physical inequality once with arbitrary sharing, free equations, all ties and possibly unbounded fibers. Good coefficients are permuted under relabeling. The $e$ exceptional coefficients are unrestricted. Equivariance of the designated multipliers is a premise.

[Equations (38)–(44)](panels.md) use physical labels in pairs, reading $`N=\Theta(n)`$ logical data bits relative to a reference. A quadratic counter exposes on one face every singleton chain and every compatible double chain. Both active selectors see the same payload. Add one actual optimizer of $H$ for that child to **all** those words and retain the columns at all competing prices. The two bare tests leave the counter free. A translate shared with another child requires simultaneous optimality there.

A double step is the sum of the two singleton changes over the intervening payload block. For aligned reference orders and at least three selectors, doubles alone recover each singleton change. The four primary comparisons per tested group pair and the [minimal-face quotient (22)](../row-cone/faces.md) give

```math
   \#\{\tau:r_\tau\le k\}\le 2^e m^{k+2(t+1)T},\qquad T\binom n2\le |J|=o(n^3).
```

Here $`r_\tau`$ is the rank of the joint exceptional changes modulo price-linear functions and signed transfers from all the panels in the exceptional support class. $T$ counts good slots supported on a particular pair. As in [the parent (37)](../row-cone/redesign.md) at `2da38e12f8b1fa59c4adc2679d29a33748f60474`, a fixed fractional deficit on one representative per class would suffice for the proposed bound when $`t,m=\Theta(n)`$. The inequality survives redesign with the indicated quantifiers. No ranks of overlapping panels were added.

## What the control reproduces

[The display (55)](control.md) gives a particular $H$ and $`P\supseteq C_n+H`$ with a positive system on **all real prices of $P$**. On the primary grid, the four translated comparisons per data or reference pair, and the marked children (39), (41), (42), its support equals that of the true sum. This holds for every split, profile and sufficiently small positive step as specified there. It includes every losing column and all ties among true points. It does not require equality on all other relabelings, unmarked children or arbitrary perturbations.

The [sorting and switch blocks](blocks.md) read each physical product consistently, including when it changes roles. Six scalar reports per block let [the transport lemma](guards.md) move whole affine payments between overlapping copies. This replaces the single active component in [the parent control](../row-cone/control.md). The marker and switch prices vanish on paired words. They separate price orbits and expose actual faces of the chosen addition.

* **Independent positions.** For $`1\le p=O(N/\log^2 N)`$, one system has $O(pN)$ negative inequalities, $`O(pD\log D)=o(n^3)`$ good slots and $O(D)$ exceptional slots. Any $p$ requested splits assigned to different positions share an optimizer of $H$ across all their orders and child types. The placement is part of the price. For fixed $p$ the total positive cost has optimal order $`D\log D`$ for this table. At subcubic good cost the exceptional cost has optimal order $D$ even under redesign of the system, by (44).
* **Fixed prices per split.** In [the two-symbol variant (59)](roles.md) every pair differing on at most $`\lfloor N/l^3\rfloor`$ labels shares an optimizer, where $`l=\lceil\log_2(N+1)\rceil`$. In [the larger alphabet variant (61)](paths.md), one optimizer per collection works along every walk of $`\lfloor N^{1/3}/l\rfloor`$ splits with at most two labels changed per step. It also works across all assignments to any $d$ specified labels, where (61) sets $`d=(2/3+o(1))\log_2 N`$. Both variants have $`O(N^2/\log^2 N)`$ negative cost, $`o(n^3)`$ good cost and $O(D)$ exceptional cost. The construction does not give simultaneous optimization for every pair of fixed families.
* **Rank across roles.** [The common support assignment and (60)](roles.md#4-one-exceptional-support-even-across-test-types) work in all three versions. With the given row functions even the signed freedoms vanish on the decisive readings. Double chains supply at least $`N+\binom N2`$ independent exceptional changes jointly. Taking the difference between the bare prices of counts one and two cancels the orders. Payloads of size one then determine every single and payloads of size two every product. This is one kernel calculation on one column array. The exact ranks for these supplied rows do not assert the same ranks for every redesign.
* **What sharing costs.** For any $H$ with $`a_-`$ inequalities and positive width $b$, [equations (57)–(58)](cost.md) give $`a_-+p\log_2 b=\Omega(pN)`$ if every tuple of the specified independent splits has a common optimizer. Even average normalized loss at most $1/32$ on a positive fraction of these tuples costs $`\Omega(pN)`$ negative inequalities for polynomial $b$. Thus the first construction has the right order of negative cost for that guarantee. A single maximizing translate for all splits would already require exponential positive width. No sharing assumption is automatic for general $H$.

**First missing implication.** Any proof of the deficit for the true sum must use further information. A direct test is to require the **whole** maximizing face at a fixed child, including all directions used to refine that face, after arbitrary addition. The extra winner here gives support at least three against a true support of one in a three-group direction. That direction separates this example. There is no proof that adding such tests always forces high exceptional width. The rank comparison alone does not resolve the unrestricted cancellation question.

## Dependencies and priority

The [ordered-prefix count](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2` supplies the odd costs. [Paired comparisons](../exceptional-width/width.md) at `3c0690c317b1a7e9ba566b23ec31df4f82ff5cf1` and [the parent rank test](../row-cone/redesign.md) supply the translates and the counting argument. [The ordinary rank bound (13)](../broken-symmetry/circle.md) at `99aafda93981300a3951a9304f5c920f38526d2a` and [its review](../check-rank/review.md) at `21fa79da8f5ecacbc928bea36af0e276723ac384` already require exceptional rank at least $(1-o(1))D$ on the full target at this good budget. Ordinary rank does not capture the quotient used here.

[Central all-split tables](../paired-slack/prefix.md) at `78a4dee43789f983ea8a8558456de85fb10e7b5c` already have order $`D\log D`$ ordinary width. [Switching](../expanded-probes/switches.md) at `578aa0872bdc7be8192688ebf1387a80a2811c2f` even preserves entire exposed faces near other prefix prices at cubic positive cost. [Overlapping blocks](../scalar-records/blocks.md) at `4912abeb9d7a7895ca7728534c7d49556113ffff` reuse roles across modes for a stronger face count. The present control simultaneously charges the good and exceptional costs of an all-price system on a containing display with the mixed and both bare readings. It loses the stronger full-face guarantee of the switching comparison.

* [Kaibel, Pashkovich and Theis, v3, Lemma 20](https://arxiv.org/pdf/0911.3712v3#page=15) gives the small supports via [the group argument](../broken-symmetry/descent.md#3-spend-the-original-pair-multiplicity). [Kaibel and Pashkovich, Proposition 5](https://arxiv.org/pdf/1011.3597v1#page=8) gives the sorting construction. The internal lifts can be asymmetric.
* [Rosenberg's product penalty as given by Anthony, Boros, Crama and Gruber, page 5](https://personal.lse.ac.uk/anthony/Quadratization_web.pdf#page=5) supplies (38). The use of one separating coloring per set has a precedent in [Alon, Yuster and Zwick, page 2](https://www.tau.ac.il/~nogaa/PDFS/col5.pdf#page=2). The translation criterion and the budget for the array of switches are proved here.
* [Braun, Fiorini, Pokutta and Steurer, v3, Lemma 4, equation (5)](https://arxiv.org/pdf/1204.0957v3#page=10) bounds a product on the two fixed-weight intersection events. In (57) one point marks a set of rows and vertex counting combines the resulting bounds across independent positions. [Clipping for variable columns](../expanded-probes/columns.md) gives a related estimate with different quantifiers.

Priority and independent review are open. I searched the program records and local history for common columns, overlapping selector roles, exceptional supports and sorting controls. Public checks included primary texts, web searches and the academic graph with arXiv 316 through 29 December 2026, S2AG CS v2 dated 10 November 2026, Crossref to arXiv from July 2026 and selected updates. S2AG coverage is partial, with citing years from 2020 and abstracts from 2018. The entries below count local incoming and outgoing records. Identifiers may resolve to the same record.

| Earlier version | Incoming and outgoing | Publication | Incoming and outgoing |
|---|---|---|---|
| 0911.3712 | 0 and 0 | [journal](https://doi.org/10.1137/110839813) | 2 and 0 |
| 1011.3597 | 8 and 0 | [proceedings](https://doi.org/10.1007/978-3-642-20807-2_23) | 8 and 0 |
| 1204.0957 | 17 and 0 | [journal](https://doi.org/10.1287/moor.2014.0694) | 17 and 0 |
| Anthony and coauthors | preprint identifier unresolved | [journal](https://doi.org/10.1007/s10107-016-1032-4) | 72 and 0 |
| [Color-coding conference version](https://doi.org/10.1145/195058.195179) | 21 and 0 | [journal](https://doi.org/10.1145/210332.210337) | 268 and 0 |

Missing references, the original 1975 edition of Rosenberg and differences between editions limit this comparison. I requested public records separately. No novelty claim follows from the search.

## Replay and coverage

Run `sh programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/shared-binary-panels/verify.sh` from the repository root with the pinned sibling mathlib build.

| Exact check | Coverage |
|---|---|
| [Panels](panels.py) | 9,216 counter checks, 653,184 jumps on 216 profiles, 28,800 comparisons of two splits with 1,241 role changes from one active selector to two among joint winners |
| [Guards](guards.py) | 120,960 relabelings including boundary cases |
| [Blocks](blocks.py) | 2,173,440 payments and 56,552 fractional gate tests |
| [Display](display.py) | 41,984 physical word comparisons, 492 switch and grouping combinations, separating triangle |
| [Roles](roles.py) | 900 ordered pairs, 9,120 scaled payments and double-chain ranks 10, 15, 21, 28 for four through seven labels |
| [Collections](paths.py) | 364 triples, 24 coordinate cubes, one incompatible four-set and 65,536 maps tested on 455 lists up to translation |

[Shared.lean](Shared.lean) checks thirteen local results with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. These include the penalty, common changes, gate and transport estimates, and the finite kernel for (60) given the payload equations. The reported axioms are `propext`, `Classical.choice` and `Quot.sound`. The group action, minimal faces, physical lift assembly, support and rank proofs, random labeling argument, external inputs and asymptotics have hand proofs. Neither the finite checks nor the local Lean lemmas constitute independent verification of those arguments.
