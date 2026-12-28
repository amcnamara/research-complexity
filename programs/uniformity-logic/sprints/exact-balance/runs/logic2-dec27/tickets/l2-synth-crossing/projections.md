# Matching small projections can miss an upper crossing

SYNTH · [Weighted estimate](weighted.md) · [Finite identities](Tilt.lean) · [Exact controls](projections.py)

## Scope

Consider retaining only the estimates on **specified groups of labels** used for [the moment price](weighted.md#price-of-a-moment). The following fixed CLOCK table and separate sampling law show that these estimates alone cannot guarantee vanishing discrepancy at fixed sample count just beyond the quadratic range. The number of groups can be $`M=J^3`$, or any integer function of $`J=\log_2 N`$ computable in polynomial time in $J$ with $`J^2=o(M)`$ and $`M\le J^3`$ eventually. Use the same blocks and unchanged prefixes as in [the question](event.md#question-and-result).

For each fixed $`k\ge2`$ and fixed rational $`\theta\in(1/2,1)`$ write $`b=\lceil k\theta\rceil`$. The alternate sampler has these properties as $N$ grows.

* On **every** choice of up to $`d=\lfloor(J^2M)^{1/4}\rfloor`$ ordinary labels the ordered $k$ membership rows have exactly the independent law. Separately, any $`k-1`$ rows on **all** ordinary labels have exactly the independent law.
* The chance that some ordinary label gets at least $b$ votes exceeds its independent counterpart by an amount bounded away from zero for that fixed $k$. One word at a time, all marginal laws are uniform.
* Here $`d/J\to\infty`$ and $`d^2/M\to0`$. For $`j\gt d`$ the estimate $`E\sqrt{2^j-1}`$ used there already exceeds one eventually at every fixed walk power and $`k\ge2`$. Even counting the actual cells for $d$ distinct groups gives exponentially many in $d$ since each string on those groups has positive probability. Indeed a layer of size $`16d^2`$ occurs in the mixture, eventually between $d$ and $`M-d`$. Repetitions of a group never increase the number of distinct labels one must observe.

This tests the inference from that part of the proof. The alternate sampler is **not** the powered window walk. In particular we do not grant it small spectral norm on arbitrary word functions. The discrepancy here shrinks as $k$ grows, and this table separately satisfies [the shared error criterion](event.md#question-and-result).

## Two exact laws on subsets

Use the square nodes from [the prior construction](https://github.com/amcnamara/research-complexity/blob/69ae7622a47c0fd22e3cd7c13768db5643584959/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-source-union/moments.md#construction), adapting [Špalek, Section 3](https://arxiv.org/pdf/0803.4516v1#page=3). For large blocks $`16d^2\le M`$. Put

```math
L=\{0,1\}\cup\{16i^2:1\le i\le d\},\qquad
w_x=\frac{\prod_{y\in L\setminus\{0\}}(-y)}
           {\prod_{y\in L\setminus\{x\}}(x-y)}.
```

Interpolation gives $`\sum_x w_x q(x)=0`$ through degree $d$ by taking the coefficient of degree $`d+1`$. We have $`w_0=1`$, $`w_1\lt 0`$ and, by factoring differences of squares,

```math
|w_{16i^2}|=\frac{2(d!)^2}{(d-i)!(d+i)!(16i^2-1)}
\le\frac{2}{15i^2}.
```

The total positive mass $Z$ equals the total negative magnitude and belongs to $`[1,19/15]`$ by $`\sum_{i\ge1}i^{-2}\le2`$. Clear all denominators and pay for the subsets themselves. Take $D$ the product over nodes of the reduced denominator of $`w_x`$ times $`\binom Mx`$, and $W$ the least power of two at least $DZ$. For sign $`s\in\{-1,1\}`$ let $`P_s`$ draw a size $x$ with probability $`\max(0,-sDw_x)/W`$ plus common probability $`1-DZ/W`$ on zero. Conditional on size choose a uniform subset of the $M$ groups. This uses exactly $`\log_2 W`$ fair bits because every corresponding layer count is divisible by its number of subsets.

Merge duplicate labels first, rejecting any inconsistent prescription. On any $`t\le d`$ specified **distinct groups** a particular membership string with $j$ ones has conditional probability

```math
\frac{(x)_j(M-x)_{t-j}}{(M)_t},
```

where falling factorials apply. Its numerator has degree at most $t$ in $x$. Thus the two laws agree on every such projection. Write $`\eta`$ for the empty probability of their equal mixture and $`\beta`$ for half the empty probability difference in the order minus, plus. Then

```math
\eta\ge\beta=\frac{D}{2W}\gt \frac{15}{76},\qquad
\mathbb E_{\rm mix}x=O(d).
\qquad (1)
```

The strict bound uses $`W\lt 2DZ`$. For the mean, the node 1 contributes at most one and the weighted contribution of each square node is bounded by a constant.

## A fixed table with small traces

On every word use two bits to produce a full flag $F$ with probability $`\alpha=1/4`$, one independent fair sign $S$ and an independent uniform rank below $W$ for $`P_S`$. At length $r$ the group is $`r\bmod M`$. A full word accepts everywhere, and a nonfull word accepts exactly the groups in its mask. One may use the same four [endpoint overrides](visible.md#the-actual-lengths) at the start of the block as exceptions. Each group occurs on ordinary lengths eventually.

All ordinary fractions equal $`\alpha+(1-\alpha)O(d/M)`$, hence are below half eventually. Under independent sampling, two nonfull masks have probability at most $`(\mathbb E_{\rm mix} x)^2/M`$ of sharing a group by counting common elements. Thus for fixed $m$ samples, except with probability $`O_m(d^2/M)`$ every ordinary trace adds at most one position to the vector of full flags. This gives $`T_m\le1+m`$ there and $`T_m\le2^m`$ in general. Taking the block limsup first proves the trace condition. The full flag also gives an ideal, with $M$ shared events of squared probabilities summing to $`O(d^2/M)`$.

## A separate sampling law

Relative to independent draws on the relevant prefixes of $k$ words, use density

```math
1+\sigma S_1\prod_{j=2}^k(F_j-\alpha),\qquad
\sigma=(-1)^{k-b}.
\qquad (2)
```

The perturbation has absolute value at most one. All factors are centered on their own words. Integrating out any one prefix leaves the independent law on the remaining prefixes. Conditional on other words, the projected first row on any $d$ labels has the same distribution for both signs by the matching property, also when its flag is full. This proves the assertions about projections. [Tilt.lean](Tilt.lean) checks cancellation for an arbitrary test whenever the signed mass sums to zero at each value of the projected row.

The two projection assertions cannot be combined. Test that the whole first row is zero and one fixed group hits in each later row. In (2) the first signed expectation for this test is $`-(1-\alpha)\beta`$ and each later centered expectation is $`\alpha(1-\alpha)(1-\mathbb E_{\rm mix}x/M)`$, nonzero eventually. Thus even this joint view detects the perturbation.

Let $C$ be the event of an ordinary crossing. Its probability change from independence equals

```math
(1-\alpha)\beta\binom{k-1}{b-1}
     \big(\alpha(1-\alpha)\big)^{k-1}\eta^{k-b}
      + O_k(d^2/M).
\qquad (3)
```

To see this replace $C$ by the event of at least $b$ full flags, or exactly $`b-1`$ and some nonfull mask nonempty. They agree unless two nonfull masks intersect. In the signed change of probability the error is bounded by the independent probability of this exception since the perturbation has absolute value at most one.

For the replacement event the first sign integrates to zero unless the first flag is zero and exactly $`b-1`$ of the remaining flags are full. There the expectation of the sign times the event indicator is $`\beta\eta^{k-b}`$, since failure requires all remaining nonfull masks and the first mask to be empty. Each of the other $`k-1`$ flags contributes $`\alpha(1-\alpha)`$ in magnitude including its probability. Their joint sign cancels $`\sigma`$. This gives (3), strictly separated by (1) at each fixed $k$. The perturbation itself is bounded by $`(3/4)^{k-1}`$, so this separation cannot refute the iterated conclusion.

## Bit and time costs

All layer products have bit length polynomial in $J$. There are $`d+2`$ nodes, each with weight numerator and denominator of $`O(d\log(M+1))`$ bits before reduction, and each binomial coefficient has at most $`M+1`$ bits. Using integer products, cumulative counts, division by the equal multiplicity within the chosen layer and lexicographic subset unranking by binomial counts costs polynomial time in $J$. The necessary prefix length $`\ell=3+\log_2 W`$ is $`o(N)`$. As in [the other table](visible.md#the-actual-lengths), compute the length by geometric halving and reject on short inputs for which the parameters or prefix do not fit. This gives one fixed deterministic linear-time table on the original words after [paid grouping](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#exact-comparison-of-deadlines). All asymptotic input conditions may be replaced for this implementation by explicit fit tests. In particular enforce $`1\le M\le J^3`$ before allocating masks.

To sample (2), draw the flags independently with their original bits, and use the independent ranks and signs except for the first sign. Given the other flags make its plus probability $`(1+\sigma\prod_{j=2}^k(F_j-\alpha))/2`$ using $`1+2(k-1)`$ fair bits. The unused suffixes may be completed by XOR of a fresh uniform string of length $`2N-\ell`$ with $k$ successive windows of that length at offsets $`0,\ldots,k-1`$ in another fresh uniform string of length $`2N-\ell+k-1`$. This keeps each word uniform. Even pairs of suffixes are independent, since the difference equations between positions a fixed positive distance apart form disjoint paths with one free initial bit per path. These suffixes are independent of all prefixes. No higher independence of entire words is required here.

Total seed length is $`4N+O_k(\mathrm{poly}(J))\le5N`$ eventually and generation takes linear time for each fixed test. For finite failures of fit one can reuse a single uniform word. The alternate law serves only as a control on the indicated table. The uniform recovery theorem continues to use the original $4N$-bit walk on all tables, with its universal single-event calibration.
