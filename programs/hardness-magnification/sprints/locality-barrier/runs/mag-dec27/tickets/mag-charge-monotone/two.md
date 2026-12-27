# A second increasing bit changes the sharp image bound

Keep the [paid square threshold, blocks, fixed lists, sufficiency and retained prefixes](proof.md) but allow a vector of $j$ increasing exterior bits per block. The bits need not be computed on separate wires. Let $I$ be a prescribed set of $P$ positions in retained blocks, with at most $`t=\lfloor n^2/32\rfloor`$ per block. Measure the list $C$ by

```math
D_I(C)=\max_v\log_2 |C(\{0,1\}^{I},v)|
```

where the same outside filling $v$ must serve all assignments on $I$.

**Sharp loss.** For $`P/L\to\infty`$, one increasing bit forces $`D_I(C)=(1-o(1))P`$ by (6) of the main proof. With **two increasing bits** the best universal lower bound is $`(1/4+o(1))P`$. More generally, for each fixed $`j\ge2`$, writing $`a=\lfloor j/2\rfloor`$, the minimum is

```math
\min_C D_I(C)=\left(\frac{1}{4a}+o(1)\right)P.
\qquad (8)
```

The minimum is over sufficient lists of width $`o(N)`$ in this model. The lower bound works simultaneously for every such $I$ for a given list. In the upper bound one may specify **any** $I$ first, then the construction gives one list for all fillings of that set, even with a joint decision decoder and no exceptions. Its implementation can be large. This obstructs applying the same recovery estimate to a second bit. It leaves open the cost on a set extracted from the implementing graph.

## Two intervals

For two bits split the suffix positions into two classes. Run through three reference tables, repeated identically on all prefixes. Start at zero, set the first class to one, then set the second class to one. At each block $p$ the two selector coordinates on those exteriors can change a total of at most twice. Thus at least one of the two intervals changes at most one coordinate. Call such an interval good for $p$. Every other coordinate is constant **throughout** that interval in the Boolean lattice.

For either interval, vary just its class. Keep earlier classes at one and later classes at zero everywhere. On the active class use the two marked groups of the main proof, with first-only marks set to ones, second-only marks to zeros. Off $I$ set the remaining active positions to zero. For a good block, at most one selector bit can vary, so the proof of (5) separates all sparse active patterns at every reached setting. Here the witness repeats the full word on the line and uses the chosen background bit only on the active class off the line. All other classes stay at their reference values. The prefix permutations preserve these classes. Both the actual and transported exteriors lie in the interval, including after previous changes. The only alternatives needed also agree on inactive classes.

The split can be made by an affine bit on the suffix. With uniform coefficients and offset, the classes of two distinct suffixes are independent fair bits. For $`k_p=|I\cap p|`$ the expected absolute deviation of the first class count from $`k_p/2`$ is at most $`\sqrt{k_p}/2`$ by the variance. The second has the same deviation. Consequently some split has at least

```math
\frac{P-\sqrt{LP}}{2}
```

good positions summed over the two intervals, since even the smaller class at each block suffices. Choose the better interval. With its common filling, vary only the good positions in that class and supply at most one auxiliary selector bit per good block. This gives $`D_I(C)\ge(P-\sqrt{LP})/4-L`$. No cut or gate estimates are added between the two intervals.

### Fixed numbers of bits

Use $`2a`$ classes in order. At most $a$ intervals per block can have two or more changes among the $j$ increasing bits. For cheap nearly equal classes, apply a random binary affine map on the $m$ suffix bits with $m$ output bits, then use $`2a`$ consecutive bins of sizes differing by at most one on its integer outputs. Distinct suffixes again have independent uniform outputs, by independence of the rows and the two independent augmented inputs. Write $`k_{pi}`$ for the count in bin $i$. We have

```math
\mathbb E\sum_{p,i}\left| k_{pi}-\frac{k_p}{2a}\right|
 \le 2a\sum_p(\sqrt{k_p}+k_p/B)
 \le 2a(\sqrt{LP}+P/B).
```

Fix a map with at most this deviation. The interval tests cost $`O_a(m^2)`$ gates for parity and integer comparisons, so combining the active pattern with the reference still fits the starting budget. At least $a$ good intervals per block give at least $`P/2-2a(\sqrt{LP}+P/B)`$ good positions in total. Taking the best interval and paying at most $L$ auxiliary bits gives

```math
D_I(C)\ge \frac{P}{4a}-\sqrt{LP}-P/B-L.
\qquad (9)
```

## A matching construction for every filling

For any table $F$ define $`w(F)=|F|_I/P`$, the fraction of ones on the **prescribed** positions. Let $`F_{-p}`$ mean its exterior at $p$. Give each block $a$ internal thresholds with consecutive spacing $`1/a`$. For each threshold $c$ supply exactly two increasing bits,

