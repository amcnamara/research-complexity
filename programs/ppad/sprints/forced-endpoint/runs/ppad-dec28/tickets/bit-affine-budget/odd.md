# Matching ranks when each term forces an odd discrepancy

Use the [switched count chain and costs](batches.md). Here is a restriction under which both ranks of that construction are optimal at polynomial mass. It allows arbitrary literal refinement, redundant affine observations and different orders of cancellation.

* For every original term, require that wherever the term holds after consistent evaluation, some **fixed** first-link step $v$ for that term has $`e_v=1`$. Polynomial real mass requires $`r=\Omega(n/\log\log n)`$, even allowing unrestricted gate-error terms.
* For a charged proof with [all readings affine](charges.md), require this property of each original term for **every** setting of helper bits. With at most a fixed positive number $a$ of direct original inputs per charged gate, polynomial mass requires $`r_{\rm all}=\Omega(n\log n/\log\log n)`$.

The original units in (2) satisfy the stronger hypothesis because they fix all relevant lifted ports. Thus both orders are attained. The extra hypothesis matters to this argument, as shown below.

## From mass to a walk of small cuts

Use a connected multigraph with $S$ vertices, one per first-link step. One raw edge is a nonconstant wire between adjacent rows, including the wires into the comparison pairs. Each edge has two private lifted coordinates. A subset $T$ of vertices gives a cut mask $`\delta T`$ containing **both** coordinates of each crossing edge and no others. Write

```math
e_v=c_v\oplus(\delta\{v\})\cdot x,\qquad
c(T)=\bigoplus_{v\in T}c_v,\qquad c(V)=1 .
```

Connectivity follows from the complete first sweep as in the batch rank argument. Thus identical cut masks correspond exactly to equal or complementary vertex sets.

Suppose the sum on original terms on the original cube is one, with affine directions in a common space $U$. For the first assertion take consistent evaluation. For the second use [the truncation in (5)](charges.md), after which all directions lie on a set $J$ of at most $`a r_{\rm all}`$ lifted coordinates. Truncation may change the settings of the gates, which explains the stronger hypothesis.

Fix a positive integer $w$. Keep a vertex subset $T$ if the Hamming distance from $`\delta T`$ to $U$ is at most $w$. In this family allow a move toggling any one vertex. We claim

```math
A\lt 2^{w/2}\quad\Longrightarrow\quad
\text{there is a walk from }\varnothing\text{ to }V
\text{ in the kept family}. \qquad (6)
```

Suppose otherwise. Let $`\mathcal C`$ be the component of the empty set. It contains no two complements, since complementation preserves moves and exchanges the two endpoint components. Define a real linear functional on the Walsh basis $`\chi_u(x)=(-1)^{u\cdot x}`$ by

```math
\mu(\chi_{\delta T})=(-1)^{c(T)}\quad(T\in\mathcal C),
\qquad \mu(\chi_u)=0\quad\text{at all other indices}.
```

It is well defined and sends one to one. Consider a nonempty term indicator $f$ fixing $k$ different ordinary coordinates, along with any conjunction of affine readings. Its Fourier support is the span of its defining equations, since the indicator of an affine coset expands as equally weighted signed characters there. The sum of absolute Fourier coefficients is one. Dependent tests change neither statement.

If $`k\le w`$, every supported index is within $w$ of $U$. For the term's witnessing step $v$ put $`h=\delta\{v\}`$. We have $`\chi_h f=-(-1)^{c_v}f`$. Consequently translation by $h$ preserves the support. On that support

```math
\mu(\chi_{u+h})=(-1)^{c_v}\mu(\chi_u).
```

Indeed whenever one index has nonzero value, the other is represented by the neighboring set, which is kept and in the same component. Hence $`\mu(\chi_h f)=(-1)^{c_v}\mu(f)`$, forcing $`\mu(f)=0`$ over the reals.

If $`k\gt w`$, at most a $`2^{-k/2}`$ fraction of the Fourier support can be cuts. Map an index to the list of XORs of its two entries on each raw edge and retain all coordinates off the graph unchanged. Every cut maps to zero. The supported span contains the $k$ ordinary unit directions, whose images include at least $`k/2`$ distinct unit vectors because an edge has only two coordinates. Thus $`|\mu(f)|\le 2^{-k/2}`$. This estimate does not require a width cap, a sparse basis of $U$, or a bound on the number of times a coordinate appears. Applying the functional to the sum proves (6).

## Pay once for the common rank

Choose an approximant $`u_i\in U`$ at each set $`T_i`$ on the walk in (6), starting with zero. The difference of consecutive approximants has weight at most $`2w+8`$ because a step has at most four incident raw edges. Select a basis from these differences. The union of their supports contains the support of **every** approximant, by summing successive changes. Delete the raw edges carrying any selected coordinate. There is a single deleted set $D$ on whose complement every set on the walk has at most $w$ crossing raw edges. The two applications give, respectively,

```math
|D|\le (2w+8)r,\qquad |D|\le |J|\le a r_{\rm all}. \qquad (7)
```

In the second application simply delete edges touching $J$. Neither argument needs the walk to be monotone. Using a different collection of directions at each step would invalidate the first estimate.

## Small sets cut many wires in this specific network

Take $`w=\lceil C\log_2 n\rceil`$ for any fixed $`C\gt0`$, and let

