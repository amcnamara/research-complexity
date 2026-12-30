# Counting inequalities whose optimal multipliers change

**PAYMENT · [Slack](../../../../../../OBLIGATIONS.md) · Author proof.** Use [the experiment, (1)](cells.md#1-experiment-and-conclusions) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1`. A lift and one preimage per atom are fixed across tests. A slot is responsive at a test when its affine multiplier has nonzero slope vector $`v_i`$. Let $N$ count the distinct inequalities responsive at some test and nonzero at some chosen atom. Lower bounds on $N$ also apply when counting every responsive inequality. Write $`\rho\gt0`$ for the common radius in $`\|\theta\|_\infty\lt\rho`$. The center payment at an atom is $`\sum_{i:v_i\ne0} w_i F_i`$. Count a responsive inequality's entire center payment. All estimates use actual loss multipliers and allow new lifts and sections.

* On the full block body $`K_k`$ the largest possible common radius is $`1/(pd)`$ with $`d=m^2`$. On the one-selector piece $`M_k`$ it is $`1/m`$.
* At each radius up to that limit the minimum mean center payment at each label and test is $`\rho d/4`$ on independent uniform bank words. Attaining all minima simultaneously costs exactly $`3pd`$ responsive inequalities on the atoms. The minimum can be much smaller than half the mean loss.
* Even for a general outer body, mean payment below twice this minimum by a constant factor forces $`N=\Omega(pd)`$. At radius $`1/m`$ on the active piece, $`N\ge 3pd/512`$ without any additional payment premise. Neither lower bound requires a norm hypothesis.

For $pm\gt1$ the last radius exceeds the limit imposed by the full guard. An arbitrarily small neighborhood alone does not give the quantitative premises in the last point.

## 1. Radius and sharp mean

Nonnegativity throughout the open box is equivalent to $`w_i\ge\rho\|v_i\|_1`$, by approaching its corners. Thus on each chosen atom, coefficient comparison gives

```math
 \sum_{i:v_i\ne0} w_i F_i
 \ \ge\ \rho \sum_i \|v_i\|_1 F_i
 \ \ge\ \rho \|A\|_1 .
 \qquad (1)
```

Every entry of $A$ has mean absolute value $`1/4`$. On an atom with a single mismatch and all ones opposite, $`L=1`$ and $`\|A\|_1=m`$, giving the active upper limit.

For the full body fix $X$ to all ones at each label. If $`p\ge2`$, take all guard selectors equal to one, all distinct selector pairs $`1/(p-1)`$ and every selector-bank reading one. Set the mixed matrix to zero. This is feasible with $`H=L=1`$ and $`A_{ab}=-p`$. For $`p=1`$ set the selector and its products to zero and the mixed matrix to all ones. This gives the same $`L=1,\ \|A\|_1=pd`$. The slack identity applies at any lift of these points, forcing $`\rho\le1/(pd)`$.

**Attainment.** On the active piece use the unsplit bit cells of [the one-bit lift](cells.md#3-a-simultaneous-stable-replacement), keeping the exact projected body via equality of outputs. Per mismatch cell change the intercept $`1/m`$ there to $\rho$, retaining the same slope. Pay the remaining fraction $`1-m\rho`$ of each mismatch with price-independent multipliers on the active bounds $`0\le X_{ja},Y_{ja}\le s_j`$. These bounds may be added explicitly at cost $`4pm`$. Thus a responsive cell pays exactly $\rho$ times its absolute contribution to $A$ on the atoms. The construction works on every fractional table. It has norm budget $`d/2`$ and the common box can be as large as $`1/m`$ in the absence of the guard.

On the full $`K_k`$ use the corresponding scaled active construction inside a lift of $`K_1`$ joined to a minimum lift of $`K_k`$. The guard weight is $`\lambda`$. Pay the scaled excess of $H$ over $`\lambda`$ and all guard mismatches as in [the first construction](cells.md). For each guard reading $`z=A_{ab}^{G}`$ we have $`-p\lambda\le z\le\lambda`$. Both $`p\lambda\pm z`$ are sums of guard slacks. Indeed for $`z=y-\sum_j q_j t_j`$ with $`0\le y,t_j\le\lambda`$ use $`y+\sum_j(\lambda-q_j t_j)`$ for the plus sign and $`(\lambda-y)+(p-1)\lambda+\sum_j q_j t_j`$ for the minus sign. Here $`q_j`$ denotes the relevant chosen bit and $`\lambda`$ is a weight slack. Put $`R=1/(pd)`$ and use

```math
 \frac{R+\theta_{ab}}{2}(p\lambda+z)+
 \frac{R-\theta_{ab}}{2}(p\lambda-z)=\lambda/d+\theta_{ab}z .
```

All multipliers are nonnegative in the full box and can be summed on repeated slacks. The guard loses strictly at positive weight there. These payments vanish at every lift of a one-selector atom. This realizes (1) with equality on the atoms, with total cost at most $`\mathrm{xc}(K_k)+4pd+O((p+m)^2)`$. The same relative bound as [the growing-block theorem](blocks.md) at `b208774fd70b0256e169c37a3b123368d24e4d56` therefore holds under these sharper specifications.

**Counting at equality.** Since the uniform law has full support, equality in the mean implies equality in the triangle inequality at every atom, in each coordinate. In the coefficient identity $`A_{ab}=\sum_i v_{i,ab}F_i`$, positive and negative parts separately recover the positive and negative parts of $`A_{ab}`$.

To isolate label $j$ and cell $`11`$ of pair $`ab`$, fix $X$ everywhere with bit $a$ zero at $j$ and one elsewhere. Take the positive part. To isolate $`01`$, reverse the bit choices and take the negative part. For $`10`$ fix $Y$ with bit $b$ one at $j$ and zero elsewhere and take the negative part. Thus the same $N$ slacks cover three single-label cell indicators per pair per label.

Any positive rectangle in this last matrix uses a single label. With $u,v$ distinct positions on the two sides it has at most $uv$ rows and $`4^m/2^{u+v}`$ columns. Thus its area is at most $`4^m/4`$, the size of one row support. This gives $`N\ge3pd`$. In the construction exactly these three cells per pair and label respond on atoms.

## 2. A spectral estimate that tolerates large individual entries

Draw a row by choosing a uniform test and a uniform mixed coordinate $`(a,b)`$, independently. Draw a column by choosing a uniform label $j$ and independent words $x,y$, independently of the row. The left bits are fair, the right bits have probability $`0\lt\alpha\lt1`$ of one, with all bits independent. Write $`\eta_j=1-2q_{ja}`$ if label $j$ fixes $X$, and $`1-2q_{jb}`$ if it fixes $Y$. For any constants $`|c_{abj}|\le1`$ define

```math
 G=\eta_j(2x_a-1)(y_b-\alpha),\qquad
 \sigma^2=\alpha(1-\alpha).
```

The same calculation works with every side fixed to $X$. For any real row function $f$ and column function $g$,

```math
 \left|\mathbb E[c_{abj}G f g]\right|
 \le \frac{\sigma}{\sqrt{pd}}\|f\|_2\|g\|_2 .                          \qquad (2)
```

Indeed, conditional on the coordinate the $`\eta_j`$ are orthonormal in the tests. Conditional on the label, the $`(2x_a-1)(y_b-\alpha)/\sigma`$ are orthonormal in the words. The sums of squares of the corresponding coefficients over all triples are at most $`d\|f\|_2^2`$ and $`p\|g\|_2^2`$, respectively. Apply Cauchy–Schwarz and divide by $pd$.

For $`g\ge0`$ let $`T=|f|g`$. Clipping at one gives

```math
 \left|\mathbb E[c_{abj}G\,\mathrm{sgn}(f)\min(1,T)]\right|
 \le \frac{\sigma}{\sqrt{pd}}\sqrt{\mathbb E T}.                       \qquad (3)
```

To see this, factor the clipped product in a continuous auxiliary coordinate $s$,

```math
 \min(1,T)=\int_0^\infty
 [s\le |f|]\,g[sg\le1]\,ds .
```

Absorb the sign into the row. Apply (2) at each $s$, then Cauchy–Schwarz over $s$. The integrated squared norms are $`\mathbb E|f|`$ and $`\mathbb E g`$, whose product is $`\mathbb E T`$. A zero column contributes zero. This integral is just a finite sum over intervals between breakpoints. The same bound holds for unsigned clipping by replacing $f$ by $`|f|`$. Summing over $N$ slots, each with its **own** constants $`c_{abj}`$, costs at most

```math
 \kappa=\sigma\sqrt{\frac{N\,\mathbb E\sum_i T_i}{pd}}.                 \qquad (4)
```

No second moment bound on the products has been used.

## 3. Stability of the count under excess mean payment

Use $`\alpha=1/2`$ and suppose the mean in (1) over tests, labels and words is at most $`(1+\epsilon)\rho d/4`$ with $`0\le\epsilon\lt1`$. Then

```math
 N\ \ge\ \frac{(1-\epsilon)^2}{8(1+\epsilon)}\,pd .                     \qquad (5)
```

Write $`A_{ab}=P^+-P^-`$ from positive and negative parts of the row coefficients times the nonnegative slacks. The target positive part is $`B=[\eta_j=1]x_a y_b`$. We have $`P^+\ge B`$ and $`P^++P^-=|A_{ab}|+2(P^+-B)`$. The first inequality in (1) gives mean excess $`\mathbb E(P^+-B)\le\epsilon/8`$. Clip each positive term separately at one, obtaining a sum $`P'`$ still at least $B$, since $B$ is binary. As $`2G=1`$ on the target and $`|2G|=1`$ everywhere,

```math
 (1-\epsilon)/8\le\mathbb E[2G P']
 \le \sqrt{N\,\mathbb E P^+/(pd)}\le\sqrt{N(1+\epsilon)/(8pd)} .
```

The middle step is (3) summed on the positive terms. This proves (5), allowing very large occasional overpayments.

## 4. The full active radius, even without minimizing the payment

Use only tests fixing $X$ everywhere, with uniform independent specified bits. Take $`\alpha=3/4`$ as a test of the exact coefficient identity. This auxiliary law leaves the definition of stability and the payment minima in Section 1 unchanged. Put $`\chi=2x_a-1`$, $`e=[x_a\ne q_{ja}]`$, $`V=y_b-3/4`$. Then $`A_{ab}=\eta_j e y_b`$ and $`G=(2e-1)V`$. For $`f_i=v_{i,ab}`$, $`g_i=F_i`$, let

```math
 M=\sum_i T_i,\qquad M'=\sum_i\min(1,T_i),\qquad
 R=\mathbb E(M-M'),\qquad D_0=\mathbb E[(1-e) M'] .
```

Suppose $`\mathbb E M\le C/2`$, $`1\le C\lt13/12`$. For a box of radius $`1/m`$ this holds with $`C=1`$ automatically. Indeed $`\rho d\,\mathbb E M\le\mathbb E L=m/2`$ by (1). The same reasoning works with $`C=1/(m\rho)`$ whenever this is in range. We claim

```math
 N\ \ge\ \frac{3}{512 C}\big(1-12(C-1)\big)^2 pd .                     \qquad (6)
```

First $`M'\ge e y_b`$ by the triangle inequality and the binary target. Also $`G\ge-3/4+(1-e)/2`$. Applying (4) to unsigned terms gives

```math
 \kappa\ \ge\ \mathbb E[G M']
 \ \ge\ 3/32-\frac{3}{4}(C/2-R-3/8)+D_0/2 .                             \qquad (7)
```

Here $`\mathbb E[e y_b]=3/8`$ and $`\mathbb E[G e y_b]=3/32`$.

For each slot and fixed $`a,j`$ choose $`c_{abj}=\pm1`$ predicting $\chi$ by its majority under the column law at $j$ weighted by $`g_i`$. Break ties arbitrarily. Under the product weight $`T_i`$, conditional on $`a,b,j`$, the row sign $`\eta_j`$ is independent of $\chi$. Its error predicting $\chi$ is at least that of the majority. The error event for $`\eta_j`$ is exactly $`e=0`$. Thus

```math
 \sum_i\mathbb E[T_i [c_{abj}^{(i)}\ne\chi]]
 \le\mathbb E[(1-e)M]\le D_0+R .
```

Test the signed identity against $`\eta_j V`$, obtaining $`\mathbb E[\eta_j V A_{ab}]=3/32`$. Clipping the signed terms loses at most $`3R/4`$. Replacing $`\eta_j V`$ on each clipped term by $`c_{abj}^{(i)} G`$ loses at most $`3(D_0+R)/2`$ by the preceding error estimate. Therefore (4) gives

```math
 3/32\le\kappa+\frac{3}{4} R+\frac{3}{2}(D_0+R).
```

Combining with three times (7) gives $`\kappa\ge (3/128)(1-12(C-1))`$. Substitution in (4) proves (6). This test is useful at a radius where the mean bound from total loss alone gives $`\epsilon=1`$ in (5), hence no positive conclusion there. No large-radius property is asserted for general outer bodies.

## 5. Evidence and limits

[Paid cells, Section 3](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-191502-paid-cells.md#3-one-affine-family-of-actual-payments) at `00e4f45e80b0b3a2ce6fb05445173586aa57780b` supplies the initial split of the mismatch. The new interval allocation minimizes the responsive part and works up to the obstruction in the actual guard. [RED's mask comparison, Section 2](../mf-red/masks.md#2-a-rank-one-inequality-for-the-half-unit-threshold) at `7a727ed4a36aaa6705ef7c572cacb35fd9669ea1` also uses orthogonality of masks and mixed signs, on a shifted cell matrix. Here the coefficients can cancel, the error is in mean, and (3) and (7) treat unbounded products and a slot-dependent choice of signs. The proof uses no hypothesis about violations of projected cell inequalities.

Compare Fawzi and Parrilo [Theorems 1–2](https://arxiv.org/pdf/1210.6970#page=3), bounding nonnegative rank by a squared nonnegative nuclear norm ratio with Frobenius normalization or specified weights. Here the argument controls individually clipped correlations by first moments of the original terms. Semantic searches included spectral clipping, rectangle corruption and approximate nonnegative rank. In the [snapshot described earlier](cells.md#4-boundaries-and-verification), both arXiv 1210.6970 and [the DOI](https://doi.org/10.1007/s10107-014-0837-2) yielded nine incoming S2AG and two incoming Crossref matches, zero outgoing S2AG and two outgoing Crossref matches. Search and journal comparisons are incomplete. No priority or independent verification claim.

[Exact arithmetic](payment.py) checks 3,267 guard terms, 1,463 closed three-cell rectangles, 6,144 atom payments, 1,296 interval pairs and 128 signed spectral estimates including large entries. [Lean](Payment.lean) checks the guard and residual algebra, threshold intersection and summation, majority comparison and final constants. The reported axioms are `propext`, `Classical.choice` and `Quot.sound`. The orthogonal estimates, conditioning, application to all sections and global proofs are by hand. The tests do not supply a common column after changing optimizers or any lower bound on a signed graph.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-payment
python3 -B "$d/payment.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Payment.lean")
node graph/github_math.cjs "$d/payment.md"
```