```math
\begin{aligned}
u_{pc}(y)&=[\text{there is no } F\in Y\text{ with }w(F)\le c,\ y\le F_{-p}],\\[0pt]
v_{pc}(y)&=[\text{there exists }F\in Y\text{ with }w(F)\ge c,\ F_{-p}\le y].
\end{aligned}
```

All exterior comparisons use ordinary coordinate order. Pad with a constant bit for odd $j$. Adjoin endpoints zero and one. Enable the block if some consecutive interval $`[\alpha_p,\beta_p]`$ has its lower test $`v_{p\alpha_p}=1`$ and upper test $`u_{p\beta_p}=0`$, skipping either endpoint test at zero or one respectively. Choose the first successful interval if several work. For **two bits** there is one threshold and the only disabled pair is $`(u,v)=(1,0)`$.

On a YES table, the interval containing its weight works, using the table itself as both references. Disabled therefore certifies rejection. Send a reserved symbol when disabled. Otherwise send an index of the local word in the projection of $Y$ onto this block, using one failure symbol for absence. This satisfies (1) since either failure certifies rejection and each nonfailure enabled index identifies the word. The joint vector can decide by rejecting any failure or disabled block and otherwise checking the reconstructed table. The total width is at most $`L\lceil\log_2(|Y|+2)\rceil=o(N)`$. All maps are finite and realizable with ordinary gates, without an efficiency guarantee.

### Two extremal witnesses

On an arbitrary input with some enabled blocks put

```math
\alpha=\max_{\text{enabled }p}\alpha_p,\qquad
\beta=\min_{\text{enabled }p}\beta_p,\qquad
\Delta=\max(0,\beta-\alpha).
```

Choose a block and reference witnessing the lower endpoint $`\alpha`$, and one each for the upper endpoint $`\beta`$. At endpoint zero or one use the vacuous lower or upper bound respectively. The lower witness forces at least $`\alpha P-t`$ ones on $I$, the upper forces at least $`(1-\beta)P-t`$ zeros, since each comparison omits only one block. These forced sets are disjoint on a consistent tuple. So the set $W$ of unforced positions in $I$ has size at most $`\Delta P+2t`$. It is determined by the two witnesses and their blocks.

If $`\alpha\lt\beta`$, every enabled block's selected interval contains $`[\alpha,\beta]`$. In particular **no enabled block has a threshold strictly inside that gap**. For a nonpositive gap use the empty open interval. For fixed witnesses, gap, enabled set and exterior filling off $I$, it suffices to reveal the positions of $W$ in enabled blocks to specify all messages. The messages transmit no other selector data. Even if enabled status depends on unrevealed entries we can pay $L$ bits for that status.

### Placing the thresholds

Independently for each $p$ choose $`s_p`$ uniform on $`\{0,\ldots,L-1\}`$, with thresholds

```math
c_{p,i}=\frac{i+(s_p+1/2)/L}{a},\qquad 0\le i\lt a.
```

For any fixed open gap of length $`\Delta`$ the probability of avoiding it is at most $`(1-a\Delta)_++1/L`$. Indeed after scaling by $a$, the common fractional offset must miss the projection of this interval modulo one, of length $`\min(1,a\Delta)`$. The grid has spacing $`1/L`$. This also covers a gap of exactly one full spacing with both endpoints excluded.

Fix any candidate witness tuple and grid endpoints, **before** drawing the offsets. For this $W$ let $Z$ count its positions in blocks avoiding that open gap. Then

```math
\mathbb E Z\le (\Delta P+2t)\big((1-a\Delta)_++1/L\big)
 \le P/(4a)+O(t+P/L),
```

using $`\Delta(1-a\Delta)_+\le1/(4a)`$. Each block contributes independently a number in $`[0,|W\cap p|]`$, and the sum of squared ranges is at most $tP$. Hoeffding's inequality bounds the probability of exceeding the expectation by $`P/n`$ by $`\exp(-2P/(n^2t))`$. There are at most $`(1+L|Y|)^2(aL+2)^2`$ candidate witness and endpoint tuples. Their log count is $`O_a(H+n)`$. Since $`P/L\to\infty`$ and $L$ is exponential, the union bound gives one choice of offsets valid for every tuple simultaneously. This order permits the actual witnesses to depend on the offsets and on the input.

For those offsets, enumerate the tuple, pay $L$ bits for enabled blocks and at most $Z$ bits for remaining local data. The all-disabled vector adds one possibility. Uniformly in every filling,

```math
D_I(C)\le P/(4a)+P/n+L+O_a(t+P/L+H+n).
\qquad (10)
```

Together (9) and (10) give (8). The obstruction uses only two increasing bits when $`a=1`$. At this loss the near-injectivity needed for the union of small-deficit cuts no longer follows.
