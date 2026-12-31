# Large residual rank on every panel with only a linear number of active inequalities

**RED · [slack](../../../../../../OBLIGATIONS.md) · Author counterexample to a lower-bound step.** The [cubic decision](../../../../SPRINT.md) stays **open**. Two proposed ways of charging simultaneous failure have different limits.

* [Every change of lifts](faces.md) · `12fcbeb6a0e28400ddc758bef0b836baf10aabf8`. Starting with any cost $s$, common padding at total cost at most $13s$ leaves at least $s$ necessary inequalities **on each side after restriction**. This holds for all panel faces and for arbitrary common face and projection sequences ending in $`C_{n-d}`$ with $`4^d=o(n)`$. Thus the number removed minus all excess over the original minimum is at most $-s$, even after arbitrary paid changes of lift. This defeats a universal positive net charge on comparable-cost pairs.
* [Every choice of optimal support multipliers](localization.md) · `e56f70aaa9361bd97f44c40083a4b5fa7a625ded`. Including that face obstruction, a presentation at total cost at most $619s$ confines every split price on every selector panel to $288D$ specified positive inequality readings. The same readings suffice after [coupled padding](localization.md#5-which-information-can-be-charged) at total cost at most $1238s$. At the point starting example all panels fail in this presentation, yet an independent product within its budget on **the same bodies** gives zero loss on every panel. The full cost of this unconditional example is exponential.

Here I test a stronger response to the second example. Allow the best signed representatives for net packing and keep the full row space, including every challenged price. **Even the high rank required on a common set of whole components can occur with packing value at most $400D$.** This tests the missing implication following [SHARE (16)](../sf-share/value.md#3-a-common-subset-forced-by-insufficient-packing). It leaves SHARE's necessary inequality intact.

## The exact test

Take $`C=C_n`$ in dimension $`D=n(n+1)/2`$, with word images $p(x)$ of the singles and pair products. Use the [point starting example, Section 6](localization.md#6-at-the-same-budget-the-opposite-behavior) with the presentations of Sections 2–4 there. Use all real prices for support validity. On one finite $W$ include all required facet rays, the selector prices and any extra challenges. Write $R=C+Q$ for the padded bodies. Concatenate the two independent sets of optimal nonnegative inequality multipliers as $U$, in the order of [the reviewed matrix](../sf-check/review.md). All support certificates can be chosen afresh. We pay for every inequality of both lifts.

Write $`L=\mathrm{im}(U^\top)`$. For a sprint panel $P$ with its uniform law $`\pi_P`$, put $`\alpha_P=U^\top\pi_P`$, $`I_P=\mathrm{supp}(\alpha_P)`$, $`I=\bigcup_P I_P`$ and $`m_0=|I|`$. A split on the panel's word list (including the origin) is a list $`g_x\in L`$ of nonnegative vectors summing to $`\alpha_P`$. Choose one shared signed representative $`b_x`$ per word with $`Ub_x=H_x=h_C-Wp(x)`$. These exist by subtraction of two slack columns. With $`\tau=1-1/D`$ define

```math
 q_i=-\sum_x g_{xi} b_{xi},\qquad e=\sum_i q_i,\qquad
 \Phi_\tau=\sup\left\{\sum_t\theta_t e_t:
 e_t\gt\tau,\ \theta_t\ge0,\ \sum_t\theta_t[q_{ti}]_+\le1\quad(\forall i)\right\}.     \qquad (1)
```

The supremum is over the shared list and all finite families of trials $t$ using it, with arbitrary panels and splits. Each split is the image of signed row weights, since their sum can be corrected in the kernel of $`U^\top`$ at the origin. Changing the representatives preserves $e$. By [localization, Section 1](localization.md#1-the-claim-and-the-charge-it-excludes) every panel admits $`e\gt\tau`$ and $`m_0\le400D`$. All $`q_i`$ vanish outside $I$. Summing the capacities gives $`\Phi_\tau\le m_0`$, even after optimizing over signed representatives. The possibly much larger full width is still paid.

## Saturation can be tested on the active coordinates

Use [SHARE's components and value](../sf-share/value.md) at `4fb7a49ac51f76914990ec459462da17058c6830` and [the minimal-support identity](../sf-share/packing.md#minimal-positive-supports) at `b179050f8da1e80c728835a93041bd8c37473fae`. Its sufficient word count in terms of the **full** width need not hold here. We give the needed direction directly with only $`m_0`$ in that count.

On $`I_P`$ join coordinates occurring together in some inclusion-minimal nonempty support of a nonnegative vector in $L$ supported on $`I_P`$. Use connected components $B$. Every nonnegative vector in $L$ supported there is a sum of minimal ones, by repeatedly subtracting the largest possible multiple of one within its support. Thus its restriction to each component, extended by zeros, lies in $`V_B=L\cap\mathbb R^B`$. In particular this holds for each panel row $u(w)$ of $U$, since the uniform law gives each row positive mass. Write $`E_{PB}`$ for the maximum split value within $`V_B`$ for total $`\alpha_P|_B`$. All these maxima exist since the split vectors are bounded by the total.

For every component, $`u(w)|_B\cdot b_x\ge0`$ on every panel row and word, with equality for the origin. Indeed use a translating generator maximizing $w$ in $Q$ to represent $`H_x`$ by a difference of column factors. The subtracted factor is zero wherever $u(w)$ is positive, since its slack is zero. For the origin the added factor has that property too. Orthogonality to $`\ker U`$ gives the statement for every representative. Hence assigning a component to the origin gives value zero. For $`J\subseteq I`$ let $`A_P(J)`$ be the union of the components entirely inside $J$.

There is a **single** set $J$ such that

```math
   |J|\le\Phi_\tau\le m_0,\qquad
   \sum_{B\not\subseteq J} E_{PB}\le\tau
                      \quad\text{for every panel }P .                    \qquad (2)
```

**Saturate coordinates.** Start with zero loads and let $J$ be the saturated indices. While the second condition fails on some panel, give each component meeting the complement its optimum and put each other component's total at the origin. Place each crossing component's full value on one unsaturated coordinate of that component as a desired debit. Give the trial weight just large enough to saturate a new coordinate without exceeding any capacity. Each trial has total value strictly above $`\tau`$. At most $`m_0`$ trials occur. At termination the weighted value is the sum of the loads, at least $`|J|`$.

**Realize these debits in the limit.** Each component optimum can be taken on at most $`|B|`$ nonzero word vectors. Otherwise a linear dependence allows rescaling those vectors in both directions preserving the total. Optimality forces constant value along this line, so take an endpoint dropping one vector. At most $`m_0^2`$ words are used across all trials. For each edge of a spanning tree in each component of each trial, reserve a different nonorigin word of its panel outside the used words. This needs at most $`m_0^2`$ further words. Each panel has at least $`2^k`$ nonorigin choices with $`k=\lceil24\log_2 D\rceil`$, which suffices.

For each edge pick a minimal vector $g$ witnessing adjacency and scale it below $`\alpha_P`$. Mix a small positive amount of the split giving $g$ to that reserved word and the balance to the origin into that trial. Mix all these perturbations with total weight tending to zero so the values stay above threshold. On the support $F$ of $g$ one has $`L\cap\mathbb R^F=\mathbb R g`$. Subtracting a least coordinate ratio times $g$ from any independent vector there would contradict minimality. The projection of $`\ker U`$ onto $F$ is therefore the orthogonal complement of $g$ there. By dividing a zero-sum debit change on $F$ by the nonzero word loads there, with the appropriate minus sign, we can realize it by changing this word's representative in $`\ker U`$. This works even if extending the change requires coordinates outside $I$. No other trial pays on this reserved word.

Tree transfers thus put each perturbed component total on its designated coordinate. For components with desired total zero use any one coordinate. Their totals tend to zero. All transfers use one shared list of representatives. The positive-part loads tend to the desired loads. Divide all trial weights by the maximum of one and the largest perturbed load. The divisor tends to one, proving (2) for the supremum in (1).

## High rank really occurs on that set

For each panel use $`A=A_P(J)`$ from (2) and form the matrix $`M_A(w,x)=u(w)|_A\cdot b_x`$ on its rows and words. This is nonnegative, by the component calculation. For every component outside $A$ take the primal of the split maximum, with signed $d$ and nonnegative $`z_x`$ on that component,

```math
  \min\ \alpha_P|_B\cdot d,\qquad
              z_x-d-b_x|_B\in V_B^\perp \quad (\forall x).
```

Indeed the equation multipliers range over $`V_B`$, nonnegative variables force nonnegative multipliers and the free offset forces their total. A sufficiently large $d$ is feasible and the dual has the origin allocation. The optimal value is $`E_{PB}`$. Pair with $`u(w)|_B`$. One obtains nonnegative factors for this component's matrix plus a row shift $`u(w)|_B\cdot d`$, nonnegative by the origin column. By (2) the sum of those shifts has mean at most $`\tau`$. The combined matrix is the full restricted $H$ plus those shifts. The [reviewed shattering and rank argument](../sf-matrix/proof.md#2-a-sufficient-panel-for-the-lower-bound) now gives, on **every** panel,

```math
 \mathrm{rank}_+(M_A)+|I_P\setminus A|+1\ge D^{3/2},
 \qquad
 \mathrm{rank}_+(M_A)\ge D^{3/2}-400D-1.                             \qquad (3)
```

Only $`m_0`$ entered the availability of words or the cost of the omitted components. Thus even for actual facets, common columns, all additional prices and the saturated-set requirement, (3) cannot by itself imply a cubic packing or a cubic number of generators in $J$. A price argument using signs at other facets or an assumption about the cost of the **whole** lift could distinguish this example.

## Scope and evidence

The starting point example does not have low total cost. On a hypothetical subcubic sequence the same padding and presentations preserve subcubic order. The calculation above uses $`m_0\le 2a+400D`$ there, where $a$ is the initial negative cost. It gives $`m_0=o(D^{3/2})`$ and the corresponding version of (3) with $`m_0`$ in place of $400D$. This conditional implication supplies neither a sequence nor a contradiction.

The [minimum-pair argument](../sf-normalize/normalization.md) at `b1c9622dd37546b3a21435f5d6c463856e921cd1` explicitly chooses the bodies by minimizing support variation under a fixed cap. The added summands here need not survive that choice. The [record-minimum inequality](../../reports/2026-12-31-063034-startup.md) at `0d59c9391e62a2940e636c7e09af15873fcf95e4` remains valid. The first missing implication is a reason that the factors outside the active coordinates must be expensive for **every** candidate, or a way to force sufficient charge on a minimizing pair. Reopen the packing route with a bound on those factors using the rest of the facet equations.

**Attribution.** The signed-literal table, the reviewed mean test, the polygon cost, quadratic anticoncentration and the net packing framework are prior inputs. [KERNEL](../sf-kernel/deficit.md) at `fd2a8c31f284c40e7c842815fd541ad105558565` gives large pairwise losses on a supplied cone. [BALANCE](../sf-balance/orders.md) at `22c7ba44392c98c4e143d6642b008a3209c584f4` gives splits surviving many orders. [TRANSPORT](../sf-transport/refinement.md) at `c473c4dac3500d3fd5d0a7b1c1b066c455eb4465` treats refinement by products of readings. The new tests here concern the actual number of surviving inequalities after projections, strict preimages excluding all fresh optimal multipliers on other facets, and the simultaneous realization of (2)–(3) at low active cost. The saturation proof adapts SHARE's support transfers. Priority and independent review of these tests are open.

**Checks.** [Face checks](faces.md#what-would-escape) and [multiplier checks](localization.md#7-dependencies-and-replay) give the exact commands and source pins. Ten Lean declarations passed with trust zero and warnings fatal. The finite computations test price recognition, strict slack identities, the product control and budgets. The saturation and rank arguments here are hand proofs. The linked independent review covers the starting calculation only. No consequence for the class problem follows.

**Search coverage.** I searched the program and cumulative indexes by terms including simultaneous redistribution, common summands, exposed faces, regular polygons and quadratic anticoncentration, with semantic search and the academic graph. The cumulative local shard flagged staleness. I used the pinned source texts for the comparisons. Offline metadata included S2AG CS v2 of 10 November 2026, arXiv snapshot 316 with changes through 29 December, July 2026 Crossref links and selected updates through 30 December. I checked both citation directions for the cited journal and conference identifiers and available preprint identifiers. S2AG returned eight incoming and no outgoing records for Braun–Pokutta's journal article and for the Kaibel–Pashkovich preprint record. It did not resolve the Kwan–Sauermann journal record, the Kaibel–Pashkovich book chapter or the FOCS record searched. I also checked the cited primary statements and the [nested pair comparison, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) ([journal](https://doi.org/10.1287/moor.2014.0694)). That comparison concerns one intervening polyhedron. Here the charges concern particular parts of certificates for two actual bodies. Citation coverage and version matching are incomplete.
