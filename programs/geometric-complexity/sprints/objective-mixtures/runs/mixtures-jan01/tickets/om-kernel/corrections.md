# How many correction directions must the factors admit?

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · author result.** In any neighborhood of any pure mask, at width $`b=O(D\log D)`$ the normalized feasible corrections in [equation (3)](../../../../MODEL.md#the-exact-subtraction-problem) have affine dimension $`\Omega(D\log D)`$. This much variation is visible on factors touching the zero columns of a single mixture. A disjoint set of the same order carries independent column changes there.

The distinction between feasible and selected corrections matters. Fix a ball around the pure mask. For **any selection**, either the chosen corrections have that order of affine dimension in the ball, or at every strictly positive mixture in the ball the chosen multipliers vary in that many dimensions under arbitrarily small changes of weights preserving the same row and subtraction. In the latter case the feasible corrections at each such mixture alone have that much freedom. A rule choosing identical coefficients on equal rows must pay the first cost. Without that rule (3) below still forces selected dimension $`\Omega(n/\log n)`$ at polynomial width.

The argument applies afresh to arbitrary real $Q$, columns and factors, with no restriction on branchwidth, changes of optimizer, redundant indices, ties or fibers. The price measures dimension on actual factor indices. It allows reuse across mixtures and gives no growth beyond $`D\log D`$ for $`B(n)`$.

## Fixed data and varying choices

Use $`r=\lfloor n/12\rfloor\ge 3`$, $`k=3r`$, $`D=n(n+1)/2`$ and the [direct layout](segment.md#model-and-scope-check). All words and all negative vertices, including losers, are columns of $F$. Write $`C\lambda=\sum_A\lambda_A c_A`$ for the linear map given by **any fixed** pure coefficients. For every positive subtraction choose any feasible $`v_\lambda`$ and put

```math
 d_\lambda=\Delta_\lambda v_\lambda,\qquad
 c_\lambda=C\lambda-d_\lambda,\qquad
 F^\top v_\lambda=\mathbf 1,\qquad c_\lambda\ge0.
```

At zero subtraction take $`d_\lambda=0`$. This is always feasible, regardless of any other kernel adjustments possible at zero. It is a convention for testing the positive subtractions alone. Indeed $`\Delta_\lambda=\min_q\sum_A\lambda_A T_A(q)`$ and the mixed row is the average of pure rows minus that constant, by the common target winner. The zero convention cannot make a claim about positive subtractions easier by adding extra directions.

Assume first that there is no common negative winner for all masks. Then every strictly positive mixture has positive subtraction, since otherwise one vertex has zero average of nonnegative pure deficits with every weight positive. The excluded case costs $`b\ge(3/2)^r`$ by the rectangle argument below.

Fix any pure anchor mask $`A_0`$ and a relatively open ball $U$ around its point mass, as small as desired. The selection and all the dimensions below can be restricted to $U$. The factors still represent the full table. Use the linear map on signed **weights** for the proof

```math
 P e_A=(1,u_A,h_Q(u_A)),\qquad
 \dim\mathrm{im}\,P\le p+1,\qquad p=\binom{k}{2}.
```

Indeed every singleton incidence on the layer of $r$-sets is the sum of its incident pair incidences divided by $`r-1`$, and the constant comes from all pairs. Only the final support coordinate can add a dimension. No signed weight is used as a tested mixture.

Write $`\rho_J W`$ for the dimension of a linear space $W$ after restriction to coordinates in $J$. Use the following spaces.

* $H$ spans differences of **selected** normalized corrections at positive subtraction in $U$.
* $`H_{\rm all}`$ spans differences of **all feasible** normalized corrections over all such mixtures in $U$ with these same $C$ and $F$. Both spaces lie in $`\ker F^\top`$.
* Fix an arbitrary strictly positive mixture $`\theta\in U`$ and an arbitrarily small relative neighborhood $`O\subseteq U`$ of it. Let $`E_{\theta,O}`$ span $`c_\sigma-c_\theta`$ for $`\sigma\in O`$ with $`P\sigma=P\theta`$. All of these have the identical table row and subtraction. The space lies in $`\ker F^\top`$.
* $X$ spans all columns of $F$. Put $`X_0=\{x\in X:c_\lambda^\top x=0\text{ for every mixture }\lambda\}`$. The codimension in $X$ is at most $`p+1`$. On individual columns the function of $`\lambda`$ is the common support $`h_Q(u_\lambda)`$ minus a linear reading of $`u_\lambda`$, whose span has dimension at most $p$.

In particular $`H+E_{\theta,O}\subseteq H_{\rm all}`$. Indeed, when $`P\sigma=P\theta`$, the vector $`(C\theta-c_\sigma)/\Delta_\theta`$ is feasible at $`\theta`$. The difference from $`v_\theta`$ is $`(c_\theta-c_\sigma)/\Delta_\theta`$. Thus this alternative use of the kernel is measurable **at one fixed mixture**.

## Local simultaneous estimate

Use the [direct order arrays](../om-outer/orders.md) of OUTER at `f3effb935e7cd1b30d4b230afdbd4c7a2c67639f`. Put

```math
 m=\lfloor(r+4)/2\rfloor,\qquad l=r-2,\qquad
 N=(m!/2)^l,\qquad L=\log_2 N,\qquad R_b(s)=\sum_{a=0}^s\binom ba .
```

Retain arrays in which position one precedes position two at every selector. For each array $`\pi`$, let $`I_\pi`$ be the positive support of the corresponding multiplier. Choose any winning negative vertex there. Let $`J_\pi`$ be the union of supports of the factor columns for its prefix words at that vertex, retaining only coordinates used by at least one order multiplier. These sets are disjoint **within** an array. All indices of $`J_\pi`$ make positive payments on actual columns at other arrays.

For any integer $`s\ge0`$, all but at most $`2R_b(s)`$ arrays satisfy both

```math
 \begin{aligned}
 \rho_{J_\pi} H_{\rm all} &\ge \rho_{J_\pi}(H+E_{\theta,O})
                      \ge s+1-(p+2),\\[0pt]
 \rho_{I_\pi} X_0 &\ge s+1-(p+1).
 \end{aligned} \qquad (1)
```

One exceptional list works for **every** $`\theta,O`$ after the initial choices. In the first line it suffices to use selected corrections at the positive-subtraction order rows, the base $`\theta`$ and arbitrarily close equal-row perturbations of it, taking all differences from $`v_\theta`$. Only finitely many perturbations are needed for each $`\theta,O`$. No additional choices of winners or assumptions on the final coefficients are required.

### Separating the contacts

Recall the short order argument. Give each position two labels and each selector two labels, fitting $`2m+2l\le k`$. For each ordered pair of different positions $`i,j`$, one mask contains the plus label of $i$, minus label of $j$, and for each selector $a$ its first label if $j$ precedes $i$ under $`\pi_a`$, its second otherwise. Relabel the ground set so that the mask for the ordered pair $`(1,2)`$ is $`A_0`$ on every retained array. This is possible because the relative order of those positions is fixed. Take $`\lambda_\pi`$ to be a common small positive fraction of the uniform average over all ordered pairs, with the remaining mass at $`A_0`$, so it belongs to $U$. On a test word take $`(s_{\rm bit},t_{\rm bit})=(0,1)`$, the pair $`(x_i,1-x_i)`$ for each position and only the first label of selector $a$ among selector labels. A hit count $`1+x_i-x_j+1_{\pi_a(j)\lt\pi_a(i)}`$ costs one exactly for an inversion, with zero otherwise. All pairs retain positive weight. Thus zero target loss means a prefix of that selector's order. The unique prefix of each size determines the order.

Let $Y$ be the span of the chosen order multipliers, and $`g_\pi`$ the sum of the prefix columns used at that array before dropping any coordinates. Define two lists of coordinate profiles indexed by arrays $`\tau`$,

```math
 M_i(\tau)=c_{\lambda_\tau,i},\qquad N_i(\tau)=g_{\tau,i}.
```

On $`J_\pi`$ all $`M_i`$ vanish at $`\pi`$. Their only common zero in this list of arrays is $`\pi`$. Indeed for any other array a prefix now loses, even if the negative vertex also loses, so its column has positive payment at some index in $`J_\pi`$. Likewise on $`I_\pi`$ the profiles $`N_i`$ vanish together exactly at $`\pi`$. For the latter statement use a prefix of the other array losing at $`\pi`$. No equality of preimages of coincident sums is used.

For either list the span of the indicated profiles determines that common zero. A span of dimension at most $s$ has a basis chosen from at most $s$ physical indices. There are at most $`R_b(s)`$ such subsets, so at most that many exceptions per list. Row and column rank agree, giving simultaneously

```math
 \rho_{J_\pi}Y\ge s+1,\qquad \rho_{I_\pi}X\ge s+1 .
```

The second implies the second line of (1). The first still counts the linear part of the prices and potentially all the freedom of the pure coefficients.

### Removing the linear part without assuming a common rule

Fix a linear section $R$ on the image of $P$. For each order mixture $`\lambda=\lambda_\pi`$ put

```math
 \sigma=\theta+\varepsilon(\lambda-RP\lambda).
```

Choose one positive $`\varepsilon`$ so small that all these finitely many $`\sigma`$ stay in $O$ with positive weights. Their mass is one and $`P\sigma=P\theta`$. The argument permits an arbitrarily small ball in the full simplex. It may use masks outside the order lists. Put $`v'_\theta=(C\theta-c_\sigma)/\Delta_\theta`$, which may depend on the order. Direct subtraction gives

```math
 \begin{aligned}
 c_\lambda
  &=CRP\lambda-\Delta_\lambda v_\theta
    -(d_\lambda-\Delta_\lambda v_\theta)
    +\frac{\Delta_\theta}{\varepsilon}
       \big((v_\sigma-v_\theta)-(v'_\theta-v_\theta)\big).
 \end{aligned} \qquad (2)
```

Indeed the final term is $`(C\sigma-C\theta)/\varepsilon`$. The first two terms have joint span at most $`p+2`$. The parenthesis with $`d_\lambda`$ belongs to $H$ even at zero subtraction, and the last term lies in $`H+E_{\theta,O}`$. Restrict to any $J$ before taking ranks. The bound for $Y$ proves (1). The exceptional lists depended on the profiles alone, so neither the neighborhood nor the linear section changes them.

### Consequences and limitations

In particular, shrinking the neighborhood around an arbitrary anchor does not diminish the order count. The same profiles give $`b\ge L`$ directly. For $`x=\log_2(2b/L)\ge1`$ take $`s=\lfloor L/(64x)\rfloor`$. For positive $s$, bounding the binomial sum by $`(\mathrm e b/s)^s`$ gives $`\log_2 R_b(s)\le L\log_2(32\mathrm e x2^x)/(64x)\le L/4`$. This uses monotonicity up to $b$, and the binomial estimate follows by expanding $`(1+s/b)^b`$. Zero $s$ is immediate. Since $`L=\Theta(D\log D)`$, at $`b=O(D\log D)`$ both lower bounds in (1) have order $`D\log D`$. The two ranks charge distinct sets of actual indices. In particular $`\dim H+\dim E_{\theta,O}\ge s+1-(p+2)`$ simultaneously for all the stated neighborhoods. If the selected coefficients are constant on each equal-price, equal-subtraction fiber, $`E_{\theta,O}=0`$.

Allowing a choice of coefficients based on the full mixture can move the cost. In the [second segment dictionary](segment.md#second-dictionary) the selected correction is constant while the target slots retain the whole distribution. On an interior fiber they change under every nonzero weight difference preserving $P$. That dictionary is exponential. It shows why erasing the last difference in (2) for arbitrary choices is invalid. Neither the rank of a feasible set nor the number of order arrays may be added again for each cell. Showing that every unrestricted selection itself needs counting-order correction dimension, or charging further factors beyond counting order, remains open here.

## An unconditional cost for the selected corrections alone

Even with the last alternative in (2), every choice of actual corrections in $U$ satisfies a separate bound. Write $H^+$ for the linear span of the selected normalized corrections there, $`h=\dim H^+`$. Then

```math
              b\binom bh\ \ge\ (3/2)^r. \qquad (3)
```

In particular at polynomial width, $`\dim H=h-1=\Omega(n/\log n)`$ for large $n$. For the equality of dimensions, evaluation on any one column of $F$ is one on all normalized corrections.

**Charging profiles to coordinate bases.** Write $`t(q)=(T_A(q))_A`$ for a vertex's list of pure losses. We have $`\Delta_\lambda=\min_q\lambda^\top t(q)`$. Count distinct profiles attaining the minimum on relatively open sets in $U$. Their closed cells cover $U$, since one can approach any tie by interior weights avoiding the finitely many proper equality hyperplanes. There is positive subtraction at these interior weights.

On $`H^+`$, all factor columns represent a single linear functional $`\phi`$ by pairing. It takes value one at each selected vector. For each counted profile choose a representing vertex $q$. Among coordinates positive in $`f(0,q)`$, take a basis of their evaluation functionals on $`H^+`$ and extend it by coordinate evaluations to a full basis $B$ with $h$ indices. In this basis $`\phi`$ has coefficients $`\alpha_i`$ supported on the first part, because $`f(0,q)`$ represents it. The entire coefficient list depends only on $B$. Throughout an open set of optimality, the selected multiplier vanishes wherever $`f(0,q)`$ is positive. Hence

```math
 \lambda^\top t(q)=\Delta_\lambda
     =\sum_{i\in B}\alpha_i (d_\lambda)_i
     =\sum_{i\in B}\alpha_i (C\lambda)_i.
```

The first and last expressions are linear and agree on a relatively open part of the simplex. They agree at every mass by affine extension. This pins the whole profile to the basis. In particular there are at most $`\binom bh`$ profiles. The $`\alpha_i`$ can have either sign. No optimizer or correction needs to be held fixed at the boundary.

**The rectangle count inside the same ball.** Use one pin in $`A_0`$, and split its complement into $r$ variable and $r$ filler labels. Use $`(s_{\rm bit},t_{\rm bit})=(0,1)`$, with just the pin and any subset $Y$ of the variable labels on. Write $`g(j)=(j-1)(j-2)/2`$. For each subset $B$ of the variable labels pad to size $r$ with fillers and mix its point mass into the anchor with a fixed positive weight $`\eta`$ small enough to stay in $U$. The target loss on this column is $`\eta g(|B\cap Y|)`$. For each row keep one minimizing profile from the counted list. Within a profile use the same vertex for every column and row. Dividing by $`\eta`$, this covers disjoint entries by at most $b$ rectangles per profile avoiding single hits. A common negative winner from the outset would need only one profile, even if every subtraction were zero.

For clarity, the [Kaibel–Weltge count](https://arxiv.org/pdf/1307.3543v6#page=3) allows at most $`2^r`$ disjoint entries per such rectangle. Delete the final bit on disjoint pairs, obtaining lists $`D_{00},D_{10},D_{01}`$. The last two cannot overlap, since crossing their original pairs would give a single hit. The first list united with either of the others consists of disjoint pairs from a projected rectangle with one final bit fixed to zero, still avoiding single hits. Their two sizes together count at least the original total. Induct from one entry at zero bits. Covering all $`3^r`$ disjoint entries gives (3). The argument also works if the corrections vary separately at every tie.

## Evidence and comparisons

* [Corrections.lean](Corrections.lean) checks the small-profile binomial count assuming separating zero sets, the rank sum, tight-coordinate vanishing, the linear perturbation, transfer at a common row and the scalar identity in (2). Six declarations passed Lean 4.19.0 at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. The geometry, order application, coordinate basis extension in (3), asymptotics and rectangle proof are hand arguments.
* [fibres.py](fibres.py) uses the unanchored order test at $`r=4`$, checking all 576 arrays on 18,432 word evaluations. The 144 retained arrays preserve their prefix contacts when adding mass 1,000 at the common anchor to 12 unit masses. Alternating differences on three slots with a fourth fixed give 36 distinct perturbations preserving the entire reading and subtraction at a strictly positive base. The integer check uses the second segment dictionary with relabeled endpoints, verifying the constant selected correction and the effect of using the nearby representative at the base. This finite test covers the algebra. The asymptotic estimate is a hand proof.
* [SPLIT's active rank](../om-split/orders.md) at `cf47aff1990803018b363831c81ca6c15104c773` already charges coordinate bases on the column side and distinguishes pairs of active sets. Here the first line of (1) prices subtraction and ambiguity on the other, disjoint set. The [robust payment review](https://github.com/amcnamara/research-complexity/blob/21fc73cb8b7730c42353d8df4bcfe66676b8310b/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-check-pay/review.md) concerns perturbations of payments at the original two-part tests. The [hidden cut argument](https://github.com/amcnamara/research-complexity/blob/236ffc57ab4353516e1784afa632d139bc92e4c3/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-hidden-cuts.md) tests branchwidth of column changes for actual lifts and gives a linear-cost cyclic control. Neither implies the correction estimate. No small width or numerical error hypothesis enters (1)–(3).
* The optimizer count compares with [one point per group](https://github.com/amcnamara/research-complexity/blob/5cb26f97436ee5a16be9c8e44627db583e8f5ff2/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-price-mixtures.md#a-necessity-after-redesign). The extra step is to charge distinct open profiles to bases of the actual signed corrections. [Gillis and Glineur, Definition 1](https://arxiv.org/pdf/1009.0880#page=3) and [Chistikov et al., Section 2.2](https://arxiv.org/pdf/1605.07061#page=4) impose equality of a factor's column space with the data column space in restricted nonnegative factorization. The present bound permits both factors to have excess rank.
* Structural comparison used the programs index and semantic search for kernel, subtraction and nonnegative factorization, plus the academic graph for restricted nonnegative rank. The local archive warned of a stale snapshot. The arXiv 316 supplement ran through 29 December 2026, the S2AG CS slice through 10 November 2026 with citing years since 2020, Crossref through July 2026. Sampled references and citations at `1307.3543`, `10.1007/s00454-014-9655-9`, `1009.0880` and `10.1016/j.laa.2012.06.038` include sparse or unmapped records. I checked the linked primary preprints for scope, without reconciling later editions. Independent review and priority remain open.

Replay from the root with the pinned adjacent Mathlib checkout.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel
python3 -B "$d/segment.py"
python3 -B "$d/fibres.py"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Corrections.lean"
)
```
