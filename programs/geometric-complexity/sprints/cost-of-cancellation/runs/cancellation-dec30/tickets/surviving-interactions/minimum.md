# Minimum real support and the crossing test

Two decisions need to be kept separate. A small graph with the **full** crossed identities would be sufficient to obtain a dimension-minimum real example up to a factor two. On a proper linear family of weights we can give an explicit minimum example at counting cost. This second statement allows every order and genuine incident endpoints but loses independent weight increments.

## A conversion preserving paired differences

Use a homogeneous signed scalar graph with $`G`$ hinges, gaps $`s=Lw+Nh`$, output $`\ell^\top w+c^\top h`$, $`h=[s]_+`$. In this section $`w`$ includes the full prices. Assume that at each test center there are designated pairs of compatible words giving the desired linear differences on the tested prices. This holds in particular for actual incident comparisons. A word is compatible if it uses strict winners on all strict comparisons and either bit on a tie. These words alone would not justify claiming true gradients for the original scalar function.

First replace $`Lw`$ by independent raw prices $`x\in\mathbb R^G`$. Use the polytope

```math
 K(b)=\left\{z:0\le z_i\le b_i+\sum_{j\gt i}N_{ji}z_j
                       \quad(1\le i\le G)\right\}.
```

Choose $`b`$ so the upper bounds are strictly positive for all feasible suffixes both here and for $`K(b+c)`$. Working backwards, each already chosen suffix polytope is bounded, so sufficiently large $`b_i`$ works. The scalar support of $`K(b)`$ is $`b^\top h(x)`$ where $`h(x)=[x+Nh(x)]_+`$. This is the triangular cube identity [uniform cost (1)–(3)](../uniform-cost/cubes.md) at `4448b49025b64b90868e8493df51e546f64e0346`, reviewed [here](../check-triangular/review.md) at `51bd3f021dbd662e7dede1b4febe4adab645cb2a`. Indeed for each feasible $`z`$,

```math
 b^\top h(x)-z^\top x
   =\sum_i\left((b_i+(N^\top z)_i)h_i(x)-z_i s_i(x)\right)\ge0.           \qquad (22)
```

Equality permits either endpoint of a tied interval and requires the appropriate endpoint at a strict gap. A word $`\sigma`$ choosing endpoints gives a vertex $`z_b(\sigma)`$ by backward substitution. It gives the linear coefficient of $`b^\top h`$ on that word and depends linearly on $`b`$. For any prescribed strict gaps $`s`$ one can set $`x=s-N[s]_+`$. Thus every word is strict on an open set and every compatible word at a center has such a set incident to it. This uses independent ambient prices. The corresponding relative price patch in the original graph need not contain that continuation.

Take the single product hull $`K(b+c)\times K(b)`$, once for all orders, and the fixed price map $`w\mapsto (Lw,Lw)`$. For an ordered pair of words $`\sigma,\tau`$ take the two vertices

```math
 \big(z_{b+c}(\sigma),z_b(\tau)\big),\qquad
 \big(z_{b+c}(\tau),z_b(\sigma)\big).
```

On every price, the pulled-back difference is exactly

```math
 \big(z_c(\sigma)-z_c(\tau)\big)^\top Lw .                               \qquad (23)
```

This is the original word difference because the direct output row cancels. Each pair is incident at its specified center. The same two copies serve all pairs. The second component can depend on the partner, so this construction preserves the list of paired differences, without identifying all occurrences of a common endpoint as a single lifted vertex.

Both factors are full-dimensional since every upper bound is positive at every feasible suffix. There are $`2G`$ maxima and the dimension is $`2G`$. In any cheaper graph, after taking the homogeneous limit a nonzero price direction would annihilate every raw comparison row. The output would be linear on that line, contradicting positive width. This proves exact minimality even for finite uniform absolute error. No binary vertex constraint or bit complexity conclusion is asserted for these real polytopes.

