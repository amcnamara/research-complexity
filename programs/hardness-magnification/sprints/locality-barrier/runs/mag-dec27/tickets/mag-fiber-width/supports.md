# An unrestricted decoder with a bound on word supports

**Density · candidate hand proof.** Small support along a computation path suffices for the requested exponent, even when every bit has its own adaptive tree, an additional common affine transcript is free, and the decoder can use the whole output arbitrarily. The argument charges distinct output functions modulo complement. A parity involving many words can escape the support hypothesis.

## A quantitative tradeoff

Write $`m=2^w`$, $`b=2w`$, $`N=mb`$, $`Q=m^2`$, $`P=\binom m2`$. Work at a fixed seed with no false acceptances. Suppose the accepted set $A$ has uniform mass at least $`1/4`$ on all ordered lists, and $`F(A)`$ has size at most $K$. In the ticket, $`K=2^{w^4}`$. The promised per-input guarantees imply the required seed by averaging over distinct lists as in [the first bound](paths.md).

A common transcript consists of at most $h$ adaptive affine observations on the input, known to all outputs. Include the information needed to supply the affine outputs. Their rank is at most $`\log_2(4K)`$ since they are jointly uniform on an affine image and accepted inputs use at most $K$ image values. Any extra common observations are optional. We allow the transcript even if the decoder sees it. This relaxation only subdivides the accepted set into at most $`2^h K`$ joint labels.

Represent the $W$ nonaffine output functions up to complement by one tree each. On the actual input $x$, let $`s_i(x)`$ count distinct word positions used by queries on the path for representative $i$, **after** the common transcript. For each reached query one may add arbitrary combinations of earlier answered forms, adjusting the returned answer from the history. Use the support of this implementation, fixed independently of the random set in the proof. Shared queries within the transcript have already been charged once. Depth need not be bounded in this argument.

Put

```math
L=h+\lceil\log_2 K\rceil+3,\qquad
u=4h+2,\qquad t=8uL.
```

If $`t\le m`$, then

```math
\boxed{\quad
\sum_{i=1}^W \mathbb E_{X\mid A}\binom{s_i(X)}2
\ \ge\ \frac{P}{2\binom t2} .
\quad}\qquad (11)
```

Here $X$ is uniform. In particular if $`h=m^{o(1)}`$ and the mean square support on accepted inputs per representative is $`m^{o(1)}`$, then $`W\ge m^{2-o(1)}`$. This applies to at most $`2w-1`$ adaptive queries each supported on $`m^{o(1)}`$ words after subtracting the common information. The claim does not multiply the cost of a common dense sketch by the number of copies. A few very long paths are allowed, with their contribution to (11).

## Leave a small set of positions variable

Choose a uniform $t$-element subset $I$ of the positions independently of $X$. On a fixed input, the chance that a path reading $s$ words reads at least two in $I$ is at most $`\binom s2\binom t2/P`$, by counting pairs of read words. If (11) fails, some $I$ therefore has more than half of the accepted mass on inputs where every path reads at most one position in $I$. Call this event good. Fix all labels outside that $I$ so that under uniform independent labels on $I$, the event of acceptance and goodness still has mass greater than $`1/8`$.

There are at most $`2^h K`$ joint labels on this event. Fix one common transcript and one accepted output occurring there with mass greater than or equal to $`2^{-L}`$. The inputs following this transcript are specified by at most $h$ affine equations in the variable words.

With this transcript hardwired and outside labels fixed, the condition that a particular representative is good and gives its specified bit is **unary or constant**. Follow its computation until a query first involves any variable position. The preceding path depends only on the fixed data. If the first such query involves two or more variable positions the good condition fails. If just one, continue using its label. As soon as a second position would be read, declare failure before using that answer. This defines a test of only the first label, even though later queries and their positions may depend on that label. Off the prescribed common transcript this simulation need not predict any real output.

Intersecting all these tests gives sets of labels $`B_i`$ for $`i\in I`$. Thus the prescribed joint label on good inputs is realized on the intersection of the transcript equations with the product $`\prod_{i\in I} B_i`$. Every point of this intersection must be accepted. Copies and complements of representatives and all affine outputs were already determined. In particular

```math
\frac{\prod_{i\in I}|B_i|}{Q^t}\ \ge\ 2^{-L},
```

so $`\sum_{i\in I}(1-|B_i|/Q)\le L\ln 2`$. The $u$ positions of smallest deficiency have total deficiency at most $`uL\ln2/t\lt1/8`$.

## Place a collision without changing the transcript

Take a witness in the intersection. Freeze the other $`t-u`$ positions at that witness. On the $u$ selected positions, start with the at most $h$ rows of transcript constraints. Whenever their span contains a nonzero row supported on at most four remaining positions, fix all positions of its support at the witness values and project the row span onto the remaining blocks. Each step lowers rank. It removes at most $`4h`$ positions in total. The residual affine system is nonempty and at least two positions remain.

The uniform law on that system is uniform on every set of at most four remaining positions. Otherwise a linear combination would constrain just those positions. Condition on equality of two remaining words, an event of probability $`1/Q`$. Every individual remaining label is still uniform, including those two. The union bound and the total deficiency below $`1/8`$ show that with positive probability all labels belong to their $`B_i`$. This gives a collision in the prescribed accepted intersection, a contradiction.

The small-support assumption was used only to get a large product via the random choice of $I$. One cannot replace it in that step by a bound on the **number** of queries. For example a single parity taking the first bit at every word reads all of $I$. An isolated such parity can be included in the shared transcript. A proof for general trees would need to handle large families that remain dense after any allowed common transcript.

## Implications for the two destinations

For a free decoder this rules out every fixed power saving in $W$ within the stated support regime. For the actual quadratic decision slice at polynomial length, the counting estimate in [the upper controls](upper.md) allows $`\log_2 K=O(w^2\log w)`$. Thus the same conclusion applies with a smaller value of $t$. Any ordinary realization of that map needs at least $W$ output gates, even if all intermediate computations can be shared. This is a gate count for the preprocessing alone. It supplies no lower bound for an unrestricted decision circuit substituted at the end.

The [projection controls](upper.md) have two-word paths. Their widths match this exponent both with a free decoder and at the exact decision threshold. For general dense masks the remaining implication is from bounded depth to a comparably strong obstruction without any word-support premise.
