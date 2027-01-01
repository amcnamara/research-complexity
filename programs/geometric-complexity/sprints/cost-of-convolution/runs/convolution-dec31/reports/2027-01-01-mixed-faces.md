# One family of mixtures tests successive choices of negative faces

**Supervisor result · convolution-dec31 · 1 January 2027.** Fix a single layout, one order array and one extension per subset, as in the [edge test](2027-01-01-paired-stars.md) at `19ff3ae9`. There is no change of layout during the test. The same positive inequalities have to serve convex combinations of the specified prices. The target support is linear throughout this region.

The previous negative example $`N_0`$ passes the large edge requirement with $O(D)$ inequalities. **Even adding together polynomially many copies with different sets of unused labels forces exponential positive width on this one region.** There need not be a single unused pair in common. The same bound allows any fixed number of further levels of convex hulls of polynomially many pieces and Minkowski sums. More generally we give a test of which motions can be confined to proper linear spaces, and a quantitative depth bound when such a restriction holds at each level.

This tests [faces and slack](../../../../../OBLIGATIONS.md). The definition of a small real lift does not require any of the stated decompositions. There is no new unrestricted order bound.

## The numerical requirement

Let $`C_n`$ be the moment hull of singles and pairs on $n$ bits, $`D=n(n+1)/2`$, $`r=\lfloor n/12\rfloor`$ and $`k=3r`$. Use [the specified prices](2027-01-01-paired-stars.md#padded-prices) and [second-part words](../tickets/cv-target-rows/rows.md#a-single-face-with-two-families-of-tests). For $`A\subseteq[k]`$ of size $r$, write $`u_A`$ for the price. Write $`x_V`$ for the word with active labels $`V\subseteq[k]`$, mode one and $`x_1=0,x_2=1`$. Two facts suffice.

* There is a common target winner. The deficit at $`x_V`$ is $`g(|A\cap V|)`$ where $`g(j)=(j-1)(j-2)/2`$.
* On every direction $e$, with coefficients linear in $e$ and fixed throughout the family,
```math
 u_A(e)=\alpha(e)+\sum_{i\in A} d_i(e)+
                  \sum_{\{i,j\}\subseteq A}\tau_{ij}(e).              \qquad (1)
```
Here $`\tau_{ij}(e)=-e_{v_iv_j}`$ on the physical pair slots in the normalized coordinates. We need (1) on the full ambient directions. The losses on the words alone would not certify it. Later restrictions use (1) with new linear coefficients and a common positive scale multiplying $g$.

For a nonempty polytope $Q$ let $b$ bound the number of common nonnegative column functions in a nonnegative factorization of
```math
 h_{C_n}(u)-u(x_V)+h_Q(u)-u(q),\qquad
 u\in\mathrm{conv}\{u_A\},\quad V\subseteq[k],\quad q\in Q.           \qquad (2)
```
Any positive real lift of $`R=C_n+Q`$ with $b$ inequalities supplies this by supporting multipliers and one fixed preimage per column. We use (2) even without a positive lift. The unrestricted problem charges both lifts, allows free equations and unbounded fibers with compact images, and requires the same pair at all signed prices and ties after arbitrary redesign.

## One restriction, with the order of choices explicit

Take finitely many nonempty polytopes $P$ in the space on which the prices act. Suppose the $`\tau`$ readings of all their edge directions are covered by a joint list of $M\ge1$ real linear spaces in $`\mathbb R^{\binom k2}`$, each of codimension at least $h$. Zero readings are allowed. Choose an integer $`t\ge1`$ with
```math
       L=\lfloor h/(4k)\rfloor\ \ge 2^{40}\big(t+\log_2(2M)\big).                           \qquad (3)
```
The constants here favor simple estimates. With all bodies and all spaces given first, there are new prices $`u'_J`$ in the **original convex hull** for every $`J\subseteq[t]`$, and one old word per $`Y\subseteq[t]`$, such that

1. The new deficit on that word is $`\epsilon g(|J\cap Y|)`$ for a common $`\epsilon\gt0`$, times the incoming scale. The new readings are quadratic in the membership bits of $J$ as in (1).
2. On **each** $P$ the entire maximizing face is the same for all new prices and their convex hull. The common faces can differ between bodies.

In particular if $Q$ is a sum of the bodies, one negative point serves all these prices and
```math
                              b\ge (3/2)^t.                         \qquad (4)
```
The common point makes all negative deficits zero. On those columns the factor rectangles cover $3^t$ disjoint entries and avoid singleton hits. The [checked Kaibel–Weltge estimate](../tickets/cv-check-target/review.md) at `495474b1` bounds each by $2^t$. A convex hull of $N$ such sums with the same list instead gives $`Nb\ge(3/2)^t`$ by choosing one maximizing sum per row and using a separate copy of the factors per sum. This uses the exact common column condition of the [one-point argument](2027-01-01-price-mixtures.md#a-necessity-after-redesign).

### Choosing the words

Use [the sparse checks](2027-01-01-paired-stars.md#a-fixed-family-of-columns-with-sparse-checks) with the present $t$ and $`m=16t`$. In that proof the size relation to $r$ was used for space only. The integer matrix $`A_0`$ has column sum eight, any $`\lfloor m/8192\rfloor`$ columns independent, and sum of squared row totals at most $2064m$. Here no weight restriction is needed. There are at most $`129^t`$ values on all $`2^{16t}`$ words by the row totals and arithmetic–geometric mean. Since $`2^{16}/129\gt16\mathrm e`$, the same shattering bound gives a binary fiber $`A_0x=f`$ shattering $t$ positions, also for small $t$. Use both literal positions $`x_i,1-x_i`$ for each bit and a pin $p$ set to one. Include the occurrence and ordinal labels from that proof, at most $2064m$ of them. With the pin these special labels number at most $`33056t+1`$. Inequality (3) leaves ample room for them and the masks below.

Every label outside this special set is independently set to zero with probability $1/2$, to one with probability $1/4$, and otherwise to a uniformly chosen one of the $2m$ literals. The draws specify functions on all words. Denote the positions drawn as zero by $F$. Require $`|F|\ge r+2`$. Since $`k\ge8L`$ and $`33056t+1\le k/16`$, this fails with probability less than $1/4$ by the binomial mean and variance. We prove below that a single draw also passes all space tests.

For $S$ away from $F$, of size at most $r$, let $`w_S`$ average the original prices on $S$ padded to size $r$ from $F$. On the new words the padding leaves the hit count unchanged. Use the following tight masks, including **every individual padding** of each.

* Use the pin alone and with any one other nonfiller. Do the same for every label drawn as one.
* Use every complementary pair, and that pair with any one more nonfiller. For a copied literal use also the pair consisting of the copy and the original opposite literal, with the same insertions.
* For each occurrence take its ordinal indicators together with the complement of its bit. For each ordinal take its indicators over the row. Use each such set $T$ alone, with the pin and separately with any one original literal.

Every mask has one or two hits. The largest row has at most $8m$ occurrences, so these tests fit. Choose a generic positive weighted average $w$ of the indicated individual prices. On any edge of any $P$ orthogonal to $w$, all indicated readings vanish individually. This avoids finitely many proper hyperplanes of weights. The proof below deals with any such direction $e$.

### Removing the padding without losing the random positions

Suppress $e$ in (1). For distinct $`i,j\in F`$ compare paddings exchanging $i$ and $j$ while keeping the pin. There are $r-2$ other fillers. Replacing one of them in both masks by an arbitrary label $`a\notin\{i,j,p\}`$ shows
```math
                \tau_{ia}-\tau_{ja}
              = \tau_{il}-\tau_{jl}                                  \qquad (5)
```
for any other filler $l$. Indeed the common $r-3$ fillers can avoid all displayed positions, and the second pair of masks is tight by the pin test. Thus there are numbers $`s_i`$ with $`\tau_{ia}=s_i+s_a`$ whenever $`i\in F`$ and $`a\ne i,p`$. For a filler take $`s_i=(\tau_{ij}+\tau_{il}-\tau_{jl})/2`$ using two other fillers. Equation (5) makes this independent of the choices. For a nonfiller other than the pin use $`s_a=\tau_{ia}-s_i`$. Choose $`s_p`$ arbitrarily.

Subtract $`s_i+s_j`$ from each pair coefficient and add $`(r-1)s_i`$ to each single coefficient. This leaves every reading unchanged. The padded readings are quadratic,
```math
              w_S(e)=c-\sum_{i\in S}\ell_i+\sum_{\{i,j\}\subseteq S}B_{ij}.
```
For nonfillers $i,j$ other than the pin, $`B_{ij}=\tau_{ij}-s_i-s_j`$. In fact adjusted pairs involving fillers vanish except possibly against the pin. Averaged filler singles are affine in the size, and the exceptional term is proportional to $`1_{p\in S}(r-|S|)`$. In particular (5) lets us keep the **zero draws too** when comparing all the random pairs. Merely ignoring a third of the coordinates could discard the whole codimension.

### The symmetric form on the surviving directions

Set $`B_{ii}=\ell_i`$ and adjoin index zero with $`B_{00}=c,\ B_{0i}=B_{i0}=\ell_i`$. On the original positive literals and index zero this symmetric array annihilates the relations $`A_0 x=f x_0`$ in each slot. More precisely each column lies in
```math
                U=\{(x_0,x): A_0x=f x_0\}.
```
Here is the check. A complementary pair has singles summing to $c$ and pair entry zero by its own mask and insertion of the pin, since the pin tests give $`\ell_p=c`$ and $`B_{ip}=\ell_i`$. Its two rows sum to row zero by insertions, including the diagonal by convention. For each $T$ its singles sum to $c$ by adjoining the pin. For any original literal $a$ outside $T$, inserting it gives $`\sum_{i\in T}B_{ia}=\ell_a`$. If it is inside, subtract the equality for its opposite from the total. Summing the occurrence equations and then using the ordinal equations gives the stated column relation, also for column zero by the singles equality. This is the [previous column proof](2027-01-01-paired-stars.md#what-a-surviving-edge-must-satisfy).

Consequently the core array defines a symmetric bilinear form $S$ on $`E=U^*`$, by factoring both slots of the array through restriction of coordinate forms to $U$. Write $`X_i`$ for the random linear forms on $U$, with one interpreted as $`x_0`$, zero as the zero form and a complemented literal as $`x_0-x_j`$. A copy and its original have identical rows because adding the same opposite gives row zero. A constant one has row zero's entries by the singleton and pair tests. For every two distinct random positions we therefore have
```math
                     \tau_{ij}=s_i+s_j+S(X_i,X_j).                    \qquad (6)
```
This includes repeated copies, opposite literals and both kinds of constants. For zero draws it follows directly from (5).

### One draw for all spaces

We use the symmetric rank argument from [selection, Sections 3–4](../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-geometry/selection.md#3-one-random-vector-tests-many-symmetric-forms-at-once) at `fbddb384f005e8feefaa83611ad14cb7a2d0e64c`. We give the estimates because the distribution, additive terms and price restriction have changed.

A random $`X_i`$ misses each proper affine hyperplane of $E$ with probability at least $`\eta=2^{-16}`$. For a nonzero right side the zero draw suffices. For a homogeneous equation given by a nonzero vector in $U$, the one draw suffices if $`x_0\ne0`$. Otherwise more than $m/8192$ entries of $x$ are nonzero by column independence. Either literal at any such entry works.

Fix a listed space. In its annihilator retain only the equations supported on pairs of random positions and killing every additive array $`(s_i+s_j)`$. These two requirements cost at most $`(33056t+2)k`$ dimensions. At least $3kL$ independent equations remain by (3). We show that on the array $`S(X_i,X_j)`$ they force $S=0$ with high probability, allowing $S$ to depend on every draw.

For a space $K$ of forms of positive dimension $d$, any injective linear $`J:E^*\to Y`$ and any linear $`A:K\to Y`$, put $`T_x(S)=A(S)+J(S(x,\cdot))`$. With $`\gamma=2^{-10}`$,
```math
        \Pr[\mathrm{rank}(T_{X_i})\ge\gamma\sqrt d]\ge\eta/2.           \qquad (7)
```
Indeed if the low-rank outcomes had probability greater than $`1-\eta/2`$, they would affinely span $E$. Subtracting one such outcome $z$ from the others gives a spanning set from which we choose a basis $`v_j`$ on which each evaluation has rank below $`2\gamma\sqrt d`$ by injectivity. Impose zero evaluations successively. The final kernel vanishes, so the number $p$ of strict drops satisfies $`d\le2\gamma\sqrt d\,p`$. At each strict drop take a surviving form from just before the drop with nonzero evaluation there. For these forms the evaluations at $`X_i-z`$ vanish on earlier basis vectors by symmetry. Each diagonal entry is nonzero with probability at least $\eta$. With probability at least $`\eta/2`$ there are at least $`\eta p/2`$ nonzero diagonal entries by expectation. The triangular matrix then gives rank at least $`\eta p/2\gt2\gamma\sqrt d`$ for $`T_{X_i}-T_z`$ since $`8\gamma^2\lt\eta`$. This contradicts the assumed probability by intersection with the low-rank event.

Order random pairs $`(i,j)`$ with $`i\gt j`$ lexicographically. Take an echelon basis with distinct last nonzero positions. At least $L$ first indices have at least $L$ pivots each, since otherwise there would be at most $2kL$ pivots. Keep $L$ such indices with $L$ pivots each. For one such row the equations have the form
```math
 S(X_i,Y_j)+A_j(S)=0,\qquad
 Y_j=X_j+\sum_{l\lt j} c_{jl}X_l ,
```
with $`A_j`$ determined by draws strictly before $i$. Until the $`Y_j`$ span $E$, each selected $j$ increases the span with conditional probability at least $\eta$ given the preceding draws. When that span is full, (7) applies at step $i$ to the current kernel of previous rows, by evaluating against the $`Y_j`$. At a success its square root of dimension falls by at least $`\gamma/2`$.

If conditional success probabilities are at least $`p_0`$ in $L$ steps, the probability of fewer than $a$ successes is at most $`\exp(a-p_0L/2)`$. For each success indicator $I$, the conditional mean of $`\exp(-I)`$ is at most $`1-p_0/2`$. Multiply by successive conditioning and apply Markov's inequality. Count an already reached goal as success. At the row step count a failed span as success too and bound these failures separately. This avoids conditioning on any future span. With $`s=\dim E\le16t+1`$ the total failure probability per space is at most
```math
             L\exp(s-\eta L/2)+\exp(2s/\gamma-\eta L/4)
                  \lt 1/(2M).
```
For example $`\ln L\le2^{-20}L`$ and $`2s/\gamma\le 2^{16}t\le2^{-24}L`$ here. The union bound with the filler count proves the simultaneous choice.

### Passing to the next prices

Take the successful draw and the generic average above. For every edge of every winning face, membership in a listed space and (6) now force $S=0$. Thus $c$, the singles and the pair entries on the original positive literals vanish on that direction. For $`J\subseteq[t]`$ let $`D_J`$ be the positive literals at the selected shattered positions in $J$. Each $`w_{D_J}`$ is constant on each winning face by connectedness of its edge graph. Put
```math
                u'_J=(1-\epsilon)w+\epsilon w_{D_J}.                 \qquad (8)
```
A single small enough positive $\epsilon$ preserves every whole winning face. There are finitely many outside vertices with strict gaps at $w$ and finitely many tests. The same faces then win throughout the new convex hull. For each $Y$ take a word of the fiber giving the specified trace, with the prescribed remaining bits. All masks of $w$ are tight on it, so (8) gives exactly the asserted loss. Quadratic dependence for **all** directions follows from the first and second inclusion probabilities of the uniform padding,
```math
       (r-|J|)/|F|,\qquad
       (r-|J|)(r-|J|-1)/(|F|(|F|-1)).
```
Mixed terms with one selected label have its membership indicator times the first probability. Nothing requires finding an optimum of an unknown target.

## Successive levels

This restriction can be used again after a whole level has common winners. Here is a geometric version permitting arbitrary ties, translations and shared children. At level zero allow any finite collection of polytopes meeting the joint edge hypothesis above, and their fixed translated nonnegative Minkowski sums. At further levels allow the sets
```math
      P=\left\{a+Bz+\sum_{i=1}^s z_i q_i:
              z\in T,\ q_i\in P_i\right\},\qquad
            T\subseteq\mathbb R^s_{\ge0}                            \qquad (9)
```
with $T$ a nonempty polytope and children from earlier levels. Each occurrence chooses its points separately. This includes a convex hull by using a simplex. It is a polytope since convex combinations use the weighted averages in each child when the resulting coefficient is positive, and zero coefficients can be ignored. Decomposing the weights and child points into vertices gives a finite generating set. Allow fixed sums again. Depth counts successive applications of (9). All inequalities in the two actual lifts remain charged. This structural hypothesis by itself assigns no discount to (9).

Suppose all earlier children have a common maximizing point each throughout the current prices. Choose those points once. Replacing $`q_i`$ by these points makes (9) a fixed affine image of $T$ with exactly the same support on the current convex hull, by nonnegativity. Every common winner of that image belongs to the original set and is a common winner there. Every image edge has a parallel nonzero image of some edge of $T$, by taking an exposing preimage face and using its connected graph.

After the first restriction keep $`k'=3\lfloor t/3\rfloor`$ of the $t$ positions and the subfamily of subsets of size $`k'/3`$. The whole convex hull remains available. Use the words with other trace bits zero. This restores (1) and the target hypothesis at a common positive scale. The linear maps on the weight polytopes are now fixed **before** selecting the next words. Spaces of dimension at most $d$ covering their edge directions give spaces of dimension at most $d$ in the current pair coordinates. Apply (3) to all images at that level at once. A child skipped by a branch still has its earlier winner, since each step only takes convex combinations. Repeat up to the root $Q$ and use (4) on the last full subset family.

For a concrete bound, let $`k_0=k`$. At step $i$ take
```math
         t_i=\lfloor k_i/2^{52}\rfloor,\qquad
         k_{i+1}=3\lfloor t_i/3\rfloor .
```
Require $`k_i\ge2^{55}`$, $`\log_2(2M_i)\le k_i/2^{52}`$ and codimension at least $`k_i^2/32`$ in the current pair space. These imply (3), and $`k_{i+1}\ge k_i/2^{53}`$. Here $`M_i`$ counts the spaces in one joint list at that level. A level of weight polytopes with at most $`M_i`$ edge lines in total meets the space condition, regardless of their vertex counts. More generally one can cover lines jointly within each weight polytope by larger spaces subject to the stated dimension bound. For $d$ levels above the leaves,
```math
                            b\ge(3/2)^{t_d}.                           \qquad (10)
```
Thus fixed depth and polynomial lists require exponential positive width. With polynomially many lines per level, polynomial $b$ requires depth $`\Omega(\log k)`$ under the initial space hypothesis. Indeed for $`d\le(\log_2 k)/106`$ all $`k_i`$ through step $d$ are at least $`\sqrt k`$ for sufficiently large $k$. These bounds apply to every redesign still satisfying the hypotheses.

## Adverse examples and price accounting

**The same negative examples under different choices of labels.** Consider the [box with the retained mask bounds](2027-01-01-paired-stars.md#one-negative-body-meets-the-face-requirement-cheaply) $`N_0`$ in that report, with its original $`\lfloor r/40000\rfloor`$ shattered positions. At least
```math
                2r-33056\lfloor r/40000\rfloor-1\ge r
```
nonfiller labels are unused for all large sizes. Call a set of $r$ of them $U$. Each retained mask uses at most one member of $U$. Its padding uses none. The same holds for the singleton bounds and optional extra pin price. Hence **no** pair coordinate internal to $U$ appears in those inequalities. This uses the actual coefficient of $`v_iv_j`$ in (1), which is fixed by the unrestricted second-part assignments. The only constraints on those coordinates are their individual box bounds.

The body is therefore a product of intervals on these coordinates and the remaining polytope. Its edges have pair readings in the space vanishing on those $`\binom r2`$ entries, or on individual coordinate lines. This gives codimension at least $`k^2/32`$ for all large sizes and at most $`1+\binom r2`$ spaces. The argument works for each permuted choice of the labels independently. Each body costs $O(D)$ negative inequalities, including the box. Sums of $p$ such bodies cost at most $O(pD)$ by products. Even for $`p=\binom k2`$ one can arrange that every pair is present in a mask constraint somewhere, by placing its two labels in the two positions of a complementary pair in one copy. The proof of (4) has no common unused-coordinate premise.

Such a sum still meets the previous projected vertex and escaping edge requirements for every included layout. At any selected average the projected face of a sum is the sum of the projected faces. Its vertex count is at least that of each summand, since a generic exposing direction selects a vertex of each and distinct summand vertices cannot give the same sum vertex. Indeed every decomposition of an exposed vertex must use each unique winning summand vertex. Use the sign choice for the lists in that layout and choose the generic average for the whole sum. The [edge argument](2027-01-01-paired-stars.md#one-sign-choice-against-all-the-lists) applies to every changing edge of that sum. Yet (4) holds for polynomial $p$ with $`t=\lfloor k/2^{52}\rfloor`$. It survives adding the [earlier pair permutahedron](2027-01-01-price-mixtures.md#two-controls-on-what-this-can-imply), with only polynomially many edge lines, or taking convex hulls of polynomially many such sums with the factor $N$ in the left side of (4). For any common addition to a supplied pair count its cost on each side separately.

**A limit of the first-level inference.** Put $`p=\binom k2`$. In the pair coordinates alone, take the pyramid with apex zero over the unit cube on $p-1$ coordinates at last coordinate one. Set all other moment coordinates to zero. This costs at most $`2(p-1)+2`$ inequalities by bounding the height between zero and one and every other coordinate between zero and the height. Its apex edges have readings up to sign $`(z,1)`$ for every binary $z$. A space of codimension $h$ contains at most $`2^{p-h}`$ such vectors by projection onto independent coordinates. Thus at least $`2^{h-1}`$ spaces are required even though this body costs order $D$. It fits the next level as the hull of a point and a box. This distinguishes the raw edge test from (10). On a point target two copies give an exact signed test at twice the displayed price. No universal conversion from an inexpensive lift to the layered hypothesis has been established.

## What the comparison changes

* The [earlier whole-space selection](../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-geometry/selection.md) chooses arbitrary exposing prices of a correlation face. Its rank estimate is the input to (7). Here the available prices all lie in one cone with linear target support. The exact-one masks and the filler identities recover the symmetric form on edge directions **inside these mixtures**. The result recovers a smaller slack test. It need not expose a smaller correlation polytope.
* The [cut-face depth test](../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/directions.md) at `be060ebd` and [integer-box bound](../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-29-192116-depth.md) at `720ed8d2` already restrict negative maximum depth on other inputs. The latter gives a stronger depth rate on its box. The present claim concerns (2) alone, with no positive lift required, and weight polytopes in (9) whose edge lines may be far fewer than their vertices. Earlier [small-lift depth controls](../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/deep-summand/result.md) at `4bb4e25a` caution against inferring shallow maximum depth from a row count. They give no verdict on all decompositions (9).
* [MixedFaces.lean](MixedFaces.lean) checks eight supporting scalar and finite-sum deductions, including the filler exchange, absorption of additive pairs, copy equality, weighted comparison and rank arithmetic. [mixed_faces.py](mixed_faces.py) checks the linear implications for every annihilating direction in 16 small copy patterns by rational row reduction. It uses 17,948 tight masks counting repetitions across patterns, 1,456 pair identities, 1,024 nested loss checks and 9,216 weighted comparisons. Keeping just one padding fails the tested filler identities. These checks concern small fixtures and individual deductions. Geometry, simultaneous selection, iteration, hypotheses and rates are hand proofs. Independent verification and priority remain open.

```sh
d=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/reports
python3 -B "$d/mixed_faces.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/MixedFaces.lean"
)
```

**Decision.** The restricted table obstructs these combinations of existing controls, even after varying their missing coordinates. We lack a bound relating the depth or the incidence spaces of (9) to the number of inequalities in an arbitrary redesigned negative lift. The reviewed $`\Omega(D\log D)`$ lower bound remains the unrestricted floor. Keep the [hour-three decision](2027-01-01-013431-hour-03.md) in place.
