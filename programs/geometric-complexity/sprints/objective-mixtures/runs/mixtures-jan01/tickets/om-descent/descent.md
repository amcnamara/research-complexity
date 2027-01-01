# Two vertices suffice when a mixture restriction loses enough dimensions

DESCENT · [Faces](../../../../../../OBLIGATIONS.md) · [Model](../../../../MODEL.md) at `8260d9f6d8e0fdb95caf9871c93a1034d85aece1` · Author proof, pending independent review.

At every surviving subset cube of size $d$, a positive width $b$ requires negative reading rank at least

```math
\binom{d+1}2 - O\big(\log^8(2b)\,\log^2\log(4b)\big).
```

The deficit is independent of $d$. The test uses only the numerical mixture table. There is also a version for small projected diameter. It needs neither a positive lift nor a decomposition, depth bound, edge list or input-space hypothesis on the added body. It **does** leave a case open. The rank can be nearly full, even at many successive restrictions. The argument does not yet charge that alternative beyond dimension. No counting floor for $B$ is assumed.

The main step is to realize a small signed error by **positive mixtures of actual masks**. Their target contributions can then be completed to a constant with a few extra nonnegative factors. On the negative side only a single scalar reading remains in the exact case. Its two extrema work across all the new tests.

## What constitutes a restriction

Write $`g(j)=(j-1)(j-2)/2`$. All prices used below are probability mixtures from the one layout. Keep one word $`x_Y`$ per $`Y\subseteq[d]`$, a nonempty list $Z$ of original negative vertices, one incoming scale $`\alpha\gt0`$ and one original mixture $`\lambda_J`$ for every $`J\subseteq[d]`$. Require the following.

1. The target loss at $`x_Y`$ is $`\alpha g(|J\cap Y|)`$ at $`\lambda_J`$.
2. Throughout the convex hull of these prices, the actual minimum negative loss on $Z$ is zero. Losing members stay on the list. The difference between two negative losses is affine on mixtures and at $`\lambda_J`$ is quadratic or lower in the membership bits of $J$.
3. The same nonnegative factors of width $b$ give all these entries. They come by restriction of the actual table, including the convex hull.

Divide rows by $`\alpha`$ in the argument. Write $`T_J(z)`$ for the normalized negative loss. Only differences are assumed quadratic. For a difference $`T_J(z)-T_J(z')`$ use its unique coefficients on the full cube,

```math
c-\sum_{i\in J} l_i + \sum_{i\lt j,\ i,j\in J} B_{ij}. \qquad (1)
```

Define its signed coordinates on labels $`0,\ldots,d`$ by

```math
y_{0i}=c-2l_i,\qquad y_{ij}=c-2l_i-2l_j+4B_{ij}\quad(0\lt i\lt j). \qquad (2)
```

There are $`p_d=\binom{d+1}2`$ such coordinates. Keep $c$ as a separate scalar. The claimed rank is the dimension of the span of the differences in (2). It also lower bounds the affine dimension of the corresponding physical negative face when the readings come from $Q$. Dropping $c$ in (1) instead of (2) changes the rank by at most one.

### Entry from the direct model

With $`j=|A\cap V|`$, the four modes $`(s,t)=(0,0),(0,1),(1,0),(1,1)`$ give respectively $`\binom j2,g(j),j+\binom j2,\binom j2`$ by substitution. The all-zero word always wins. Target support stays zero on the entire simplex. On any $r$ free labels, pad every subset uniformly to size $r$ using a disjoint set of $r$ fillers, zero on the chosen words. Use mode $`(0,1)`$, the chosen subsets of free labels and zeros elsewhere. This gives $`d=r`$, $`\alpha=1`$, all negative vertices and the whole subset cube. Filler inclusion probabilities are affine for singles and quadratic for pairs in the number needed. Terms with a selected label multiply an affine probability by one bit. Thus (1) holds on all negative differences. For $`r=1`$ no two fillers enter.

