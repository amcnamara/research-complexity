# One comparison passes the full grid but misses another patch on each wall

**Supervisor adverse result for [signed reuse](../../../../../OBLIGATIONS.md).** The [two-bank list theorem](../tickets/po-construct/lists.md) at `f04fea2e27d82f88a4c2a14db4fd75d5f2f60757` requires exponentially many conditional responses even after discounting a fixed space of up to $`m^2/4`$ mixed dimensions. Here is the falsifier requested in its fourth section for inferring physical cost **from those local tests alone**.

* One fixed comparison with $`O(m^2)`$ gates including its ancestors has exactly the required full slope difference at every prescribed contact. Every earlier comparison is strict there. Both adjacent output residues are correct on neighborhoods, with all pair prices allowed to be common across the grid.
* On a different open patch of **each of those walls** arbitrarily close to the same nonzero center the comparison is strict. One step away from the wall gives an integer parity error.
* Equality of two convex hulls tests whether a fixed list of physical maxima covers the nearby walls throughout. It accounts for varying the responsible maximum. On a paired face it imposes an identity involving a full smaller correlation polytope.

The first two statements concern a deliberately invalid graph. The third is necessary for valid graphs and carries no superpolynomial cost estimate. The unrestricted size question remains **Open**.

## What the probes specify

Use the [sprint model](../../../SPRINT.md) with $`n=2m+1`$, $`m\ge2`$, $`D=n(n+1)/2`$. Inputs are zero and the signed price coordinates. Count every physical binary addition and maximum once, allowing arbitrary sharing and depth. There is no charge for an auxiliary lattice polytope. All identities concern exact values.

