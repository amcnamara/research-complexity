# Linear pick access in a constant number of batches

This is an optional improvement to [the elementary probes](probes.md). One direct observation can satisfy exactly the same no-discovery implication (1) with $O(m+1)$ pick-bit calls in a single batch, polynomial time and $O(1)$ original-member rechecks. No gain in overall time over the elementary construction is asserted. The constants here are large. The point is that losing consistency on **all other sizes** need not cost a factor in pick-query order or unboundedly many adaptive rounds.

## From triple responses to two-symbol lists

Fix the alphabet $`\Sigma`$ of size 256. We will encode each $m$ bit word $u$ by a sequence $E(u)$ of $H=O(m)$ symbols. For now fix a position and write $s(u)$ for that symbol. Use a fixed family of maps $c$ from the alphabet to $`\{0,1,2\}`$ realizing every assignment on up to four distinct symbols. One can simply use all maps that are zero except at up to four symbols. Write $J$ for the constant family size.

For each map, give every other member $u$ multiplicity $c(s(u))$. Query both anchor types, reading at $`x_0`$ alone and the OR at $`x_0,x_1`$ respectively in their own predicates. There are $3J$ pick-bit calls at this position. For each of the two response tables separately, call a pair of distinct symbols $i,j$ feasible if **each** bit can be forced on some pattern of two multiplicities. Precisely, for each bit $v$ there must be values $r,t$ such that every queried map with $c(i)=r,c(j)=t$ gave response $v$. The maps need not have the same values elsewhere. All these pattern classes are nonempty. Find the first feasible pair in a fixed order and list its two symbols. Use an empty list if none exists.

Any two feasible pairs for the same table intersect. For disjoint pairs, impose a zero-forcing pattern for the first and a one-forcing pattern for the second. A queried map realizes both, impossible. This argument compares answers at **one map**, without any equality assumption for its off-size variants.

Suppose (1) fails at $x$ on a triple with companions $y,z$. Then one of the three rows of the [profile table](probes.md) has different forced bits. Fix that response type for the whole argument. Wherever $`s(y)\ne s(z)`$, their symbols are a feasible pair, because matching each profile prints exactly its original three words. Thus the list at every such position contains at least one of the two true symbols. The positions can favour different words. Both response types are processed, so the computation does not need to guess which type works.

## An explicit encoding with short lists

For $`m\ge1`$ let $k$ be the least positive integer with $`k\lceil\log_2(k+1)\rceil\ge m`$, and put

```math
b=\lceil\log_2(k+1)\rceil,\quad N=8192k,\quad
N\lt P\lt 2N,\quad s=\lceil\log_2 P\rceil,\quad t=32s,\quad H=Nt,
```

