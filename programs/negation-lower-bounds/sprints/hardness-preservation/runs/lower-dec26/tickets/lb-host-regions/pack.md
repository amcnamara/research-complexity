# Column sets that work for every choice of one equation per clause

**HOST · family · removing the distinct-region assumption.** In [the exact-target estimate](prime.md) the independent-input step could use different colors for different alternatives in a clause. This fails for two allowed counts of the **same** region. Also, high row rank alone is insufficient for this step. The rows $`x_1+x_j`$ for $`2\le j\le m`$ are independent, but the tests $`x_1+x_j\in\{0,1\}`$ all pass whenever $`x_1=0`$.

Here is a replacement. We allow the rows **within a clause** to be dependent, including exact repetition of a linear form with different targets. All linear algebra in the estimates is over the prime field of order $m$. See [the seed parameters](reserve.md#target-and-model). Write $`w\ge1`$ for an integer bound on the number of alternatives per clause. Use

```math
 B=4096w^2,\quad t=wB,\quad h=2t^2,\quad
 z=\max\{\lceil\nu^{1/4}\rceil,w(wh+2)\},\qquad
 \alpha=2^{-16z}.
```

Assume $`z^2=o(\nu)`$ for the asymptotic statements, for example $`w=\lfloor\nu^{1/18}\rfloor`$. In particular all fixed widths are covered eventually.

## Choose the columns

Build an ordered list of projected clauses. A projected clause can have a Boolean alternative on a private set of at most $wh$ raw coordinates, false on at least one assignment. Call it the small part, taking the constant false when absent. The other alternatives are at most $w$ scalar equations on arbitrary rows. For different projected clauses the private sets must be disjoint. Keep $B$ pairwise disjoint sets of columns, disjoint also from the private sets. We call them $`I_b`$, for $`1\le b\le B`$.

Let $R$ consist of **all** equation rows chosen so far. For each $b$ maintain these two properties.

1. On $`I_b`$ each row is outside the span of all rows from **strictly earlier clauses**.
2. In the matrix $R$, the columns on $`I_b`$ span every still unused column, meaning a column in none of the private sets or the $`I_j`$.

Start with empty sets. To add one projected clause reserve its private set from unused positions. Suppose each of its equation rows, on the remaining unused positions, has Hamming distance at least $t$ from the span of the old rows there. Append all the new rows, then in order extend each $`I_b`$ by unused columns to span the remaining unused columns in the augmented matrix. This uses at most $w$ new indices per set. Indeed the old projection of the extended column span equals that on $`I_b`$ alone by property 2, and there are at most $w$ new coordinates in each column. The quotient by the span on $`I_b`$ thus has dimension at most $w$.

Before extending $`I_b`$, fewer than $`Bw=t`$ columns have been used by the earlier extensions at this step. So no new row agrees on the remaining unused columns with a combination of old rows. If such agreement held on the extended $`I_b`$, the column span would give agreement over all those unused columns as well. This proves property 1 for the new rows. The old properties persist because the column sets only grow and the unused set only shrinks. Consequently **every** choice of one equation from each of any subset of the projected clauses gives independent rows on **each** of the $B$ sets.

## What failure of the distance test buys

Consider one vector equation $`A x=y`$. Any row in the row space of $A$ gives a necessary scalar equation by the same combination of the targets. Let $U$ be the current unused positions after reserving a proposed private set. Suppose **no** row in that space has distance at least $t$ on $U$ from the old row span on $U$.

In the quotient by the old row span, every class contributed by $A$ has a representative of weight less than $t$. There are at most $`(1+m(m-1))^t\le m^{2t}`$ such vectors, by using up to $t$ position and nonzero-value pairs with a blank option. Hence the quotient image has dimension at most $2t$. Choose a basis of these classes and one such representative per basis member. The union of their supports has size at most $`2t^2=h`$. Thus **all** rows of $A$ are combinations of the old rows and the individual coordinate rows on those at most $h$ additional positions and the already removed positions. There is no dependence on the length of the target vector.

## Probability of passing the projected clauses

Use the [unconditioned background, polynomial and mask](blocks.md#the-exact-draw-and-the-needed-estimate). For any fixed system produced with properties 1 and 2, of size

```math
 L\lambda^{1/8}\le s\le L\lambda^{1/3},
```

the probability of passing all $s$ projected clauses on $X$ is at most $`\exp(-\alpha s/5000)`$ eventually. The argument also works without locality.

**First use independent bits** of possibly different biases in $`[\beta,1-\beta]`$ with $`\beta=1/64`$. Fix all positions off the $`I_b`$. Suppose there are $j$ clauses whose small parts fail. Choose one equation per such clause, in at most $`w^j`$ ways. If some choice is impossible because the clause has no equation, success probability is zero. For any choice, each $`I_b`$ contains a basis of $j$ columns on these rows. By character inversion and Hölder on these $B$ disjoint bases, the probability that all chosen equations hold is at most

```math
 \left(\frac1m\sum_{a=0}^{m-1}
 \exp\left(-\frac{B}{16}\left(\frac{\min(a,m-a)}m\right)^2\right)\right)^j
 \le (1/m+8/\sqrt{B})^j .
```

Indeed for a bit of bias $p$ the squared magnitude at phase $`a/m`$ is $`1-4p(1-p)\sin^2(\pi a/m)`$. The magnitude is at most the exponential in the sum with $`B=1`$, using $`\sin(\pi u)\ge2u`$ for $`0\le u\le1/2`$. Ignore all but the chosen bases. Apply Hölder with $B$ equal exponents to their products of magnitudes over a uniform frequency vector. Each basis maps that vector bijectively to $j$ uniform coordinates. This is the [same inversion step](prime.md#large-residual-rank) for a deterministic collection of bases. The sum is bounded by the term at zero plus twice the integral on the nonnegative half-line. Since $`w(1/m+8/\sqrt B)\le1/2`$ eventually, the conditional success probability is at most $`2^{-j}`$. The $s$ small parts use disjoint sets, each with failure probability at least $`\beta^{wh}`$. Averaging over their independent failures gives at most

```math
 (1-\beta^{wh}/2)^s\le\exp(-\alpha s).
```

This still holds with arbitrary shifts to all equation targets and on any larger set of independent bits containing the private sets and the $`I_b`$.

**Now use the actual draw.** We detail the adaptations of [the two rank cases](prime.md#separate-the-true-equations-according-to-residual-rank). Let $I$ initially contain every private set and all $`I_b`$. In the matrix of all scalar rows, add to $I$ a column basis outside the current $I$ in each of $`\lceil m^{1/4}\rceil`$ rounds. The final size is at most

```math
 s(wh+Bw)+ws\lceil m^{1/4}\rceil \le m^{3/4+o(1)} .
```

Write $`d=\lceil\alpha s/(64\lambda)\rceil`$. We have $`d\le c`$, $`d=m^{1/2-o(1)}`$ and $`\theta k=o(\alpha s)`$ for $`\theta=m^{-1/8}`$, the density of the original mask. The log number of choices of at most $d$ rows among $ws$ is $`o(\alpha s)`$, since $`\log_2(\mathrm e ws/d)=O(z+\nu)=o(\lambda)`$. Define the rank for the case split using all **true scalar equations** on $X$, restricted outside the final $I$.

* Below rank $d$, first discard the event $`|(S\cup C)\cap I|\ge d`$ of probability at most $`\binom{|I|}d(2k/m)^d\le2^{-\lambda d/5}`$ by interpolation and independent sampling. Fix $`S,C`$ off that event. Give all of $I$ independent background bits, including fictitious bits on $C$. The actual word on $I$ can be obtained by flipping some subset of $`(S\cup C)\cap I`$. Pay for all at most $`2^d`$ choices. Every fixed choice retains independent biases in $`[\beta,1-\beta]`$, so small parts remain nontrivial on the binary cube. Guess a basis of the true outside rows and all contributions to those rows from outside $I$, with cost at most $`2^{o(\alpha s)}m^d`$. This fixes the outside contribution to every true row, extending arbitrarily to the other rows. At correct guesses every true equation is still true after shifting targets. All small parts use only $I$. By the independent estimate the cost for this case, apart from the discarded event, is at most $`2^d 2^{o(\alpha s)}m^d\exp(-\alpha s)\le\exp(-\alpha s/2)`$. No conditioning on correctness of the guesses is used.
* At rank at least $d$, choose $d$ true rows independent outside $I$. Each of the added bases projects onto a spanning set on these rows. Apply [the fair-bit calculation, (3) and (4)](prime.md#large-residual-rank) to these prescribed equations. It bounds the probability by $`\exp(O(\theta k))m^{-d/17}`$ for each choice. The earlier calculation uses only the projected bases, their disjointness, the prime and the rule that the chosen pivots depend on the pool and polynomial alone. Other rows may be dependent. The factor $`2^{o(\alpha s)}`$ for the row choices gives probability at most $`\exp(-\alpha s/2000)`$ eventually.

Summing proves the asserted probability bound. Cases with no scalar equations use just the small-rank argument. The target shifts in the first case may be inconsistent with equations not needed to witness truth. A single surviving alternative per clause is sufficient.

## Checks

[Lists.lean](Lists.lean) checks the fresh-row implication from column extension and the distance bound. Run `python3 -B pack.py` here with [prime.py](prime.py). The [finite test](pack.py) checks 180 column extensions, all 5,040 selections in that sample including skipped clauses, 72 dependent groups and 72 reserved positions. It also checks lifting through the quotient in 42 small cases and finds a distant combination in 138 others. The scalar integral estimate is compared numerically in 36 cases. Dimension accounting, the probability argument and asymptotics are hand proofs. The comparison with [Ferber, Jain and Zhao, v1, Theorem 1.11](https://arxiv.org/pdf/1808.07222v1#page=5) concerns the use of disjoint bases for point probabilities. Here the columns work for all choices, permitting dependent alternatives within clauses, and the second estimate concerns the masked prime-field experiment. No priority or independent verification claim.
