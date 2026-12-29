# What the vote cube can certify

The comparison with the labelled grid depends on the meaning of an anonymous vote. On the ordinary vote cube each face has two fixed locations and the correct answer depends only on the number of ones. We allow the polynomial to use the individual vote bits and to break symmetry on unpromised levels. Requiring the completion itself to be invariant under every vote permutation gives a different answer.

## Exact degree on any two Hamming tails

Let $m$ Boolean votes have weight $w$. Specify zero on $`w\le r`$ and one on $`w\ge m-s`$, with nonnegative integer radii $r,s$ and $`r+s\lt m`$. Allow arbitrary field values in between. Over **any field** the exact multilinear degree is

```math
 d=\max\left\{j\,:\,r+1\le j\le r+s+1,\quad \binom{j-1}{r}\ne0\ \text{in the field}\right\}.
```

In particular $`d=r+s+1`$ over the reals. There is an ordinary symmetric signed test of this order supported entirely on the specified levels, even when the matching polynomial breaks symmetry.

**Upper bound.** Ignore all but $`r+s+1`$ coordinates, using the same chosen positions on every word. Their weight is at most $r$ on the low tail and at least $`r+1`$ on the high tail. The exact threshold on these coordinates has coefficient

```math
 \sum_{i=r+1}^j (-1)^{j-i}\binom ji
   =(-1)^{j-1-r}\binom{j-1}{r}
```

on each monomial of size $`j\ge r+1`$ by subset inversion and Pascal's recurrence. Smaller monomials have coefficient zero. This gives degree $d$.

**Lower bound.** Set $`b=d-1-r\le s`$ and give each word of weight $w$ the integer weight

```math
 \lambda_w=(-1)^w\binom{w-r-1}{m-d}.
```

Use generalized integer binomials for negative arguments. This is zero on $`r\lt w\lt m-b`$, hence on every unspecified level. For any monomial of degree below $d$, multiplication by the binomial factor leaves real degree below $m$. Its full alternating sum is zero, since each multilinear term misses a coordinate. This is an identity of **integers** which therefore holds in the field, including when factorials are nonunits.

The pairing with the target is the sum on the high tail. Count by the number $i$ of zeros. Writing $`[z^b]`$ for coefficient extraction, we obtain

```math
 \begin{aligned}
 \sum_{w=m-s}^m\binom mw\lambda_w
 &=(-1)^m\sum_{i=0}^b(-1)^i\binom mi\binom{m-d+b-i}{b-i}\\[0pt]
 &=(-1)^m[z^b]\,(1-z)^m(1-z)^{-(m-d+1)}\\[0pt]
 &=(-1)^{m+b}\binom{d-1}{r}.
 \end{aligned}
```

This is nonzero in the field by definition of $d$. The calculation proves the lower bound against arbitrary coefficients. It avoids division by a layer size.

## One supplied face

At fixed population $k$ take $k$ positive slots and $`k-1`$ negative slots. Right positives and left negatives vote one. Pin a supplied vote to zero, exchanging sides and complementing the answer for a one vote. Every residual vote has one potential site on each side, chosen independently. The [pulse placements](https://github.com/amcnamara/research-complexity/blob/f21bc0bcdb19fe811e8040e6a709c96f6edc8edd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree/profiles.md#independent-positions-for-the-lower-bound) realize these choices on all required rows. Each triangle indicator is a literal or a constant on the cube and each vote can be read as a single site indicator there.

For $`k\ge2`$ the free cube has $`m=2k-2`$ votes. The margin specifies the radii $`r=\lfloor(2k-1)/3\rfloor`$ and $`s=r-1`$. Thus the exact degrees on this cube are

```math
 d_{\mathbb R}^{\mathrm{cube}}=2r,\qquad
 d_2^{\mathrm{cube}}=B,\qquad B=\min\{2^j:2^j\gt r\}.
```

Indeed $`B/2\le r\lt B`$, so $`r+1\le B\le2r`$ and $`\binom{B-1}{r}`$ is odd. For $`B\lt j\le2r`$, the coefficient of $`z^r`$ in $`(1+z^B)(1+z)^{j-1-B}`$ is zero, since $`j-1-B\lt r`$. This proves the binary formula. At $`k=1`$ the supplied face decides the answer. Both degrees are nondecreasing, so allowing a separate vote cube and polynomial for each known $`k\le n`$ gives the same worst case as $`k=n`$.

For $q$ a power of two and $`2q\lt n\le3q`$, the worst binary degree of these cubes is $`2q`$ throughout. For $`3q\lt n\le4q`$ it is $`4q`$. This extends the [earlier test at one population](https://github.com/amcnamara/research-complexity/blob/f21bc0bcdb19fe811e8040e6a709c96f6edc8edd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree/binary.md#what-a-fixed-vote-cube-misses) to all populations, with exact integer witnesses for arbitrary radii. On the cube binary degree can never exceed real degree. In the labelled grid the opposite strict inequality occurs infinitely often.

## Three distinct symmetry requirements

At $`k=2q+1`$ for $`q\ge2`$ a power of two, take a supplied left positive. The same prescribed counts have three different costs over the two-element field.

| Observation and completion rule | Exact degree |
| --- | --- |
| One pair of possible locations per vote, free completion | $`2q`$ |
| All positions of both signs, free completion at that fixed population | $`3q`$ |
| Only the weight may matter even on omitted levels of the vote cube | $`4q`$ |

The middle row follows from the [full-position lower and upper tests](https://github.com/amcnamara/research-complexity/blob/f21bc0bcdb19fe811e8040e6a709c96f6edc8edd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree/binary.md#exact-price-with-fixed-population-just-above-a-power-of-two). For the last, a symmetric function on $`m=4q`$ votes has equal multilinear coefficients at every fixed order by uniqueness. Below degree $`4q`$ it has the same value at weights zero and $`4q`$, since every intervening binomial coefficient on row $`4q`$ is even. Those two words have opposite prescribed labels. Degree $`4q`$ always suffices on this cube. The extra restriction concerns the polynomial's values on the missing levels. It has no analogue in the posed grid problem.

[Finite check](tails.py) verifies all radii through 24 votes, including the signed pairing for every candidate order.