```math
s=\lceil100w\log_2(w+2)\rceil,\qquad h=\lceil\log_2(s+1)\rceil .
```

For sufficiently large $n$, every set $B$ of $s$ vertices has at least $8w$ crossing raw edges in the original graph. We prove this directly to include partial rows, reversals, copied networks and the two boundary rows with no incident exterior variables.

Take a uniform starting position and at every switch row independently choose one of the two outgoing indices uniformly. In abstract labels this resamples the current bit. The terminal vertex is the comparison pair of the last position. Each position stays uniform, each raw edge is traversed with probability $`1/M`$ and each vertex with probability $`2/M`$. These probabilities concern the fixed wiring graph only.

Any interval of $`\ell`$ switch directions contains at least $`\min(m,\lfloor\ell/2\rfloor)`$ distinct directions. A segment missing a direction cannot cover both extremes of the sweep. It therefore meets at most one turn, counting the repeated zero between copies as a single turn, and each direction occurs at most twice there. After these switches, the distinct resampled bits are independent uniform bits regardless of the earlier history. Thus the conditional probability of any one vertex $`\ell`$ rows after a visit, given the history through that visit before choosing the outgoing bit, is at most $`2^{1-\min(m,\lfloor\ell/2\rfloor)}`$.

The expected number of visits to $B$ is $`2s/M`$. Conditional on first hitting it, the expected number including that hit is at most $`2h+7`$. Count offsets less than $`2h+4`$ trivially. For later offsets before saturation the sum is bounded by $`4s\sum_{j\ge h+2}2^{-j}\le2`$. Saturated offsets add at most $`2(R+1)s/M\le1`$ eventually. This works uniformly for every first-hit history. Therefore the hitting probability is at least $`2s/(M(2h+7))`$. Staying entirely in $B$ has probability at most $`(2s/M)^2`$, since the first and last vertices are independent after the complete sweep. A path that hits but does not stay has to cross an internal edge. By the union bound the number of crossing raw edges is at least

```math
\frac{2s}{2h+7}-\frac{4s^2}{M}
\ \ge\ \frac{s}{2h+7}\ \ge\ 8w
```

for all sufficiently large $n$, using $`h/\log_2(w+2)\to1`$.

## Extract disjoint pieces even if vertices toggle repeatedly

Restrict every set on the walk to a remaining vertex set $W$, initially $V$. The restricted sizes start at zero, end at $`|W|`$, and change by at most one. Whenever $`|W|\ge s`$, take a restricted set of size exactly $s$ as the next piece and remove it from $W$. At its selection it cuts at most $w$ undeleted raw edges **within** $W$. The same walk, restricted anew, suffices each time.

With $`j=\lfloor S/s\rfloor`$ pieces, at most $`jw+|D|`$ original edges run between pieces or to the remainder. Each is counted at most twice by the sum of the original piece boundaries, so

```math
8wj\le2(jw+|D|),\qquad |D|\ge3wj. \qquad (8)
```

For any polynomial mass bound choose $C$ large enough for (6). Since $`S=\Theta(n\log n)`$ and $`s=\Theta(\log n\log\log n)`$, (7) and (8) prove both assertions. All approximation distances here concern index sets in a proof of an exact identity.

## A failed extension to all clauses

Take $`U=0`$, $`w\ge8`$ as above. The walk cannot exist by (7)–(8). Choose a switch $v$ in a middle copy with at least one whole copy strictly before and one strictly after. Deleting this vertex leaves the graph connected. The earlier rows are connected by an entire sweep, as are the later rows in reverse, and other switches in the row join these two sides. Thus the only cut masks supported on the eight lifted bits of this switch are zero and $`\delta\{v\}`$. The singleton is kept and adjacent to the empty set.

Fix one lifted assignment on those eight bits decoding to two incoming zeros and two outgoing ones. This is an original violated clause, with $`e_v=0`$. Its cube contributes $`2^{-8}`$ from the constant and another $`2^{-8}`$ from the singleton to the functional, giving $`1/128`$. In particular the narrow-term cancellation fails by a constant. The rank lower bounds here address the odd-discrepancy subclass. The sublinear **upper** holds without a subclass restriction.

## Verification

[Walk.lean](Walk.lean) proves the graph deduction (8) given the small live cuts, the original boundary hypothesis and the intersection-size condition. Extend the finite walk constantly after its last step. Toggling one vertex ensures the condition for every restriction. The proof charges the remaining undeleted cut and both remaining endpoints of deleted edges. Both printed declarations use only `propext`, `Classical.choice` and `Quot.sound`. Use the [Lean replay](charges.md#verification) with `Walk.lean`. The Fourier and expansion arguments are by hand.

[cuts.py](cuts.py) counts paths from one fixed label over 3150 intervals in three consecutive copies, with $m$ from two to eight. Translation covers every starting label. It also enumerates all 16384 subsets of a toy four-position two-copy graph with a single unit charge. With $`w=4`$ and zero common space, 14 sets are kept, seven in the empty component. Adding a shared coordinate and its sum with one interior cut doubles these counts. The check verifies the character sign relation on 24 and 76 directed neighboring pairs respectively. In the second case the interior singleton is kept. Across its 256 local patterns, odd violations have zero value while the displayed even error costs $`2/256`$. This small graph tests the identity and the obstruction, outside the large-parameter estimates.
