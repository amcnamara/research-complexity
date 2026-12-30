# One low-defect row is the exact limit for a sampled addition

**Decision for SLACK.** A polynomial lift of the added term can coexist with the strongest possible failure of the single-point test. Even if the price distribution and a whole chain of exact faces and projections are selected after inspecting the term, a point may cover **only one** row up to a preassigned threshold. This includes distributions on very small blocks. The choice of the addition here uses nonuniform advice. The [explicit sparse construction](protection.md) has different quantifiers and a [genuine small-block escape](escape.md).

## Statement

Fix $n\ge1$, $0\le k\lt n$, $p\ge1$ integral and $D\ge0$. It suffices to take integer $`T=n^2`$. More generally let $T\ge1$ be any integer. There is a single rational polytope $Z$ in the dictionary of $`C_n`$ with the following guarantee.

* Take any finite sequence of whole exposed faces and affine maps sending $`C_n`$ exactly to $`C_m`$ with $m\ge n-k$. Apply the same exposures and linear parts to $Z$, yielding $Z'$ up to translation. Normals and maps may be real. Intermediate dimensions need no bound.
* Take **any** other nonempty terminal polytope $Y$ and any decomposition $`Z'+Y=Q+\sum_j S_j`$. Allow no removal, or give the removed supports the [line budget (5)](protection.md#costs-and-line-budget) with the box and tolerance below. All these choices may know $Z$.
* Consider every terminal price $w$ with integer scores in $[-T,T]$ on **all** terminal binary generators. For each $q\in Q$ the set of such prices satisfying $`h_Q(w)-w\cdot q\le D`$ spans dimension at most one.

In particular, take $`T=n^2`$. The entire [row dictionary](defect.md#rows-and-statement) with all $`1\le h\le |A|`$ has at most **one** low-defect row at any one point. The singles determine $A$ up to any nonzero proportionality, and for $`|A|\ge2`$ the common pair coefficient fixes the multiplier and hence $h$. A singleton admits only $h=1$. The one-bit target satisfies this assertion trivially.

For any probability law on these rows, sort the atom masses as $`a_1\ge a_2\ge\cdots`$ and pad by zeros. The **optimal** success probability of a list of $L\ge1$ points fixed before observing the row, with the choice inside the list made afterwards, is

```math
\max_{q_1,\ldots,q_L\in Q}\Pr\left\{\min_{1\le i\le L}(h_Q(w)-w\cdot q_i)\le D\right\}
=\sum_{i=1}^L a_i .
```

The upper bound follows from the one-row assertion. For equality take an exact maximizing point for each heaviest atom. Randomizing the list independently of the row cannot improve this. Thus no distribution on two different rows guarantees a common good point. Point masses are the unavoidable exception. No mean-error hypothesis is used.

## Why a random triple can see any two prices

Let $`d=n+\binom n2`$. Every chain pulls back to a common set $F$ of surviving source words and an affine map $A$ on the original dictionary. The first step takes all maximizers of a score. At each later step pull the score back to the source and maximize on the current survivors. Hence $F$ consists of precisely the words where a list of affine equalities holds. Every intermediate projection commutes with taking the convex hull of the surviving generators. One may take a single source hyperplane for $F$, allowing the whole space. Indeed use any finite lexicographic combination of these scores with successive weights small enough to preserve all earlier strict comparisons among the finite generators. Each terminal generator is extreme by its singles, so fix **one** surviving representative mapping to it. Other words may map to fractional points.

Take two linearly independent allowed terminal prices $w,w'$. On a uniform terminal word $x$ consider the pair of readings

```math
r(x)=(w\cdot p(x),w'\cdot p(x)).
```

At least one quarter of the words lie off any prescribed affine line of readings. Its equation gives a nonconstant multilinear polynomial of degree at most two, since independence makes the linear combination of the two price vectors nonzero. For a nonzero pair coefficient, fixing every other bit leaves a nonzero alternating difference on the four corners. At least one corner misses the equation. With only singles use a nonzero coefficient and the two corresponding corners. The property holds in particular for the level sets of the first reading.

For three independent uniform terminal words the pair of readings on the second word differs from that on the first with probability at least $1/4$, even just testing the first coordinate. Conditional on any two distinct pairs, the third misses their line with probability at least $1/4$. Thus three independent uniform source words, drawn with replacement, have probability at least

```math
2^{-3k}/16
```

of landing among the fixed representatives and giving three noncollinear pairs of readings. Indeed a uniform source word lands among them with probability $`2^{m-n}\ge2^{-k}`$, and conditionally its image is uniform. The three pairs have integer entries in $[-T,T]$. We will use **only** survival, these bounded integer values and noncollinearity. We need no test for whether an individual survivor really was the chosen representative.

## Paying for all chains and real maps at once

An event on ordered triples is determined by three tables on the $`2^n`$ source words. Record membership in $F$ and, for each of the two pulled affine prices $`w\cdot A(\cdot)`$ and $`w'\cdot A(\cdot)`$, its exact integer value in $[-T,T]$ or a blank otherwise. A triple succeeds if all three survive and their three fully recorded reading pairs are noncollinear. This event contains the one just counted.

For each table the data amount to the equality pattern of at most $`2^n(2T+1)`$ prescribed affine equations on $d+1$ parameters. For the survival table use just the zero-level equations of its hyperplane. Any realized pattern is determined by at most $d+1$ satisfied equations. Choose a basis of their normals. Consistency fixes the constants on all dependent satisfied equations and the intersection of the basis equations forces exactly the original satisfied set. Unused slots can be marked empty. Consequently all possible events together number at most $`2^\beta`$ where

```math
\beta=3(d+1)\left(n+\lceil\log_2(2T+2)\rceil\right).
```

This count uses no discretization of an exposing fan or of the coefficients in $A$. Choose

```math
s=16\cdot 2^{3k}(\beta+1)
```

independent triples. A union bound over realizable events gives failure probability at most $`2^\beta\exp(-\beta-1)\le e^{-1}`$. Fix one successful list **before** any choices of chains, corrections, distributions or points. This count is inspired by [FACE's sampled lists](../vary-selector/samples.md) at `8be9b6caea9e0f1e4574fc8a7b8daf8fb671d77e`. The earlier test seeks some line with a depth obstruction. Here the two endpoints can be prescribed last, and the counted tables only record their values.


## Installing the polygons and measuring the residual

Take $`M=2^p`$, the least power of two $B\ge4T$, and

```math
G=8MB^3,\qquad N=2BG,\qquad K=2(\lceil D\rceil+1).
```

For a sampled triple $x,y,z$ use the two directions $`U=p(y)-p(x)`$, $`V=p(z)-p(x)`$. Install the [folded polygon](protection.md#costs-and-line-budget)

```math
\mathrm{conv}\{K(2GiV-i^2U):-N\le i\le N,\ i\in\mathbb Z\}
```

for every signing and ordering of these two directions. Sum over the at most $8s$ factors, keeping even degenerate factors if desired. This is $Z$.

If two independent allowed prices were both good for the same point, take a successful triple for those endpoints. Its three words tie at every pulled exposure. Each polygon from their differences therefore survives whole, even at intermediate projections and through tied faces of all other factors. This follows from additivity of nonnegative deficits for sums. The two terminal readings of each direction are integer differences bounded by $2T$ in magnitude. Noncollinearity gives a nonzero integer determinant $\Delta$. Order and sign the directions so that $w$ has first reading at least one. These are exactly the hypotheses of the [two-endpoint calculation](protection.md#two-small-endpoint-defects-force-proportional-readings).

For precision, the sup norm of each endpoint price is at most $3T$. Each single is the score of its one-bit word. Subtract the two corresponding singles from the score of a two-bit word to recover its pair coefficient. The calculation constructs $M+1$ consecutive integer probes on an affine line. Each is a nonnegative combination of the two endpoints with coefficient sum at most $`2G|\Delta|\le4GB^2`$. Hence use the terminal box of radius $`12TGB^2`$ for approximate removals. Keep sum of uniform absolute errors $E\lt G$ and total line breakpoints less than $M/2$, as guaranteed by (5). The surviving polygon has second difference $`2KG|\Delta|`$ on the probes. Some three consecutive probes have an affine sum of approximate removals, and the true removals cost at most $4E$ in second difference there. The remaining defect would have second difference greater than $`4DG|\Delta|`$, although all its values lie in $`[0,2DG|\Delta|]`$ by nonnegativity and endpoint sublinearity. This contradiction proves the claim.

### Costs, limits and controls

There are at most $`8s(2\log_2(2N)+2)`$ lift inequalities by [the known polygon lift](../deep-summand/depth.md#a-folded-lift). Each block needs $`O(d+p+\log(2T))`$ nonzeros, including word products in the printed directions and shared output additions. Coefficients use $`O(p+\log(2T)+\log(2+D))`$ bits each, plus wire indices. The selection uses $3ns$ random bits or the same number of advice bits. From these words the lift is printable in polynomial time in the stated description length. There are no random bits in use. I have no efficient certificate that a particular sample serves **all** real maps. The list bound $`s=O(2^{3k}n^2(n+\log(2T)))`$ is polynomial for $`k=O(\log n)`$ and polynomial bit length of $T$. For $p=n$ and polynomial bit length of the threshold the lift is then polynomial, and it tolerates polynomially many polynomial-size removals of maximum depth $`o(n/\log n)`$. Requiring uniform deterministic generation leaves the weaker [explicit bound](protection.md). A fixed finite list of triples providing such witnesses for every pinning of $k$ prescribed deleted bits needs at least $`2^k`$ triples when $m\ge2$, since one surviving triple can serve only one prescription. This lower bound concerns this proof with literal simultaneous survivors.

Adding $Z$ to both terms preserves the difference exactly. Applying the same exposures lets the other term supply $Y$ above. The cheap [matching cube](controls.md#matching-and-changes-of-presentation) admits the same addition with the same effect on the original price rows, with both lifts small. Real invertible changes of coordinates preserve the defect at the corresponding prices. The finite-box error claim uses terminal units. Pay for the inverse matrix and any denominator clearing to transport a finite test. No arbitrary joint optimization is assumed to have the line budget, and removing the entire addition can erase the obstruction.

## Replay

Run `python3 -B triples.py`. For two, three and four terminal bits the code checks all 6, 66 and 496 unordered pairs of distinct rows across all $h$, respectively. The least ordered triple success fraction in each test is $3/16$. A single seeded prefix of 1723 triples from five bits works for all 66 pairs on each of 200 binary registers, 40 pinning faces, 10 maps complementing by a common pivot and 10 averages of selectors. In the averages the test discards all fractional images. The two summands of such an averaging map differ in only one selected bit. Every binary terminal word has a representative on which both agree. The map with common pivot $z$ takes a retained product of bits $a,b$ to $`ab-(a+b)z+z`$, still affine on the source dictionary.

[Triples.lean](Triples.lean) checks the nonzero alternating difference on a square, counting by four flips given the orbit premise, and the triple count from the two successive quarter estimates. Use the [Lean command](controls.md#checks-and-provenance) with `Triples.lean`. All three printed axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. The equality-pattern count, probability argument and geometric application are human proofs. The sampling idea is shared with FACE, and the removal comparison uses [RED's plane test](../aligned-addition/planes.md) as detailed in [the explicit construction](protection.md#scope-and-provenance). No priority claim is made.
