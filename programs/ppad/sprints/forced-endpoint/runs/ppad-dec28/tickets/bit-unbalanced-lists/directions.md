# Each list needs many possible reads after any small restriction

Fix $`0\le\delta\lt 1/2`$ and let $`r=\lfloor\delta m\rfloor`$. In particular $`\delta=1/100`$ is allowed. Keep the ordered model of [the restriction lemma](freeze.md), the [zero source conditions](../../../../../../CONTROL.md), a fixed sequence of $m$ label coordinates, and literal projection of the **entire** print, with unlimited repetitions. Require every nonzero endpoint of either orientation, including those in detached components, to have the old sink colour and at most $r$ label errors. The proof uses only the guarantee for the sink reached from zero.

## One family for the two directions

Put $`\nu=(1-2\delta)/16`$. Let $`n=2^k`$ be the largest power of two at most $`\nu m`$, for sufficiently large $m$. Use $q=m-n-3$ queries with independent $k$-bit addresses $`A_i`$ and put $N=qk$. This is a cube of $`N=\Theta_\delta(m\log(m+1))`$ independent variables in the print. Fix each array entry $`X_j`$ to the parity of the $k$-bit index $j$. Each query bit therefore flips the corresponding old answer.

For clarity, use the [preceding two-edge construction](../bit-approximate-labels/physical.md) at `5ed01174db6581d1e13e566054be1268a13ae82b`. Place the current data bits $x$ in positions $n$ through $2n-1$ with zero-based indexing. Set both proposals' first colour bit to zero, use two flags $a,b$ and fill the remaining $q$ positions with query outputs. In this logical order suppressing colour, take

```math
          S=(1,a,X,(x_{A_i})_i), \qquad P=(b,0,bX,0).
```

A query address has fixed high bits for the data block and the independent low bits. Other print positions are fixed, including the unary or constant tables. $P(0)=0$, and $P(S(v))$ is zero or $u=(1,0,X,0)$ according as $a=0$ or $1$. Thus there are precisely the edges $`0\to u\to (1,1,X,(X_{A_i})_i)`$ and otherwise isolates. All collisions are legal.

Choose either target list $`D\in\{F,G\}`$, forward or backward. On **any** subcube obtained by fixing at most $`\nu N`$ bits, call a field possible if it is a genuine argument somewhere on the subcube. Denote their number in $D$ by $J$. Count positions separately, including repeated and ignored real arguments.

**Claim.** There is a constant $`c\gt 0`$ depending only on $`\delta`$ and the format such that $`J\gt cN`$ for both choices of $D$ on every such subcube, for all sufficiently large $m$. No bound on $M$ or the number of fields in the opposite list is used.

## A fixed small image if one list has few possible fields

Suppose first $D=G$. A row outside the at most $J$ potentially active rows has no dependency on the vertex, so is zero by $G(0)=0$. Including all labels yields a set $I$ of size at most $m+J$ supporting the image of $G$ throughout the subcube.

For $D=F$ we must control entries that depend on the old print but take no vertex arguments. Write $y=F(0)$. Each coordinate of $y$ is a literal or constant since the zero row value is entry zero. More generally the proof allows a fixed decoder using at most $g$ old variables per zero value, for any constant $`g\ge1`$. Take $g=1$ in the standard convention.

Call a query good if at least $2g+1$ of its bits are free. For $`k\ge4g`$ each bad query costs at least $k/2$ pins. At least $`(1-2\nu)q\ge(1-4\nu)m`$ queries are good, since $`q\ge(1-2\nu)m`$ for large $m$. Force the true old answer to disagree with the corresponding readable bit of $y$ in every good query. These constraints have a uniform distribution of solutions on which **any** at most $g$ remaining variables are fair independent bits.

