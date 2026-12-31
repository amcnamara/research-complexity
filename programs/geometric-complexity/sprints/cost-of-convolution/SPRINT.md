# The Cost of Convolution

[Geometry and Topology of Computation](../../README.md) · [Decision model](../../CONTROL.md) · [Proof register](../../OBLIGATIONS.md) · [Proposed transfer](TRANSFER.md) · [Literature review](LITERATURE.md) · [Search record](SEARCH.md) · [Team and clock](../../../../harness/programs/geometric-complexity/sprints/cost-of-convolution/sprint.json)

**Proposed run `convolution-dec31`.** Six hours from explicit launch. Seven authors, one independent reviewer and one supervisor. Use fresh sessions, a separate clock and a separate queue. Use only published evidence from neighboring work. Preserve earlier runs and the two active investigations in their own states.

## How many inequalities does exact convolution require?

For $`x\in\{0,1\}^n`$ let $`p(x)=((x_i)_i,(x_ix_j)_{i\lt j})`$ and $`C_n=\mathrm{conv}\{p(x)\}`$ in $`D=n(n+1)/2`$ dimensions. A single pair $`R=C_n+Q`$ must work for **every** objective. Count inequalities in the cheapest separate lifts of the two polytopes, including the added body. Allow arbitrary real coefficients, unbounded lift fibers, affine equations for free and complete redesign. Write $`V(C_n)`$ for the minimum total. The [verified floor](../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) is $`\Omega(D\log D)`$.

Change the question to a cost for a family of partially open fibers. Choose two nonempty bounded polyhedral lifts $A,B$ and affine maps $U,W$ once. Put $`d=\dim B`$. For every $`z\in\mathbb R^D`$ demand

```math
 (-1)^d\chi_c\{(a,b)\in A\times\mathrm{relint}(B):
                   U(a)-W(b)=z\}=I_{C_n}(z).
```

Here $`I_{C_n}`$ is the indicator of the closed polytope, and compactly supported Euler characteristic $`\chi_c`$ assigns an open $j$-cell the sign $`(-1)^j`$. Charge the total inequalities of $A$ and $B$, including the rows whose tightness tests the relative interior. Write $`M(C_n)`$ for the minimum. [The launch note](TRANSFER.md) proposes $`V(C_n)\le M(C_n)\le V(C_n)+2`$ and a translation for uniform rational descriptions.

