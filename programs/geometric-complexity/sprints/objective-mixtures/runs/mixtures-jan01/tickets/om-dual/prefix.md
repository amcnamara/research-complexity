# A signed witness from two order arrays inside the mixture family

**DUAL · [slack](../../../../../../OBLIGATIONS.md) · author argument.** For every nonempty real polytope $Q$, even without charging its lift, the [mixture table](../../../../MODEL.md) needs

```math
 b\ge 2(r-2)\log_2(m!),\qquad
 r=\lfloor n/12\rfloor\ge 3,\qquad m=\lfloor(r+4)/2\rfloor .
 \qquad (1)
```

This proves $`B(n)=\Omega(D\log D)`$ as a lower bound, where $`D=n(n+1)/2`$. For every narrower nonnegative dictionary $F$ there is a mixture and **one** signed vector $z$ with

```math
 \mathbf 1^\top z=1,\qquad Fz\ge0,\qquad S_\lambda^\top z\lt0.
 \qquad (2)
```

The positive mass uses at most $`(r-2)(2m+1)`$ columns at one maximizing vertex. There is just one negative column. If $F$ works on pure rows, (2) forces a strictly positive subtraction at this mixture. The bound survives arbitrary redundant rows within the budget and any signed corrections in the kernel. The [full-pair counting review](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` counts independent orders at other prices. The point here is to realize the orders by **averaging only the supplied masks**. This gives no higher order for the full pair.

## Checking the model

I used [MODEL](../../../../MODEL.md) at `8260d9f6d8e0fdb95caf9871c93a1034d85aece1`. With $`k=3r`$, $`j=|A\cap V|`$ and $`g(d)=(d-1)(d-2)/2`$, substituting a moment word gives deficits

```math
 t(1-s)+(s-t)j+\binom j2=g(s+1-t+j)=\begin{cases}
 g(j)&(s,t)=(0,1),\\[0pt]
 \binom j2&s=t,\\[0pt]
 j+\binom j2&(s,t)=(1,0).
 \end{cases}
```

These are nonnegative at every integer hit count. The zero word always wins. Every target deficit therefore averages linearly. Keep all vertices of $Q$ with the true loss $`T_\lambda(q)=h_Q(u_\lambda)-u_\lambda(q)`$. Taking the minimum of the averaged pure losses on those vertices gives exactly the row subtraction $`\Delta_\lambda`$ in (2) of MODEL. Subtracting the equations for any pure average and any feasible mixture coefficients gives (3) there when $`\Delta_\lambda\gt0`$. Conical separation in the finite column space gives its dual. At zero subtraction the pure average suffices. On any closed cell for a fixed maximizing vertex the entire row is affine, so the convex hull of the cell's extreme rows suffices there, including overlaps.

For a full positive lift choose one preimage for each sum, keeping coincident columns separate if desired. Its inequality slacks work by finite-dimensional linear programming duality. The support is attained in the compact image even with unbounded fibers, so the optimal dual is attained with zero constant remainder. Equation residuals vanish. Charging the same $Q$ gives $`B(n)\le V(C_n)`$. This direction cannot import a lower bound on $`V(C_n)`$.

The [specified old extensions](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-paired-stars.md#padded-prices) at `19ff3ae9718fda1dc943a945b74c47ec05f5613e` have quadratic mask readings at one fixed order array. Their differences of displayed second-part words from the common tight word give the negatives of the deficits above. In the direct display, weight-one and weight-two words span all moment coordinates by subtracting singles. The $t$, $`tv_i`$ and $`v_iv_j`$ slots give the constant, singles and pairs up to signs. Hence both linear reading maps have the same image, the restrictions of quadratics to the slice. Lifting a basis of this image in either display maps any added body to the other without increasing its lift size. Support and every loss agree at corresponding points. Each image vertex has a vertex preimage since a convex combination yielding an extreme point uses only its preimages. The direct words and the old second part give the same target profiles with possible duplicates. For the old first part copy the zero word at the same vertex and add one factor for its fixed nonnegative deficit. Thus $`B\le\widetilde B\le B+1`$. This changes the added body in general and compares one fixed old array only.

## Encoding orders without changing the family

Take $`r-2`$ mode labels, two banks of $m$ payload labels and $`r-2`$ filler labels. This uses $`2(r-2)+2m\le 3r`$ positions. In each mode independently order the payload by alternating left and right, starting on the left. The internal permutations of both banks are arbitrary. Call the array of orders $`\pi`$.

Our columns have $`(s,t)=(0,1)`$, one mode label $a$ on and all unused and filler bits off. For a payload subset $Y$ write $`y_i=1_{i\in Y}`$. The left bank stores $`y_i`$, the right bank stores $`1-y_j`$. Use one mask for each cross pair $`(i,j)`$ of a left and a right label. Include both labels, all modes in which $i$ follows $j$, and enough fillers to reach size $r$. Mix these $`m^2`$ masks uniformly. Write $`d=1`$ if $i$ follows $j$ in the active mode, and zero otherwise. The contribution before averaging is

```math
 g(y_i+1-y_j+d)=(1-d)(1-y_i)y_j+d\,y_i(1-y_j).
 \qquad (3)
```

Thus each cross pair contributes precisely the violation of its order. Every adjacent pair is a cross pair. The target loss vanishes exactly on the prefixes in each displayed mode. Two distinct arrays have some different prefix of the same length in some mode, hence a prefix of either array losing at the other.

## One vector against the entire dictionary

For arbitrary $F$ with $b$ nonnegative rows indexed by factors and columns $`f(x,q)`$, choose **any** vertex $`q_\pi`$ maximizing the mixture for each array. Let $`\nu_\pi`$ be uniform on all its displayed prefix columns paired with that vertex. Set $`U_\pi=\mathrm{supp}(F\nu_\pi)`$. If $`U_\sigma\subseteq U_\pi`$ for distinct arrays, let $w$ be a prefix column of $`\sigma`$ losing at $`\pi`$, paired with $`q_\sigma`$. Its loss at $`\pi`$ is strictly positive even if its translation also wins. Put $`u=F\nu_\pi`$, $`v=F\delta_w`$. Then $`v_i\gt0`$ implies $`u_i\gt0`$. Choose a common $`\epsilon\gt0`$ so $`\epsilon v_i\le u_i`$ for every factor, taking the minimum of one and all positive-coordinate ratios. Now

```math
 z=(1+\epsilon)\nu_\pi-\epsilon\delta_w,\qquad
 Fz\ge\epsilon u\ge0,\qquad S_\pi^\top z=-\epsilon S_\pi(w)\lt0.
 \qquad (4)
```

This uses the dictionary after all additions. For example, a new indicator of $w$ would kill this particular vector. Repeating the argument on the enlarged dictionary still works below (1). Indeed without a witness the supports are an antichain, so in particular $`2^b\ge(m!)^{2(r-2)}`$. The last half of the factors of $`m!`$ already give the stated order. If every pure row factors, its pairing is nonnegative. Averaging and using the unit mass in (4) forces $`\Delta_\pi\gt0`$. No assumption on branchwidth, sparsity, bit size, choice of pure representatives or continuity of mixture multipliers enters.

## An inexpensive pure control and a limit on sparse witnesses

Here is a control for the same direct family, related to the [old local payments](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-complete-columns.md) at `4da9a12d2695bc44a1b1b56aa968f02750b50a3a`. Use the image of $`[0,1]^k`$ under the map sending unit vector $i$ to $`k(2e_{tv_i}+e_t)`$. At a pure mask with bits $`a_i`$ this gives readings $`k(2a_i-1)`$. For a binary box corner $q$ set $`d_i=|a_i-q_i|`$. Its true loss is $`k\sum_i d_i`$. Write $`H(q)`$ for the target deficit formula above using the corner as mask, even if its weight differs from $r$. Then the entire pure row at a word with bits $`s,t,v`$ and that corner is

```math
 H(q)+\sum_i \big[d_i+(s-t)(a_i-q_i)v_i\big]
 +\sum_{i\lt j}\big[d_i+d_j+(a_ia_j-q_iq_j)v_iv_j\big].
 \qquad (5)
```

The discrepancies contribute $k$ times each, while the other terms telescope to $`H(a)`$. Every bracket is nonnegative since any change in a single or pair needs a discrepancy there. The first term costs one factor. Index the other factors by their one or two local mask bits, costing $`2k+4\binom k2`$ more in total. With the $`2k`$ box inequalities the pure cost is $`O(D)`$. This covers losing columns and all words. In contrast, (1) applies to the continuum with any redesign. In this particular box the only readings are additive, so even the stronger common-point obstruction with fixed marginals in the [price-mixture test](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-price-mixtures.md) at `5cb26f97436ee5a16be9c8e44627db583e8f5ff2` applies by its equations (2)–(4).

For any proposed pure dictionary and any $Q$, add $`a=\mathrm{xc}(Q)`$ rows of negative-lift slacks depending only on $q$. Their nonnegative span includes every $`T_\lambda`$ by the same support argument. For an integer $`s_0\ge1`$, also add $`O(n(s_0+1)^2)`$ binary rows depending only on the word. Require that for each word and list of at most $`s_0`$ other words, one row equals one on that word and zero on the list. These are ordinary disjunct matrices. For completeness, take independent bits of probability $`1/(s_0+1)`$. A row separates a fixed choice with probability at least $`1/(\mathrm e(s_0+1))`$. There are at most $`2^n(2^n+1)^{s_0}`$ choices by padding lists with a dummy. The claimed number of rows with a sufficiently large absolute constant makes the sum of miss probabilities less than one. The dictionary is then fixed and exact.

Any witness passing all added rows must have negative target pairing, so some word has negative total signed mass after summing over translations. If at most $`s_0`$ words had positive total, a separating binary row would pair negatively. For (5) we can take $`s_0=\lfloor\sqrt n\rfloor`$ while keeping order $D$ total cost and setting all added pure coefficients to zero. Therefore every witness then needs more than $`s_0`$ positive words, **yet (4) still exists** for large $n$. This rules out a universal bounded-support attack, even before charging arbitrary signed kernel corrections.

## Scope, sources and checks

* Parallel author arguments also obtained the positive order of growth directly. I saw [OUTER](../om-outer/orders.md) at `f3effb935e7cd1b30d4b230afdbd4c7a2c67639f`, [SWITCH](../om-switch/orders.md) at `abe47e4e2c8e31489bbe56b7d865fbd8af47e959` and [SPLIT](../om-split/orders.md) at `cf47aff1990803018b363831c81ca6c15104c773` during delivery. The first two also fix label frequencies, which (1) does not require. The alternating banks above give two independent permutations per mode and the support inclusion produces an actual vector after dictionary augmentation. These parallel findings supply no independent review.

* The [active rank review](../../../../../cost-of-convolution/runs/convolution-dec31/tickets/cv-check-target/review.md) at `495474b10c2286363154359abe58c33057adac47` needs target facets and a shared full preimage table for its simultaneous ranks. No such facet hypothesis is used here. The [trimming result](../../../../../cost-of-convolution/runs/convolution-dec31/tickets/cv-trim/result.md) at `bd5bdce9fc3475b98e51264283d2b1e21131808e` concerns ranks of rows active throughout a subfamily after a paid change of witnesses. Inequality (4) uses the union of positive **column** coordinates and the actual losses at the other array. No rank from before trimming is carried over.
* [Braun, Fiorini, Pokutta and Steurer, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) gives the pair version of the slack factorization bounds with a possible unit difference. Here exact support attainment removes a constant directly. [Aldridge, Johnson and Scarlett, Definition 1.11](https://arxiv.org/pdf/1902.06002#page=24) specifies the disjunctness used above. The probabilistic estimate and application to mass are included. The counting and comparison methods have precedents as cited. Priority of these mixture statements is open.
* [Witness.lean](Witness.lean) checks the common scale, mass and sign implication, (3), and the $`2^b`$ count from the support and loss premises. It passed Lean 4.19.0 at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. The geometric realization, choice of columns, counting of arrays, asymptotics, duality and guard argument are by hand. [prefix.py](prefix.py) checked 116 arrays and 5,888 displayed entries, 245,760 pure dictionary entries and one rational witness with a redundant component requiring a small common scale. These are author checks.
* A larger lower bound needs a charge for reuse beyond counting these supports. In particular (1) does not exclude width $`O(D\log D)`$. No unrestricted cost improvement, converse, signed circuit conclusion or complexity class consequence is inferred.

Replay from the repository root.

```sh
t=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual
python3 -B "$t/prefix.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Witness.lean")
node graph/github_math.cjs "$t/prefix.md"
```