Indeed each constraint prescribes the parity of the free bits of one query as a function of at most $g$ free variables anywhere in the print. First fix any additional $`l\le g`$ variables to any values. Among any $`s\gt 0`$ outstanding constraints there are at least $(2g+1)s$ originally free parity variables owned by those queries, at most $gs$ seen on the right sides, and at most $g$ lost to the additional fixing. Remove a constraint owning an unseen, unpinned bit, reserving that bit for it. Continue until none remain. Assign all other free bits arbitrarily, then restore constraints in reverse order by setting their reserved bits. Exactly one setting works each time. Earlier restored constraints are unchanged. Thus, with $d$ originally free variables and $`b_*`$ good queries, the number of solutions after those additional pins is exactly $`2^{d-l-b_*}`$, proving the marginal assertion. This works with cross references, repeated functions and repeated readable coordinates.

Since $`b_*\gt r`$, on every such solution $y$ cannot be the sink of the path from zero. It has the incoming edge from zero, hence also an outgoing edge. In particular

```math
           G(y)=0,\qquad G(F(y))=y .
```

For any two words at a fixed print, the Hamming distance between their images under $G$ is at most three times their distance. Each changed output must name a changed input and each input is named at most three times. Meanwhile $F(y)$ and $F(0)$ can differ only in rows making a forward read. It follows on these solutions that

```math
       |y|=d_H(G(F(y)),G(y))\le3d_H(F(y),F(0))\le 3J .                 \qquad (2)
```

This charges the forward list even if the backward list has unboundedly many rows. For any coordinate of $F(0)$ ever one on the subcube, at most $g$ free bits witness such a value. Its probability of being one on the disagreement distribution is at least $`2^{-g}`$. Summing (2) bounds the union of those coordinates on the **entire subcube** by $`3\cdot2^gJ`$. Add the potentially active forward rows and the readable label positions to this union. The resulting set supports the image of $F$ on every vertex for every print of the subcube.

In either direction the set size satisfies

```math
                 h=|I|\le m+CJ,\qquad C=1+3\cdot2^g.                  \qquad (3)
```

[Distance.lean](Distance.lean) checks the incidence charge by summing over reads in both orders, and the conversion of sample frequencies to a union bound on the set of ever-one coordinates. The choice of the distribution and the implications from mutuality are hand arguments.

## Contradiction by the number of readable answers

Take $`B_\nu`$ from (1), and $`c=\nu/(4B_\nu C)`$. If $`J\le cN`$, then $`B_\nu h\le\nu N/2`$ for large $m$, because $m=o(N)$. By [fixing both restricted maps](freeze.md) we can impose at most $`\nu N`$ additional pins. The one supported direction retains its image bound. The [first-departure lemma](exit.md) now gives at most $`4(1+h^2)`$ possible projected zero-path sinks, throughout the final subcube.

At most $`2\nu N`$ old bits in total have been fixed. The number $l$ of queries with a free bit satisfies

```math
                     l\ge(1-2\nu)q\ge(1-4\nu)m .
```

Their parities realize every vector in $`\{0,1\}^l`$ since the queries own disjoint sets of variables. Restrict the candidate labels to these $l$ positions. Their Hamming balls of radius $r$ must cover the entire cube, even if the readable coordinates repeat. Consequently

```math
    2^l\le 4(1+h^2)\sum_{i=0}^{r}\binom{l}{i}
       \le 4(1+h^2)\,2^{l H_2(\alpha)},\qquad
                \alpha=\frac{\delta}{1-4\nu}<\frac12 .                \qquad (4)
```

Here $`H_2`$ is binary entropy. For $`\alpha\gt 0`$ each string of weight at most $`r\le\alpha l`$ has probability at least $`2^{-l H_2(\alpha)}`$ under independent Bernoulli bits of mean $`\alpha`$. For $`\alpha=0`$ the ball has size one. The strict gap $`H_2(\alpha)\lt 1`$ contradicts $h=O(N)$ and $`l=\Omega(m)`$. This proves the claim.

All steps applied to an arbitrary initial set of pins with arbitrary values. This is what permits a [simultaneous count](density.md) instead of picking unrelated witnesses for the two directions. The use of a fraction below half occurs at (4). Two complementary words alone cover all labels at radius $`\lceil l/2\rceil`$, so this last step cannot justify an extension to larger fractions.