Thus allowing this real minimum family costs at most a factor two for the paired crossing problem. Conversely, restriction along a fixed price map gives an ordinary scalar graph with compatible words on the price image, possibly without open incident words **in that image**. The construction supplies no all-price identity with correlation support. The common positive terms affect the values and the full faces.

## A counting-size example on additive weight matrices

Use all positions of the [grid (1)](transfer.md) and

```math
 X_{lj}=s_l+v_j,\qquad |s_l-1|\lt 1/(16q),\quad |v_j|\lt1/(16q).         \qquad (24)
```

Here $`s_l`$ denotes a weight parameter, distinct from a graph gap. We use the unique representation with $`v_1=0`$ and the displayed open bounds on the other parameters. Read $`s_l=X_{l1}`$ and $`v_j=X_{1j}-X_{11}`$ by fixed linear maps. The case of constant weights is included. Both the independent row and independent column variation are included locally. The parameter space has dimension $`p+q-1`$.

The graph will produce terminal gaps

```math
 g_{ij}= C_{ij}-\sum_{l:u_{il}\lt j}s_l
                 -\#\{l:u_{il}\lt j\}\,v_j .                             \qquad (25)
```

The displayed formula is for the **linear form on a word** at $`u`$. No position is given as input. All terms involving the positions are selected by the following construction. Read the unit as the selector single price divided by the fixed penalty. Hence every constant denotes a homogeneous linear input.

1. Read $`B_{il}`$ from the true price. It lies within $`1/8`$ of $`u_{il}`$. For a number $`r`$ within $`1/8`$ of a nonnegative integer at most $`q`$, recover its bits from largest to smallest. The bit of value $`2^h`$ on the current remainder is
   $`\min\{1,[2(r-2^h+3/4)]_+\}`$. Subtract $`2^h`$ times this bit before continuing. The remainder retains the same error. The clipping comparisons are strict and the bit has constant value on an open neighborhood at unit scale. This takes $`O(\log(2q))`$ maxima per position.
