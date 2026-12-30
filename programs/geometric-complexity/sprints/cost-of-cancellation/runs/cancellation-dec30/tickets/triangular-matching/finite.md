# Exponentially many different sets of opposing endpoints on finite prices

**Candidate.** Use complete perfect matching on even $N$ labels with $`D=\binom N2`$ prices and a comparison budget $B\ge1$. A single distribution depending only on $N,B$ uses integer prices of

```math
O(\sqrt N\log(NB))\qquad\text{bits per coordinate}. \qquad (26)
```

Every price has a unique winning matching. A fixed graph may use signed real affine gates, biases, unrestricted reuse and $G\le B$ physical binary maxima. Assume absolute error at most one on the support of this distribution, without any condition between these prices. Write $`\log(B+2)\le c\sqrt N`$ for a sufficiently small absolute constant $c\gt0$ and take $N$ sufficiently large.

Collect the hinges as in [the scalar model](faces.md), now retaining biases. Write $F$ for the output. At a price $w$ choose a compatible mask $s$, allowing every fraction at ties, and define $d,\lambda$ by (2). Use the endpoint coefficients and nonnegative row functions

```math
y_{i,+}=\lambda_i-d_i,\quad y_{i,-}=d_i,\qquad f_{i,+}(u)=(z_i(u))_+,\quad f_{i,-}(u)=(-z_i(u))_+ .
```

A slot $(i,\sigma)$ belongs to the list at $(w,s)$ if **some other price** $u$ in the same finite support satisfies

```math
(-y_{i,\sigma})_+ f_{i,\sigma}(u)\gt\frac{\lVert u-w\rVert_\infty}{2BA}, \qquad A=\left\lceil256(D+1)/\tau\right\rceil,\quad \tau=\frac{1}{1024 B\log(2BN)}. \qquad (27)
```

The factor in (27) is invariant under a positive hinge rescaling with inverse outgoing scaling. A fixed prescribed list can occur under **some** compatible resolution on a set of mass at most $`\exp(-\Omega(\sqrt N))`$. Thus every policy for resolving ties requires $`\exp(\Omega(\sqrt N))`$ different lists. Except on a set of mass $`\exp(-\Omega(\sqrt N))`$, **every** compatible resolution has at least $`\Omega(\sqrt N/\log(B+2))`$ distinct physical comparisons on its list. Each has negative downstream coefficient. The same conclusions hold for the strict triangular lifts with one moving facet with the correct linear shift. In particular a fixed sign of each width change as in [the doubled control](directions.md) is consistent with many different sets of opposing **endpoints**.

## The price distribution

