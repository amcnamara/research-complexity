# How much does the choice of replacement cost?

Use the [three-block result](transfer.md) with a fixed first donor, $s$ random bits and a predetermined final interval $I$ of length $\ell$. In particular, $`\ell=\Theta(N)`$ and $`s=O_c(\log N)`$. Take the length large enough that $\ell\gt s$. Write $`P=2^s`$. All $P$ schedules are equally likely. Different schedules can accept different false inputs.

## Independent lists and adaptive selection

For a fixed list of $M$ masks, assign to each mask a fixed list of candidate words with nonnegative integer weights totaling at most $D$. This includes uniform redraws of differently sized masks by using a common denominator. Let a hit mean acceptance of a false word. If every word has at most $E$ hits across schedules and each of $F$ schedules can select some mask with hit weight at least $A$, then

```math
FA\le MDE. \qquad (1)
```

Sum all weighted hits over schedules, masks and words. Counting schedules first gives the lower bound by retaining just the selected mask. Counting each fixed word across schedules first gives the upper bound. Repeated words count with their multiplicities. A schedule-dependent word law cannot be used for the upper bound. [Incidence.lean](Incidence.lean) checks this inequality with the sum of arbitrary row scores on the left, including zero for exceptions.

For example, if a schedule yields one accepted nonmember among $2^\ell$ possible replacement strings, it guarantees only $`A/D=2^{-\ell}`$. A proof giving density $`2^{-C-1}`$ instead shows

```math
\frac{F}{P}\le M\,2^{C+1}\frac{E}{P}.
```

When the premise applies after discarding an exceptional set of donors separately on each schedule, first average over an independent donor and schedule. The discarded joint probability is bounded by the average exceptional fraction. For each fixed donor apply (1) to the retained schedules and then average that bound. No common exceptional set of donors is needed. This use of finite uniform schedules is sufficient for the present example.

## One mask and two different costs

For any change of $I$, indexed backwards, the only new syndrome is the binary polynomial $D_\Delta$ of degree below $\ell$ from [the splice calculation](transfer.md#a-reversible-pairing-with-one-predetermined-interval). Every nonzero change is false. The original legal donor can stay fixed throughout the following comparisons.

**Best fixed false word and minimum list.** Let $`p_*`$ be the largest acceptance probability of a fixed nonzero change. Let $`M_*`$ be the fewest such changes in a fixed list covering every schedule, meaning that for each seed at least one listed change is accepted. These changes all use the *same* interval. Then

```math
\frac{\ell-s}{P}\le p_*\le\frac{\ell-1}{P},
\qquad
\left\lceil\frac{P}{\ell-1}\right\rceil
\le M_*\le
\left\lceil\frac{P}{\ell-s}\right\rceil . \qquad (2)
```

The root bound gives both restrictions, using [the formal cover count](Incidence.lean) for the list. To see near attainment, take the orbits of squaring in $K$. Each has at most $s$ elements since the $s$-fold iterate is the identity. Partition these orbits greedily into groups of at most $\ell-1$ elements, closing a group when the next orbit would overflow it. Every group except possibly the last has at least $\ell-s$ elements. There is more than one group since $P\gt\ell$. For each union $U$ of orbits in a group,

```math
\prod_{z\in U}(X-z)
```

has coefficients fixed under squaring and hence binary. Its coefficient vector is an allowed nonzero change, and it is accepted exactly on the seeds in $U$. This proves (2). All changes can be realized by copying from another legal donor because the final $\ell$ positions are free information bits. The list upper bound in (2) requires no equality of donor records.

For the stricter list requiring equal records on each covered seed, the lower bound in (2) still applies. One can cover any group of $`g=\lfloor(\ell-1)/(1024(s+1))\rfloor`$ seeds by **one** nonzero change, by intersecting their linear record kernels. The total number of binary constraints is at most $`1024g(s+1)\lt\ell`$. Thus $`\lceil P/g\rceil`$ entries suffice once $g\ge1$. This leaves a factor of order $s$ between bounds on that stricter list. No claim about efficiently finding a shortest list is needed.

**Uniform redraw.** Redraw all $\ell$ bits independently of the seed, allowing the unchanged pattern and counting only false acceptances. For $\beta\in K$ let $`d_\beta=[\mathbb F_2(\beta):\mathbb F_2]`$. Evaluation from the $\ell$ coefficient bits has binary rank $d_\beta$ since the powers up to degree $d_\beta-1$ span this subfield and $\ell\ge s$. The exact false acceptance density at this seed is therefore

```math
p_\beta=\frac{2^{\ell-d_\beta}-1}{2^\ell}=2^{-d_\beta}-2^{-\ell}.
\qquad (3)
```

Conditioning on a nonzero change divides (3) by $`1-2^{-\ell}`$. For the unconditioned redraw, $`\min_\beta p_\beta=2^{-s}-2^{-\ell}`$. Indeed $d_\beta$ divides $s$, and each proper divisor $j$ accounts for at most $2^j$ roots of $`X^{2^j}-X`$. Even summing over all positive integers up to $`\lfloor s/2\rfloor`$ gives fewer than $2^s$ elements. Consequently the smallest nonnegative integer $C$ guaranteeing $`p_\beta\ge2^{-C-1}`$ on **every** schedule for this mask is exactly $s$. The subtraction for the unchanged word matters.

The average over seeds is between $`2^{-s}-2^{-\ell}`$ and $`\tau(s)2^{-s}`$, since each divisor contributes at most one to $`\sum_\beta 2^{-d_\beta}`$, where $\tau$ counts positive divisors. The adaptive involution achieves probability one with uniform donor marginals. By (2) even the best independent law on false changes achieves only order $N/P$. By (3) a full independent redraw can lose still more. These are different distributions on the very same positions.

## Which premise did SOURCE add?

The [published local claim at 4fc2563](https://github.com/amcnamara/research-complexity/blob/4fc25632d3e20d7e2ece4ad8917f311bac4ddbe2/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-source-mass/local.md#finite-claim) bounds both costs. Its equation (3) supplies $`A/D\ge 2^{-C-1}`$ for a selected mask by counting distinct projections, multiplying across selected colors and subtracting the entire YES catalogue. Its library has at most $`2(N+1)^{\lfloor C/(15n)\rfloor}`$ masks in that note's notation. A clock aligns local random responses. The product and the library do separate work in (1).

The three-block suffix has a uniform projection on $I$ and a linear distance bound. It fails general row uniformity across copies, since a bit of $u$ agrees identically with its last copy. It has no license to import the local claim's row hypothesis, cost bound or catalogue slack. Even with no mask choice and the clock already aligned, (3) here shows exactly how many replacement bits can be lost. This defeats the initial inference from marginal donor laws and equal records. It leaves the revised conditional counting argument intact. The comparison concerns the [source obligation](../../../../../../OBLIGATIONS.md) only. It supplies neither a new lower bound for the December donors nor an efficient refuter.
