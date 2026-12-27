# Average ambiguity depends on how many copies are allowed

[Rank and actual matches](ambiguity.md) · [Separate histories in a DAG](history.md) · [Local normalization](local.md)

Use the full row law $`\nu`$ from the [kernel](kernel.md) and the column law $`\pi`$ conditioned on a set $B$ of rejected columns, with $`\pi(B)=\beta\ge b_0\gt0`$. The two samples remain independent. Both $K$ and $h$ are positive constant fractions of $N$, with $h/N$ bounded away from one. Write $L$ for the number of rectangles in a directional disagreement cover, and $`\mu`$ for the mean number matching a pair. A rectangle can be a physical terminal after independent proof selection. Count that terminal once, without counting its separate histories.

* Any such cover satisfies

```math
\mu=\Omega\left(\frac{N^2}{L(1+\log_2(1+L/N))^2}\right).
\qquad (31)
```

In particular for $L=O(N)$ the mean is linear. If all input occurrences of each rail are identified **before** taking common terminals, there are at most $2N$ such terminals, independent of the number of internal gates. Thus even the average number of common rail labels in this representation is linear.

* In contrast, for any fixed $`C\gt0`$, with polynomially many rectangles and repeated labels there is a cover for which the mean is at most $`1+N^{-C}`$ **on every individual row and column**. The same holds for any fixed positive integer moment after choosing the polynomial accordingly. The total rank of any exact nonnegative disagreement assignment remains exponential. The construction is unconditional as a cover. It can also be imposed on the independent proof matches of any given circuit with polynomial overhead if terminal copies are permitted.

## A lower bound from the rarer endpoint

Write $`A_j\times B_j`$ for the rectangles, $`a_j=\nu(A_j)`$ and $`b_j=\pi(B_j\mid B)`$. Then $`\mu=\sum_j a_j b_j`$. Assign each rectangle to the side where its membership probability is smaller, breaking ties publicly. On its own input each side lists the assigned rectangles containing that input on its side. Every matched rectangle is in one of the two lists. Their combined expected length is

```math
w=\sum_j\min(a_j,b_j)\le \sum_j\sqrt{a_j b_j}\le\sqrt{L\mu}.
```

Keep just the rows and columns on which the corresponding list has length at most $`4w/b_0`$. Markov's inequality on each side separately leaves a **product**, of row mass $`\alpha\ge 1-b_0/4`$ and column mass $`\beta'\ge\beta(1-b_0/4)\ge 3b_0/4`$ under the unconditioned laws. Each pair there matches at most $`p=\min(L,\lfloor8w/b_0\rfloor)`$ rectangles. Use the [supervisor's first-match bound](https://github.com/amcnamara/research-complexity/blob/bfd478c8547ada5013b0dc63926db799d98268de/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/reports/2026-12-27-072445-hour-four.md#addendum-on-the-cost-of-overlap) on this product, followed by (17) in the assignment argument. Since $`\sqrt{\alpha}-\sqrt{1-\beta'}`$ is bounded below by a positive constant, we have

```math
2^{\Omega(N)}\le\sum_{i=1}^p\binom Li\le(eL/p)^p .
```

Here $e$ is the base of natural logarithms. The final inequality follows by weighting terms by $`(p/L)^i`$. This forces $`w=\Omega(N/(1+\log_2(1+L/N)))`$. For detail let $`D=1+\log_2(1+L/N)`$. For a sufficiently small constant $`a\gt0`$, $z=aN/D$ satisfies $`z\le L`$ since already $`L=\Omega(N)`$ by the binomial sum. The increasing function $`z\log_2(eL/z)`$ there is at most $`aN(2+\log_2(e/a))`$ using $`\log_2 D\le D`$. Thus $`p\ge aN/D`$ for small enough $a$, proving the claim about $w$ and then (31).

This also works on any fixed positive-mass subfamily of the columns with all rows. With $`L\le c_0 N`$ the conclusion cannot come from very rare high counts alone. A constant fraction of pairs must have a linear number of matches because the maximum is $`c_0 N`$.

## An almost unambiguous cover on every line

Let $`k=\lceil D\log_2 N\rceil`$ with $D$ a fixed sufficiently large constant, so $`k\le K`$. Fix $`\lambda\gt0`$ with $`N-h\ge\lambda N`$. Bob can select $k$ known positions from a public family $`\mathcal S`$ of polynomially many sets, using only the mask. For example partition the positions into consecutive blocks of lengths between $`r=\lceil k/\lambda\rceil`$ and $2r$ by adjoining a remainder to the last block. Some block has at least a $`\lambda`$ fraction known. Include every $k$-subset of each block and choose the first available one in a fixed order. Thus $`|\mathcal S|\le N2^{2r}`$.

Partition by Bob's chosen set $S$ and Alice's pattern $`a=x|_S`$. For this pair of choices use the following rectangles.

1. If $a$ differs from Bob's known signs on $S$, split by the first such coordinate. Each piece is a rectangle because within these choices the coordinate is determined by Bob. Use that disagreement.
2. Otherwise intersect the agreement rectangle with each of the $2N$ raw directional rail rectangles, retaining one copy of each. Every pair in the agreement rectangle has a legal answer by hypothesis.

There are at most $`|\mathcal S|2^k(k+2N)`$ rectangles. Each pair has one match outside the agreement case and between one and $2N$ inside. On **each fixed column**, agreement has probability exactly $`2^{-k}`$ by the projection law. On **each fixed row**, before conditioning on $B$ its probability is $`2^{-k}`$ since the choice of $S$ used no signs. After conditioning it is at most $`2^{-k}/\beta`$. For moment order $`d\ge1`$ the excess over one on either line is at most $`(2N)^d2^{-k}/b_0`$. This proves the claim by choosing $`D\gt C+d+1`$. A different polynomial can be used for each requested moment and error. Equation (16) still requires exponential total rank for an exact nonnegative assignment, even one allowed to use any legal rail.

## Same output under a circuit transformation

If a circuit $R$ is given, replace it on the nonempty partial words by

```math
\bigwedge_{S\in\mathcal S}
\ \bigvee_{a\in\{-1,1\}^S}
\left(\left(\bigwedge_{i\in S}[a_i\text{ offered at }i]\right)
\land R_{S,a}\right),
\qquad (32)
```

where each $`R_{S,a}`$ is a separate copy of $R$. Use binary trees for the displayed connectives. Every $S$ has an offered pattern, so the value is identical on the entire required domain. The size multiplier including the additional tests is polynomial. Even a hypothetical polynomial robust circuit would remain polynomial and robust.

Use distinct guard terminals for distinct occurrences, and within each copy of $R$ use at most one input terminal per rail. On a singleton, Alice's proof selects its unique pattern for each $S$ and proves all corresponding guards and copies. On a rejected partial word, Bob selects the same mask-dependent $S$ as above. For a mismatching pattern Bob rejects by one first mismatched guard only. For the one agreeing pattern he rejects by its copy of $R$. These are legal separate choices. The number of common physical terminals is exactly one off agreement and at most $2N$ on agreement. Thus the low means above apply despite raw gate overlaps. This argument concerns one specified rule for the rejecting proofs. Other choices can give larger counts.

If input wires are required to originate at a single common vertex per rail, one can mark the occurrences by separate identity gates $`z\land z`$ and count them as stops whose local answer is that rail. The estimate concerns those physical stops. Going one step further to count **globally identified input vertices** changes the quantity, and (31) gives linear mean at those vertices. Counting all unused copies of a true or false input in the raw gate rectangles also changes the quantity. No averaging here charges a proof history more than once at the same matched terminal.