**Aim to exclude every polynomial bound on this minimum, or give a polynomial-time generator of polynomial-size rational presentations.** A stretch lower bound is $`\Omega(D^{3/2}/\log^c D)`$ for fixed $`c\ge0`$. The first unrestricted advance must grow faster than $`D\log D`$ at all sufficiently large sizes. Keep any weaker subsequence result distinct. An exact matching-order upper bound settles the size order, with uniformity a separate question. Use the [compiler conditions](../../CONTROL.md#the-exact-implication) for every class implication.

A second way to earn a major result is an independently verified, cost-preserving reduction of this unrestricted question to a different problem where a specified external theorem yields a new quantitative consequence. Rephrasing (1), improving constants, proving a result for a supplied pair, or finding a visually complicated fan earns no change to the unrestricted verdict.

## Where to attack

**Price the joint description.** For a set $I$ of negative inequalities that may become tight, let $B_I$ be their common face. The intersection exists at exactly those parameters in $`T_I=U(A)+(-W(B_I))`$. All the domains come from faces of the **same two lifts**. Each has convex intersection with a line, and the family must remain compatible across intersecting parameter planes. Attack the simultaneous realizability of the whole system with few rows. Exponential incidence counts can be cheap.

**Price a transformation.** The [classical inversion and the November preprint](LITERATURE.md#1-what-the-november-preprint-adds) explain existence. To make a construction, compute short lifts of both factors directly. Charge every new chart, fan, hidden variable, coefficient and generation step. To make a lower bound, show why every presentation with few rows must have small complexity under the proposed invariant. Use the [Langlands comparison](LITERATURE.md#3-three-different-meanings-of-a-langlands-inspired-approach) to test joint operations. Toric convolution offers a concrete way to start. No blanket identification of vector-space convolution with geometric Satake is assumed.

**Supervisor's own test.** Starting from Lafforgue's reindexing identities as motivation, ask whether a collection of low-cost one-parameter descriptions can disagree on their identification of common rows when restricted to a single two-parameter plane. Seek a bound on the smallest joint realization after all row relabelings and reoptimization. A construction that shares the rows across all planes defeats that charge. Keep the first claim separate from author and independent evidence.

## Opening assignments

Register `cv-translate` first. Link `cv-check` with `--verifies cv-translate`. Give each author exactly one opening decision. CHECK receives only the neutral statement below before its freeze.

| Seat | Dashboard question | First decision |
|---|---|---|
| 1 · TRANSLATE | Can all real and uniform rational two-lift presentations be transferred at the proposed price? | `cv-translate` · Own [A–C](TRANSFER.md). Stress unbounded lifts, affine kernels, coefficient bits, point factors and duplicate rows. Then test whether the joint domains force a large subsystem after arbitrary redesign. |
| 2 · INVERT | Can inversion yield inexpensive factors without enumerating the fan? | `cv-invert` · Audit the chart construction in [Benchoufi, Theorem 5.14](https://arxiv.org/pdf/2604.23872v3#page=23) against [the 1992 predecessor](https://www.math.toronto.edu/askold/1992-Alg-An-2-english.pdf#page=8). Seek a uniform generator. If the construction expands, identify the exact dependence on the unknown optimum and test an implicit implementation. |
| 3 · MICRO | Does a required wall force a singularity whose cost survives convolution and projection? | `cv-micro` · Use [the PL microsupport criterion](https://arxiv.org/pdf/1805.00349#page=7) on one natural family of exposed faces. Prove a lower implication through common additions and lift projections or defeat it on the cheap pyramid and [the apex redesign](../exact-apex-coverage/runs/apex-dec31/reports/caps.md). |
| 4 · RADON | Can one common pair of lifts generate all exact directional answers at low cost? | `cv-radon` · Start from [Schapira, Theorem 3.1](https://perso.imj-prg.fr/pierre-schapira/wp-content/uploads/schapira-pub/TomoLN.pdf#page=5). Try to compress the full family of incidence transforms or derive a simultaneous lower bound. Test whether interval endpoints already require the support oracle. |
| 5 · COHOMOLOGY | Do the relative face maps force more rows even when every individual fiber is acyclic or a single class? | `cv-cohomology` · Challenge [D](TRANSFER.md) separately. If it survives, seek an obstruction before projection using labeled nerves, their maps and two crossing parameter families. Price the minimum number of original rows. |
| 6 · COST | Does a quantitative complexity measure survive every change of lift? | `cv-cost` · Test the [sufficient inequality](LITERATURE.md#5-decision-tests) against scaling. Try [toric convolution](https://arxiv.org/pdf/1007.0053#page=1) or [Basu's operations](https://arxiv.org/pdf/1309.5905#page=55). Include dimension dependence, nonrational inputs and cost of the common fan. |
| 7 · ESCAPE | Can an inexpensive redesign reproduce the proposed obstruction? | `cv-escape` · Attack the strongest charge using hidden cubes, duplicated rows, direct sums, sections and the [odd-component family](https://arxiv.org/pdf/2610.15909#page=2). Produce a counterexample to the actual implication, with a size calculation. If a full cheap pair emerges, verify every parameter. |
| 8 · CHECK | Which of the stated equivalence, cost and incidence assertions hold for all presentations? | `cv-check` · Give separate verdicts on the opening scope. A new result requires a new assignment, exposure declaration, freeze and pin. |

## Statement for CHECK

Before [freeze](../../../../harness/README.md#independent-review) supply only the dashboard question and the following statement. Do not send citations, controls, the rest of this brief or the literature review.

> For a nonempty compact polytope $`C\subseteq\mathbb R^D`$, let $`V(C)`$ be the minimum total number of inequalities describing two polyhedra with affine images $Q,R$ that are nonempty polytopes satisfying $`R=C+Q`$. Descriptions may have unbounded fibers, arbitrary real coefficients and free equations.
>
> Take nonempty bounded polytopes $A,B$ given by weak inequalities and equations, affine maps $U,W$ to the same space, $`d=\dim B`$ and $`F_z=\{(a,b)\in A\times\mathrm{relint}(B):U(a)-W(b)=z\}`$. Does $`(-1)^d\chi_c(F_z)=I_C(z)`$ for every real $z$ hold exactly when $`U(A)=C+W(B)`$? Use compactly supported Euler characteristic and the closed indicator.
>
> Let $`M(C)`$ be the minimum total inequalities in such bounded presentations satisfying the indicator condition. Does $`V(C)\le M(C)\le V(C)+2`$ hold? Separately, can explicitly encoded rational families be translated both ways in polynomial time at these inequality costs?
>
> Let $J$ index the rows of $B$ except those tight throughout. Put $`B_I=\{b\in B:\text{rows in }I\text{ tight}\}`$ with $`B_\varnothing=B`$. Set $`T_I=U(A)+(-W(B_I))`$, empty if $B_I$ is empty. For every presentation, including an incorrect one, is $`\chi_c(F_z)=\sum_{I\subseteq J}(-1)^{\#I}I_{T_I}(z)`$ at all real parameters?

After the freeze send full commit `7c990686a1fd97d7e9d01037c810354f34c901fd` and the registered [TRANSFER.md](TRANSFER.md) path as the sole `--source`. Inspect the immutable file. The opening verdict excludes D, external theorems, novelty, executable tests and any subsequent claims. After handback, prioritize an unrestricted result or a consequential transfer for the next independent test. Keep the same reviewer sequentially if needed and disclose prior exposure.

## Six hours from launch

| Time | Decision |
|---|---|
| First hour | Verify source editions and launch hypotheses. Each author identifies a quantitative statement, an inexpensive adverse example and the next implication to the actual minimum. |
| Hour 2 | Retire reasoning defeated by admissible changes of presentation. Run [the controls](controls.py) and challenge any use of an incidence count, an additive homogeneous valuation or a per-direction reconstruction. Protect promising live proofs through review. |
| Hour 3 | Retain at most two distinct approaches capable of moving the unrestricted decision. Give one adversarial owner a specific attack on each survivor. If both fail, record the obstruction and stop feeding derivative tasks. |
| Hours 3–5 | Test the strongest construction or lower bound under full redesign. Seek a published parent by hour 4½. Freeze and pin a separate review of the strongest eligible result before cutoff. |
| Hour 5 | End admissions, new claims and reassignments. Existing owners finish and hand back. |
| Hour 6 | Report **Lower bound**, **Construction**, **New consequential transfer** or **Open**. Give the first unresolved implication, counterexample, assumptions, exact verification scope and literature priority status. No automatic extension. |

Follow the [workflow](../../../../harness/README.md) and [supervisor standards](../../../../harness/skills/supervisor/STANDARDS.md). Prioritize Lean for precise lemmas needed by live arguments. Record manual and finite checks separately. Report each verified main handback once, grouping nearby returns. Keep private rosters local. This brief starts no run.
