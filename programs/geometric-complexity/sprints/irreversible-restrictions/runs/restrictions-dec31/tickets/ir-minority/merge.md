# Combining strict choices on one child by adding changes in the actual executions

**RESTRICT · [signed](../../../../../../OBLIGATIONS.md) · author conditional deletion rule**
[Record test](../../../../SPRINT.md#the-test-at-a-hard-length) · [Opening minority condition](../ir-restrict/disagreement.md) at `3016b1d64cdf9fea2d0de844fb994892b43bacc4`

## 1. The witness

After homogenization, start with one graph of $M$ physical binary maxima for $`h_m`$ at all real prices. Choose $k$ labels to remove and use the same inclusion $L$ of all remaining single and pair prices into the parent for every experiment. The base execution at $Lu$ computes $`h_{m-k}(u)`$. Each price exposing a face projecting onto the full coordinate child supplies another execution for the **same scalar function**. At strict slots keep the derivative of the winner. At tied slots take the maximum of the two derivatives. This follows from [directional specialization](../../../../SPRINT.md#expose-a-smaller-problem-and-eliminate-strict-comparisons) and holds for every $u$ including ties.

Write $`H(t)=\max(t,0)`$. Collect linear maps with all signs and bypasses to give gaps and scalar

```math
 g=Bu+A x,\qquad f=b u+c x ,
```

with $A$ strictly lower triangular. Base values $`x^0_i=H(g^0_i)`$ and alternatives $`x^j_i`$ have the same wiring. Each alternative gate applies $H$, zero or the identity to $`g^j_i`$. The two linear choices encode the two winning slots. One may swap the slots of each physical gate throughout, absorbing the corresponding linear term everywhere. In particular orient according to any reference including the majority. **Both directions of an exception** to this reference are retained. No simultaneous realization of a reference word is assumed.

Use $P$ potential comparisons in this display, ordinarily $`P=M`$. If all experiments first agree on a fixed choice, eliminate it and collect the paths before starting. More general changes are permissible when each resulting scalar is proved equal to $`h_{m-k}`$ and the resulting executions have the stated common wiring. Count the whole new size, including any added maxima, in $P$. The alternatives are proof witnesses only. The final graph will have one fixed set of substitutions and one wiring independent of $u$.

For a selected subcollection $J$ put

```math
 \bar x=x^0+\sum_{j\in J}(x^j-x^0),\qquad
 \bar g=g^0+\sum_{j\in J}(g^j-g^0).                            \qquad (1)
```

The coefficient of the base can be negative. We have exactly $`\bar g=Bu+A\bar x`$ and $`bu+c\bar x=h_{m-k}(u)`$. In particular each increment of a gap already sums the actual changes along all signed paths entering it. A large formal transfer column can give zero increment. The [one-copy control](guard.md) at `e0a924e7314b6d42bfb25e41f9ec48afac8d9895` exhibits that issue near a minimum.

## 2. A signed test allowing cancellation through all fixed gates

Choose a set $F$ to remove, with diagonal matrix $S$ of fixed bits there, and write $R$ for the remaining labels. At some labels $`B_*\subseteq R`$ optionally supply $`\bar x_i`$ by an auxiliary shared graph on $u$ costing $r$ maxima, eliminating their own maxima as well. Set

```math
 e=\bar x_F-S\bar g_F,\qquad
 z=(I-SA_{FF})^{-1}e .                                       \qquad (2)
```

The inverse is a finite signed path sum, well defined even with all skips. A sufficient test at all $u$ is

```math
 c_F z=0,\qquad
 \bar x_i=H(\bar g_i-A_{iF}z)\quad (i\in R\setminus B_*).     \qquad (3)
```

**Proof.** Assign $`x'_R=\bar x_R`$ and $`x'_F=\bar x_F-z`$. Equation (2) gives $`x'_F=S(\bar g_F-A_{FF}z)`$. Together with (3) and the supplied signals these are all gate equations of the proposed graph. They have a unique solution by forward substitution. The scalar changes by $`-c_F z=0`$. In particular the shift of a retained gap need not be zero when both readings still give zero output. The graph costs at most

```math
 M'=P-|F|-|B_*|+r .                                          \qquad (4)
```

The test even allows other affine combinations with coefficients summing to one and chosen separately for each $u$, provided the graph in (4), including its auxiliary outputs, stays fixed. No choice is computed in the child. On the retained labels, no propagated error can be discarded solely because an affected path looked inactive before the substitutions.

This gives an exact way to test a proposed set without charging every minority signal individually. The following selection bound uses the stronger local condition $`e=0`$ and no shifts in (3). It can be applied without assuming a successful joint scalar identity.

## 3. Which probes can coexist?

For each label $i$ mark as owners $`O_i`$ the alternatives imposing a strict slot, with bits $`a_{ij}`$. A nonowner must give $`x_i^j=H(g_i^j)`$ on the whole child. Thus a strict substitution whose selected slot always agrees with the hinge on its own execution may instead be left unmarked. Write $`F_j=\{i:j\in O_i\}`$ and $`w_j=|F_j|`$. All definitions are on actual child functions. With selected set $J$, fix a gate having selected owners to their common bit and otherwise keep one hinge. Some gates may instead use paid auxiliary outputs as below.

Here is a family of forbidden subsets of probes, each attached to a gate. An edge is included if a specified identity fails **anywhere** in child price space. The checks use the base and the individual legal alternatives.

**Owners.** Include an edge on every two owners with opposite bits. For two owners with common bit $a$ include their pair if $`x_i^0\ne a g_i^0`$ anywhere. For an owner with bit $a$ and any nonowner $j$ include the pair if

```math
 x_i^j-x_i^0\ne a(g_i^j-g_i^0)                              \qquad (5)
```

anywhere. If a selected owner is present and these edges are absent, that owner's value already takes the desired slot. Every other selected increment commutes with it by (5), or by the base identity for multiple owners. Hence $`\bar x_i=a\bar g_i`$. This argument uses the physical slot once even under multiple ownership.

**No selected owner.** Among nonowners include every inclusion-minimal subset $E$ for which, at some $u$, writing $`g=g_i^0(u)`$ and $`d_j=g_i^j(u)-g`$,

```math
 H\left(g+\sum_{j\in E}d_j\right)
 \ne H(g)+\sum_{j\in E}\big(H(g+d_j)-H(g)\big).              \qquad (6)
```

These edges all have size at least two. Forbidding them also in the presence of a selected owner is safe and can be conservative. Any set containing no forbidden edge satisfies the local equations simultaneously, by (1), (5) and (6). There is no induction hypothesis that alternative costs add.

**Direct test of (6) on all subcollections of a given list at a price.**

* At $`g=0`$ all nonzero changes must have the same sign, by testing pairs.
* At $`g\gt0`$ either at most one change is nonzero, or the precise test is $`\sum_j[-d_j]_+\le g`$. A single change that crosses strictly below zero conflicts with any other nonzero change by testing the pair. Without such a crossing the right side of the equality in (6) is linear on subsets. Taking just the negative increments gives necessity and bounding the negative sum gives sufficiency.
* At $`g\lt0`$ negate $g$ and all changes, using $`H(-v)=H(v)-v`$.

The tests may use all cones of the common refinement of the individual functions. Existence of a finite check follows from piecewise linearity. The test is on whole inputs, with no cost bound asserted for finding a certificate. [An exact scalar obstruction](interaction.md) shows why testing pairs only can miss a failure of any prescribed larger order.

## 4. Pay for exceptions or discard an alternative

Partition the edge occurrences into a discard list $`\mathcal D`$ and repair lists $`\mathcal E_\nu`$. For each repair list give a cost $`r_\nu`$ for supplying the values in (1) on **all** its affected gates for any final subset. One legitimate bound is obtained by taking the union of the backward computations of their positive parts in the base and every alternative. Delete the already strict slots there by linear substitution. Charge each remaining physical maximum in each distinct copy, sharing only identical computations. Take the required affine combinations for free. This can cost more than the original saving. A smaller certificate is possible, for instance if those outputs are linear combinations of raw prices and $`r_\nu`$ fixed positive parts of linear forms. Each such part costs one regardless of reuse. If one helper serves several edge lists, group them to pay once. No general small cost is assumed.

Choose probes independently with probabilities $`p_j\in[0,1]`$ for the existence argument. Write $`p(E)=\prod_{j\in E}p_j`$. There exists a **single** child with net loss at least

```math
 \begin{aligned}
 W={}&M-P+\sum_i\left(1-\prod_{j\in O_i}(1-p_j)\right)\\[0pt]
 &-\sum_{E\in\mathcal D}p(E)\min_{j\in E} w_j
 -\sum_\nu r_\nu\min\left(1,\sum_{E\in\mathcal E_\nu}p(E)\right).       \qquad (7)
 \end{aligned}
```

**Proof.** Count the union of initially owned labels. For each initially contained discard edge mark one endpoint of minimum weight and drop all marked alternatives together. A dropped alternative loses at most its own weight from the union. Buy each repair whose list had a contained edge. Every remaining bad occurrence is now covered by an auxiliary output. If a repaired gate had owners, cancel its original comparison once and use the auxiliary signal instead. The sum in (7) takes no extra credit for repaired unowned gates. Apply the gate proof to the final set, compute every auxiliary once and charge it fully. Taking expectations and using a union bound for each repair gives (7). Fix one realization attaining at least that much. No random input or approximation is used. This is the usual [probabilistic alteration argument, Alon and Spencer, Chapter 3](https://math.bme.hu/~gabor/oktatas/SztoM/AlonSpencer.ProbMethod3ed.pdf#page=46) with union weights and explicit exceptions.

Even for owner edges whose bit choices clash, the only actions are to discard or to supply the aggregate gate value. There is no free bit describing an unresolved exception. The actual graph never runs a different derivative for each child input.

## 5. A growth condition at a minimum

Apply (7) to a minimum at the same length. It is enough that $`W\ge M(1-f(m-k)/f(m))`$. Here is one concrete regime to make the scaling explicit. Take $`P=M`$, $n$ proposals, each owning at least $w$ private gates, and each with $`w_j\le Cw`$. Suppose for constants $`B,C\ge1`$ independent of length there are at most $`n B^l`$ discarded edge occurrences of each cardinality $`l\ge2`$. Choose a fixed $`p\gt0`$ with $`Bp\le1/2`$ and $`2CB^2p\le1/4`$. Their expected charge is at most

```math
 Cnw\sum_{l\ge2}(Bp)^l\le pnw/4 .
```

If the last repair term in (7) is at most $`pnw/4`$, the guaranteed loss is at least $`pnw/2`$. In particular with $`k=\Theta(\log m)`$ the following are sufficient, with these assumptions imposed at the relevant minima.

| Condition | Consequence |
|---|---|
| $`nw=\Omega(m^2/\log m)`$ at all putative near-cubic records tending to zero | $`G(m)=\Omega(m^3/\log_2^2(2m))`$ |
| $`nw=\Omega(m^2)`$ at records for $`m^3/\log_2(2m)`$ tending to zero | $`G(m)=\Omega(m^3/\log_2(2m))`$ |
| $`pnw/2\ge AkM/m`$ at records for each fixed integer $`A\ge4`$ without an upper cap | No polynomial bound |
| $`pnw=\Omega(M)`$ at every large length | $`G(m)\ge 2^{\Omega(m/\log m)}`$ |

The first two lines use $`1-f(m-k)/f(m)\le3k/m`$ and the small record ratio. The third uses the same inequality with exponent $A$. The last iterates to half size. The argument does not require inheriting the original graph's labels at the next minimum.

For example $`w=\Omega(m\log m)`$ private gates on $`\Omega(m/\log^2 m)`$ choices would give the first scale. The opening result supplies a strict count on most weighted probes. It does **not** supply private gates, few interactions or cheap repairs. Even sparse sign disagreements can affect many later gaps in ways that break (6). This is the first missing implication for this rule. All rates in the unrestricted model remain **Open**. The argument uses slot derivatives, without an analogue asserted for $V$.

## Verification

[Merge.lean](Merge.lean) verifies affine superposition, one and several compatible owners, the pair obstruction after an individual crossing, the sufficient adverse-sum condition and selection at least at the expected guarantee given finite probabilities and charges. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound`. [merge.py](merge.py) tests 16,807 scalar lists, 2,000 small signed triangular systems and an exact weighted example with overlap and a shared repair. In 65 of those systems the fixed-slot errors are nonzero, the retained values agree and the output correction cancels. These are arithmetic checks without assuming the sampled alternatives compute the target. The simultaneous child, exhaustive scope of the tests, resource accounting and rate implications are hand proofs.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-minority
python3 -B "$d/merge.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Merge.lean")
node graph/github_math.cjs "$d/merge.md"
```