Write $a$ for the anchor single price, $s_i$ for the other $2m$ singles and $`f_{ik}`$ for pairs among those positions. Use the [common center](../tickets/po-construct/lists.md#2-a-common-price-for-the-actual-wall-tests) $`w^*`$ where

```math
 a=m^2,\qquad s_i=2m-1,\qquad f_{ik}=-2,\qquad
 \text{anchor pair prices}=-2m.
```

For an ordinary set $X$ write $`q_X`$ for its price sum over its singles and internal pairs. At the center, with $z$ ordinary bits selected, the scores without and with the anchor are $`m^2-(z-m)^2`$ and $`m^2-z^2`$. Thus the anchor alone ties with every set of size $m$.

At $`H w^*`$ with $`H\ge12m`$, add one on singles in $X$, minus one on the other ordinary singles, and $m$ on the anchor. Pairs stay fixed. The anchor alone and $X$ tie strictly above all other words. A different set of size $m$ loses two per exchange. Other sizes lose at least $H$ at the base price and the change on all ordinary singles is at most $2m$ in absolute value. This last bound also excludes all words combining the anchor with other bits.

These probes include the entire balanced grid with $`\lfloor m/2\rfloor`$ selected in the first bank of $m$ and $`\lceil m/2\rceil`$ in the second. In fact the same calculation works for **all** $`\binom{2m}m`$ anchored contacts. Divide prices by $H$ to approach $`w^*`$. The graph below is fixed independently of $H$, $X$ and all perturbations.

## The two child faces

Take reference prices $`u=s_1`$ and $`v=f_{12}`$. For each singleton or pair $S$ of ordinary positions write $`x_S`$ for its price and $`z_S`$ for $u$ or $v$ respectively. Define

```math
\begin{aligned}
 A_i &= 2s_i+(2m-1)v, &
 B_S &= 4\sum_{i\in S} A_i+2 A_1, &
 C &=\max(4 A_1,0),\\[0pt]
 L_S &=\max(B_S+x_S,C+z_S), &
 R_S &=\max(B_S,C).
\end{aligned}
```

The offset and the final comparison are

```math
 Z=mu+\left(\binom{2m}2-\binom m2\right)v,\qquad
 P=Z+\sum_S L_S,\qquad U=2Z+\sum_S R_S,\qquad
 F=\max(P,a+U).
```

All coefficients used as multipliers are nonnegative integers. Only the final input $`a+U`$ uses the anchor, and no anchor pair enters. Compute $`(2m-1)v`$ once. The large multiples in it and in $Z$ cost $`O(\log(m+1))`$ additions by doubling and adding. Each position, pair and summation entry costs bounded further work. Even counting both lists and a separate comparison at each displayed occurrence gives $`O(m^2)`$ gates. At $`w^*`$ all $`A_i`$ vanish and $`x_S=z_S`$. The two lists give $`P-U=mu+\binom m2 v=m^2`$. Every maximum is tied there and reached from the root.

At a prescribed probe $`A_i`$ is $2$ on the set and $-2$ outside. The difference of the two unadjusted arms is

```math
 B_S-C=4\sum_{i\in S} A_i-2|A_1|.
```

This is at least $4$ for $`S\subseteq X`$ and at most $-4$ otherwise. Also $`|x_S-z_S|\le2`$. Hence each of $`L_S,R_S`$ is strict, and so is $C$. Throughout a full neighborhood their **linear forms** satisfy

```math
 L_S-R_S=\begin{cases}
 x_S & S\subseteq X,\\[0pt]
 z_S & S\not\subseteq X .
 \end{cases}
```

The inactive singles and pairs supply exactly $Z$ in total, independently of the set. Consequently

```math
                   P=U+q_X,\qquad F=U+\max(q_X,a).
```

This is an identity of values on the neighborhood. All slopes of $U$ are even because $`B_S,C`$ use only even multiples. Its values are even at every integral input. In particular the children expose points with the correct individual residues, and the sole odd segment at the wall has exactly the target primitive difference. The root is reached and no earlier gate changes there. All strict margins persist on relative patches of the wall, including the simultaneous small perturbations of the published test. No representative choices have been fixed for an unknown valid graph.

For example, perturb each field except $a$ by at most $`1/(64m)`$ and adjust $a$ by the induced change in $`q_X`$. Each $`A_i`$ moves by less than $`1/16`$, so the two strict branch decisions persist. For a competitor differing by $r$ exchanges the score difference changes by at most $`2rm/(64m)`$. The other base gaps suffice since $`D\le4m^2`$ and two word scores including any anchor correction change in difference by at most $`3D/(64m)`$. The same initial perturbation can be used for every cell.

On mixed coordinates the two child residues are the outer product of the two bank words and zero. Thus even the freedom to exchange the children per cell and to discount a fixed subspace per gate in [the list bound](../tickets/po-construct/lists.md#1-the-finite-bound) leaves its exponential requirement in force for this example when $`r\le m^2/4`$. The number of physical gates tied at the common center is still quadratic. The finite list inequality survives. Its conversion to cost from only these patches fails.

There is also a test in a **supplied** valid graph. Adding $`F+F`$ leaves value parity unchanged. If the order matters, the [common even translation](../tickets/po-lattice-flags/reuse.md#stacking-the-blocks-in-an-order-forced-by-ancestry) at `48747ddf2016c0af69d0424dac890f541f102f34` can put this addition before every nonlinear gate in the supplied graph. In brief, translate each leaf by $`2F`$, add translation degrees at sums and equalize the two degrees with extra copies of $`2F`$ at a maximum. All old comparisons retain their gaps. The degree bit lengths are at most one more than the supplied size, so this adds polynomial relative cost. Now $F$ is the first reached odd maximum at those tests in every order. Its contribution to final parity cancels. This says nothing about a different choice of eligible gates or deletion under redesign.

## A missed patch for every tested edge

Again start at $`H w^*`$. Give the least member of $X$ increment $-2$, its remaining members $-1$, all outside singles $-3$ and the anchor $`-m-1`$. Pairs stay unchanged. Among sets of size $m$ each exchange now loses at least one. Other sizes and anchor combinations lose by the base gap since the increments are nonpositive and $`H\ge12m`$. The exposed target edge is unchanged, as are all raw signs.

Every $`A_i\le-2`$. Both lists now take their second arms strictly in every entry. Hence

```math
       P-U=mu+\binom m2 v,\qquad
       P-(a+U)=m\,\Delta u+m+1\le 1-m\lt0,
```

where $`\Delta u`$ is $-2$ if position one is selected and $-3$ otherwise. This strict failure holds on another relative neighborhood of that same edge. Double the displayed integral price and decrease the anchor single by one. The true set $X$ wins by one over the anchor, while the comparison still takes the anchor side. The even value of $U$ gives an error of one modulo two. Taking arbitrarily large integral $H$ makes both families approach the same center after rescaling.

## A test of all directions using two convex hulls

Here is the stronger necessary condition. It concerns any fixed nonempty list of physical maxima of any graph, with no restriction on repetitions elsewhere in the graph. At the center take the finite set $`V_i`$ of **vertices** of each listed wire's exposed face. Split each vertex into $`(k,b)`$ where $k$ is its anchor single coefficient and $b$ retains every other coordinate, including the anchor pairs. The heights $k$ are nonnegative integers. Write $B$ for the hull of the ordinary word vectors of weight $m$ in those other coordinates, with zero anchor pairs.

For each tuple choosing one vertex per wire let $`(k,b)`$ now denote its sum. Form the two compact convex sets

```math
 Q_e=\mathrm{conv}\bigcup_{\text{tuples with } k\equiv e\bmod 2}
                (b+kB),\qquad e=0,1 .
```

Here $`0B=\{0\}`$, and a missing class has support minus infinity. The symbols $`Q_e`$ denote test sets, unrelated to the unrestricted lattice summand of a valid graph. This definition makes no assumption of an inexpensive description of the hulls.

**Criterion.** Some listed maximum has odd exposed length at each generic point sufficiently close to the center on every anchored wall for a set of size $m$, allowing a different maximum at each point, **if and only if** $`Q_0=Q_1`$. For just the balanced walls the equivalent condition is equality of their supports in every direction $y$ where at least one balanced word of weight $m$ maximizes on $B$.

Indeed, take a direction $`(t,y)`$ from the center. Small positive movement first restricts every wire to its exposed face and then exposes there by this direction. There is one common small ball preserving all strict exclusions, by finiteness. The wall in question has $`t=h_B(y)`$. For each tuple the support of $`b+kB`$ at $y$ is

```math
                     b\cdot y+k h_B(y).
```

So a tie of the two supports means that maximizing tuples have both height parities. Their scores add over the wires. A tuple maximizes precisely when each individual vertex maximizes in its own wire. Thus both parities occur precisely when some one wire has two such vertices with opposite height parities. One can hold the other choices fixed. At generic points with one ordinary winner all wire faces are points or segments parallel to its difference from the anchor. The anchor coordinate of that primitive difference has magnitude one, so the vertex condition is exactly odd length. Every direction where a given word ties for first is a limit of directions exposing it uniquely, and the finitely many extra nongeneric hyperplanes can be avoided. Continuity now gives the criterion, including ties. If a class is absent both coverage and equality fail.

For a valid graph take all physical maxima. The [reviewed odd-gate property](../tickets/po-check/review.md) guarantees this coverage. For a smaller list the test ignores reach and whether the gate was first. It is only a necessary check for a list that is also required to meet those conditions.

It matters that we keep vertex choices per wire. For example take $`B=[0,1]`$ and the triangle with vertices $`(1,0),(0,0),(0,1)`$. Two copies as separate wires have odd changes at the boundary. The single doubled triangle has only even vertices. Taking vertices of the total sum before splitting by parity loses the two separate witnesses. Using all its lattice points would instead invent a witness on the doubled wire.

## An integer certificate for a missed patch

Suppose the list misses a generic patch on the anchored wall for $X$. Put $`d'=D-1`$ and let $`a_+`$ be the number of physical additions in the graph. There is a missed direction $`(t,y)`$ with **integer** coordinates satisfying

```math
       \|y\|_\infty\le R=d'!\,(2^{a_+})^{d'-1},
       \qquad |t|\le D R .
```

To see this, restrict to $`t=q_X(y)`$, writing $`q_X(y)`$ for the ordinary word score on the perturbation. Every vertex on any wire has nonnegative integral coordinates and coordinate sum at most $`2^{a_+}`$. Each addition can at most double the previous bound, and a hull takes vertices from its inputs. Substitution of $t$ therefore keeps each resulting linear coefficient between zero and $`2^{a_+}`$ even if it receives the anchor coefficient too. Differences have absolute coefficients bounded by $`2^{a_+}`$. The same holds for comparing ordinary words.

Fix a point in the missed patch avoiding all nonidentical vertex equalities on this wall and all coordinate hyperplanes of $y$. Among vertices tied at the center, orient every comparison of distinct restricted forms by its strict sign. Include the signed coordinate inequalities. These are homogeneous, so the finite system with every signed form at least one is feasible by scaling. Its normals span by the coordinate inequalities, and it has a vertex. For instance minimize the sum of the signed coordinates, whose sublevels here are bounded, and take a vertex of the minimizing face. Use $`d'`$ independent tight rows there. Multiplying by the absolute determinant gives integral coordinates bounded by $R$ via Cramer's rule, since the replacement column is all ones. All signs persist. The bound on $t$ follows from the size of a word support.

For any integer $`H\gt 2(2^{a_+}+D)DR`$, the price $`Hw^*+(t,y)`$ preserves every center exclusion. An excluded vertex loses by at least one at the integral center and the perturbation changes any comparison by at most the displayed threshold. Thus the miss persists arbitrarily close after rescaling. This is an existence bound conditional on a miss. It does not bound the number of directions to consider or charge a comparison for each one. Compare the bounded minors in [the earlier genericity test](../tickets/po-lattice-flags/reuse.md#choice-of-large-constants).

## A consequence even for the balanced family alone

Let $`d=2\lfloor m/2\rfloor`$. In each bank pair up $`2\lfloor m/2\rfloor`$ positions internally. If $m$ is odd prescribe its one spare bit as zero in the first bank and one in the second bank. Require exactly one member of every pair. These $`2^d`$ words are all balanced and form an exposed face of $B$. For a pair of bits $`r,s`$ use the penalty $`-(r+s-1)^2`$, and for a spare use minus squared deviation from its prescribed value. Discard constants and use the sum as the exposing price $`y_0`$. The projection retaining the first position in each pair and their mutual products takes this face to $`C_d`$.

Keep in each $`V_i`$ just the individual winners at $`(h_B(y_0),y_0)`$. Project their nonanchor coordinates by that same projection. For these reduced lists the two hulls above, formed now with **$`C_d`$** in place of $B$, must be equal under complete balanced coverage. To see this, perturb $`y_0`$ in any projected direction, extended by zeros. For small positive step the base winners remain in the paired face, and the support increment per step is the support of $`C_d`$ in that direction. The strict wire exclusions persist. Equality of the two supports after the perturbation therefore says precisely that maximizing reduced tuples have both parities. This proves the assertion for every projected direction.

For instance, if the surviving total heights have width one with layers $k$ and $`k+1`$, write $`T_k,T_{k+1}`$ for the hulls of their projected sums at fixed height. The identity forces

```math
                       T_k=T_{k+1}+C_d .
```

This follows by cancelling $`k h_{C_d}`$ from both support functions. The width-one hypothesis is unnecessary for the two-hull criterion and is **not** assumed of arbitrary graphs.

## What would reopen the charge

One must price coverage on the full family of directions, or justify a choice of different readings that forces cost despite the example. A possible test is to bound how cheaply a shared physical prefix can supply the two equal hulls for all paired restrictions at once, allowing arbitrary heights and every consistent choice of contributing comparisons. A count of tuples or a bound on the cost of an explicit hull description is insufficient by itself. The criterion does not prove that this cost is high or that the hulls can be formed cheaply.

For a precise sufficient step, let $`T(m)`$ be the least gate count of a graph on the stated inputs whose list of all physical maxima passes the reduced two-hull equality for **every** pairing within the two fixed banks at this one center. Require no output correctness in this definition. Then

```math
            T(m)\le S(2m+1).
```

Thus $`\log_2(T(m)+2)\ge c m^\delta`$ for some absolute $`c,\delta\gt0`$ at all sufficiently large $m$ would suffice. Setting all fields involving unused positions to zero cannot increase graph size and preserves the smaller target, so the next even length follows too. An inexpensive list satisfying the equalities simultaneously without output validity would defeat this particular approach. Failing the full wall test, as our local example does, need not imply failure of every reduced test.

The [positive-slice test](boundary.md) at `285725ed56b0e401d6d5f87d0e5d1df6a5d836fa` uses a margin from insertion and deletion. Here inactive terms are replaced by common same-type prices, so the margins persist arbitrarily close to the prescribed center where all raw prices are nonzero. Compare the [earlier margin comparisons](../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-bridge/proof.md) and the [one-patch failure](../tickets/po-construct/walls.md). The [marked boundary calculation](../../../../universal-winner-sets/runs/winners-dec31/tickets/uw-cones-boundary/boundary.md) at `7823d5e332c29082214e9f7c1165b2fc7d9f00c4` uses complete cones and marked crossings of real lifts. Here the condition uses height parity of individual physical wire vertices. No cost implication from real lifts is used.

**Verification.** The comparison snapshot is `d91094233bab2be1cc0b9273772f9b0a7f78d15a`. The [exact checks](anchor.py) cover all 348 anchored sets for $`2\le m\le5`$, including 149 balanced cells, at the original, commonly perturbed, missed and unit-error prices. They check 2,218,752 word scores, 134,880 strict entry inequalities and 1,125 parity-layer fixtures. [Lean](Anchor.lean) checks the margin and selection identities, offset accounting and erroneous strict branch over the rationals, the optimal tuple and parity equivalences for finite families, and width-one cancellation. Strict selection over the reals, wire geometry, the paired projection and general cost are written arguments. Independent review and priority are open.

```sh
r=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/reports
python3 -B "$r/anchor.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$r/Anchor.lean")
node graph/github_math.cjs "$r/anchor.md"
```
