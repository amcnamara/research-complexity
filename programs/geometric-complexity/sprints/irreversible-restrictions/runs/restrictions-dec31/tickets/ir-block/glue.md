# One positive part for several unavailable inputs

**RESTRICT · [signed](../../../../../../OBLIGATIONS.md) · author conditional rule**
[Internal repair](../ir-internal/internal.md#2-sum-the-errors-before-requesting-any-signals) and [partial graph](../ir-internal/progress.md#2-a-simultaneous-inequality) at `89754e41e1547341321780aa8361183a4a5e91d9` · [Brief](../../../../SPRINT.md)

## 1. Which functions have to agree?

Work on the whole child price space after homogenization. It has all retained singles and unordered pairs. Write $`H(z)=\max(z,0)`$. One homogeneous graph of $P$ physical maxima, its base execution and its directional executions at selected weighted register prices give the same scalar $`h_n`$ at every child price. Substitute the winner at a strict comparison and compare both derivatives at a tie. Use one sublist, with weight one on each selected execution and the compensating weight on the base. Use the **actual** gaps of these evaluations, including earlier changes of branch. For a comparison strict $t$ times and positive strict $s$ times the proposed operation on its updated gap $z$ is $`sz+(1-t)H(z)`$. Exactly $Q$ labels with $`t=1`$ then have no hinge charge before repair.

In the notation of internal (3), each desired surviving hinge and the scalar have the form

```math
 y_i=H(a_i),\qquad a_i=\bar g_i+\tau_i=l_i+\sum_{j\lt i}n_{ij}y_j+r_i,\qquad
 h_n=l_*+\sum_i c_i y_i+r_* .                                  \qquad (1)
```

Here the $l$ terms are raw readings, $`\bar g_i`$ is the affine combination of actual gaps, and $r$ denotes the signed residuals after eliminating the linear slots. One can choose zero shifts $`\tau_i`$ initially. For a new list of proposals, recompute the residuals including the scalar. It suffices to recover the hinge values. Even a successful recovery of every $y_i$ still owes the scalar in (1) if it is unavailable.

Let $U$ be the generated span of all currently paid signals and raw readings. Take the first unavailable $y_i$ and any later desired receivers, in one chosen order. Write $`F_i`$ for $U$ enlarged by the span of the earlier receiver **outputs** in this block. An omitted output is unavailable unless otherwise generated. All statements below about availability are functional identities with fixed real coefficients.

Choose $`g\in U`$ and pay for $`q=H(g)`$ once. Each receiver can use $`f_i+\lambda_i q`$ with $`f_i\in F_i`$. For a fixed helper, opposite signs and different coefficients never conflict. For example $`H(a+H(x))`$ and $`H(b-H(-x))`$ use $`a+q`$ and $`b+x-q`$ with the same $`q=H(x)`$, even on their common positive region. The difficulty is choosing **one input** $g$ before the receivers. The following operation lets this input act differently on different price regions without computing any selector.

## 2. Use a paid reading to suppress all spurious positives

Choose a nonnegative $`d_i\in F_i`$ vanishing wherever $`y_i\gt0`$. Write $`Z_i=\{d_i=0\}`$. The zero guard is allowed. There is a choice with smallest zero set. Sum a basis drawn from the cone of qualifying guards in the finite-dimensional space $`F_i`$. Nonnegativity makes its zero set the common one. An arbitrary indicator or newly computed maximum is not free.

**Guard rule.** For any proposed input $f$ built from available signals, if $`H(f)=y_i`$ on $`Z_i`$ then there is a single finite constant $`C_i\ge0`$ with

```math
 H(f-C_i d_i)=y_i \quad\text{on the whole child space}.         \qquad (2)
```

Indeed $`H(f)-y_i`$ vanishes on $`Z_i`$. Refine finitely many polyhedral cones so both this difference and $`d_i`$ are linear. On generators with positive denominator take the largest nonnegative ratio of the difference to $`d_i`$, also including zero as a candidate. On generators with denominator zero the difference is zero. Include both signs of lineality directions if necessary. Linearity on each cone gives $`H(f)-y_i\le C_i d_i`$ everywhere. Where the guard is positive the desired output is zero, so the corrected input is nonpositive. Else it is unchanged. This proves (2), including boundary prices. Exact agreement on $`Z_i`$ is also necessary for a correction by a multiple of this guard.

In particular the active set alone suffices if its closure is $`Z_i`$. Otherwise one must still check the inactive part of $`Z_i`$. Section 4 shows why ignoring this distinction can fail.

## 3. Combining different helper inputs by linear equations

Suppose that for each candidate there is an **individual** input $`g_i\in U`$ and $`b_i\in F_i`$ with

```math
 H(b_i+\lambda_i H(g_i))=y_i\quad\text{on } Z_i .                \qquad (3)
```

The individual helpers need never be computed. We seek $`g\in U`$ and real scales $`c_i\ne0`$ satisfying just

```math
 g=c_i g_i\quad\text{on } Z_i \quad\text{for all selected } i.  \qquad (4)
```

These are homogeneous linear equations before requiring the nonzero scales. For a finite fan they only need the generators of the cones in each zero set. **It suffices for each scale to be nonzero in some solution of the entire linear system**, possibly a different solution for each scale. In the solution space the failure of any one scale is then a proper subspace. Finitely many such subspaces cannot cover over the reals. Equivalently, add one witness at a time with a coefficient avoiding finitely many forbidden values.

Compute just $`H(g)`$. At receiver $i$ replace its individual helper by the free reading

```math
 q_i'=\frac{H(g)-\mathbf 1_{\{c_i\lt0\}}g}{|c_i|}.
```

It agrees with $`H(g_i)`$ on $`Z_i`$ including when the scale is negative. Apply (2) to $`b_i+\lambda_i q_i'`$ with its own constant. Induction gives every prescribed output because the earlier values defining $`F_i`$ are now the actual ones. The changes to the earlier *inputs* have no other consumers unless separately included as demands. A raw or shared bypass of an earlier gap cannot silently take its changed value. The common triangular form (1) has eliminated such affine paths first. No signs from an uncorrected run are carried forward.

This test is sufficient for one block. It is exact for matching the specified input traces up to nonzero scale. A successful block can also exist with other individual traces. For a freely chosen order or set, the earlier signals used in each $`F_i`$ must really be supplied. In particular, the next packing test takes the individual certificates using $`F_i=U`$ so it can discard arbitrary receivers.

### A rooted packing test

Take a family of candidates independent modulo $U$, including the actual first unavailable receiver. Discard cases with $`g_i=0`$ throughout $`Z_i`$, since (2) already works without a helper. In the dual space of $U$ let $`D_i`$ be the span of evaluation functionals at prices in $`Z_i`$ and put

```math
 X_i=\{v\in D_i:v(g_i)=0\}.
```

This has codimension one in $`D_i`$. For a set $J$ let $`E_J=\sum_{i\in J} X_i`$. Precisely the inputs annihilating $`E_J`$ satisfy the trace equations with possibly zero scales. This follows by factoring their evaluation on each $`D_i`$ through the one-dimensional quotient by $`X_i`$. By the simultaneous choice above, the set can be combined by (4) exactly when

```math
 D_i\not\subseteq E_J\quad(i\in J).                              \qquad (5)
```

Start with the first receiver. At a maximal compatible set $J$, adding any omitted receiver $j$ violates (5). Either its own trace scale is forced to zero, or an older one is. For the former, the image of $`D_j`$ must equal the image of $`X_j`$ in the quotient by $`E_J`$. For the latter, the image of $`X_j`$ must contain one of the nonzero old lines. Explicitly,

```math
 D_j\subseteq E_J+X_j
 \quad\text{or}\quad
 \exists i\in J:\ (D_i+E_J)/E_J\subseteq (X_j+E_J)/E_J.           \qquad (6)
```

For example if at every compatible $J$ of size below $s$ at most $b$ unselected receivers obey the first alternative and at most $c$ hit each of the old lines, a pool of more than $`b+(1+c)(s-1)`$ candidates suffices for $s$ receivers including the first. Otherwise a maximal smaller family violates that count. This is a sufficient condition on actual restrictions to zero sets. Pairwise compatibility alone does not imply joint compatibility.

## 4. An exact check with the helper itself unspecified

There is also a way to describe the direct block without committing to the individual traces in (3). For a receiver using a nonzero coefficient of $`H(g)`$, normalize by its absolute value. Seek $`s_i\gt0`$, $`f_i\in F_i`$ and $`\epsilon_i\in\{-1,1\}`$ such that

```math
 s_i y_i=H(f_i+\epsilon_i H(g)) \quad\text{on } Z_i.             \qquad (7)
```

An unassisted receiver just uses $`H(f_i)=y_i`$ there. These conditions are necessary and sufficient for this ordered form, by (2) and free rescaling. They permit different signs on overlapping positive sets.

Take a common fan for $U$, the prescribed outputs and the guards, independent of the choice of $g$. On each cone in $`Z_i`$ where $`y_i`$ is positive on the relative interior, $`H(g)`$ must be linear there by (7). Thus $g$ has a single weak sign there, since a linear form taking both signs would have a nonlinear positive part. Choose that sign and check the equality and the sign on all generators. Ties on faces follow by continuity. On a cone with $`y_i=0`$ use these tests.

* At positive coefficient require $`f_i\le0`$ and $`f_i+g\le0`$ on every generator.
* At negative coefficient require one $`\beta\in[0,1]`$ for this cone with $`f_i\le\beta g`$ on every generator.

For the second test one needs $`f_i\le H(g)`$. At generators with $`g=0`$ require $`f_i\le0`$. On positive generators the ratios $`f_i/g`$ give lower bounds on $`\beta`$ at most one. On negative generators they give upper bounds at least zero. Every lower bound is at most every upper bound, by taking the nonnegative combination of the two generators with $`g=0`$. This proves necessity, and sufficiency follows from $`\beta g\le H(g)`$. Testing just the original positive part at the generators fails. On the nonnegative quadrant take $`f_i=x`$ and $`g=x-y`$. Both axes give output zero but $`(1,1)`$ gives one. The unknown product $`\beta g`$ is not asserted linear in the joint choices.

## 5. A strict saving from changing the inputs

Here is a local test with an arbitrary number $r$ of receivers. It also shows what the operation would save in an actual child with this structure. Take raw variables $`t,s,x_i,z_i`$ and suppose the following signals have already been paid for. Use disjoint intervals and clipped readings

```math
 p_i=H(t-|s-4it|),\qquad
 L(x,p)=x-H(x-p)+H(-x-p),\qquad
 g_i=L(x_i,p_i),\qquad b_i=p_i/4+L(z_i,p_i).
```

The available span includes the raw variables and exactly the hinge readings in these formulas, using one hinge for each absolute value. This preparation costs $`6r`$ comparisons if it must be built. Let $`a_i=b_i+(-1)^i H(g_i)`$ and $`y_i=H(a_i)`$. At most one $`p_i`$ is positive. The guard $`d_i=\sum_{j\ne i}p_j`$ works. For arbitrary nonzero $`c_i`$ take $`g=\sum_j c_j g_j`$. Formula (4) holds. Off $`Z_i`$ one can use $`C_i=\max_j|c_j|/|c_i|`$ since the wrong helper contributes at most that multiple of $`d_i`$ and $`b_i=0`$. This computes the $r$ values with exactly $`r+1`$ additional comparisons. Without the guard a positive outgoing coefficient can create a spurious positive value in another interval.

If the original inputs as well as the desired outputs must all be available, $`2r`$ additional comparisons are necessary and sufficient. In the interior of interval $i$ fix $`p_i\gt0`$ and vary $`x_i`$ across zero with $`z_i=-p_i/2`$. All $`y_j`$ then vanish locally. Only $`a_i`$ has a kink in this variation among the requested functions. All old hinge outputs are locally affine in the variation. This kills each input coefficient in any relation modulo the earlier span. With $`x_i\lt0`$ small, vary $`z_i`$ across $`-p_i/4`$ to isolate $`y_i`$ next. Each extra comparison can supply only one more dimension. Conversely computing the two hinges per receiver works.

Even with only the outputs required, $r$ additional comparisons cannot suffice. Otherwise the first independent new hinge would be a nonzero combination of the $`y_i`$ modulo the old span. Near $`x_i=0,\ z_i=-p_i/4`$ the old span is affine on that two-variable slice and only the chosen $`y_i`$ can vary. It has the form $`H(v\pm H(u))`$ there. Its two different boundary rays cannot be the single straight kink line of a positive part of an affine function, even modulo affine functions. Each coefficient must vanish. This proves the exact price $`r+1`$. This test is local, with no assertion that a minimum parent supplies these earlier signals or that its target uses these outputs.

## 6. Apply the price to the child

Let $W$ contain the proposed outputs and scalar over the raw and common input span. Write $T$ for its dimension over that span and $B$ for the outside allowance in [progress (6)](../ir-internal/progress.md#1-fix-the-space-and-budget). If the constructed $s$ receivers are independent modulo $U$, the block supplies at least $s$ new desired dimensions and at most one outside dimension. This is enough for $`s\ge\lceil T/B\rceil`$ with $`B\ge1`$. No auxiliary maxima beyond the one helper and the $s$ receivers enter when the guards and individual inputs are already in the specified spans. The operation may instead finish at any stage with a verified scalar identity and the remaining budget.

If every required receiver of (1) is recovered by blocks, direct hinges or available linear terms, and the final scalar demand is free, count at most $`P-Q+b_0+b`$ maxima with $`b_0`$ for preprocessing and $b$ paid helpers, plus any further charged operations. Subtract $`P-M`$ from any savings credited against the starting minimum $M$. In particular, a set of compatible helpers serving $s$ receivers improves the price of $s$ separate helpers by $`s-1`$ only when those individual readings have no other unpaid uses. The rank accounting permits further omissions. The remaining issue is finding compatible receivers or another affordable finish on the real graph at a minimum.

## Attribution and checks

The domination step in (2) also follows from the global error bound in [Dolgopolik, Corollary 1](https://arxiv.org/pdf/2210.02606#page=7) applied to a nonnegative homogeneous piecewise linear guard and Lipschitz continuity of the discrepancy. The direct ray proof here keeps track of which readings are already available. For an inactive edge compare [Grigsby, Lindsey and Rolnick, mechanisms (ii) and (iii)](https://proceedings.mlr.press/v202/grigsby23a/grigsby23a.pdf#page=5). Those symmetries describe parameters hidden from downstream activation. Equations (3)–(6) ask for simultaneous replacement by one new positive part with paid inputs.

[Glue.lean](Glue.lean) proves simultaneous nonzero choice under linear equations, both signs of the scaling identity, extension of ray inequalities to sums, the guard implication and the opposite-ray ratio inequality. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound`. [glue_check.py](glue_check.py) tests 600 signed instances, with 633 errors before applying guards and 2,201 changed input values, 441 opposite-ray cases and 63 positive overlaps. The fan, packing, dimension and circuit arguments are by hand.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-block
python3 -B "$d/glue_check.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Glue.lean")
node graph/github_math.cjs "$d/glue.md"
```