For a positive lift of $`C_n+Q`$, one fixed preimage per sum column and any supporting dual multipliers give the required factors. This follows from finite attained support and strong linear programming duality. The equation terms vanish and the constant at an optimum is zero even with unbounded fibers. Equal sums need not share a preimage. This checks $`B(n)\le V(C_n)`$ with the same $Q$ on both sides. No change to this one-way comparison follows from the smaller table. A factorization may freely vary its multipliers through the full signed kernel allowed by (3) of the model. We use only the entries, so every redesign and such correction is included.

The fixed-order comparison also checks out for the [specified extension](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-paired-stars.md#padded-prices) at `19ff3ae9718fda1dc943a945b74c47ec05f5613e`. Both images lie in the space of quadratic functions on the mask slice. The direct readings contain the constant, each single and each pair by coordinate evaluation. In the other direction, differences of displayed second-part words from the all-zero second-part assignment have precisely the direct readings. Words of weight one and two span the direct moment coordinates by subtraction. Hence linear sections of the common image transport the body at no increase in lift cost. For each image vertex fix one preimage, interpolating the old factors with fixed convex coefficients if necessary. This preserves every negative deficit and tie on mixtures. The second part covers all direct words by duplication. In reverse, first-part words need the common winner's negative factors and one additional factor for their fixed deficit. Thus $`B\le\widetilde B\le B+1`$ for that one array. The body can change and there is no inference about simultaneous arrays or unrelated ambient extensions.

### Iteration and a pyramid test

Pick a set of masks tight on **all** the intended next words and let $w$ be a generic positive average on them. Every difference tied at $w$ vanishes separately at each such mask. Avoid the finitely many proper tie hyperplanes in their simplex. Keep the full list $`Z_0`$ of winners there. For any finite set of proposed tests $`v_J`$ in the old hull, use

```math
(1-\epsilon)w+\epsilon v_J .                 \qquad (3)
```

One sufficiently small $`\epsilon\gt0`$ excludes all outside optimizers throughout the new hull by the strict gaps and finiteness. For each old loser compare with one fixed old winner. On $`Z_0`$, negative differences scale by $`\epsilon`$. If $`v_J`$ gives the required next target losses at relative scale $`\beta\gt0`$ and quadratic readings, (3) gives another restriction with scale $`\alpha\epsilon\beta`$. Each row is the composed probability mixture, each new word one old word and every negative column one old column. At depth $s$ multiply the incoming scale by $`\prod_{i=1}^s\epsilon_i\beta_i`$. No uniform lower bound on this product is needed. A surviving linear cut alone supplies neither the next masks nor common winners.

For instance, the [historical pyramid](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-mixed-faces.md#adverse-examples-and-price-accounting) on positive pair coordinates already has the apex as a common winner at the direct prices, since all pair coefficients there are nonpositive. Here is a variant on a free cube with pin $p$ and $`d\ge4`$ further labels. Let $Q$ be the pyramid with apex zero and base

```math
e_t+e_{tv_p}+\sum_{i=1}^d a_i e_{tv_i} -\sum_{1\le i\lt j\le d} a_{ij} e_{v_i v_j}, \qquad -1\le a_i,a_{ij}\le1 .
```

Bounding height between zero and one and each variable in absolute value by height costs $`2+2p_d`$ inequalities. The first tight mask $`\{p\}`$ ties **every** vertex on words with $`p=1`$. At the next tests $J$ on the remaining labels the maximum base reading is $`-1+|J|+\binom{|J|}2`$. The empty set selects the apex, singleton tests tie it with part of the base, larger sets exclude it. This remains true after (3). All $`p_d`$ nonconstant degrees of freedom survived. There is no common optimizer yet. Use next the tight mask $`\{1,2\}`$ on words with both these bits on. The maximum base reading is two. One base corner with all coefficients one now serves every subsequent subset on labels $`3,\ldots,d`$ at small positive perturbation. Its column is fixed, the final scale is the product of the two perturbation sizes, and $`d-2`$ labels remain. The example defeats inference from the first cut, without defeating the test itself.

## Finite alternative

Choose an integer $`t\ge1`$ and put $`m=2+t(t+1)`$. Suppose $`h\ge 2^{16}`$ is an integer and one of these tests holds for the **incoming** differences (2).

* Their rank is at most $`p_d-h`$. Use $`N_*=2h+1`$.
* There is a matrix $`Z_*`$ with $h$ orthonormal rows such that $`\|Z_*y\|_2\le\sqrt{h/(64N_*)}/(4\sqrt m)`$ for every difference. Use $`N_*=d+1`$.

Require

```math
\sqrt h\ \ge\ 2^{13}m^2 \left\lceil\log_2(512N_*/\sqrt h)\right\rceil .              \qquad (4)
```

Then

```math
2b+2\binom m2+1\ \ge\ \begin{cases} 2^{t/10} & \text{in the rank case},\\[0pt] 2^{t/12} & \text{in the diameter case}. \end{cases}                                                          \qquad (5)
```

The rank bound in the introduction follows by taking $t$ a sufficiently large constant times $`\lceil\log_2(2b)\rceil`$, so even the second right side beats $`2b+O(t^4)`$. In the rank case $`h=\lceil C t^8\log^2(2t)\rceil`$ meets (4) for a sufficiently large absolute $C$. If $`h\gt p_d`$ there is nothing to prove.

### Reduction of the labels

In the rank case take $h$ independent equations annihilating (2). Select the endpoints of $h$ independent columns of this matrix. If there are any other labels, retain one of them as anchor, choosing zero if it is among them. Thus zero is retained and the number $N$ of retained labels is at most $`2h+1`$. On the new words all omitted labels will copy the anchor, interpreted as the fixed bit zero if it is label zero. On surviving differences we will enforce that an edge with identified endpoints has reading $c$ and every other edge has the reading of its image. Hence, for a retained edge vector $`y'`$,

```math
y=L y' + c v
```

with $L$ copying distinct-endpoint readings and $v$ indicating identified pairs. The original equations composed with $L$ still have rank $h$, since none of the selected columns touches the spare anchor. Orthonormalize these rows, keeping the corresponding right side. They now say $`Z_* y' = a c`$ for a fixed vector $a$. In the diameter case use all labels, $`y'=y`$ and $`a=0`$. In either case write

```math
e=Z_*y'-a c,\qquad \|e\|_2\le \frac1{4\sqrt m}\sqrt{\frac{h}{64N}}.             \qquad (6)
```

Here $`e=0`$ in the rank case. The reduction adapts [EXTRACT section 2](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/existence.md#2-reducing-exact-codimension-to-a-small-ground-set) at `86e6345adaa72ef9607c703d3154ba84b74c1f48`. Retaining the scalar $c$ is important on this table.

### A quantitative input

Apply [EXTRACT, Selection sections 2–4](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/selection.md) at `fb0fdad00aa0b92ede98557f007aeae788981285` with $`r=h`$, $`N\le N_*`$ and $m$ as above to $`Z_*`$. We use its estimates **before** the bounded-error implication. They supply signs $`\sigma`$ with $`\sigma_0=1`$ by overall reversal, a Euclidean contraction $K$, $m$ distinct nonzero labels $I$ and $`s\ge h/(64N)`$. For the columns $`z_{ij}`$ of $`Z_*`$ put

```math
v_i=\sum_{j\ne i}\sigma_i\sigma_j K z_{ij},\qquad u_{ij}=\sigma_i\sigma_j K z_{ij}.
```

Let $V$ have columns $`v_i`$ for $`i\in I`$ and $U$ have columns $`u_{ij}`$ on pairs in $I$. With $`P=(V^\top V)^{-1}V^\top`$ the estimates give

```math
PV=\mathrm{Id},\qquad \|P\|_{2\to2}\le\sqrt{2/s},\qquad \|PU\|_{\infty\to2}\le 1/(8\sqrt m).                     \qquad (7)
```

Specifically $`V^\top V/s`$ has diagonal at least one and off-diagonal Frobenius norm at most $`1/2`$. For $`C=V^\top U/s`$ the squared incident and other sums $`B_1,B_2`$ satisfy $`256m^2 B_1+256m^3 B_2\le1/4`$. The sum $`\sqrt{mB_1}+m\sqrt{B_2}`$ bounds $`\|C\|_{\infty\to2}`$ and is at most $`1/(16\sqrt m)`$. Multiplying by the inverse Gram matrix in these units gives (7). The input is purely linear algebra. No diameter bound on individual pair entries has been imposed.

### Tight masks on actual words

On the $m$ selected **physical labels**, place two distinct pins $`p,p'`$ fixed to one, $t$ literals $`x_i`$ with their complements and one product bit $`z_{ij}^*=x_i x_j`$ with its complement for every $`i\lt j\le t`$. Here $`x_i`$ denotes a logical bit, distinct from the earlier word indexing. The $`2^t`$ logical words specify one old column word each. Every other retained label has sign $`\sigma_i`$ in the convention $`1-2x`$. Use the anchor copies already specified. These assignments precede the next mixture.

Take a generic average $w$ of all masks with one or two hits throughout these words. Work on any difference of negative winners there, so (1) vanishes separately on every such mask. Write $`B_{ii}=l_i`$.

* A fixed one $p$ has $`l_p=c`$ by its singleton and $`B_{pi}=l_i`$ by its pairs. For a fixed zero $i$, the triple with both pins gives $`l_i=0`$ and the triple with one pin and any other nonpin gives $`B_{ij}=0`$.
* For complements $`i,\bar i`$, use the pair by itself, then with a pin. This gives $`l_i+l_{\bar i}=c`$, $`B_{i\bar i}=0`$. Inserting any other label $j$ gives $`B_{ij}+B_{\bar i j}=l_j`$, also true on the pair by convention. If the anchor is a variable label, use the same opposite for each copy. Thus the copy has the original's entire row and single, including the pair between copies. This proves the identification in (6) for all omitted labels.
* For a product $`z=z_{ij}^*`$, the tight triples $`\{p,z,\bar i\},\{p,z,\bar j\}`$ give $`B_{z\bar i}=B_{z\bar j}=0`$. Hence $`B_{i\bar z}=l_i-l_z`$ and $`B_{j\bar z}=l_j-l_z`$. Substitution in the tight triple $`\{i,j,\bar z\}`$ gives $`B_{ij}=l_z`$.

For a target word itself take $`c=1`$, $`l_i`$ its bits, $`B_{ij}`$ their products. The same identities apply. Equations (6) and (7) will only be used to control **negative** differences.

For each $`i\in I`$, let $`d_i`$ be the single of its flip from the prescribed sign $`\sigma_i`$. This equals $`l_i`$ for sign $`+1`$ and $`c-l_i`$ otherwise. Write $`f_{ij}`$ for the corresponding pair of flips, expanding a complement by linearity, for example $`l_j-B_{ij}`$ if just $i$ is complemented. These readings can use whichever physical labels represent the flips. Treat a repeated literal as itself and a pair of opposite literals as zero. Pins give the constant $c$ or zero. No positivity of these numbers is assumed on differences.

### The remaining error is inexpensive in mixture weights

Let $`y^\sigma`$ be the vector of products of the prescribed signs. By (2) and the fixed outside signs,

```math
K Z_* y' = c K Z_* y^\sigma - 2 V d_I + 4 U f .                    \qquad (8)
```

Here $`d_I`$ is the vector of flip singles. Each internal pair contributes to both endpoint columns of $V$ and once to $U$. By (6) and (7),

```math
d_I=\tfrac12 P K (Z_* y^\sigma-a)c+2PU f-\tfrac12 P K e .          \qquad (9)
```

For $`A\subseteq[t]`$ the mask containing the corresponding positive logical literals has loss $`g(|A\cap Y|)`$ on word $Y$. Its reading (1) on a winning difference is $`\gamma_A c + w_A^\top d_I`$ by the product identities. Only the singles of the chosen bits and of their stored products occur with sign $`\pm1`$, so $`\|w_A\|_2\le\sqrt m`$. Substitution gives

```math
a_A c + \beta_A f + E_A,\qquad \beta_A=2w_A^\top P U,\qquad E_A=-w_A^\top P K e/2 .             \qquad (10)
```

By duality of the one and infinity norms, $`\|\beta_A\|_1\le1/4`$ by (7). By (6), $`|E_A|\le\sqrt2/8\le1/4`$ on **every pair** of winners, and $`E_A=0`$ in the rank case. An error bound on (10) for bounded $f$ would be insufficient. The coefficient bound permits exact cancellation even if individual negative readings are arbitrarily large.

### Positive mask correction and two fixed columns

For each flip pair choose two nonnegative combinations of original masks once. Their readings on winning differences are $`f_{ij}`$ and $`c-f_{ij}`$ and on the target words are some zero-one function $`F_{ij}(Y)`$ and $`1-F_{ij}(Y)`$. Each combination has total mass at most two.

Indeed for two distinct nonopposite variable literals $`u,v`$, the mask $`\{p,u,v\}`$ reads $`B_{uv}`$ and the two masks $`\{u\},\{p,u,\bar v\}`$ together read $`c-l_u+B_{u\bar v}=c-B_{uv}`$. A single literal $u$ uses $`\{\bar u\}`$ and $`\{u\}`$. Constants use the empty mask and $`\{p\}`$. These conventions cover repetitions, pins and opposite literals. Every mask is on the **incoming** full cube, possibly already a mixture on the original $r$-slice.

Start with the positive-literal mask of (10) at unit mass. Add the first combination with weight $`|\beta_{A,ij}|`$ for each negative coefficient and the second with weight $`\beta_{A,ij}`$ for each positive coefficient. Fill to total mass $`3/2`$ with $`\{p\}`$ and normalize. Call the resulting probability mixture $`v_A`$. Use (3), taking one sufficiently small $`\epsilon\gt0`$ for the entire list. After division by the **same** $`\alpha\epsilon/(3/2)`$, negative differences inside $`Z_0`$ are exactly

```math
\left(a_A+\sum_{\beta_{A,ij}\gt0}\beta_{A,ij}\right)c+E_A. \qquad (11)
```

Choose once a vertex minimizing and a vertex maximizing the scalar $`T_\varnothing(z)`$ on $`Z_0`$. Its differences are $c$. Use the minimum for nonnegative coefficients in (11), the maximum otherwise. At these respective fixed columns the normalized negative losses $`\delta_A`$ lie in $`[0,1/4]`$ by comparison with a true minimizer at (3), since that minimizer belongs to $`Z_0`$. They are zero in the rank case. This uses both signs, handles ties and permits the actual optimizer to change arbitrarily.

The normalized target entries are exactly

```math
g(|A\cap Y|)+ \sum_{\beta_{A,ij}\lt0}|\beta_{A,ij}| F_{ij}(Y)+ \sum_{\beta_{A,ij}\gt0}\beta_{A,ij}(1-F_{ij}(Y)). \qquad (12)
```

Use two copies of the $b$ factors, with columns at the two fixed vertices for each word, activating only the relevant copy in each row. The sum of (12) and $`\delta_A`$ has this factorization. To obtain a uniform shift, adjoin the two nonnegative column functions $`F_{ij},1-F_{ij}`$ for each pair. Add the missing complement of each summand in (12) with its same absolute coefficient. One all-ones column function then adds $`\eta-\|\beta_A\|_1-\delta_A`$ in row $A$, with $`\eta=1/4`$ in the rank case and $`\eta=1/2`$ otherwise. All new weights are nonnegative. This is a rank comparison after taking the actual entries. It claims no additional price direction. The resulting matrix is $`g(|A\cap Y|)+\eta`$ on **all** pairs, so its disjoint and single-hit entries are $`1+\eta,\eta`$.

Apply [Braun and Pokutta, ECCC TR13-056 revision 5, Theorem 4.4, page 14](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14) with $`\rho=1+\eta`$ to obtain (5). This external published input also has a [direct project check](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/entropy.md) at `b68593cc3391d01059190648b0045c729fdae37e`. The empty row is already present here. We stop at this shifted table. A further subset-cube iteration on (12) would require a new argument.

## Consequences and boundaries

* The proof applies simultaneously as a necessity to **every** restriction satisfying the entry conditions. Each contradiction can choose its own masks after seeing the entire coefficient space. There is no sum of overlapping ranks. Width, coefficients, hidden variables, kernel corrections and the number of ties have no caps. In particular $`\mathrm{xc}(Q)`$ must at least cover the affine dimension just obtained on the initial $`d=r`$ cube. This follows by mapping directions through the lift slacks, since any line annihilated by all inequalities and equations has zero output. This gives only an bound of order $D$ for small positive width.
* In the [mixed cut argument](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-mixed-cuts.md) at `37eca07c921aacacf8b7458c253a48b0ae2c019b` the restriction following (5) fits the entry conditions. If its first selection and vanishing steps hold, the projected rank in its negative case is at least $`p_d-h`$ by the rank comparison after (2) whenever (4) holds and (5) would fail. This replaces a deficit proportional to $`d(1+\log b)`$ by one depending only on $b$. This use is conditional on the historical first step. The present proof does not depend on that step.
* [Successive mixtures](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-mixed-faces.md) at `a15027aa27475cf4b7aa00504922400ba2805579` used a joint list of edge spaces or a depth condition for exact common winners. Its intermediate full cubes admit the present alternative without an edge list. The [earlier selection argument](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-geometry/selection.md) at `fbddb384f005e8feefaa83611ad14cb7a2d0e64c` permits general exposing prices and avoids many prescribed spaces by the whole span of a correlation face. Neither that exposure nor an exact image of the smaller hull is assumed here.
* [Joint readings](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/joint.md) at `2793c7213b0eeae88a38e7accce32b2189e4f763` and [orientation](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/orientation.md) at `86e6345adaa72ef9607c703d3154ba84b74c1f48` give a smaller polylogarithmic deficit in their full positive lift model, using bounds on actual tightened images. A numerical table need not supply that containment. Here (11) cancels the quadratic error on the negative side with real masks. The target pays for that correction in (12). The simplex example in joint readings still blocks counting repeated use of tight coordinates once.
* A large numerical width would transfer to the full price under the same hypotheses. In particular the [shared maximum comparison](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-triangular/review.md) at `51bd3f021dbd662e7dede1b4febe4adab645cb2a` gives total cost at most $`4(G+1)`$ for its $G$ gates. The small-width necessity applies to that pair's negative readings. There is no improved unrestricted gate or class conclusion.

**First missing implication.** No proof forces any cheap redesign to lose the required dimensions or have small normalized diameter on some surviving cube. The initial size, dimension of a cut, or count of available masks alone does not do this. A further test should force the cost of preserving nearly all the directions on many different cubes while deduplicating actual inequalities.

**Verification.** General derivation by hand. The quantitative selection estimates above are adopted from the pinned earlier proof, also discussed in the [grouped review](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/review.md#the-dimension-premise) at `b68593cc3391d01059190648b0045c729fdae37e`. That earlier verdict concerns its own grouped implication. Independent verification of this application and priority are open.
