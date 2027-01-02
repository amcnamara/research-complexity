# Overlapping supports from signed column scores

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author candidate. This positive branch needs neither a low rank nor complementary spans. It can generate whole supports for continuous components even when none of their individual masks is identified.

## Sufficient separation

Given $h$ axes, use a threshold $`\lambda`$ from the nonzero absolute values of the visible mixed array. Form $K$ with diagonal one and off-diagonal equal to the entry sign at magnitudes at least $`\lambda`$, zero otherwise. In the saturated case work on just the data pairs. For a prospective ternary term $t$ with $k$ nonzero coordinates set $`u=Kt/k`$. For a continuous slot take $t$ to be its unsigned support indicator. Fix a threshold $`0\lt a\lt1`$ and gap $`\gamma\gt0`$. Suppose
```math
        t_i u_i\ge a+\gamma\quad(t_i\ne0),\qquad
        |u_i|\le a-\gamma\quad(t_i=0).
```
This is a condition on the coefficients and one proposed position. For completeness we need one decomposition in which **each** necessary position passes for some visible threshold, or is covered separately. This does not allow free access to that decomposition.

Enumerate sequences of $l$ signed column indices. Average and round to the entry sign at absolute value at least $a$, otherwise zero. Include this candidate. Also for each guess $`1\le k\le h`$, multiply the rounded vector by $K$, divide by $k$, round again and include that candidate. For unsigned supports use positive coordinates. No randomness is supplied to the circuit.

* A length $`l\gt 2\log(2h)/\gamma^2`$ suffices for the first rounding. In the existence proof sample columns independently and uniformly on the nonzero coordinates of $t$, multiplying each by its sign. Each coordinate has expectation $`u_i`$ and lies in $`[-1,1]`$. Its centered log moment generating function has second derivative at most one, the variance under tilting. The exponential bound for each tail of the mean at $`\gamma`$ is thus $`\exp(-l\gamma^2/2)`$. A union bound proves existence.
* Suppose $`\sum_{j:t_j\ne0}\sum_i K_{ij}^2\le C k^2`$. A constant length $`l\gt2C/\gamma^3`$ suffices for fixed $`C,\gamma`$. The expected squared Euclidean error of the averages is at most $`Ck/l`$ by summing variances. For one sample it is at most that. Each wrong coordinate uses at least $`\gamma^2`$ squared error and changes the rounded vector from $t$ by at most two. Hence the first rounded vector differs from $t$ by less than $`\gamma k`$ in absolute sum. Every corrected score is within $`\gamma`$ of $`u_i`$. This proves exact recovery. For saturated supports $`h=3s`$ and $`k\ge s`$ give $`C=3`$ automatically.

