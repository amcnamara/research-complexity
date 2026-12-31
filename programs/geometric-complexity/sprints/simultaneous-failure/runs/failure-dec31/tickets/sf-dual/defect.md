# Nonlinear slack variation in a single translation

**DUAL · structural lower bound · author proof.** The [recourse question](../../../../../../OBLIGATIONS.md) concerns witnesses for $p(B)+Q$ inside a lift of $`R=C_n+Q`$. A feasible response may change independently at every input. Even after giving it **all affine functions of the entire negative lift for free**, almost every disjoint probe forces $`\Omega(n/\log n)`$ nonlinear dimensions on the active positive inequalities alone, if both lifts have polynomial size. This holds for every replacement of the lifts. The proof forces the obstruction inside the kernel of the positive output map.

The [earlier variation test](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-095327-winner-variation.md) counts motion among winning witnesses, including motion explained by the addition itself. Here a signed combination cancels that motion. The [shared-domain argument](../../../../../../SECOND-LOOK.md#2-ask-a-control-theorists-question-about-the-two-lifts) tests affine policies simultaneously across vertices. Here even the nonlinear subspace, policy, and tested positive support may change **per disjoint cell**. The number of inequalities in the negative lift enters the exceptional count.

## Set-up and bound

Use the [sprint model](../../../../SPRINT.md). A negative domain $E$ is a nonempty polyhedron with an affine map $q$ onto $Q$. A positive lift $Y$ maps by $r$ onto $R$ and has $b$ physical inequality slacks $`s_i`$. Free equations, arbitrary real coefficients, unbounded fibers, and ties are allowed. Write $p(B)$ for the displayed word of support $B$. For all $w$, the equality of supports gives

```math
 C_n=\{c:c+Q\subseteq R\}.
```

Indeed containment is equivalent to $`w\cdot c\le h_R(w)-h_Q(w)`$ for all $w$, so separation gives the identity. We use both containment for **all** the translated points and the support identity on the tested rows. Erosion alone need not give those equalities.

Allow a fixed finite menu of negative domains, each with $`a_E`$ inequalities. In the main application use the given negative lift with $a$ inequalities. Let $h,k$ be nonnegative integers with $`k\ge1`$. For each nonempty row $A$ use singles priced one on $A$ and pairs priced $-2$ inside $A$, with other prices zero. Denote this price by $`w_A`$. Its value on a word is $`2t-t^2`$ with $`t=|A\cap B|`$, so the maximum is one and the slack is $`(1-t)^2`$.

Except for at most

```math
 2^n \left[1+
 \left(\sum_E (a_E+1)\sum_{\ell=0}^h\binom{a_E}{\ell}\right)
 \sum_{i=0}^k\binom bi\right]                                             \qquad (1)
```

of the $`3^n`$ disjoint pairs $`(A,B)`$, the following conclusion holds for **every** choice below. Count the empty row among the exceptions.

1. Pick any menu domain, any input $`u_0`$ with $`q(u_0)`$ maximizing $`w_A`$ on $Q$, and set at most $h$ of the domain slacks that vanish there to zero as equations. Write $E'$ for the resulting face.
2. Choose any nonnegative vector $`\lambda`$ of support $P$ representing the support slack on $Y$,

```math
 \sum_{i\in P}\lambda_i s_i(y)=h_R(w_A)-w_A\cdot r(y).
```

Such vectors exist by attained linear programming duality. The set $P$ is nonempty since the positive slack is one over $`p(B)+q(u_0)`$.

3. At each $`u\in E'`$ take any feasible response $y(u)$ above $p(B)+q(u)$. In the space of all real functions on $E'$ modulo the affine functions on $E'$, the classes

```math
       [u\mapsto s_i(y(u))],\qquad i\in P
```

span dimension at least $k$. In particular this is an obstruction to one affine rule with fewer than $k$ additional arbitrary scalar features, even with a different affine decoder for every probe. No regularity, timing, precision, or computation hypothesis on the features enters.

With $`a+b\le n^3`$ as eventually holds on any putative subcubic sequence, take one domain and $`h=k=\lfloor n/(32\log_2 n)\rfloor`$. Each binomial sum is at most $`(1+n^3)^k`$ by encoding a subset as a padded list. Thus (1) divided by $`3^n`$ is $`2^{-\Omega(n)}`$. For any fixed polynomial bound on both costs the same conclusion holds with an appropriately smaller constant. The physical formulation cost in this test is $a+b$. The same inequality in different tests counts once.

## Why one more negative row matters

For each domain, fixed set $K$ of at most $h$ zeroed rows, one domain slack $`d_j`$ (including the constant one), and set $I$ of at most $k$ positive row indices, define a set of prices. A nonempty row $A'$ belongs if both conditions hold.

* Some optimal multiplier on $Y$ for $`w_{A'}`$ is positive on every member of $I$.
* Some input maximizing $`w_{A'}`$ on the original addition belongs to the face defined by $K$ and satisfies $`d_j\gt 0`$.

Take the rectangle of these rows times all columns $B'$ for which **none** of these rows meets $B'$ exactly once. By [Kaibel and Weltge, v6, Lemma 1 and proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) each rectangle contains at most $`2^n`$ disjoint pairs. This is the established rectangle input C1, also [published](https://doi.org/10.1007/s00454-014-9655-9). Summing over all such labels and adding the empty row proves the count in (1).

Fix a nonexceptional pair and the choices in steps 1 and 2. For **each** $`I\subseteq P`$ of size at most $k$ and **each** $j$ with $`d_j(u_0)\gt 0`$, the row $A$ qualifies. Hence there is a qualifying row $`A_j`$ meeting $B$ exactly once. Choose a corresponding maximizing input $`u_j\in E'`$. At this input **every** positive preimage of $`p(B)+q(u_j)`$ has $`s_i=0`$ for all $`i\in I`$. Indeed the two summands both win at $`A_j`$ and the multiplier there is positive on $I$. The witness for a different $j$ may use a different row and multiplier.

Average these inputs with equal positive weights, writing $m$ for the mean. The constant slack keeps the list nonempty. Every domain slack strict at $`u_0`$ is strict at $m$. Therefore for all sufficiently large $`L\gt 0`$,

```math
             v=((1+L)m-u_0)/L\in E'.                                    \qquad (2)
```

Every equation is preserved. A slack zero at $m$ is zero at $`u_0`$, and finitely many positive slacks at $m$ tolerate this short extension. There is no uniform bound on $L$. This step is why the rectangle records a negative row in addition to the positive marks.

## Subtracting affine motion

For each $I$ separately take **fresh** feasible responses over the listed $`u_j`$ and over $v$. Write $z(u)$ for the vector $`(\lambda_i s_i(y(u)))_{i\in P}`$ at that occurrence, and $`\bar z`$ for the average over the $`u_j`$. Define

```math
 W_I=(1+L)\bar z-Lz(v),\qquad
 \sum_{i\in P}(W_I)_i=1,\qquad (W_I)_i\le0\quad(i\in I).                  \qquad (3)
```

The sum of each input vector is one plus the negative support deficit at $A$, an affine function equal to one at $`u_0`$ after including the unit gap. Equation (2) extrapolates it exactly. The sign uses the forced zeros of the averaged vectors and nonnegativity at $v$. Averaging the actual responses matters. A new preimage over the mean need not have those zeros.

The $`W_I`$ have affine dimension at least $k$. In fact this persists under simultaneous errors bounded by $`e_i`$ per coordinate on the **extrapolated** vectors, with $`\eta=\sum_i e_i\lt1/2`$. Otherwise in an affine parameter space of dimension less than $k$, take for each $i$ the convex set where coordinate $i$ is at most $`e_i`$ and the sum of all coordinates is at least $1-\eta$. Any collection of at most $k$ such sets meets by (3) and the approximant for their index set. Finite Helly gives a point in all sets. Its sum is both at most $\eta$ and at least $1-\eta$, impossible. The error statement does not allow fixed error on the original preimages because (2) can magnify errors.

For any one response function, write each paid coordinate as an affine function of $u$ plus a linear combination of a basis of the classes in step 3. In (3) every affine part becomes its value at $`u_0`$. The resulting affine dimension is at most the basis size. This proves step 3. The affine dimension conclusion of (3) itself permits unrelated choices for repeated inputs.

## What this charges

On the direction space of the affine hull of $Y$ let $T$ be the linear part of the slack map and $`r_*`$ the linear part of the projection. Put $`H=T(\ker r_*)\subseteq\mathbb R^b`$. Each unweighted extrapolation has the same output $`p(B)+q(u_0)`$ by (2), although it can be outside $Y$. Consequently every difference of extrapolations belongs to $H$ before restriction and weighting. If $`\pi_P`$ selects coordinates in $P$, then

```math
   k\le\dim\pi_P H\le |P|-1.                                            \qquad (4)
```

The last inequality uses the nonzero annihilator $`\lambda|_P`$. The lower estimate is on the actual lift with no assumed common row between the positive and negative lifts. It applies anew after arbitrary redesign, including the [padded pair](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at cost at most $a+2b$. The exceptional cells can change with the lift. When $Q$ is a point the affine quotient is zero and (1) must cover all cells, consistent with C1.

For an adverse comparison, [Black, Hertrich, Kober and Loho, v1, 11 October 2026, Theorem 1.1](https://arxiv.org/pdf/2610.15909v1#page=2) report exponential ordinary and polynomial virtual size for their odd-component polytope. This is external preprint V2, used only as a control. On that family [the shared-domain inequality](../../../../../../SECOND-LOOK.md#2-ask-a-control-theorists-question-about-the-two-lifts) forces exponential shared affine cost against any polynomial positive replacement despite pointwise feasibility. The polynomial exponent there gives no subcubic test here. High recourse cost alone cannot justify charging that cost to a pair.

**Open step.** A physical row may participate in many $P$ and the same subspace can project with large dimension on all of them. The argument needs an additive bound for genuinely different directions or inequalities with total $`\Omega(D^{3/2})`$ on one pair. Equation (4) alone supplies no such addition.

## Verification and attribution

[Defect.lean](Defect.lean) checks finite slack preservation in (2), scalar cancellation, the mass and sign implication in (3), and the Helly dimension inference with errors. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The geometry, rectangle argument, interpretation in the quotient and asymptotics are hand proofs. No independent verdict.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-dual
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Defect.lean")
node graph/github_math.cjs "$d/defect.md"
```

Internal comparisons above are pinned at `7640c81f7cd1f9186b8feccc37c0f4814f85907b`. [The joint feature result](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/joint-feature/span.md) fixes the output directions on an entire rectangle. The earlier single-word test uses uncorrected witness variation. The present step uses a negative slack label and extrapolation to remove arbitrary affine dependence on the negative input for each cell separately. [Sadraddini and Tedrake, v1, Theorems 1–2](https://arxiv.org/pdf/1903.05214v1#page=4) address sufficient affine containment certificates and extra hypotheses for necessity.

I searched the programs and historical indexes, semantic paper search and the academic graph under affine policies, polytope containment, Pontryagin difference, virtual extension complexity and witness variation. The historical vector search flagged a stale index. I also checked the pinned program files directly. The local [coverage](../../../../../../../../graph/knowledge/README.md#academic-graph) includes arXiv 316 with changes through 29 December 2026, S2AG CS v2 of 10 November 2026 and July 2026 Crossref links. I checked selected primary text and indexed references and citations for 1307.3543 and 1903.05214 under both arXiv and publication identifiers, and for 2610.15909 under arXiv. Non-CS links, older references, newer editions and priority remain open.
