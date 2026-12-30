# Matching the scale on the interval tests

Use the [fixed array and prices (6)](packing.md). Here is a quantitative adverse example for those measurements. Take **any supplied** exact pair $`C_n+Q=R`$ of positive lift size $`b_0`$. For every integer $`1\le k\le p`$ add just

```math
 O\big(D+q(p/k)^2\big)                                             \qquad (9)
```

inequalities on each side, whenever that side is charged. There is a single section and a simultaneous nonnegative choice with

```math
 E_d(T)\le 9\delta k/p                                               \qquad (10)
```

for all the tests on designated winning translates. At $k=1$ the residual can be zero. The original identity remains true in the entire ambient space. This compares **added cost**, with no upper estimate on $`b_0`$. The independent tractable object here is an interval table with a selector penalty.

Take the [outer layout](../common-zero-columns/overlap.md#the-layout) at `9bc3d91b6bd208b052e71659a319eaf1ab943443`. Fix one long template common to all selectors, and vary all short tags. At each outer price the surviving words of interest have every short length zero. Choose the same ordinary and reference categories for all selectors. Fix a selector by penalizing the other selectors on the base, short lengths by penalizing nonzero short lengths, and unwanted long lengths by their prefix indicators. Use these restrictions without further generic changes that distinguish the retained words within a selector. Extend each to score zero at both endpoints. Earlier outer prices may vary generically in their target normal cones. Use the explicit weighted refinement on all categories, including when evaluating words in another selector. Thus the earlier losses at the listed words depend just on their selector. The tests stay on the same exposed face throughout each weight box.

## Transferring one small nonnegative table

Here is the transfer for a general panel. Let $`o,o'`$ be the two endpoint words in moment coordinates. Take a finite panel $P$ of actual base word points. At the prices $w$ of interest, $o$ wins on $`C_n`$. Suppose there are $m$ nonnegative column readings $`z(c)`$ on $`c\in P`$ and nonnegative rows $`a(w)`$ with

```math
 w\cdot(o-c)=a(w)z(c).                                              \qquad (11)
```

Allow an infinite set of prices. Form the bounded visible image $B$ of

```math
 x\in[0,1]^D,\quad \mathrm{height}(x)=1,\quad
 z\ge0,\quad w\cdot(o-x)=a(w)z \quad\text{for every listed } w.
```

Use just a basis of the linear equations in the augmented space with constant coordinate. The height is $1-s-t$ for the two endpoint bits. This is the slack sandwich from [Braun, Fiorini, Pokutta and Steurer, v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7). It contains every panel point with its prescribed column. Use $`H=\mathrm{conv}(\{o\}\cup B)`$ by scaling all base variables and constants by a mass in $`[0,1]`$ and taking the remaining mass on $o$. Use zero auxiliary coordinates at zero mass. The box forces zero scaled visible output then, even if the fibers are unbounded. These operations use at most $m+2D+2$ inequalities. Equation (11) holds on the lift with $c$ replaced by the output and $z$ replaced by the scaled readings. Thus $o$ wins, and $`a(w)`$ on the nonnegative coordinates alone pays the full support slack.

Add the same $H$ and the segment $`G=[0,o-o']`$ to each side. The new identity is exact as sets with the actual sum of tied faces at **every** price. On unlisted prices choose optimal dual multipliers. On listed prices use (11), optimal old multipliers and zero multipliers for $G$, which ties. This application of [the retained winner construction](../paired-columns/redesign.md#case-1--a-retained-winner-on-every-row) at `7b0e4181d64aec78125aee2b67a7b63e2d7b6580` has the following additional convention.

For each representative $v$ of a projected negative vertex on the original edge wall choose a fixed $`g_v\in G`$. Choose them successively to make **all** sums $`c+v+o+g_v`$ with $c$ any original word distinct across distinct pairs $`(c,v)`$. Each earlier pair forbids at most one choice for each new word. Within one translate the words are distinct. The choices are finite and work simultaneously on every listed row. Whenever $v$ wins, $`v+o+g_v`$ wins on the new negative side. These choices can be made for any additional finite list of negative points as well.

At any listed row one may choose a visible $v$ by first moving slightly toward the edge using negative height and then perturbing generically in the edge wall. On $H$ the height tilt strictly excludes the whole base since $o$ was optimal. The projection of $G$ to the wall is a point. A uniquely exposed old projected winner along this perturbation therefore gives a uniquely exposed new projected winner. Its representative above belongs to the new trace at the unperturbed price. For a patch with constant old negative face the same tilt and generic tie breaking within that face give one representative for the patch. Shrink the perturbation as needed. This argument also applies at each preceding boundary where (11) holds. It requires no claim that every old trace member remains visible at every price.

For each selected sum with $`c\in P`$ use the fixed lift of $o+v$ on the old positive side, the designated lift of $c$ in $H$ and $`g_v`$ in the segment. For other word points at these selected translates one can instead keep $c+v$ in the old lift and $o$ in $H$. At any remaining coincidence prioritize these prescriptions and take just one feasible preimage elsewhere. This defines a single column on every distinct sum. In particular the rule holds even when $v$ loses. On four panel points with the same translate the entire old lift cancels in (2). The operation costs at most $m+2D+4$ extra inequalities per side, without copying either supplied lift.

## The panel and its prices

Include every ordinary and reference corner from (6), at every selector, with all other items zero and the fixed long template. In each column include an indicator of its selector. Its coefficient pays the selector penalty. This includes any rescaling by previous steps. The other restrictions vanish on the panel. At earlier rows before the last step this suffices. At the last step the remaining slack is zero except for ordinary columns with item $j$ on. It is the step times (6). All these assertions hold at every $X$ in the weight box and at the outer rows, including arbitrary short tags.

Partition the anchor positions consecutively into blocks of length $k$, with the last possibly shorter. In each interval $`(h,l]`$ take the consecutive run of whole blocks contained in it. If nonempty, use one slot indexed by that run and $j$ with price the sum of $`X_{aj}`$ over the run. Use one slot per remaining anchor and $j$ with price $`X_{aj}`$. These slots have unit column entries when used and zero otherwise. Multiply prices by the final step. The category and prefix recover the interval on ordinary words. The reference and zero-item columns require no interval slots. Thus (11) has width at most

```math
 t+pq+q\binom{\lceil p/k\rceil+1}{2}.
```

At most $2k$ positions lie outside the run. For (7), each remaining anchor contributes at most $`\delta X_{aj}/A_T(X)`$ to the residual, since the relative changes divided by $`\delta`$ lie in $`[0,1]`$. The run contributes at most their sum because the signed residual is zero. In fact for any weights in the box this gives $`E_d(T)\le 24\delta k/p`$ by $`l-h\ge p/2`$. For the near-unit weights in (6), a slightly sharper argument gives the rate without relying on this constant. The total weight fraction $u$ outside the run is at most $`2k(1+1/(1000p))/((p/2)(1-1/(1000p)))`$. The mean absolute deviation of the block changes from their common mean is at most $2u$. Thus $`E_d(T)\le 9\delta k/p`$ at the near-unit weights. With no remaining positions the residual is zero.

For a budget parameter $M$ between $qp$ and $`qp^2`$, take $`k=\lceil p\sqrt{q/M}\rceil`$. The additional cost is $`O(D+M)`$ and distance $`O(\delta\sqrt{q/M})`$. In particular $`M=D\log D`$ gives exactly the order forced by (5) at counting width if such a starting pair is available. This example bounds the distance for the listed pair family and the exhibited section. It makes no claim about a different translate chosen adversarially, or about perturbations breaking the interval structure.
