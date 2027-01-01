# Inequalities needed to certify the same contact on both sides

**Author candidate for [faces](../../../../../../OBLIGATIONS.md).** A polynomial total row budget forces order $D$ independent tight inequalities on **hidden directions alone**, on both sides at the same price near any prescribed edge. At total cost $`O(D\log D)`$ it forces order $`D\log D`$. This holds even restricting to differences of arbitrary fixed preimages over the open wall, and only charging rows used with positive weight by a certificate of the supporting inequality. The counting argument gives a superpolynomial lower bound with a restriction on these ranks. A [comparison family](#a-control-with-the-same-order-of-charge) shows why the restriction matters.

## Fixed data and varying tests

Use [the model, joining price and notation](shallow.md#quantifiers), including $`V=\mathrm{dir}(Q^w)`$ when a full face is being tested. Use base two logarithms. Suppose $`b\le n^A`$ with $A$ fixed. Use $`(3/2)^g\gt 2b+1`$ in choosing $g$ and $`k=g(g+1)/2`$. The negative cost $a$ is arbitrary. Neither polytopality of the lifts nor a bound on their dimensions is required.

Fix a neighborhood of $`w_0`$ small enough that no vertex losing strictly at the joining price can return on any of the three polytopes. Write $U$ for its relatively open part exposing just $e$ on $`C_n`$. Take **any finite list** $`T\subset Q^{w_0}`$ containing an optimizer at each price in $U$. It suffices to cover a dense subset by continuity and finiteness. For example, project $Q$ orthogonally along the edge direction and take one arbitrary preimage of each projected vertex uniquely exposed in $U$. Such unique prices are dense in $U$ by avoiding finitely many proper hyperplanes in the edge-perpendicular space. At every price in the neighborhood retaining both endpoints, the trace $`T_w=T\cap Q^w`$ is nonempty by the closed wall property.

Fix $`c\in e`$. For every $`q\in T`$ choose any one preimage over $q$ in the negative lift and any one over $`c+q`$ in the positive lift. Share these choices over all tests. On either side let $L$ be the span of differences of these preimages, $P$ the linear part of its projection restricted to $L$ and $`H_L=\ker P`$. Thus a vector of $`H_L`$ is a combination of observed differences with zero visible motion.

A supporting inequality at $w$ has a certificate as a nonnegative combination of the lift inequalities modulo equations, with the same right hand side. This follows by finite-dimensional linear programming duality since the optimum is finite and attained. It also holds for unbounded polyhedra. For **any** such certificate write $J$ for its positive support and $`M:L\to\mathbb R^J`$ for the corresponding row differences. Define

```math
                   s_J(w)=\mathrm{rank}(M|_{H_L}).
```

The sign chosen for row differences does not matter. On each side a list entry attains equality precisely if every row of $J$ is tight there. Both sides pick exactly $`T_w`$ by [the based contact identity (6)](contact.md). This equality of contacts is essential. The charge is unchanged under removal of duplicate row directions and ignores any hidden factor held constant by the representatives.

## Traces of large affine dimension

We first extend the [cube test](shallow.md#reading-a-cube-through-a-contact) to $`V=\mathrm{dir}(\mathrm{conv}\,T_w)`$ **in place of** the full face direction. Use only readings obtained from linear combinations of the extended base coordinates $`\beta`$, vanishing at both endpoints. On the surviving base words they may read the free bits up to a translation. The proof needs this allowance because arbitrary pivot rows can have nonzero offsets. Compare [the earlier one-sign argument, Section 4](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-100827-visible-chains.md).

Keep both endpoints in each restriction. Any base score can be normalized to have top value zero on the current base face and extended with $H$ and $`\beta`$ as in [the price construction](shallow.md#the-family-of-prices). This realizes each desired pinning or product restriction together with the endpoints. Small successive perturbations keep all negative maximizers in the previous negative face. If the $k$ slots could be read, at the final price $`w'`$ the surviving base readings $X$ would be

```math
                         X=p(x)+d,\qquad x\in\{0,1\}^g
```

with a common vector $d$. Choose one surviving base word per $x$. By hypothesis the linear parts of $X$ are constant across $`T_{w'}\subseteq T_w`$. For a nonempty set $`I\subseteq[g]`$ write $`\eta_I`$ for the sum of the single entries indexed by $I$ minus twice the sum of the pair entries within $I$. Refine $`w'`$ by a common sufficiently small positive step times

```math
                        \eta_I(X)-(1+\eta_I(d))H .
```

At the endpoints the increment is zero. On the chosen base words it is $`-(1-\lvert I\cap\mathrm{supp}(x)\rvert)^2`$ before scaling. All resulting prices still have a negative representative in $`T_{w'}`$. If $`1+\eta_I(d)\ge0`$, the **same** minimizer of the linear part of $H$ in that trace works for the entire sign class. In the other class its maximizer works. Indeed the $X$ contribution is constant on this trace and at least one global maximizer belongs to it.

For each sign class add its representative to the chosen base words and fix preimages in the positive lift. Dividing slacks by the step gives the square above with positive sign. Certificate multipliers against the preimage slacks give a nonnegative factorization of width at most $b$ per class. Concatenate the two factorizations with zero row padding and add one factor for the all-ones empty row. The resulting width $`2b+1`$ contradicts [Kaibel and Weltge v6, proof of Theorem 1 and valid-set bound, pp. 2–3](https://arxiv.org/pdf/1307.3543v6#page=2). Each positive rectangle avoids singleton intersections and covers at most $`2^g`$ of the $`3^g`$ disjoint pairs. This proves the required trace version. It does not assume a linear reading constant on all negative maximizers when it is known only on a list.

In particular the pivot bound of [the contact count](shallow.md#counting-distinct-contacts) works for this $V$. All the required restrictions there were base bit fixings and all the pivot forms vanish at the endpoints. The projection and star arguments work as well, since the subsequent restrictions keep both endpoints and the rank computation only uses the base words. Thus (7) holds for **distinct traces** of affine dimension at least $`D-K`$.

## Nearly the full leading count with small codimension

The following overlapping version suffices for the strongest rank conclusion. Adapt [the overlapping layout, Section 3](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-100827-visible-chains.md) to untied permutations of a whole chain as in [the reviewed prefix score](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md). Here we only need the mixed pivot argument.

Use $B$ blocks each of $`m=h\ell`$ data bits, each block divided into $h$ groups of length $`\ell`$. Reserve two flag bits $`a_j,b_j`$ and $`\lceil\log(n+1)\rceil`$ count digits per block, encoding $`c_j`$. Write $`u_j`$ for the data count in that block. On the base expose zero of the following nonnegative quadratic, also penalizing unused bits by their sum.

```math
  \left(\sum_j a_j-1\right)^2+\left(\sum_j b_j-1\right)^2+
  \sum_{j\ge l}a_j b_l+
  \sum_j\left[(u_j-a_j-c_j)^2+(1-b_j)c_j\right].
```

Each mode consists of an earlier block $i$ with a single active label $p$, and one later block $j$ with arbitrary data. No other data bits are on. Counts are determined and the active flags are $`a_i,b_j`$. There are $`M_0=\binom B2 m`$ modes. For every mode and every group $l$ in its later block choose an independent permutation of the group with positions $`\pi_{ipjl}(v)`$. With $`x_{ip}`$ denoting one data label and $`x_{jlv}`$ label $v$ of group $l$ in block $j$, use the base score

```math
       \sum_{j,l}\left(\sum_v x_{jlv}\right)^2-1
       -\sum_{i\lt j,p,l,v}(2\pi_{ipjl}(v)-1)x_{ip}x_{jlv}.
```

The earlier singleton contributes exactly one to the first sum. Only cross terms of the active mode survive. The resulting simultaneous ties are exactly the independent prefixes, with the endpoints kept by extension as before. Use common small steps for the finite family.

The $`M_0 h\ell=\binom B2 m^2`$ cross coordinates are all distinct and each can be nonzero only in its mode on the base. For each direction space of a trace, reduce the annihilator in these cross coordinates. In a fixed mode, pivots in $k$ different groups would read $k$ free adjacent bits up to offsets. Thus at most $`k-1`$ groups per mode contain pivots. Differences of the exposing prices are supported on the cross coordinates and annihilate the shared trace direction space whenever it is the same. The pivot coordinates determine such differences. Consequently there are at least $N$ distinct traces, all of codimension at most $K$, now with

```math
  N=(\ell!)^{M_0(h-k+1)},\qquad
  K=D-\binom B2 m^2+M_0(k-1)\ell .                               \qquad (8)
```

Indeed intersecting the annihilator with the cross span loses at most the first two terms of $K$ combined. Take $`g=O_A(\log n)`$ satisfying the strict bound, $`B=\lceil\log n\rceil`$, $`h=kB`$ and

```math
 \ell=\left\lfloor
   \frac{n-2-B(2+\lceil\log(n+1)\rceil)}{Bh}
   \right\rfloor .
```

For all large $n$, $`Bm=n-O_A(\log^4 n)`$, $`\log \ell=\log n-O_A(\log\log n)`$, and $`(k-1)/h\le1/B`$. Hence

```math
             K=O_A(D/\log n),\qquad
             \log N=(1/2-o(1))D\log D .
```

The leading log count alone was already obtained in the linked report. Here we need that count **together with** a codimension bound on every selected trace. In this construction the count uses entire permutations and no generic perturbation of the final tied price.

## Rank on each certificate

Fix one price for each of $N$ distinct traces in (8). The following also applies with any distinct traces and common codimension bound, including (7). Define $`B(m,r)=\sum_{j=0}^r\binom mj`$ for nonnegative integer arguments. For any two thresholds $`s_-,s_+`$ the number of prices admitting **some** certificate on the negative side of charge at most $`s_-`$ **or** some certificate on the positive side of charge at most $`s_+`$ is at most

```math
                   B(a,K+s_-)+B(b,K+s_+).                         \qquad (9)
```

To prove this, all preimage differences among trace members lie in $`\ker M`$. Their projected differences span at least $`D-K`$ dimensions on either side. Rank-nullity on $L$ and on the two kernels gives

```math
 \mathrm{rank}\,M+\mathrm{rank}(P|_{\ker M})
       =\mathrm{rank}\,P+\mathrm{rank}(M|_{\ker P}).
```

Both kernel computations use the same intersection. Thus $`\mathrm{rank}\,M\le K+s_J(w)`$. Choose a basis of the rows of $M$ by original indices. A trace member proves consistency of their tight equalities. On the affine span of the chosen preimages these equalities imply all tight equalities of the certificate by row dependence. So the index subset determines the trace on the list. Distinct traces have distinct subsets on each side, even with a different certificate chosen per price. Counting subsets and taking a union bound proves (9). Compare [earlier counting of bases inside a face](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-wall/ranks.md). The extra restriction here is to hidden differences of the chosen open-wall columns and **every** dual support, including minimum supports.

For the original full preimages $`F_0,F_w`$ of the joining face and its exposed subface on either side, put $`P_0`$ for the full linear projection. Each certificate row annihilates $`\mathrm{dir} F_w`$. Since $`L\subseteq\mathrm{dir} F_0`$, it follows that

```math
 s_J(w)\le
 \dim(\mathrm{dir} F_0\cap\ker P_0)-\dim(\mathrm{dir} F_w\cap\ker P_0).
```

These losses add along nested faces. Lineality contributes no loss. For bounded negative lifts this loss is precisely the drop in the shift of [the source test (1)](contact.md) less the drop in dimension of the visible negative face. The pushed test itself has no such shift. For unbounded fibers the rank argument above is entirely facial and charges the original rows.

### Rates and limits

* If $`a+b\le n^p`$ for a fixed $`p\gt 2`$, then for every fixed $`0\lt c_0\lt 1/(p-2)`$ all except a $`2^{-\Omega(D\log D)}`$ fraction of the selected prices force $`s_J(w)\gt c_0D`$ on **both** sides for **all** certificates. Indeed with threshold $`\lfloor c_0D\rfloor`$ the log of (9) is at most $`(c_0(p/2-1)+o(1))D\log D`$ by the binomial sum bound $`B(m,r)\le(\mathrm e m/r)^r`$ for $`1\le r\le m`$, using the budget as $m$.
* If $`a+b\le C D\log D`$ for a fixed positive $C$, use threshold $`\lfloor\delta D\log D\rfloor`$ for a sufficiently small positive $`\delta`$ with $`\delta\lt C`$ and $`\delta\log(\mathrm e C/\delta)\lt 1/2`$. The same exceptional fraction then applies. In particular order $`D\log D`$ hidden motion must be lost **on the same contacts**.
* Conversely, with positive budget polynomial as above, if every selected contact admits a certificate on at least one side of charge at most $`c_0D`$ for fixed $`c_0\gt0`$, then $`a+b\ge D^{1+1/(2c_0)-o(1)}`$ by (9). The side can vary. A uniform $`o(D)`$ allowance on at least one side per contact excludes every polynomial. These are restricted conclusions. We do not have such an allowance under arbitrary redesign.

The estimates hold for each fixed simultaneous choice of representatives. The exceptional prices may depend on them. One can use the same counts for both endpoints at once by counting one further exceptional set. No choice of a minimizing lift, unique certificate, generic optimizer or regular fiber was assumed.

## A control with the same order of charge

Work in the zero-sum hyperplane on $m$ labels. Let $S$ be the centered permutahedron of $`1,\ldots,m`$, and $`P=S^{\ast}`$ its polar in that space. Here the superscript denotes polarity, separate from relative interiors in [the sheaf calculation](contact.md). For $`m\ge3`$ the origin is interior to $S$ by averaging, since differences of the permutations span by swaps. Each permutation is a vertex by the strict rearrangement inequality. Thus $P$ has $`m!`$ facets $`P^u`$ at height one, indexed by those vertices $u$.

The specific external cost input is [Goemans, Theorem 3, author text, pp. 3–4](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4), [journal DOI](https://doi.org/10.1007/s10107-014-0757-1). A sorting network with $k$ comparators gives a polyhedral extension of the permutahedron with two inequalities per comparator plus equations. The [Ajtai–Komlós–Szemerédi bound, Combinatorica 3, pp. 1–19, abstract](https://link.springer.com/article/10.1007/BF02579338) supplies $`k=O(m\log m)`$. We use the existence statements. If a lift of $S$ has $l$ rows, membership of $v$ in $P$ is validity of $`v\cdot x\le1`$ on that lift. By LP duality this takes $l$ multiplier nonnegativities and one right-hand-side inequality, plus equations. The polar lift can be made bounded with at most one further row by the cap argument of [the contact note](contact.md#what-survives-the-cost-model).

Put $`I=[0,1]`$, write $`Y=\mathrm{conv}((P,0)\cup\{(0,1)\})`$ and use visible coordinates $`(x,y,z,t)`$ of dimension $`d=m+2`$. Consider

```math
       C'=Y\times I\times I,\qquad Q'=P\times I^3,\qquad R'=C'+Q'.
```

If the bounded lift of $P$ costs $l'$, the pyramid costs at most $`l'+2`$ by scaling its defining right sides and affine output constant by $`1-y`$ with $`0\le y\le1`$. At zero scale the recession cone is zero. The negative body costs $`l'+6`$ and the positive one at most $`2l'+12`$ by independent products and addition. Total cost is $`O(d\log d)`$. Both bodies are fixed for all prices.

Prescribe the edge $`e'=\{(0,1)\}\times I\times\{0\}`$ and the joining price $`(0,0,0,-1)`$. For every permutation vertex $u$ and any common sufficiently small $`\epsilon\gt0`$ use $`w_u=(\epsilon u,\epsilon,0,-1)`$. The target face is the pyramid over $`P^u`$ times $I$ times the last endpoint zero. The negative face is $`P^u\times\{1\}\times I\times\{0\}`$. Both have codimension two. The positive face contains a translate of the latter. All target ties include the prescribed edge, and increasing just the second price exposes the edge alone.

Even on a finite list covering the open wall, the trace at $`w_u`$ projects onto **every vertex** of $`P^u`$ in its first coordinate. Perturb the first price infinitesimally to single out that vertex and increase the second price enough to keep the apex strictly ahead. These prices belong to the open wall and approach $`w_u`$. Any maximizing list entry has the specified first coordinate, second coordinate one and last zero. Thus trace codimension is at most three and the $`m!`$ traces are all distinct. Formula (9) applies without using any correlation-specific hypothesis, with $`D=d`$, $`K=3`$, $`N=m!`$. It forces simultaneous charge $`\Omega(d\log d)`$ except on an exponentially small fraction for the indicated cost. The ratio $`\log(m!)/(d\log d)`$ tends to one.

This is an adverse example for inferring a larger order from many large contacts, their source shifts, or the ranks in (9) alone. It has a different target. The missing unrestricted step is a constraint special to the required correlation contacts on **how the same inequalities can realize large hidden ranks at different prices**. Counting basis choices separately or bounding the dimension of the images leaves this open.

## Verification and attribution

[Micro.lean](Micro.lean) checks rank-nullity on a subspace, the two-map identity, its bound given the visible rank hypothesis, the subset count given injections, and the two-sided union. On the pinned Lean 4.19.0 toolchain all five declarations report only `propext`, `Classical.choice` and `Quot.sound`. The affine geometry, injections from active rows, sign split, asymptotics, control and sheaf theory are hand arguments. There is no independent verdict here.

```sh
T=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-micro
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$T/Micro.lean")
```

Program comparisons use the linked files as of `5aa35c204c8506f7b9f1e9c37dc2bd024b5a0a54`. The earlier trace count already obtains the leading logarithm and bounds the total affine dimension of chosen columns. The new deduction tested here is rank **used on hidden differences by every certificate on both sides at the same contact**. The rank count is elementary once large trace dimensions have been proved. The earlier [rank obstruction](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-wall/ranks.md) already cautions against inferring lift realizability from numerical basis budgets.

On 1 January 2027 UTC I checked the [corrected extension preprint](https://arxiv.org/abs/1307.3543), the Goemans author text and the AKS publisher abstract. In the [offline collections](../../../../../../../../graph/knowledge/README.md#academic-graph) described in [the contact note](contact.md#what-survives-the-cost-model), the extension preprint and DOI matched the same 13 incoming S2AG links, no outgoing links in that slice and nine Crossref matches. The dated OpenAlex snapshot had 68 incoming hits. The two control DOIs gave 35 and five incoming S2AG links, zero outgoing there, and two and zero Crossref reference matches, respectively. I compared program and public semantic hits and searched for related extension dimension bounds and corrections. I did not reconcile the journal proof against the corrected preprint, inspect the full AKS proof or check every later citation. Priority is open.