2. For selector $`i`$, give left record $`l`$ key $`(p+1)u_{il}+l`$ and payload $`(s_l,1)`$. Add one marker of key $`(p+1)j`$ and zero payload for each right label $`j`$. The keys are distinct integers. Apply an [Ajtai–Komlós–Szemerédi sorting network](https://doi.org/10.1145/800061.808726) ([journal](https://doi.org/10.1007/BF02579338)) of $`O((p+q)\log(2p+2q))`$ comparators. Move both payloads through each comparator with a constant number of maxima. Indeed
   $`\psi(z,d)=[z+Md]_+-[Md]_+`$ equals $`z`$ for $`d\ge1`$ and zero for $`d\le-1`$ when $`|z|\lt M`$. Take $`M=16(p+q+1)`$. With $`d`$ the second key minus the first, the lesser key gets the second payload plus $`\psi`$ of the first minus second payload and $`d`$. Obtain the other payload by subtraction from the sum. Sorting keys themselves uses one maximum and free linear operations.
3. Take the two running sums at the sorted positions. Reverse the comparator sequence on these sums using the same saved key differences. All payload differences remain smaller than $`M`$. This returns to each marker the sum of the earlier $`s_l`$ and their count. The keys guarantee precisely the strict inequality in (25). Extract the count bits as in step 1 with bound $`p`$. Apply each bit to $`v_j`$ by $`\psi(v_j,2\,\mathrm{bit}-1)`$ and combine by powers of two. This yields (25). It also handles empty buckets and the positions zero and $`q`$.
4. Take one terminal hinge per $`g_{ij}`$. The preprocessing is strict on the tested centers. On a given word, keys, counts and clipping bits affect no payload slopes because each transfer is identically a wire selection in a neighborhood. Thus when the fixed word of $`u`$ is evaluated at the prices of $`u'`$ in (24), its linear gap is exactly $`\sum_l(A^j_{il}(u')-A^j_{il}(u))X_{lj}`$. At the original center every terminal gap is zero.

Use just one triangular cube (22) with independent ambient inputs for all gaps and with the original raw rows as the fixed input map. Set terminal widths to one, then choose positive widths for the preprocessing as above. The terminal gates have no later dependents. At each order fix the single strict preprocessing word. For the prefix of length $`k`$ in the right order of selector $`i`$ use terminal bits one just on $`(i,j)`$ with $`j\gt k`$. The consecutive before-minus-through differences now give (25), since the common preprocessing contribution cancels. In particular these pairs are even consistent along each right chain. Every selected word is genuinely incident in the ambient cube. The scalar computation takes $`\Theta(D\log D)`$ maxima at balanced sizes and is **dimension-minimum**. The upper estimate counts the forward and reverse routes, every auxiliary clip and every terminal. The lower order follows also by the full-record count below. This is an all-real support of a real triangular cube. There are additional tied completions and there is no claim of equality of full faces with correlation.

## The small example and the rank premise

With $`v_j=0`$ and all $`s_l=1`$, a change in any position changes the winning face of the cube. Indeed the two orders disagree on a recovered bit, hence on a strict comparison of the preprocessing, so no common winning vertex can use that coordinate at both ends of its positive-width interval. The same holds for (24). Therefore in **any** signed redesign computing this cube support the complete ternary record determines the whole order at these centers. This follows by the directional derivative [whole-face argument](../scalar-records/records.md#3-signed-scalar-work) at `4912abeb9d7a7895ca7728534c7d49556113ffff`.

Apply the complete-record part of [the replay estimate (4)](../interval-entropy/boundary.md) at `c9f5c59c2a90e3ac56ef54a89448f1db48dac6a0`. On any subset $`F`$ where any supplied signs are fixed, eliminate them for value replay by (3), including the option of removing ties for this count alone. If the remaining labels are in local pieces of length at most $`\ell`$ with joint observed incoming affine dimension $`r_F`$, then

```math
 \log_2|F|\le r_F\log_2(2\mathrm e\,2^\ell G/r_F).
```

The right side is zero at zero dimension. At counting cost, $`|F|\ge(q+1)^{\epsilon a}`$ forces $`r_F=\Omega_\epsilon(D\log n/\ell)`$, even with optimized local subtractions, ordering and elimination. Thus small budget, minimum size, the entire equal-weight grid and even both additive families of increments are consistent with refusal of low **full-record** rank on every such part.

The precise failure of transfer is visible already in a two-by-two rectangle. A variation supported at $`(2,2)`$ alone is invisible to the readings $`X_{l1}`$ and $`X_{1j}`$ in (24). If only the comparison of left label two with right label two is reversed at one selector, the true difference includes that entry while (25) subtracts only the additive reconstruction. This can be tested at fixed words by evaluating at the order having that left label **after** right label two, using the word of the order having it **before**. In the first order the corresponding $`C`$ coefficient of this entry is zero, so the discrepancy is one in magnitude. The true $`B`$ changes but has zero coefficient in the selected linear form. This is why the independent $`pq`$ directions and the off-column spanning requirement in [the rank proof](transfer.md) cannot be dropped. No low-cost example satisfying the full crossing table has been obtained here.

## Small checks

[control.py](control.py) uses a fixed adjacent comparison schedule for its small examples. All comparisons use integer scaling by 256. It checks every pair and right column on one selector at the constant center and two additive perturbations, with 36,864 tests for $`(p,q)=(3,3)`$ and 589,824 for $`(4,3)`$. It also exhibits the one-unit discrepancy under an independent variation of the second diagonal entry. A separate four-gate recurrence checks (23) on every one of the 1,296 compatible word pairs over 81 prescribed gap vectors. The small schedule checks transport only. The asymptotic comparison count uses the cited sorting theorem.