where $P$ is the first prime above $N$ (Bertrand's postulate). Use trial division. Now $`2^b\le 2(k+1)\lt P`$. Pad the word canonically to $kb$ bits, giving $k$ coefficients in the prime field by reading $b$ bits at a time. Evaluate the resulting polynomial of degree below $k$ at the first $N$ different field elements. Distinct inputs agree on at most $k-1$ blocks by the polynomial root bound. Minimality of $k$ implies $`k\log(k+1)=O(m)`$, since for $`k\ge2`$ we have $`(k-1)\lceil\log_2 k\rceil\lt m`$. Thus $H=O(m)$.

For each field element assign a different inner word of length $t$ over $`\Sigma`$ with any two agreeing on fewer than $s$ positions. To construct the table successively, consider a uniform trial word. The fraction matching a fixed earlier word at least $s$ times is at most

```math
\binom{32s}{s}256^{-s}\le (32e/256)^s\lt  (3/8)^s.
```

The expected number of bad earlier words is less than $`P(3/8)^s\le(3/4)^s\lt 1`$. Choose each successive symbol to minimize this conditional expectation, breaking ties by order. Every conditional count is computed exactly by summing binomial counts of suffixes with sufficiently many matches to each earlier word. The mean over the next symbol is the current expectation. At the end the bad count is an integer below one. No randomness or advice is needed. Concatenate these inner words on the $N$ evaluations.

Take the lists from a successful response type. The two true encodings differ on at least $(N-k)31s$ positions, so their combined hit count is at least this number. At least one word hits on more than $5H/12$ positions, since $`(N-k)31s\gt 5H/6`$. It must then hit in at least a third of the positions of **more** than $N/8$ blocks. Otherwise even giving full credit in those blocks gives at most

```math
H\left(\frac18+\frac78\cdot\frac13\right)=5H/12.
```

In each block list every field element whose inner word matches the two-symbol lists at least $t/3$ times. There are at most 17. Indeed, take 18 such elements if possible. A bucket is a position and a listed symbol there. There are at most $2t$ buckets. For occupancies $r$ among the chosen 18 words, $`\sum r\ge6t`$. The inequality $`4r\le r(r-1)+6`$ holds for every nonnegative integer, so ordered collisions total at least $12t$. But the 306 ordered pairs of distinct words each agree in fewer than $t/32$ positions. This gives fewer than $12t$ collisions.

[Batch.lean](Batch.lean) checks intersection of feasible pairs and the occupancy, agreement and interpolation inequalities. The coding construction, interpretation of counts and polynomial operations are written arguments.

## Recovering a short list of original words

Use ordinary polynomial interpolation with two variables. Impose one homogeneous vanishing constraint at each listed point (evaluation index, field element). With monomials $`X^iY^j`$ for $`0\le i\lt 512k`$ and $`0\le j\lt 512`$ there are $32N$ coefficients and at most $17N$ constraints. Compute any nonzero solution $Q$ by elimination. If a polynomial $f$ of degree less than $k$ hits more than $N/8$ block lists, then

```math
\deg Q(X,f(X))\le 512k-1+511(k-1)\lt 1024k=N/8
```

whenever this polynomial is nonzero. It has too many distinct zeros, so it vanishes identically.

For completeness, extract all such candidate polynomials with the coefficient recursion of [Roth and Ruckenstein, Reconstruct](https://ronny.cswp.cs.technion.ac.il/wp-content/uploads/sites/54/2016/05/rs.pdf#page=12). Divide out the largest common power of $X$ from the current bivariate polynomial, so its specialization at $X=0$ is nonzero. For each field root $a$ of this specialization take $a$ as the next coefficient, substitute $Y=a+XY'$ and normalize again. Every sought polynomial root follows one branch at every step. A nonzero bivariate polynomial stays nonzero under this substitution, for example by its leading coefficient in $Y$.

If a specialized root has multiplicity $r$, the term with $`(Y')^r`$ after substitution has lowest power of $X$ exactly $r$. All higher powers of $Y'$ carry higher powers of $X$. Thus normalization divides out at most $`X^r`$, and the next specialization has degree at most $r$. Summing these degrees over a level never exceeds 511. There are at most 511 children per level in total. After $k$ coefficients test the identity directly and undo only canonical input encodings. This argument works for any lists, including those produced on a dense input. Recheck every returned address on the original predicate and require inequality to $x$. Process both response types for at most 1,022 candidates. On a promised triple violating (1), at least one companion is retained. Truncating to the least two distinct other members is harmless.

## Uniform cost

A direct observation uses $3JH$ pick-bit calls and at most 1,022 rechecks. Substituting into the [signed rule](transfer.md) gives at most $3(3JH+6)$ calls per proposed tag. Three successive observation batches and one final batch for local scores suffice. The latter can print all needed full and doubled predicates once the graph is known. This counts batches of pick tests. The tests themselves can make adaptive oracle reads.

For clarity take $A=L+m+2$ with $L$ the charged original predicate length. Each projected predicate includes one copy of that circuit. Evaluating a fixed coordinate of $E$ uses a polynomial evaluation by Horner's rule, a table lookup among $P$ rows and a fixed map on 256 symbols. Each field operation uses schoolbook arithmetic on $`O(\log A)`$ bits, implementable by $`O(\log^3 A)`$ gates including division with remainder. A lookup by parallel comparisons and Boolean selection takes $`O(Pt\log A)`$ gates or fewer. Thus $`B'=K'A^5`$ bits per printed query generously covers all wires, constants, headers and the proposed word. The family of maps is fixed and enumerable independently of the input length.

One deliberately loose sequential time bound, with the same nondecreasing clock $T$ as in the elementary construction, is

```math
O\big(A^{20}+(m+1)T(B')\big).
```

Indeed $P,N,H=O(A)$, and the inner table is built by checking $P$ earlier words at each of $O(Pt)$ steps with a fixed alphabet and counts of $O(t)$ bits. Interpolation uses cubic field-operation count in $N$. In coefficient recursion the degree in $X$ starts below $512k$ and grows by at most 511 per step. Trying all $P$ elements for each node, including all polynomial substitutions and checks, is polynomial with $`O(A^3)`$ field operations for fixed degree bound in $Y$. Even using quadratic time per printed description and sequential scans of the arithmetic tables in place of random access fits the displayed bound. The large preprocessing and constant factor are costs of this construction. The three passing tags of the elementary construction are unchanged.