Use the odd size $t$ and length $T$ of [the matching chain](simultaneous.md#a-chain-that-records-distinct-comparisons) with $`T=\lfloor N/(2(t+1))\rfloor`$. Repeat on the free labels. Draw a uniform $t$-set, then pair all but one uniform label inside uniformly and match the remaining label to a uniform free label outside. Freeze these pairs. After $T$ stages complete the matching uniformly. At each prefix the final completion on the remaining labels is uniform.

Make two price digits per stage, first the indicator of all edges internal to the chosen set and then the indicator of the pairs just frozen. Append the indicator of the final full matching. For $`J=2T+1`$ let $`\xi_j`$ be these digits. Draw independent uniform integer noise $z$ in the box $`[-R,R]^D`$ and return

```math
R=4DA\,2^{\lceil\sqrt N\rceil},\qquad a_j=R A^{J-j+1},\qquad w=\sum_{j=1}^J a_j\xi_j+z . \qquad (28)
```

The final matching maximizes every digit, and the last uniquely. Its margin of at least $RA$ before noise exceeds $2DR$, proving uniqueness even throughout the box. The price norm is at most $`2RA^J`$, which proves (26). The random experiment proves existence and measure statements. It gives the evaluator no random coins, advice or extra observations.

## A marked set with no large interaction

For each price of a subset $X$ mark **one** compatible mask, before comparing to other prices. Suppose (27) fails for every ordered pair of prices in $X$ and every slot of the source price. We show $X$ has exponentially small mass on the square-root scale.

At each source $w$ let $`g_w=v_0+\sum_i d_i v_i`$, with no presumption of membership in the matching polytope. Formal affine substitution of all the marked fractions agrees with the graph at $w$. Its affine form is $`F(w)+g_w\cdot(u-w)`$. Keeping the biases in the double-sum cancellation from (3) gives

```math
F(u)-F(w)-g_w\cdot(u-w)=\sum_{i,\sigma} y_{i,\sigma}f_{i,\sigma}(u).
```

In fact the left side before subtracting its value at $w$ differs from $`F(u)-g_w\cdot u`$ only by a constant. The sum at $w$ vanishes by compatibility. Clip every negative coefficient on the right to zero. This gives at most $2B$ nonnegative factors shared across $X$, and increases any entry by at most $`\lVert u-w\rVert_\infty/A`$ by hypothesis.

### Getting a column with the right slope

Fix a terminal sequence of digits in (28). Inside its translated noise box retain the points of $X$. On each coordinate line discard the first and last $A$ retained points, or the whole line's retained set if shorter, using the original retained set in every direction. The union of discards occupies at most $`2DA/(2R+1)\le2^{-\lceil\sqrt N\rceil}`$ of the **full box**. Call the terminal sequence viable if at least one point survives and select such a column price $w$.

For each coordinate $e$ it has two points of $X$ on the line, one on either side at distance at least $A$. Their masks need not agree with its mask. At each such $u$ the clipped form gives

```math
g_w\cdot(u-w)\le F(u)-F(w)+\lVert u-w\rVert_\infty/A\le M\cdot(u-w)+2+\lVert u-w\rVert_\infty/A,
```

where $M$ wins throughout this box. Consequently $`\lVert g_w-M\rVert_\infty\le3/A`$. This is where we use accuracy at both neighbors. A formal tie mask by itself need not give a target vertex, as the [four-label test](faces.md#a-matching-failure-test) shows.

### Using the same columns against other terminal prices

At a prefix of full stages, let $E$ be the family of next $t$-sets admitting **some** viable continuation. Let $\mathcal A$ be the free matchings realized by viable continuations. Take one surviving price $u$ per row and one surviving price $w$ per column from their respective continuations. They may have different next sets. All previous digits agree. For the current internal-edge digit $j$ the total of the later digits and noise has infinity norm at most $`2a_j/A`$ on either price. Thus $`\lVert u-w\rVert_\infty\le2a_j`$. The target winners agree on the earlier digit **scores**. The winner at $u$ takes the maximum number of edges internal to the current row. Hence

```math
\left|\frac{h_P(u)-M\cdot u}{a_j}-S(U,M_{\rm free})\right|\le2D/A.
```

Here $M$ is the full matching at $w$ and $S$ is the slack of the free matching block. Divide the clipped factors' row functions by $`a_j`$. Compared with the last display, the two output errors cost at most $`2/a_j`$, the slope error at most $6D/A$ and the clipping at most $2/A$. The resulting nonnegative factorization therefore differs from $S$ by at most $`(8D+4)/A\le\tau`$ in each entry.

Use the [rectangle leakage estimate](interaction.md#the-rectangle-estimate-tolerates-small-leakage) with budget $B$. Here the error is two-sided. In that proof the retained mass at a three-crossing entry is still at least $`1-\tau-24B\tau\log(2BN)\ge31/32`$, and the same upper bound at $k$ crossings applies. Thus if at least $3/4$ of the next sets belong to $E$, the relative size of $\mathcal A$ is at most $`\exp(-\gamma\sqrt N)`$.

### Counting the viable sequences

If a prefix has this high row density, the conditional chance of a viable continuation is at most the relative size of $\mathcal A$ by uniformity of the final matching. Union over the $T$ possible prefix lengths. At every other prefix fewer than $3/4$ of next sets allow viability. Iterating conditional probabilities, the probability of a viable sequence never passing a high-density prefix is at most $`(3/4)^T`$. Adding back the discarded grid points, we obtain

```math
\Pr(X)\le 2^{-\lceil\sqrt N\rceil}+T\exp(-\gamma\sqrt N)+(3/4)^T=\exp(-\Omega(\sqrt N)). \qquad (29)
```

## From marked sets to simultaneous negative comparisons

Fix a proposed list of slots. Take all prices admitting it, marking one realizing mask at each. At any two such prices a listed slot has negative coefficient at the destination too, so its row factor vanishes there by compatibility. An unlisted slot at the source cannot meet (27) anywhere. Thus the marked-set argument applies.

There are at most $`(3B+1)^r`$ possible lists involving at most $r$ physical indices. Each index contributes its first slot, its second or both, and one can pad a sorted list. Apply (29) with $`r=\lfloor c'\sqrt N/\log(B+2)\rfloor`$ for a sufficiently small absolute $c'$. A union bound proves the claimed lower bound simultaneously against **all** compatible choices. This includes independent fractional resolutions at persistent ties. For polynomially many graphs fixed before sampling, a further union bound works with the same distribution at their common budget. It even permits $`\exp(c''\sqrt N)`$ graphs for a sufficiently small $`c''\gt0`$.

The [finite influence candidate](../uniform-cost/finite.md) at `4448b49025b64b90868e8493df51e546f64e0346` uses hierarchical prices, one-sided inequalities and neighboring observations for correlation. This test uses a different family, the rectangle lemma for complete matchings and paired marked prices. It bounds the number of distinct interacting endpoints and the number of physical comparisons affected at a price. Taking a logarithm of the number of lists would still give only a polynomial lower bound on physical work. All probabilistic and circuit arguments here are hand proofs.

## Local verification

[Finite.lean](Finite.lean) proves the two-neighbor slope bound, dot-product error and final normalized arithmetic assuming the displayed local errors. The three printed declarations use `propext`, `Classical.choice` and `Quot.sound`. Use [the Lean command](ancestors.md#limits) with `Finite.lean`. [finite.py](finite.py) uses a fixed eight-label graph with biased matching scores and a pair of equal hinges with opposite output coefficients. It checks 400 terminal row-column comparisons, including 119 positive target slacks. All 800 deliberately extraneous binary slopes had a detecting same-box neighbor. Run `python3 -B finite.py` here. The small test uses three-label sets and two stages for local arithmetic. It is below the parameters of the asymptotic rectangle lemma.
