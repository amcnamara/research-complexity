# What a neighborhood of one mixture costs

**OUTER · [faces](../../../../../../OBLIGATIONS.md) · author argument.** The [fixed-frequency transfer](interior.md) uses a center with exponentially many tight words. Here is a comparison identifying the relevant subtable at **any one** center of the direct family. The neighborhood price differs from its cost by at most the dimension of the tested slice plus one. The comparison keeps actual negative bodies, all their vertices and arbitrary signed changes of the nonnegative factors along the full kernel.

## 1. Which rows remain

Use the [direct pair readings](incidence.md#1-which-supports-are-charged). Fix one law $`\lambda_0`$, pair vector $u$ and mask support $S$. Freeze any list of singleton and pair coordinates at their values at $u$. The list can also be empty. Write $L$ for these linear readings together with mass. Let $e$ be the affine dimension of the slice of actual mixtures $`Lw=Lu`$ in pair space. Use the following two restrictions of [the same direct table](../../../../MODEL.md).

* $`B_\rho`$ charges all words at all actual rows in this slice at distance less than $`\rho`$ from $u$.
* $`B_*`$ charges just the words with $`u^\top a_x=0`$, including the zero word. Keep all actual rows $w$ satisfying

```math
                    Lw\in\mathop{\mathrm{span}}\nolimits
                       \{Lw_A:A\in S\}.                               \qquad (1)
```

Both costs still minimize the sum of lift size and common width, retaining the entire negative vertex set. For every sufficiently small positive $`\rho`$,

```math
                           B_*\le B_\rho\le B_*+e+1 .                  \qquad (2)
```

The first inequality holds at **every** positive radius. In particular when no coordinates are frozen, or when only singletons are frozen and the incidence second moment is nonsingular, (1) keeps every mixture. In the second case the mask incidence vectors in $S$ span the entire label space, and mass is their coordinate sum divided by $r$.

## 2. One reweighting and one physical image

Take linear coefficients $`c_A(w)`$ representing $`Lw`$ in (1) on its span, by fixing a linear section and extending off that span. Their sum on the tested rows is one by mass. For any law $`\lambda`$ giving such a row, use

```math
                 \lambda_0+\theta
                 \left(\lambda-\sum_{A\in S} c_A(w)[A]\right) .        \qquad (3)
```

Here $`[A]`$ is unit mass. The coefficients are uniformly bounded by compactness. Negative changes are confined to $S$, where the original law has positive mass. Thus one sufficiently small $`\theta\gt0`$ gives actual laws in the exact slice and within the radius for every row. The pair map $`M_\theta`$ is linear, using mass to supply the constant. Every tight word vanishes on each supported mask by nonnegativity. Thus its loss on (3) is $`\theta w^\top a_x`$.

From any neighborhood witness take the negative body in pair readings and apply $`M_\theta^\top/\theta`$. At each vertex of this image choose a vertex preimage. Support deficits at the new row $w$ are precisely the old ones at $`M_\theta w`$ divided by $`\theta`$. Restrict columns to the tight words and the selected preimages, dividing row coefficients by $`\theta`$. This gives the first bound without assuming unique wins, a minimum radius or a canonical choice of factors.

## 3. Paying all omitted words

The exact slice is included in (1). Keep the body and factors for $`B_*`$. For every omitted word use the zero-word column at the same vertex to pay its entire support deficit.

On the affine hull of the slice take coordinates $`z_1,\ldots,z_e`$ centered at $u$. For an omitted word its loss has form $`c+\sum_i a_i z_i`$ with $`c\gt0`$. When $e$ is positive, choose a common $`\delta\gt0`$ small enough that the following column values are nonnegative for all omitted words,

```math
             v_0=c-\delta\sum_i a_i,\qquad v_i=v_0+2e\delta a_i .
```

Shrink the radius so $`|z_i|\le\delta`$. Use the same additional row entries throughout,

```math
       t_i=(z_i+\delta)/(2e\delta),\qquad t_0=1-\sum_i t_i .
```

They are nonnegative and $`t_0v_0+\sum_i t_iv_i=c+\sum_i a_i z_i`$. These columns are independent of the negative vertex. Give tight words zero on these additional factors. If $`e=0`$ use just a constant. Thus the price on the right of (2) pays for every word and vertex of one body. This proof uses no assumption on the number of omitted words other than finiteness.

## 4. What this says about the dense example

For the [four-type law](interior.md#1-a-mixture-with-exactly-the-designated-tight-words) with fixed singleton frequencies, the subtable in (1) has the **whole** mixture simplex and exactly the matching words of that argument besides the identically zero slopes. By [the hit identity](interior.md#2-the-smaller-family-inside-one-slice), these words alone retain the smaller full direct price. The local body may be redesigned even as the radius goes to zero. Equation (2) prices this restriction at that center up to $`O(d)`$.

If instead **all** singleton probabilities at the center are at least an absolute $`\tau\gt0`$, each tight mode $01$ word selects at most $`2/\tau`$ labels since its mean hit count is at most two. Tight losses in the other modes are sums of singleton and pair readings with nonnegative coefficients. The singleton negative body at zero and individual coordinates therefore pay the subtable with at most

```math
                   k+d+\sum_{j=0}^{\lfloor 2/\tau\rfloor}\binom kj
```

factors, counting each distinct mode $01$ selection once. Adding $`e+1`$ pays all other columns locally. This is a polynomial bound for one center. Neither it nor (2) supplies a common cost across a growing set of centers. Compare [the earlier simultaneous neighborhoods](../om-kernel-radial/contacts.md), where a particular body and common dictionary cover many single-form centers, and [the one-word perturbations](edges.md). The full rate remains open. This is a hand argument with the [same direct scope and evidence pin](incidence.md#scope-and-comparison).

## Verification

[Lean 4.19.0](Center.lean) checks the nonnegativity of all common weights, the finite residual identity with nonzero denominator, and the atom inequality under the common step bound. All three axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The [exact block reweightings](interior-checks.md) test a particular instance of the lower direction. The affine section, common radius, cost and all-size implications are by hand. No external result on comparison bodies, independent verification or novelty claim is used.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Center.lean")
```
