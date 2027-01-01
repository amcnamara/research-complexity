# How much do the smallest positive entries remember?

**Supervisor · tensor-prices-jan01 · 1 January 2027 · [slack and pin](../../../../../OBLIGATIONS.md).** Candidate at `7a35f1ed11b82c8938cae7462d7cb7d0b9386339`. In the [graph comparison](2027-01-01-175045-alignment.md) a polynomial-size body defeats exact tests within any prescribed polynomial edge distance of the winners. Here a different notion of proximity retains the **entire unrestricted question**, up to a fixed change in size. Sample prices near just one prescribed pure price. Test only strictly positive entries tending to zero, with a vanishing mean error and with a new dictionary allowed at each scale.

## A single average

Use the [direct known-winner table](../../../TRANSFER.md#1-the-actual-table) with $`r=\lfloor n/12\rfloor\ge6`$, $`k=3r`$. Fix any $`r`$-mask $`A`$ and pin $`i\in A`$ **before** the designer moves. Only test mode $`01`$ words selecting $`i`$ and an arbitrary subset of the $`2r`$ outside labels. Set unused bits to zero. Denote this list by $`X`$. Every such word has zero loss at $`A`$ and positive loss on every full-support law. Indeed, if a label outside $`A`$ is unselected, take it with $`A\setminus\{i\}`$ to miss the word. Otherwise three selected labels can be included.

The designer chooses any one nonempty real polytope $`Q`$ of lift cost $`a`$. At radius $`0\lt t\lt1`$ use prices from laws
```math
 \lambda_t=(1-t)\delta_A+t\mu .
```
Draw $`\mu`$ uniformly in the probability simplex of all masks, independently drawing a uniform word in $`X`$ and a uniform vertex of $`Q`$. All these mixtures have full support almost surely. For $`S=S_Q(\lambda_t,x,q)`$ define the error of a nonnegative comparison $`Y_t`$ by
```math
 L_t(Y_t)=\mathbb E\left[\mathbf1_{\{0\lt S\le\sqrt t\}}
        \min\{1,|Y_t/S-1|\}\right] .
```
Read the integrand as zero outside the indicated band. Demand just measurability of the error. Equivalently use upper integrals without a measurability condition. Charge at most $`b`$ nonnegative outer products between the row and the paired column, arbitrary at every $`t`$. No agreement is imposed elsewhere. Using only the displayed rows and columns is equivalent to permitting arbitrary values given by those factors elsewhere, by zero extension.

Write $`b_A(Q)`$ for the smallest integer $`b`$ admitting $`L_t(Y_t)\to0`$ **along some sequence** $`t\downarrow0`$. Write $`P_A(n)`$ for the minimum of $`a+b_A(Q)`$ over all redesigns with the usual free equations, affine maps and unbounded fibers. Then
```math
 B(12m)\ \le\ P_A(n)\ \le\ B(n)\ \le\ V(C_n),
 \qquad m=\left\lfloor\frac{2r-2}{3}\right\rfloor .                    \qquad (1)
```

The same bounds hold for any fixed sampling law with full topological support on directions and almost surely full-support mixtures, and with any fixed strictly positive probabilities on all tested columns independent of the direction. The upper inequality uses exact payment. The lower one survives both a changing dictionary and errors on exceptional sets of directions which can vary with the scale.

## Exact meaning at a fixed body

Let $`F`$ be the **whole face** of $`Q`$ winning at $`A`$. Use every vertex of $`F`$, even if it wins only on a boundary. Form the smaller table in the sense of restricting columns,
```math
 G(\mu,x,q)=M(\mu,x)+h_F(u_\mu)-u_\mu(q),
 \qquad x\in X,\quad q\in\mathrm{vert}(F).
```
Then
```math
                       b_A(Q)=\mathrm{rank}_+(G).                        \qquad (2)
```
The right side is exact on **all** directions $`\mu`$ in the simplex. In particular the upper bound in (2) can use a fixed set of column factors through all sufficiently small radii.

For sufficiently small $`t`$ no outside vertex wins at any sampled price. Its deficit at $`A`$ is strictly positive and all directional readings are bounded on the compact simplex. Finiteness gives a single threshold, and all outside deficits stay bounded away from zero. On $`F`$ the actual entries are exactly $`tG`$ by linearity, since both losses vanish at the anchor. They are bounded by $`t`$ times a fixed constant, so the band eventually consists precisely of $`X`$ paired with the vertices of $`F`$ almost surely. This also proves (2) from above. Any bandwidth tending to zero with bandwidth divided by $`t`$ tending to infinity works.

For the reverse, take the finite list of vertices of all closed optimizer cells of $`F`$ in the direction simplex, retaining lower-dimensional cells. Exact width on that list is exact width on the entire simplex, by affine interpolation on each cell. Let the directions on the list be $`\mu_j`$. Fix a positive integer $`l`$. Every relative neighborhood of radius $`1/l`$ of a $`\mu_j`$ has positive probability. At sufficiently small error along the sequence, each such neighborhood contains a full-support direction at which **all** the tested face columns have relative error at most $`1/l`$. Indeed, otherwise the mean is at least the neighborhood probability times the smallest column probability divided by $`l`$. One radius works for the entire finite list. Under upper integrals the same pointwise lower bound on a measurable neighborhood of full-support directions suffices.

Choose one such direction per row at that radius and let $`l`$ grow, taking radii tending to zero. The restricted comparisons divided by their radii have width at most $`b`$ and converge entrywise to the exact finite table by continuity and boundedness of $`G`$. The rows can move independently because **each finite matrix comes from a single dictionary**. All nonnegative summands are bounded by the corresponding totals. Take a common convergent subsequence of summands, padding by zeros as needed. Nonnegativity and the vanishing two-by-two minors persist. Every nonzero limit summand splits at any positive pivot, so the limit still has width at most $`b`$. No bounds on the factors individually are necessary. This proves (2).

In particular, below this exact width some positive error floor holds **uniformly over all dictionaries and all sufficiently small radii** at fixed $`Q`$. Otherwise one could select the sequence just used. This is a per-body statement. It supplies no uniform numerical tolerance across competing bodies.

## A larger copy inside one tie

Choose $`3m`$ of the outside labels for a smaller mask universe and two more outside labels $`j_1,j_2`$. Fix $`r-m-2`$ fillers in $`A\setminus\{i\}`$, possible by the choice of $`m`$. For a smaller $`m`$-mask $`C`$ let $`D_C`$ consist of $`C`$, both extra labels and the fillers. Use as direction $`\mu`$ the pushforward to the $`D_C`$ of any smaller law. For a smaller word $`(s',t',V')`$ select $`i`$, the labels of $`V'`$, and the extras according to $`s',1-t'`$. On $`D_C`$ the pin is absent. The loss is
```math
 g\big(|C\cap V'|+s'+1-t'\big),\qquad g(j)=(j-1)(j-2)/2 .
```
This gives every smaller word, even its zero word, although all the large probes had strictly positive word loss almost surely. Duplicate irrelevant bits by copying columns.

The reading $`u_{D_C}(q)`$ is a quadratic in the smaller mask indicators with coefficients linear in $`q`$. Since $`m\ge2`$, the pair indicators span these readings on the fixed layer. Divide incident sums by $`m-1`$ for singletons and the pair sum by $`\binom m2`$ for the constant. Negating the resulting coefficients in the smaller pair slots gives a linear image $`Q'`$ of $`F`$ preserving every reading. Every vertex of $`Q'`$ has a vertex preimage on $`F`$. Fix such a preimage for all laws. Thus $`G`$ contains the entire smaller joint table, retaining each losing deficit and all ties. The face costs just one free equation in the original lift and projection adds no inequalities. This proves (1).

In fact if a nonnegative supporting multiplier vector at $`A`$ has $`u`$ positive components, the lower comparison gives $`B(12m)\le a-u+b_A(Q)`$ for that lift of size $`a`$. Each indicated inequality is tight on every lift preimage of $`F`$ and can become a free equation. There is no deduction for the comparison factors at the anchor, since they need not pay anything there.

## What this decides

* The tests of superpolynomial cost, the proposed $`2^{\Omega(\sqrt n)}`$ rate and uniform growth beyond $`D\log D`$ are each equivalent for $`P_A`$ and $`B`$. Use (1) and $`12m=(2/3)n+O(1)`$ for uniform lower rates. Every sufficiently large smaller integer $`m`$ occurs, so a polynomial upper bound for this average also transfers back to $`B`$. No new lower rate follows just from the comparison.
* Requiring exact agreement everywhere on all columns whose vertex wins **somewhere**, even on a single boundary tie, already costs at least $`B(12m)`$ including the lift. The same holds for exact agreement on every sufficiently small positive entry at fixed $`Q`$. This is why the graph-ball result does not resolve these tests. Requiring an ordinary constant relative tolerance at each size instead allows the [flags construction](../tickets/tp-escape/flags.md#5-losing-values-and-the-price-of-equality) after dilation.
* The fixed physical scale matters. Even keeping a single shape, if its dilation can be reset for every radius the flag predictor with $`d=\binom k2`$ terms is exact at all contacts. At fixed $`t`$ every strict loss eventually leaves the band as the dilation grows. Bounded convergence makes $`L_t`$ arbitrarily small. The predictor itself is independent of the dilation. Thus swapping the body choice and the small-radius limit destroys the restriction used in (1). Concentrating the direction law at just one point likewise allows width one by tabulating one row.

## Attribution and verification

The exposed-face restriction and two control bits build on [SWITCH's chamber construction](../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-switch/chambers.md#2-the-whole-smaller-model-on-one-face) and the [prescribed facet review](../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-facet/review.md). The former kept fixed singletons and an ordered chamber. Here the directions vary freely, which permits the larger bank. The new part is the exact limiting price under a single average, with arbitrary refitting, errors on moving exceptional sets and no zero entries tested. Compare [PRICE's perturbation argument](../tickets/tp-price/limit.md), concerning regularized covers on a fixed body. This argument uses no external preprint. No independent verdict or priority claim.

[Shell.lean](Shell.lean) reuses [the product limit lemma](../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-coeff/Contact.lean). At trust zero the four added declarations check pivot splitting, the common finite dictionary limit with moving probes, the scaling identity and a finite column sum bound. Only `propext`, `Classical.choice` and `Quot.sound` appear in their axiom reports. The probability argument, polyhedral geometry and asymptotic transfer are hand proofs. [Exact control](shell.py) tested 172,032 unperturbed word entries and 49,152 strictly positive entries in the band on a three-dimensional cube, including 36,864 actual losses. The matching 49,152 far entries were excluded. The fixture samples finitely many directions.

```sh
python3 -B programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/reports/shell.py
set -eo pipefail
dir=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/reports
proof=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-coeff/Contact.lean
(echo "import Mathlib.Algebra.BigOperators.Ring.Finset" && git show ee0e8a44278c3a8d93d22d27becdbdc2104812d1:"$proof" && cat "$dir/Shell.lean") |
  (cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin)
```
