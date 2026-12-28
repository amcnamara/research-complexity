# Which hypotheses carry over to the ordered vote laws?

PRIOR · [realization](../../../../../../OBLIGATIONS.md) · primary-source comparison

I started from `dc168825a4037fa6c4fea444d02a64b77756602f`. The targets are [the exact decision at the stated level](https://github.com/amcnamara/research-complexity/blob/7002ba4dcaa189c3dbe5b82b32fb7df50df0709a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free/review.md), [the proposed transfer to one marginal](https://github.com/amcnamara/research-complexity/blob/d49ad9d0221f07e53aa8f09d2bb105d67c82a987/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/mean_vote.md) and [the small positive scores on the rejecting stream](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/result.md). I use those hand arguments as premises. The [coefficient comparison](ratio.md) gives a sufficient published parameter and its exact restriction here. The [control](control.md) tests whether that restriction follows from general marginal axioms. This record concerns attribution and applicability. Independent review of the compiler and of the new mean bound is separate.

## A cut on the expected coverages

The most direct precedent I found for the **two disjoint arcs** is the necessary half of David Gale's [Feasibility Theorem, (4)–(5), pp. 1075–1076](https://msp.org/pjm/1957/7-2/pjm-v7-n2-p04-s.pdf#page=4), *A theorem on flows in networks* (1957). For a finite network with nonnegative directed capacities and a skew flow bounded above by those capacities, demands bounded by net inflow on vertices are bounded in sum on a set by the capacity entering it. Only this implication is needed. There is an exact reduction after conditioning.

Fix the long strip leaf in the [mean argument](https://github.com/amcnamara/research-complexity/blob/d49ad9d0221f07e53aa8f09d2bb105d67c82a987/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/mean_vote.md#charge-a-remote-hit-on-two-disjoint-arcs) and one contributing remote hit. Fix the word, its retained start $p$, separation $t$ in $`[m/3,m/2]`$ and remote residue $r=p-t$ modulo $m$. Bars below denote expectations under this conditioning. Write $`S_z,E_z`$ for starts and ends of that word at $z$, counting an end at the first residue **after** the interval. The arc identity at one residue gives

```math
 \bar C_z-\bar C_{z-1}=\bar S_z-\bar E_z .
```

Give the directed cycle edge from $z$ to $z+1$ flow and capacity $`\bar C_z`$, reverse flow $`-\bar C_z`$ and reverse capacity zero. Set the other entries to zero. Demand $`\bar E_z-\bar S_z`$ equals net inflow. Delete the two edges leaving $`p,r`$ with their reverse entries. At each deleted edge add its flow to demand at the tail and subtract it at the head. The remaining flow is feasible, with equality.

Apply (5) to the demand set

```math
 A=(p-a,p]\ \cup\ (r-b,r],\qquad a,b\in[m/8,m/4]\cap\mathbb Z .
```

In backward coordinates these are $`[0,a)`$ and $`[t,t+b)`$, separated even when $2t=m$. Both tails lie inside and both heads outside. The two incoming capacities are $`\bar C_{p-a}`$ and $`\bar C_{r-b}`$. Consequently

```math
 \sum_{z\in A}\bar S_z
 \ \ge\ \sum_{z\in A}\bar E_z+\bar C_p+\bar C_r-\bar C_{p-a}-\bar C_{r-b}.
```

This implements the sum of the two arc inequalities as one cut. All its entries are numbers obtained from the separate local expectations. The actual intervals need no simultaneous probability law.

**What the compiler supplies.** First, the [ordered charge](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md#charge-failed-steps-explicitly) and [potential check](https://github.com/amcnamara/research-complexity/blob/7002ba4dcaa189c3dbe5b82b32fb7df50df0709a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free/potential.md) give one total $S$ of starts over all words paid by the defect $D$ (corners, uncovered names and twice the eligible failures). They identify a common height by order comparisons, charge a broken predecessor strip once at its first bad root and recover the start by inverse ports. Disjointness then bounds the left side by $`\bar S\le\bar D`$. Separate bounds paying each arc from the full defect would lose this conclusion. Second, both $`\bar C_p`$ and $`\bar C_r`$ are at least one because the observations have been retained. Third, $`\sum_z\bar C_z\le6n`$ continues to hold under this conditioning, the circle has $`m\ge2^{15}n`$, and every averaging band has at least $`m/16`$ residues. Each incoming term thus costs at most $`96n/m\le1/4`$ on average. This gives $`\overline{D-1}\ge1/2`$. The separate short leaves, the support of the intervals and the available names all come from the strip argument.

## The second comparison uses two sums

On the long leaf, before specifying a hit, the [mean identity (2)](https://github.com/amcnamara/research-complexity/blob/d49ad9d0221f07e53aa8f09d2bb105d67c82a987/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/mean_vote.md#the-input-to-the-new-estimate) writes $`\Delta=D-1\doteq R_*-Z`$ in affordable joint expectations. Expand $`R_*,Z`$ as sums of event indicators with nonnegative weights $`\alpha_i,\beta_j`$. For the resulting events $`R_i,Z_j`$ form the finite array

```math
 h_{ij}=\alpha_i\beta_j L[{\bf1}_{R_i}{\bf1}_{Z_j}].
```

For each entry query the union and sum over the extra comparisons. The sum by columns is at least $`L[Z]/2`$ by the conditioned cut and $`L[Z^2]\ge0`$ term by term. The sum by rows is at most $`L[R_*]/4`$ by the remote average after retaining each row event. This uses a fresh cut index in $Z$ even for a row whose definition uses a cut. It makes no independence assertion about the events.

This is finite summation in two orders. [Aldous and Lyons, Definition 2.1](https://arxiv.org/pdf/math/0603062v6#page=10) assumes an actual law of a rooted network for the mass transport principle. Here there is no such requirement. Indeed if the two aggregate estimates have additive losses $`e_1,e_2`$ in the upper and lower bounds respectively, the same argument gives

```math
 L[Z]\le L[\Delta]+4(e_1+e_2).
```

[Gap.lean](Gap.lean) checks this last implication over rational arrays. No control of errors in inconsistent tables is asserted. At zero loss, averaging all leaves gives $`g\ge0`$. With $`\ell=2\lceil\log_2(2^{15}n)\rceil`$ and $`h=10^5(c+2)(\ell+2)`$, the mean argument asks for $h+1$ names to retain a further winning answer as well. Then each $`L[B_i(n-2B)]\ge0`$, so

```math
 P=(n-1)g-2\sum_{i\ne1}L[B_i(n-2B)]\le(n-1)g .
```

The lower bound on $Q$ in terms of $g$ uses $`P\le3Q`$ from the earlier strip proof. These are linear bounds on the original table entries. Dividing a small total by the probability of an arbitrary rare conditioning can still incur large loss.

## Integer lifts and what survives projection

Burer and Letchford's [Proposition 12, (7)](https://sburer.github.io/papers/037-miqp.pdf#page=14), *Mathematical Programming* **143** (2014), applies to integer quadratic lifts and their convex combinations. Take every entry of the integer vector equal to $-2$, shift $n$ and lift the products of the vote bits including their squares. This gives $`P\ge0`$ by the split between consecutive integers. A constraint $`P\le0`$ selects equality on this lift. The upper bound $`P\le3Q`$ in the strip proof is a further comparison. Projecting a family of ordered observations onto vote strings gives consistent local distributions. Membership in the convex hull of lifts of **whole** strings has not been established.

Kothari and Lin [Theorems 1.2 and 1.3, APPROX 2026, pp. 77:3–4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol392-approx-random2026/LIPIcs.APPROX-RANDOM.2026.77/LIPIcs.APPROX-RANDOM.2026.77.pdf#page=3) (also [v1, p. 4](https://arxiv.org/pdf/2608.18048v1#page=4)) give the more relevant comparison. Apply their approximate Cauchy–Schwarz bound to $`\sum_i(1-2B_i)`$ in the sign basis and a constant of either sign. With $`a,b`$ positive integers and $`a+b\le k`$ this yields

```math
 |g|\le\sqrt{(1-1/a)Q+n^2/a}.
```

The additive error survives at $Q=0$. Their [Theorem 2.2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol392-approx-random2026/LIPIcs.APPROX-RANDOM.2026.77/LIPIcs.APPROX-RANDOM.2026.77.pdf#page=6) constructs local signs with zero second moment and a first moment on the scale $`n/\sqrt{k-1}`$ when $`n/k`$ grows. A fixed winning name can be added together with a fixed losing name so their signs cancel. Permuting all but the winning name preserves both moments. This is a test of the **vote projection alone**.

For an exact small instance of the same method, take $`N=n-2\gt4`$ free signs. On any four sample uniformly at sum $`2\sigma`$ with probability $`w=(N-4)/(N-1)`$ and uniformly at sum zero otherwise, where $`\sigma=\pm1`$. Use their restrictions on smaller sets. Exchangeability gives compatibility and each pair has product expectation $`(4w-4)/12=-1/(N-1)`$. Including the two fixed opposite signs gives $Q=0$ and $`P=g=\sigma Nw/2`$. One sign violates split validity. The other violates the upper comparison. [split.py](split.py) checks exact restrictions and both signs at $`n=18,50,98`$, giving $`|g|=32/5,1056/47,4416/95`$ respectively. All are twice odd squares. No claim is made that these tests are admissible graph observations.

## Which coefficient bounds address the price?

The [mass to score ratio](ratio.md#two-equivalent-scales) uses the nonnegative part of a homogeneous kernel. Its conformal decomposition and the sufficient all-circuit bound come from [Ekbatani, Natura and Végh, Lemma 2.1 and Definition 3.11](https://arxiv.org/pdf/2108.03616v2#page=11). A bound on the maximum ratio by $`2^{n^A}`$ would be in the required units. Bounds on the bit size of a representation in terms of the number of **expanded** coordinates can be much larger even for linear constraints. The first missing premise is control of the relevant coordinate ratios or a bounded charge against the score on this particular system. No bound on the number of terms alone supplies it.

**Sherali–Adams.** Göös et al., [*Separations in Proof Complexity and TFNP*](https://doi.org/10.1145/3663758), [v1 Theorem 13](https://arxiv.org/pdf/2205.02168v1#page=36), [v3 Theorem 15, Appendix A](https://arxiv.org/pdf/2205.02168v3#page=42), start from a refutation of degree $d$ of an unsatisfiable CNF on $N$ variables. They write a linear system for a conical representation, bound rational bit lengths and clear denominators, absorbing the excess constant into a nonnegative term. They obtain integer coefficients of magnitude $`\exp(N^{O(d)})`$, hence $`N^{O(d)}`$ bits. Even supposing a translation with polynomially many variables, a growing degree of order $k$ leaves the exponent uncontrolled. One must also preserve the exact level, allowed atoms and normalization of the score multiplier. A refutation with a different normalization cannot be priced by counting monomials.

Their [v3 Theorem 1](https://arxiv.org/pdf/2205.02168v3#page=3) forces magnitude $`\exp(N^{\Omega(1)})`$ in degree $`N^{o(1)}`$ on some formulas with constant-width Resolution proofs. This magnitude lower bound only forces polynomially many bits. Bonacina, Bonet and Levy, [JAIR 79, pp. 464–466](https://ilariobonacina.github.io/publications/2024-BBL-jair.pdf#page=18), give a particularly important distinction. Their observation about $`N^{O(1)}`$ binary coefficient size on p. 464 concerns **integer Nullstellensatz**. Their Sherali–Adams statement on p. 466 gives size $`N^{O(d)}`$. Equality multipliers alone could never separate the [unit-mass signed zero](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/scans.md#applying-the-two-bounds) here. The nonnegative surplus in the certificate is essential.

**Why the sum-of-squares comparisons stop early.** A nonnegative table on each set supplies positivity for a square tested within one such set. An arbitrary square of a polynomial mixing all names need not have nonnegative expectation. Already the four-name example has $`L[(n-2B-g)^2]=-g^2`$. There is no positive semidefinite moment constraint in the question.

* [O'Donnell, ITCS 2017, Theorem 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol067-itcs2017/LIPIcs.ITCS.2017.59/LIPIcs.ITCS.2017.59.pdf#page=6) needs $`\Theta(2^N)`$ bits for degree two in a bounded real example even at slack $`0.01`$. [Raghavendra and Weitz, ICALP 2017, Theorem 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol080-icalp2017/LIPIcs.ICALP.2017.80/LIPIcs.ICALP.2017.80.pdf#page=3) exhibit Boolean quadratic equations with a degree-two proof and very large coefficients required through degree $`\sqrt N`$. Both statements give costs for sum-of-squares certificates. Neither supplies a small positive value of the linear vote functional.
* Their [Definition 5 and Theorem 10](https://drops.dagstuhl.de/storage/00lipics/lipics-vol080-icalp2017/LIPIcs.ICALP.2017.80/LIPIcs.ICALP.2017.80.pdf#page=8) (compare [v1 Theorem 4.1](https://arxiv.org/pdf/1702.05139v1#page=8)) use a solution set with lower bounds on nonzero moment eigenvalues, bounded-degree derivations of vanishing relations and strictly positive slack on the inequalities. The rich case still allows $`\mathrm{poly}(N^d)`$ bits. A rejected balanced problem gives no such set of balanced solutions.
* [Bortolotti, Mastrolilli, Palomba and Vargas, v1 Theorem 4.6](https://arxiv.org/pdf/2509.06928v1#page=21) assume a fixed number of permutation blocks, a fixed number of equation orbits, fixed finite domain parameter $`k_0`$ and fixed degree parameter $d$. Their refutation of degree $2d$ is replaced at degree $`2(d+k_0-1)`$ with magnitude bounded by $`2^{\mathrm{poly}(N^d)}`$. Mere invariance under relabelling falls short. [Mastrolilli, v1 Theorem 3.3](https://arxiv.org/pdf/2609.37929v1#page=11) assumes bounded Gram certificates of **both signs** of each truncated reduced graded basis element on a rational Boolean system. Its magnitude bound also depends exponentially on a polynomial in the monomial count $`\binom{N+2d}{2d}`$ and other input bounds. Neither conclusion gives a conical proof with the required coefficient at this growing level.

## A global fraction gives a decisive adverse test

Here is a quantitative hypothesis on the **actual** laws which would have sufficed and which the sparse stream rules out. Use Abramsky, Barbosa and Mansfield's [noncontextual fraction, (2)–(3), pp. 2–3](https://arxiv.org/pdf/1705.07918v1#page=3), [Physical Review Letters 119, 050504](https://doi.org/10.1103/PhysRevLett.119.050504). Their parameter measures the largest global subprobability dominated by a given family of tables. The following application concerns the rejection score.

* Use a measurement for each centre's entire named ball and one for each unordered pair's preorder relation, with a null symbol when either endpoint is unchecked. Tag the answer types inside one finite alphabet. A context consists of all these measurements on a specified $k$-set. Intersections give exactly the common smaller observations. The [joint data](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/result.md#common-data) are recovered because comparisons specify the entire preorder. The allowed-support predicates on each context are retained. Exact restrictions give the compatibility hypothesis.
* Let $`\beta(x)`$ denote the maximum total mass of nonnegative weights on **complete assignments of readings** whose marginal masses are entrywise bounded by $x$ on every context. This is (3). The same domination then holds on all smaller tables. An assignment of positive weight has every context allowed. Its restrictions therefore constitute a feasible deterministic family in their own right. There is no need to build a graph from these readings.
* At a rejected schedule at the exact level, such a family has integer vote total and positive square by rejection, hence square at least four. Subtract the dominated family of mass $`\beta(x)`$ from $x$. The remainder satisfies all homogeneous restrictions, has allowed support and is nonnegative. Normalize it if nonzero. Writing $`\delta`$ for the rejected minimum gives

```math
 Q(x)\ \ge\ 4\beta(x)+(1-\beta(x))\delta .
```

Consequently a uniform positive lower bound on $`\beta`$ of order $`2^{-\mathrm{poly}(n)}`$ would suffice. But whenever $`\delta\lt4`$, **every minimizer has $`\beta=0`$**. Equivalently, no complete assignment has all its readings supported by that minimizer. Otherwise the least of its finitely many positive context masses would give a positive dominated weight. This is strong contextuality in the cited terminology. It holds also at an invariant minimum, by applying the argument to the full labelled tables. Subtraction can break invariance since $`\delta`$ is the same for the unrestricted minimum.

On the [sparse rejecting subsequence](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/result.md) we have $`\delta\le Q(\rho)\lt4`$ eventually. In particular, extracting even an arbitrarily small positive dominated global part from **every** law fails on the very system in question. The explicit law only yields $`\beta(\rho)\le Q(\rho)/4`$ by this argument. The coefficient of the honest correction in its signed expansion need not be a dominated weight. For comparison, the true convex mixture $`(1-\eta)\rho+\eta\nu`$ with $`\eta=1/(1+H)`$ in [the notation of the score calculation](ratio.md#what-the-signed-stream-forces) has dominated weight at least $`\eta`$ and score $`(2-\eta)Q(\rho)`$. Each graph used for $`\nu`$ comes with simultaneous readings. Those two nearby upper bounds on scores cannot certify the support of an optimum.

## Signed extension, rare observations and replay

Abramsky and Brandenburger [Theorems 5.5 and 5.9, v7](https://arxiv.org/pdf/1102.0264v7#page=16) give a real signed global representation of consistent finite tables. Their incidence equations give neither entrywise positivity on larger contexts nor the required small correction. Thapper and Živný [Lemma 7.4, (33), v2](https://arxiv.org/pdf/1606.02577v2#page=35) use uniform solutions on selected subinstances of a finite Abelian group problem on a toroidal grid for their local distributions. This is close to the initial positive marginal construction. A bound on **edge** queries needs additional work to give one on **named** queries.

In [the rejecting stream](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/grid.md#positive-marginals-on-the-edges) three increasing partial matchings carry bits, with one odd vertex and fixed spacing on each tape. A parity reversal hidden in a majority component gives consistent edge marginals. With $m$ edges and an edge budget $`h_0`$ the [signed extension](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/grid.md#a-signed-extension-with-controlled-weights) uses inclusion and exclusion with total absolute weight at most

```math
 G=\sum_{i=0}^{h_0}\binom mi 2^i\le(h_0+1)(2m)^{h_0}.
```

The physical scan and spacing bounds handle fixed pair readings and sparsely placed observations. For dispersed observations, [copying the band](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/copies.md#combining-the-laws) preserves the induced balls, slots and order comparisons. Multiplicity of placements absorbs negative contributions. Both the signed model and the correction use admissible graphs with their row orders before taking linear combinations. The combined nonnegative tables have the small positive score.

A [three-name event](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/result.md#where-conditioning-loses-the-estimate) illustrates the division problem. Retain a checked corner and two distinct tied checked first-column roots outside the first row. All signed extensions of this event have zero contribution. The correction realizes it with positive probability. A positive answer $E$ there has mass at most $`\eta`$ under $`\rho`$, yet has conditional square at least four, with two more queries available. The unnormalized contribution of $E$ is its mass times that conditional square. There is no uniform rule for dividing a small total by an uncontrolled probability.

I replayed the four [component fixtures](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/evidence.md) at the cited source bytes with `python3 -B`. The stream had 127 rows, 3,486 description bits, 6,974 bits before the suffix and 770 prescribed traces. The band tests covered 440,640 field windows, nine exponent comparisons, 15 square controls and 30 misses. Grids of sides two through five reached 65 edges, 45,826 tables, 135,265 deletions and 50 stars on the largest case. The copying test covered 189 ball comparisons across 27 choices with 38,151 names and 10,201 separate deletion cases. These are finite component checks. The universal computation, asymptotic dependence and graph arguments remain hand premises.

## Search and limits

I searched the program and project history, the academic index and external sources for local marginal denominators, small positive gaps, Sherali–Adams coefficients, total coefficient size, conical proofs, nonnegative subcube sums, circuit imbalance, quantitative separation, signed extensions, split inequalities, interval packing, network cuts and bit complexity under symmetry. Local history used lexical search where vectors were stale. Program and paper searches included vector results. I checked the primary statements linked above, preprint changes where available and citation leads in both directions. No correction changing the cited implications surfaced.

The indexed sources included arXiv 316 with metadata through 25 December 2026, Crossref to arXiv from July 2026 and S2AG CS v2 from 10 November 2026, with citing years from 2020 and abstracts from 2018. For example the index returned 42 citing papers and 67 references for arXiv 2205.02168, and 20 and 65 respectively for 2108.03616. The forward search from 1702.05139 led to 2509.06928. I also checked published aliases for the split, proof complexity, signed representation and grid results. Coverage is incomplete. The graph missed the ICALP alias for Raghavendra and Weitz and the [journal alias for the symmetry result](https://doi.org/10.1137/25M1796576). I used the ICALP PDF and the symmetry preprint for those locators. The contextual fraction entry returned citing records but no indexed S2AG references. I used the paper and its signed-representation predecessor directly. Priority of the new deductions remains open.
