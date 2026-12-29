# Changing matrices on both signs before the prefix scan

[One related construction](../l3-nullity-guards/deadlines.md#supply-one-deadline) at `cb93c1fc03eb26e267d7410b0ead264c0819664a` extends the equations on either side by fixed rows and tests a list of right sides with the same matrix. Its implemented calls require independence, and its tradeoff also considers small residual nullity. Does changing the matrices let a fixed small bank cover everything, if one only needs enough **actual decisions** to combine? Here the number of added rows can be arbitrary. We charge the number of distinct matrices and the lengths of the lists. Selection among them can be free for the lower bound.

## What a batch promises

Use exactly [the middle problem (1)](matrix.md#promise), with $`C=[B\mid t]`$. Take a marked dual $`C^*`$ whose rows are a basis of $`\ker C`$, with the same last position marked. Its equations with the marked column as target ask on $`\bar T`$ for the opposite answer. Indeed the solutions with the last coefficient set to one are

```math
 (B^\top x,1),\qquad B_T^\top x=0,\qquad t^\top x=1.
```

Such a functional exists exactly in the absence of a primal solution. This uses the row space of $C$ as the kernel of $`C^*`$ and the full rank of $C$ for uniqueness of $x$ from the whole word.

Choose an integer $`1\le b\le g`$. On either polarity fix a batch by appending **any** linear equations on the ordinary coefficient word and specifying $`L_i\ge1`$ allowed appended right sides. The old target and equations are retained. Each right side gives a positive decision on that side's permissions, required correct in its weight interval if the enabled nullity **after** appending is below $b$. In particular $`b=1`$ asks for independence. No guarantee is made outside this promise, beyond monotonicity. Each positive oracle uses the whole lower and upper weight limits of its polarity. The two weight intervals start at $M$ and $`M-g+1`$ respectively and have width $g$. Repeated batches with the same equations can pool their lists.

Consider the [robust use of positive oracles](../l3-nullity-guards/strips.md#the-two-directions-share-one-width-budget) in which the guarantee must work for every monotone completion. Grant all individual answers, with or without syntactic dualization, to any fixed combiner. It sees no other mask data. First consider the local goal of obtaining **one** batch with an attainable listed right side and residual nullity below $b$ on the feasible polarity of each required mask. We will rule out this local requirement on both signs, and then prove the stronger obstruction to arbitrary combination here. The local and combination tasks need not in general coincide.

If the two budgets, summed separately over all batches on their respective sides, both satisfy

```math
  \sum_i(1+\lfloor\log_2 L_i\rfloor)\lt s,\qquad
  s=\left\lfloor\frac{r}{b}\right\rfloor,\qquad
  r=\lfloor P/256\rfloor ,                                        \qquad (21)
```

there is a single matrix chosen before the batches with a positive and negative mask giving identical reports under allowed completions. Free testing of raw weight thresholds in a **positive** final combination also fails. The example uses $g$ nullity throughout the whole band. In particular for $`L_i\le2^{O(g)}`$ the worst-case number of whole batches needed by this method is

```math
                           \Theta(M/(bg)).                        \qquad (22)
```

Here the upper allows $`2^{10g}`$ right sides per batch and charges every answer in the combination. This statement counts whole batches and is separate from the size of a circuit implementing them.

## One matrix supporting both data spaces

Write $`a=bs`$, and keep $`d=\lfloor P/(256g)\rfloor`$ and the $g$ later groups from [the original example](matrix.md#three-parts-of-a-single-example). Fix any of their hyperplanes with the corresponding positive pairs. Their individual direction tests still work if these choices are made as in [the successive cuts](cover.md#one-simultaneous-counterexample). Replace the initial data part and $U$ by the following two families in disjoint bottom spaces.

**Primal data.** Use $b$ copies of the pair construction with $s$ data bits. Denote one local augmented matrix by $`H=[E\mid u]`$, of rank $`15s`$ with $`16s`$ ordinary columns. For each data word $y$ the ordinary solution $`v(y)`$ picks one of the two options in every position. Every distinct pair $`y,z`$ is realized by a mask $`J(y,z)`$ of size $`15s+1`$ and rank $`15s`$ with just those two solutions. Use this kind of mask in each primal component. Include all the local targets in the global target.

**Dual data.** In each of a further $b$ components put the $`16s`$ ordinary columns of $`H^*=[E^*\mid u^*]`$, a row basis of the kernel of $H$, in its own $`s+1`$ dimensions. Write $`u_i^*`$ for the local mark in component $i$. Include just $`u_1^*`$ from these components in the global target. Add $`b-1`$ enabled columns with bottom parts $`u_1^*+u_i^*`$ for $`2\le i\le b`$. No separate ordinary copy of any mark is needed.

For the **negative** mask enable in each dual component the complement of $`J(y,z)`$ on the $`16s`$ positions, independently choosing each component's words. These $`s-1`$ columns are independent. A dependence extended by zero at the mark would be a row combination of $H$ vanishing on the full-rank $`E_J`$. The mark $`u_i^*`$ is outside their span, since $`(v(y),1)`$ belongs to the row space of $`H^*`$ vanishing on the complementary positions. Thus the linking columns are independent modulo the enabled components and the first mark still cannot be obtained. In fact a linear combination of the links has even parity in the independent marks.

For the **positive** mask change just the first dual component. Take two ordinary columns corresponding to the two options for one nonconstant data bit of the encoded word. Their sum equals $`u_1^*`$ by the pair equation of $H$. They are independent as each is nonzero, as seen on the solutions choosing it, and the mark is nonzero. Extend them to $`s-1`$ independent ordinary columns, possible because the ordinary columns span the mark and together have rank $`s+1`$. This choice is fixed independently of the data words. The links remain independent modulo the enabled components by the other marks. The target is now obtainable. The comparison even has a cheap positive control, the AND of those two physical permissions. The negative complement of a pair union can never contain both.

**Complete and count.** Keep the $g$ later parts with their usual targets. Add $`g-b`$ permanent zero-bottom columns and $`g-1`$ optional columns on independent new bottom units with target zero there. Enable $`\Delta`$ optional columns at the corresponding layer. Use

```math
 K=M-16a-gd-2g+1,\qquad F=M-16a-18gd+1
```

top units and disabled fillers. The number of ordinary positions is $`K+32a+19gd+(b-1)+(g-b)+(g-1)+F=2M`$. The prescribed bottom coordinates use $`16a+b+gd+3g-1`$ of $`16a+gd+4g-1`$ available. As $`a\le r`$, the [same completion proof](matrix.md#complete-the-augmented-matrix-before-any-proposed-choices) gives all three global conditions simultaneously before the menus. It includes the global mark. At layer $`\Delta`$ both signs have

```math
       K+(15a+b)+(a-b)+(b-1)+(gd+g)+(g-b)+\Delta=M+\Delta
```

enabled positions. After removing the units there is one dependence per primal component plus the $`g-b`$ zero columns. Thus nullity is exactly $g$. Contraction of all top units preserves these bottom tests. Putting all these new parts before the later groups leaves counts (3) unchanged.

## The two affine descriptions

On each feasible side all the true coefficient words have the form

```math
               v_0+A y+D z,\qquad y\in\prod_{i=1}^b\{y_i,y'_i\},
               \quad z\text{ free}.                              \qquad (23)
```

Here each pair of distinct $s$-bit words may be chosen at will. The affine formula is fixed before these choices and injective on the full domain of $`bs`$ bits and the free bits.

* At the positive use the primal data. The $`g-b`$ permanent positions are free. The other nonunit terms are fixed and the top coefficients are affine functions. Formula (23) follows from the two-option encoding and independent rank extensions.
* At the negative use the dual data. The top units force the top coordinates of $x$ to zero. Its primal components vanish by full enabled rank. It must take value one on $`u_1^*`$ by the target equation, since it kills the other target summands which are in the local enabled spans. The links force one on every $`u_i^*`$. Therefore the word of local evaluations under $`H^*`$ must belong to $`\ker H`$ with last coordinate one and ordinary support inside $`J(y_i,y'_i)`$. There are exactly two possibilities, the prescribed pair. Each word determines the local functional uniquely by full row rank of $`H^*`$, through a fixed linear inverse on its row space. The remaining coordinates of $x$ range over a fixed space, independent of all data words, for this layer and these later groups. They contribute $`3g-\Delta-1-b`$ free bits since the annihilator has dimension $`m-(M+\Delta-g)=3g-\Delta`$ before the marked equation. Evaluation on the full matrix gives (23), including the filler positions. They are available on the complementary side. The last coefficient is fixed at one, so ordinary evaluations suffice for injectivity.

The two data choices do not interfere. The primal formula is independent of the other dual masks because the links and their components have a unique solution supported just on the fixed first pair there. The dual formula ignores all primal choices by full enabled rank. These observations also allow fixed precomputation of the free spaces. For the primal one can omit all the top units and the permanent free coordinates when testing the smaller representation after contraction. The displayed data words remain distinct and the description uses fewer free bits. On the dual side the evaluations on those positions are always zero.

## Restrict by the number of targets

Apply the next argument to the whole menu on one polarity at a fixed layer. Start with the entire data space $`Y=\mathbb F_2^{bs}`$. For a batch with added linear map $`Q_i`$ pass to the quotient by $`\mathrm{im}(Q_i D)`$. Let $`q_i(y)`$ be the resulting affine map of $`v_0+Ay`$ and project the list there too. A data point has a completion meeting a listed target exactly if its image is listed.

Keep $Y$ a nonempty affine subspace. Set $`k_i=1+\lfloor\log_2 L_i\rfloor`$.

* If $`q_i`$ has rank at least $`k_i`$ on the directions of $Y$, project its range further by $`k_i`$ independent bits giving all patterns on $Y$. Fewer than $`2^{k_i}`$ are listed. Restrict $Y$ to the preimage of a missing pattern, spending $`k_i`$ dimensions.
* Otherwise restrict to any nonempty fiber of $`q_i`$ on $Y$, spending fewer than $`k_i`$ dimensions.

There is a second proof of this step useful for [formal checking](Batch.lean). In binary coordinates of the quotient, whenever the current output varies, split on a varying bit and retain the side with fewer listed patterns, breaking ties arbitrarily. Both sides have data points. After $`k_i`$ such splits no listed pattern can remain. Stopping earlier because the whole output is constant also suffices. Each split costs one dimension by affinity.

These steps persist under every later restriction. Under (21), final codimension is less than $s$. Its direction space therefore meets each of the $b$ separate data blocks nontrivially. Take a point of $Y$ and a nonzero supported direction per block. The resulting product of pairs lies entirely inside $Y$. Use those pairs to specify the physical mask.

Each batch either has no feasible listed target or has constant projected image on the product. In the latter case each chosen direction $w$ lifts to a surviving difference $`Aw+Dz`$ for some free adjustment $z$, since $`Q_i Aw`$ is in $`\mathrm{im}(Q_i D)`$. Both endpoints of each such difference are supported in this very mask by (23). The $b$ differences are independent even if their adjustments vary by direction and batch, by injectivity in (23). They are in the original homogeneous space and killed by all the added rows of that batch. Equivalently each attainable listed target has solutions at all $`2^b`$ corners with suitable adjustments, so its residual nullity is at least $b$. This conclusion is unaffected by a subsequent projection of equations that is faithful on feasibility of the tested right sides and preserves the coefficient directions. A projection introducing new feasible targets could invalidate the first case.

The argument works at any layer on its own. To handle the entire band by the same pairs, charge the union of the batches after quotienting for each desired layer in (21). Even charging $g$ copies leaves the power obstruction for $`M^{1-\epsilon}`$ batches of polynomial list size per layer at any fixed $`\epsilon\gt0`$. In particular all stages in the included scan can still change their lists under the [separate dimension budgets](cover.md#one-simultaneous-counterexample).

## Opposite answers with identical reports

Use the primal adverse choice at $`\Delta=0`$ for the positive. Use the dual adverse choice at $`\Delta=g-1`$ for the negative. Both choices fit together on the same matrix by the independence of the descriptions. The masks can share all data choices aside from the change at the first dual component and the optional permissions.

For each side and every listed right side use the least monotone extension, taking the upward closure of its true positives within its promise. This is legal by monotonicity of span membership. On an infeasible polarity all such answers vanish, since appending equations cannot create feasibility. On a feasible polarity our tests place the input at the **lowest** weight for that side. No proper subset of it lies in the weight promise. At the point itself no listed positive is required, by the restriction argument. So all answers here also vanish. Any dualized outputs are identically one on these two masks. The reports coincide. Even a positive combiner also reading increasing functions of weight alone cannot accept the smaller positive and reject the larger negative.

This uses the promise convention essentially. A gate that recognizes more inputs outside the weight interval, or a proof that uses the actual values of the particular circuits at large residual nullity, can escape. Direct readings of raw permissions can already distinguish these examples. No necessity is inferred for a cover fixing only selected masks of the original port problem.

## Matching number of batches

On the primal alone append $`q=10g`$ independent random rows and list all $`2^q`$ targets. At any fixed input with original nullity at most $`7g`$, residual nullity at least $b$ requires some ordered independent $b$-tuple of kernel vectors to be killed. Union over fewer than $`2^{7gb}`$ tuples, with probability $`2^{-qb}`$ each. Thus one draw fails with probability at most $`2^{-3gb}`$. On success, OR over all targets gives the exact answer even under the completion convention. A true witness has one of the listed images. No infeasible right side can pass.

Take the least odd $`N\ge 8M/(gb)`$ trials and a majority. At any mask the chance of losing a strict majority of successes is at most $`2^{N-3Ngb/2}\le2^{-Ngb}`$. Union over all masks fixes one bank with the required majority at every mask. Apart from the calls themselves, even with no sharing of the ORs this uses $`O(N2^{10g}+N^2)`$ positive binary gates including the last threshold table. With actual cost $`s_{\rm batch}`$ per batch for its answers the full price is $`O(N(s_{\rm batch}+2^{10g})+N^2)`$. Bounds (21) and (22) apply even with arbitrary orders, different row counts and sharing of computation. They do not lower-bound this physical price.

For $`b=1`$ there is also an implemented comparison using [the independent trial](../l3-nullity-guards/labels.md) and [its residue price](../l3-nullity-guards/deadlines.md#price-after-sharing-residues) from `cb93c1fc03eb26e267d7410b0ead264c0819664a` as candidate inputs. Take $`10g\le\ell`$. The $`2^{10g}\le P`$ right sides cost together at most $`P^3 2^{g+O(\sqrt\ell)}`$ per draw with per-fixed-independent-mask error at most $`P^{-4}`$. This implementation is used directly **inside** the random draw. Its table circuit need not meet the robust promise for every independent mask before the outside vote. The combined per-input failure is at most $`2^{-3g}+P^{-4}\le2^{-2g}`$. With the same $N$ the majority error is at most $`2^{N-Ng}\lt 2^{-2M}`$, sufficient to fix all draws. The whole stand-alone positive supplier costs at most $`P^4 2^{g+O(\sqrt\ell)}`$. Under [the deterministic transfer](transfer.md#two-separate-prices) this costs at most $`P^6 2^{g+O(\sqrt\ell)}`$ on both closures, below $`P^8`$ with $`\ell-\log_2 g+O(1)`$ NOTs. This simple use of all right sides needs a smaller width multiplier than [the two-grid construction](../l3-nullity-guards/transfer.md#scaling-and-scope). The additional conclusion is the necessity of that order of repetitions in the robust model, even when the independence proofs use different numbers of appended rows and separate lists of size $`2^{O(g)}`$ for each draw. No extra trial necessity follows just from the price of a single common table.
