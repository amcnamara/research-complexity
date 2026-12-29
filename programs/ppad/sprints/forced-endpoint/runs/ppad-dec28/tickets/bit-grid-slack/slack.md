# A fixed tolerance around the output grid

**Answer.** On both selected locality-three families in [the exact grid comparison](https://github.com/amcnamara/research-complexity/blob/cadf6822255a9f93ff320781fbbcc144b96592e3/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-output-grid/grid.md), polynomial absolute coefficient mass first becomes possible at **scale $`q^{-2}`$**. This is an order bound. Write $`q=2^k`$, $`Q=q^2/2`$ and measure tolerance in grid steps by $`\epsilon=Q\delta`$.

* For every fixed $`\epsilon_0\lt 1/64`$, all $`\epsilon\le\epsilon_0`$ force mass $`2^{\Omega_{\epsilon_0}(k^2/\log k)}`$. Mixed answers may depend on all the printed bits together. For example, $`1/128`$ of a step suffices for this lower bound.
* There is polynomial mass at $`\epsilon=1/2-(q-1)/(8q^2)`$, just inside half a step.
* If only the **rounded** answers depend just on the number of passing blocks, the lower bound holds for every fixed $`\epsilon_0\lt1/6`$, including $`1/8`$. For arbitrary answers the case $`1/8`$ and the optimal constant remain open here.

In absolute units, $`\delta=1/(64q^2)`$ is one explicit hard tolerance. The construction succeeds at $`\delta=1/q^2-(q-1)/(4q^4)`$. Thus an error $`o(1/q^2)`$ cannot give polynomial mass on these sequences, and an error of order $`1/q^2`$ can.

## Domain, witness and cost

There are $`n=2q-1`$ independent blocks of $r$ pairs of printed bits. A block passes when every pair differs. Write $s$ for the number of passing blocks. Require $`F=0`$ at $`s=0`$, $`F=1`$ at $`s=q`$, and on every other row require $`0\le F\le1`$ and distance at most $`\delta`$ from $`\{0,1/Q,\ldots,1\}`$. Both sides and the mixed rows occur. One common exact sum $`F=c+\sum_C a_C\mathbf1_C`$ is used on the whole selected subcube. The offset is free, the columns are conjunctions of literal bits of arbitrary widths across blocks, and $`M=\sum_C|a_C|`$. All real coefficients are allowed at unrestricted precision. The tolerance is only on mixed **outputs**. No auxiliary observations, additional gates or randomness are given to the representation.

We use the [pinned graph embedding](https://github.com/amcnamara/research-complexity/blob/2bf1ea68c990e25551ddae7a07a1229a9d1ab371/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-rounding-gap/graphs.md). Its two local maps have at most three inputs per output. Every raw bit occurs once in a binary name and all other printed bits are fixed, so restricting and lifting literal columns preserves the optimum. All descriptions are source-valid. Those with $`s=0`$ are blue and those with $`s=q`$ red. A detached edge makes exactly the remaining rows mixed. The vertex and description lengths are

```math
 m_0=2\cdot4^r+2(22q-4k-13)+2,\qquad
 N=2m_0(3\lceil\log_2 m_0\rceil+8).
```

We take $`q=4^r`$ or $r$ fixed and positive as $k$ grows, so $`\log_2 N=\Theta(k)`$. The numerical lower bound below is uniform in $`r\ge1`$. Its interpretation as superpolynomial in $N$ needs a growth condition such as these.

## A perturbation on the cheap side

Put $`w=q-s`$, so $`1-q\le w\le q`$. Use

```math
 Q(1-F)=\frac{w^2}{2}+\frac{w(w-q)}{8q^2},
 \qquad F=\frac{2s}{q}-\frac{s^2}{q^2}+\frac{s(q-s)}{4q^4}.
```

The correction vanishes at $`w=0,q`$ and has magnitude below $`1/4`$ in scaled units. At every other integer the first term lies between $`1/2`$ and $`(q-1)^2/2`$, so the range is respected. For even $w$ the first term is integral. For odd $w$ it is halfway between integers and $`|w(w-q)|\ge q-1`$, with equality at $`w=1`$. This gives the stated maximum distance in steps. A passing indicator is the sum of $`2^r`$ disjoint conjunctions. Expanding the polynomial with $s$ at cost at most $`n2^r`$ and multiplying conjunctions gives $`O(4^r)`$ mass, hence polynomial in $N$.

## Why direct rounding does not settle it

Pointwise rounding of $`QF`$ preserves the two promised values and gives an integer table. On a pass cube, write $`a_S'`$ for the coefficients of its multilinear expansion. The red incidence equation still reads

```math
 Q\binom{2q-1}{q}=\sum_{|S|\le q}a'_S\binom{2q-1-|S|}{q-|S|}.
```

But $Q$ is divisible by $q$. The integer linear function $`qs/2`$ already satisfies the equation and the blue value. It exceeds $Q$ beyond the red layer. This explains why the coarse divisibility argument cannot force high degree here.

Also, [the earlier signed projection](https://github.com/amcnamara/research-complexity/blob/cadf6822255a9f93ff320781fbbcc144b96592e3/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-output-grid/grid.md#signed-evaluations-for-coarse-grids) can amplify rounding errors. Each failed block has $`2^r-1`$ assignments with signs of magnitude one summing to one. On a fixed mixed pass pattern, give each supported row scaled value $`Q/2`$ plus $`\epsilon`$ times the product of its signs. Round before taking the signed sum and the value is $`Q/2`$. Sum first and the shift is $`\epsilon(2^r-1)^{n-s}`$. This is a valid mixed-row test at $`0\lt\epsilon\lt1/2`$. Other mixed rows can be fixed at grid values.

Even locally a degree-four approximant can round to full degree at tolerance $`1/32`$, as shown in [the fourth-power control](energy.md#a-limit-to-using-rounding-alone). It fits on a mixed face with one permanent pass and $a$ moving blocks, the rest failing, if $`1+a\lt q`$ and $`1+a^4/16\le Q`$. Use one passing and one failing word per moving block. Extend by exact grid values on other rows. This tests a local inference and makes no cheap global claim.

## Uniform approximation on chosen sets of variables

Suppose for a contradiction that along a sequence $`k\to\infty`$ there are such representations with $`\log_2 M=o(k^2/\log k)`$. We have $`M\ge1`$ from the two promises. The following choices will be used throughout.

```math
 d=\left\lceil1000\left(4+\frac{\log_2 M}{k}\right)\right\rceil,\qquad
 \rho=q^{-10},\qquad m=2^{\lfloor 0.99 k\rfloor}.
```

In particular $`d=o(k/\log k)`$. Every factor $`K=\exp(O_{\epsilon_0}(d\log(d+2)))`$ below is $`q^{o(1)}`$, even after any fixed number of products.

**Choose a genuine pass cube once.** In each block independently take a uniform passing word for bit one and flip a single uniform member for bit zero. Each original column becomes zero or a conjunction on the pass bits. For width $l$ of a surviving column give it weight $`(3/2)^l`$. Its expected weight, counting zero as zero, is at most one by [the actual-pair estimate](https://github.com/amcnamara/research-complexity/blob/cadf6822255a9f93ff320781fbbcc144b96592e3/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-output-grid/grid.md#actual-passes-and-failures). Indeed a nonempty block test touching $j$ pairs is constant one with probability at most $`2^{-j}(1-1/(2r))`$, and changes with probability at most $`j/(r2^j)`$. The latter needs a touched pair selected, agreement elsewhere and a change within the pair with conditional probability at most one half. For $`j=1`$ the sum of the first probability and $`3/2`$ times the second is at most one. For $`j\ge2`$ use $`1/4+3/(4r)\le1`$. Independence multiplies the bounds.

Fix a realization with weighted absolute mass at most $M$. Write $`H=Q(1-F)`$ on this cube and $G$ for its pointwise nearest integer. Then $`|H-G|\le\epsilon_0`$, $`0\le G\le Q`$, $`G(0)=Q`$, and $G$ vanishes on weight $q$. We never assume that $G$ has small mass.

**Restriction rule.** For any prescribed set $T$ of pass variables and integer $`1\le u\le |T|q^{-1/100}`$, there exists a subset $U$ of size $u$ for which **all** outside fixings admit degree at most $d$ approximation to $H$ with uniform error at most $`\rho`$. To see it choose $U$ uniformly. A term of width $l$ has probability at most

```math
 \binom{l}{d+1}q^{-(d+1)/100}
 \le (3/2)^l(2q^{-1/100})^{d+1}
```

of touching more than $d$ positions of $U$, by sampling without replacement and the binomial expansion. Delete all such terms before any outside fixing. Their expected scaled mass is at most $`QM(2q^{-1/100})^{d+1}\le\rho`$ for large $k$. Choose a good set. Every retained term has degree at most $d$ in these coordinates and the deletion bound holds pointwise, even on rare slices.

We use [the energy bounds](energy.md) with $`\eta=\epsilon_0+\rho`$, taking constants at a fixed slightly larger tolerance below $`1/64`$. If $P$ is such an approximant on a restriction, the corresponding rounding satisfies

```math
 \deg G_{\mathrm{res}}\le 4+K\|P\|_\infty^{2/5}. \qquad (1)
```

Indeed every fifth difference of $P$ is within $`32\eta\lt1/2`$ of the integer difference. The bound applies to further restrictions of $P$ too.

**Global degree of the rounding.** We have $`\deg G\le q^{0.82}`$ for large $k$. Otherwise take $T$ to be the support of a monomial of largest degree and choose $`u=\lfloor |T|q^{-1/100}\rfloor`$. The coefficient of the full $U$ monomial as a polynomial of the outside variables contains the nonzero monomial indexed by $`T\setminus U`$. Thus some outside setting gives full degree $u$ on $U$. The uniform restriction rule and (1) bound this by $`4+K(Q+\rho)^{2/5}=q^{0.8+o(1)}`$, contradicting $`u\ge q^{0.81}-1`$.

## Near a red layer

Fix an integer $`m/3\le h\le2m/3`$ and **any** row of weight $`q-h`$. It has at least $q$ zeros. Apply the restriction rule to these zeros with $`u=m`$, leaving every other bit at the chosen row. In these $m$ variables the original row is now zero and the red layer is weight $h$. Write $P$ for the approximant and $g$ for the restriction of $G$. In particular

```math
 -\rho\le P\le Q+\rho,\qquad |P|\le\rho\ \text{on weight } h,\qquad
 |P-g|\le\epsilon_0+\rho.
```

**Univariate estimate.** For a polynomial of degree at most $d$ bounded in magnitude by $`Q+\rho`$ on the integers from zero to $`L\ge m/3`$, the absolute derivatives of orders $`j=2,3,4`$ on the entire real interval are at most $`KQ/m^j`$. Interpolate at $`d+1`$ integer nodes $`\lfloor iL/d\rfloor`$ including the endpoints. Each denominator in a basis product is at least $`L/(2d)`$ in magnitude per factor. Each numerator factor is at most $L$ and there are at most $`d^j`$ terms in its differentiated product. This gives the claimed bound and also bounds unit differences by repeated integration.

**Uniform control at every row.** For $`1\le R\le m`$, on rows whose weight differs from $h$ by at most $R$ we have

```math
 |P|\le K(Q/m^2)R^2. \qquad (2)
```

For a row below weight $h$, turn on $v$ of its zero bits uniformly and average $P$. Above weight $h$, turn off $v$ of its one bits instead. The resulting polynomial $`p(v)`$ has degree at most $d$ by the monomial average, on an interval of at least $`m/3`$ steps. Let $l$ be the distance in weight from the red layer. For $`l\ge1`$ we have $`|p(l)|\le\rho`$, both neighbours are available and each has value at least $`-\rho`$. Thus the two one-step changes out of $l$ are at least $`-2\rho`$ and their sum is bounded in magnitude by $`KQ/m^2`$. Each has magnitude at most $`2\rho+KQ/m^2`$. Telescope back to zero using the same second difference bound. This proves (2), since $`p(0)`$ is the value at the original row and $`\rho\ll Q/m^2`$. The red layer itself already satisfies (2).

## A common set of exceptional coordinates

Put $`W=\lfloor q^{0.08}\rfloor`$. On a fixed slice $`|t-h|\le W`$, take a maximal matching of disjoint coordinate transpositions changing $g$ somewhere on that slice. For each such swap $`\tau`$ the polynomial $`P-P\circ\tau`$ is within $`2(\epsilon_0+\rho)\lt1/2`$ of a nonzero integer function. The [slice bound through a witness](energy.md#a-slice-through-a-witness) gives mean square at least $`1/K`$, since $`m/4\le t\le3m/4`$ for large $k$.

At a uniform point of the slice independently apply or skip each matched swap by fair signs. For a fixed starting point the resulting $P$ is a degree at most $d$ polynomial in the signs. Each coordinate uses at most one sign. The sum of mean squared changes on flipping each sign is at most $`4d`$ times the mean square, by orthogonality since each sign monomial changes on at most $d$ flips. Average over the initial point. The final row is uniform and flipping a sign applies exactly the corresponding swap. The matching therefore has size at most $`4dK\mathbb E_t P^2`$, where the expectation is on that slice.

Take the union $E$ of the matching endpoints over the $`2W+1`$ slices. By (2),

```math
 |E|\le K (q/m)^4 W^5 \le q^{0.44+o(1)}=o(m).
```

By maximality every transposition outside $E$ fixes the rounded table throughout this band. This inference only uses the small mean square of the **unrounded** approximation on each slice.

**Propagation out of the band.** Fix any such transposition and write $`f=g-g\circ\tau`$. Suppose $f$ is nonzero somewhere, and take an offending row nearest to weight $h$, at distance $`R\gt W`$ from weight $h$. Free $R$ coordinates whose flips move toward weight $h$. They exist in either direction. On this face all points except the base have smaller distance and hence $`f=0`$ there. The face and its transposed image both lie within distance $R$.

Apply (1) to the two restrictions with (2). On this face $f$ has degree at most

```math
 4+K(q/m)^{4/5}R^{4/5}\lt R.
```

The inequality holds uniformly since $`(q/m)^{4/5}=O(q^{0.008})`$ and $`R^{1/5}\gt q^{0.016}`$. But a function supported at a single vertex and nonzero there has full degree $R$ by its alternating sum. This contradiction makes the swap valid on the **whole** subcube.

## Quadratics and the value at zero

Fix the exceptional coordinates to zero, retaining the original row. The remaining $`M'=m-o(m)`$ coordinates are symmetric for $g$ since transpositions generate every permutation. Write $`z(t)`$ for its integer value at weight $t$ and $`p(t)`$ for the layer average of $P$ there. The latter has degree at most $d$ and $`|z-p|\le\epsilon_0+\rho`$. Thus every third difference of $z$ has magnitude at most

```math
 KQ/m^3+8(\epsilon_0+\rho)\lt1.
```

It vanishes by integrality. Hence $z$ agrees with a quadratic on the integer interval. It vanishes at $h$. Put $`a=z(h-1)`$ and $`c'=z(h+1)`$. Both neighbours are available, and interpolation gives

```math
 2G(x)=2z(0)=a h(h+1)+c'h(h-1). \qquad (3)
```

Here $x$ denotes the original pass row of weight $`q-h`$. Nonnegativity and $`G(x)\le Q`$ imply $`0\le a,c'\le B=64(q/m)^2`$, an integer. The set of possible pairs is the same for every such row, though the choices may all differ.

Return to the full pass cube. As in [the exact list argument](https://github.com/amcnamara/research-complexity/blob/cadf6822255a9f93ff320781fbbcc144b96592e3/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-output-grid/degree.md#the-list-and-its-propagation), form the product over all integer pairs $`0\le a,c'\le B`$ of

```math
 2G(x)-a w(w+1)-c'w(w-1),\qquad w=q-\sum_i x_i.
```

Its degree after multilinearization is at most $`(B+1)^2\max(2,\deg G)=O(q^{0.86})=o(m)`$. Equation (3) makes it zero on at least $`m/3-1`$ entire layers. The mean on a weight layer is a univariate polynomial of at most this degree since each monomial averages to a binomial ratio. It must vanish identically. Weight zero is a singleton, so

```math
 q^2=2G(0)=a q(q+1)+c'q(q-1).
```

For $`q\ge4`$ this would require $`a+c'=1`$, and neither choice works. The contradiction proves the asserted lower bound. Indeed failure of the asymptotic lower bound would supply a subsequence with the assumed little-oh logarithmic cost. The proof never rounds real coefficients, nor does it use the mass of the rounded table.

## A stronger test if the rounding is symmetric

Assume only that the rounded gap depends on $s$, and denote this integer sequence by $`z(w)`$ in the variable $`w=q-s`$. The unrounded outputs need not be symmetric. Suppose $`\epsilon_0\lt1/6`$ and mass has the small growth used above. The restriction rule alone gives on every interval of $m$ consecutive steps of $w$ a polynomial approximating $z$ within $`\epsilon_0+\rho`$, with the univariate derivative bounds above. To see this, take $m$ variables using the rule on all $n$ positions. Hold the other variables at an appropriate weight and average over the free layer, reversing the order for $w$.

Let $T$ be forward translation by one. The stencil

```math
 (1-T)^2(1-T^2)=1-2T+2T^3-T^4
```

kills quadratics. Its application to $z$ is an integer of magnitude at most $`6(\epsilon_0+\rho)+O(KQ/m^3)\lt1`$. Here it is a sum of two consecutive signed third differences on the approximant. Any four-step interval fits inside one of the windows above. Thus the stencil vanishes everywhere it is defined. Multiply by $`(1+T)^2`$ to obtain zero third differences with step two.

For $`u=q/2`$, the even subsequence $`z(2j)`$ is quadratic in $j$, with $`z(0)=0`$, $`z(2u)=Q=2u^2`$. Write $`a=z(2)`$, $`c'=z(-2)`$. Then $`4u=(a+c')u+a-c'`$. Nonnegativity gives $`a+c'\le 4u/(u-1)\lt5`$ for large $u$. Since $u$ divides $`a-c'`$, this forces $`a=c'=2`$. In particular $`z(w)=w^2/2`$ on even arguments.

Take a single approximating window containing $`-2,0,1,2,4`$. Cubic interpolation at one from $`-2,0,2,4`$ has weights $`(-1,9,9,-1)/16`$. Its error on the approximant is $`O(KQ/m^4)`$ by the fourth derivative bound. It reproduces $`w^2/2`$. Hence $`|z(1)-1/2|\le (9/4)(\epsilon_0+\rho)+o(1)\lt1/2`$, impossible. This separate test does not justify symmetrizing arbitrary rounded outputs.

## Scope and evidence

The lower bound transfers by restriction to any model of the same printed conjunctions required to meet these constraints on the selected rows. The cheap perturbation only promises correctness on those rows. The full forced-endpoint promise places no such constraint on mixed answers. Counting the blocks is inexpensive for ordinary circuits. Neither the optimum fixed fraction for correlated answers nor an unrestricted computational lower bound is established here.

Run the following from the repository root with Lean 4.19.0 and the built sibling Mathlib tree.

```sh
sh programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-grid-slack/check.sh
```

* [Energy.lean](Energy.lean) and [energy.py](energy.py) check the portions described in [the energy proof](energy.md#evidence-and-prior-work).
* [Band.lean](Band.lean) proves cancellation of the alternating sum for degree below the face dimension, and propagation from a band given the local polynomial representation of the difference on each inward face.
* [Round.lean](Round.lean) proves the two small-stencil implications, the change to step two and the quadratic identity from exact third differences. The ten printed declarations across the three files use only `propext`, `Classical.choice` and `Quot.sound`.
* [slack.py](slack.py) checks the perturbation, incidence and error amplification, sample restrictions and both stencil calculations with exact arithmetic. These tests are finite. The energy estimates, asymptotic choices, construction of the restrictions, matching, polynomial interpolation and assembly are hand proofs.

**Comparisons.** This continues the same researcher's exact-grid proof. That proof used integer coefficients of the multilinear expansion to bound the number of monomials. Here we choose free variables by weighted width and use the energy of approximants to propagate symmetries of rounded values. [Liu, v1, 6 August 2026, Lemma 3.1 and Theorem 2.5](https://arxiv.org/pdf/2608.06256v1#page=7) use an exponential monomial estimate and transfer witnesses under restrictions. The close-to-integer and inward-face steps are additional here. See [the energy comparisons](energy.md#evidence-and-prior-work) for degree, nonvanishing and slice results.

Searches included program records, history and paper semantic queries, academic titles and sampled citations and references under preprint and journal identifiers where available. Terms included integer rounding, approximate degree, low-degree polynomials and distance on slices. The [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) covered S2AG computer science of 10 November 2026 with citing years from 2020, July 2026 Crossref links and arXiv updates through 25 December 2026. The local historical index reported staleness. Older reference lists and recent citing records were incomplete. The external comparisons are for attribution. Independent review and priority remain open.