Pay at most $`h^2(1+h)(2h)^l`$ positions per parameter choice and polynomial bit work per attempt, including the comparisons, generation and all length guesses. For fixed rational thresholds and gaps the arithmetic uses $`O(w+\log(hl+2))`$ bits at field width $w$. Compile with polynomially many gates per attempt and a constant number of inequalities per gate. Include the cube and [the complete costs](slice.md#lift-price) at `9e3983e47149ebcb1f23c48878231af3604f2ef2` for every attempted position, plus any extra list. In particular the continuous version pays the cuts through $`2b`$ per position. Thus fixed gaps give quasipolynomial size, polynomial with bounded $C$, at fixed cutoff. The joint equations or slot inequalities still test the original array. At zero use zero masses. The proof follows the sampling and correction idea of [Arora et al., Section 2](https://schoeneb.people.si.umich.edu/papers/OverlappingCompostsoc.pdf#page=5), here with signed mixed coefficients and a summed square bound for the two rounds.

## Signed terms that cannot all be shortened

Take two copies of the edges of a complete graph on $`g\ge5`$ indices, giving each edge a block of $`d\ge3`$ axes. Thus $`h=2d\binom g2`$. In each copy take one term for each star, on all $`k=(g-1)d`$ axes incident to its index. Give it exactly one negative literal. The first two stars use the same first axis of their common block. The remaining stars are ordered cyclically among themselves and negate the first axis of the block joining each to its successor. Give every star weight $h$. Add a unit pair on each pair of corresponding axes across the copies, positive on the first copy and negative on the second.

Every axis is shared. Some within-block entries cancel to zero, for instance the first two axes in a successor block. The mixed matrix across copies is minus the identity. Every signed explanation therefore has Gram rank at least $`h/2`$, precluding the small-rank and three-disjoint-basis premises on the full set in [the cubic approach](signed.md) at `99622e018c52872a72f65e592ea04648b571c4bd`.

At $`\lambda=h`$ choose one axis in each of four different blocks of a star. Orient them by that star. An inside coordinate receives at least three votes of its correct sign. The possible fourth is correct or zero since there are just two equal-weight stars on a block. An outside axis matches at most two sampled blocks. Thus $`a=5/8`$ works with four samples and no second round. Their mutual signs give the orientations up to simultaneous reversal, so two orientations per mutually consistent sample suffice. Include all signed pairs and the empty term.

All terms hit once at the origin. A unit decrement loses there. Even a different genuine representation must use long terms. Flip the shared negative axis of the first two stars in copy one. Those two now have zero hits, its connector has two, all other terms have one. At this word the [short face functional](short.md#exact-threshold) at `564a438a0532301bcc562f3cd055e12ec9eef412` for cap $`r\le k-g`$, $`r\ge3`$, evaluates to
```math
                  2h(r-k)+(2g-2)h+(h/2-1)\lt0.
```
This excludes every short explanation. All coefficient magnitudes are polynomial in $h$, so the earlier physical box transfer also applies with all correction masks charged.

## Positive full rank with no direct split of any substitute law

Take mask size $`s=10d`$ and split the $`3s`$ data labels into ten equal blocks indexed by edges on five indices. Each star contains $`12d`$ labels. Let $`U_i`$ denote the incidence second moment of **all** $s$-subsets inside star $i$, with arbitrary individual integer weights one or two. Use $`U_*`$ for the sum over all $s$-subsets on all labels with unit weights. Use $`G_0,G_1,G_2`$ from [the three matrices](rigid.md#three-separated-contributions) at `340d4ecd25f5606a1a6afeee88a940a0aee84d1d` at this size, with any two labels as markers and all others available as fillers for the tree. Take the off-diagonal entries of
```math
 L^4(2^s U_1+U_2+U_3+U_4+U_5)+L^3 U_* + L^2 G_2+L G_1+G_0,\qquad
 L=2^{\lfloor w_s/8\rfloor}.
```
The entries fit the signed width by $`L^4 2^{O(s)}\lt 2^{w_s}`$. All pairs are positive. The matrix has full rank. No genuine representation admits a direct split since the same integral projection of height at most $`(3s)!`$ would have to intertwine the **bottom** three matrices separately, by reducing successively modulo $L$. The scalar conclusion is unchanged. Some singleton fractions are $`O(2^{-s})`$ because their labels lie outside the first star. The whole array fails a fixed singleton floor.

Nevertheless six supports suffice at cutoff four. Each individual star has relative inclusion at least $`5/12`$ on its support by the weight bounds. All four lower summands together have singleton fractions at least $`1/4`$ since the uniform contribution has fraction $`1/3`$ and dominates the remaining mass by a factor tending to infinity. Supply the full support always. At the smallest visible entry among pairs in a common star the unsigned threshold matrix is exactly the relation of belonging to some common star, since all lower terms together contribute less than $`L^4`$ per edge. For any star sample three labels from three different incident blocks. Every star label is related to all three. No outside label is related to more than two. Threshold $`5/6`$ suffices, so enumerating triples at every observed level gets all five supports, without their identities as advice. This charges all $`O((3s)^5)`$ proposed positions and their inequalities, even though only six carry mass. Each slot uses actual mask mixtures, so it has nonnegative losses. The construction is uniform in the visible input. It never enumerates the individually weighted masks of an unknown law.

## Checks

Run `python3 -B scores.py`. The [exact checks](scores.py) shuffle the data before the readouts. At 60 signed axes all ten long terms occur among 588 distinct signed outputs. The cap-seven face value is $`-91`$. At 30 positive labels the replay uses a smaller radix $`2^{160}`$, checks the integral projection bound and the six floors, and recovers all supports among 3,482 distinct candidates at 186 observed levels. [Scores.lean](Scores.lean) checks the scalar recovery estimate and the negative face calculation. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The sampling, lists, constructions and prices are hand proofs awaiting review. They give no universal separation gap.
