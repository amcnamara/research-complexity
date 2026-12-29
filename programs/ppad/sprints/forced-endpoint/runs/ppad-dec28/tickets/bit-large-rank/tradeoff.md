# A rank and size tradeoff at constant error

Use the [same quadratic face, reader, gate costs and adaptive reduction](path.md). Every ordinary circuit here has depth at most two on the original literals. Each circuit can depend on the entire history. There is no bound on the total number of different circuits. Write $n$ for the number of pairs and $S$ for gates per ordinary question. The full print length is $`\Theta(n)`$.

**Theorem.** Fix $`0\lt\kappa\lt1`$, $`s\gt0`$ and $`0\lt g\lt1`$. Suppose every path has affine rank at most $`\kappa n`$ and at most $`n^g`$ ordinary replies of size $`S=O(n^s)`$. Then

```math
s\lt (1-g)\left(2+\log_2(1/\kappa+1/2)\right)\space
\quad\Longrightarrow\quad |1-2e|\le\exp(-\Omega(n^g)).\qquad (6)
```

Here $e$ is uniform error on the entire cube. This also holds for independent random coins under a common path budget.

For $`\kappa=1/2`$ the threshold in parentheses is $`b_*=2+\log_2(5/2)=3.321928\ldots`$. For every fixed $`0\lt s\lt b_*`$, error at most $`1/3`$ requires

```math
r\ge n^{1-s/b_*-o(1)}.
```

For example, sizes $n$, $`n^2`$ and $`n^3`$ require more than $`n^{0.69}`$, $`n^{0.39}`$ and $`n^{0.09}`$ ordinary replies respectively for all sufficiently large $n$. For **any** fixed polynomial size exponent the tradeoff gives some positive power lower bound at a sufficiently small **constant** affine rank fraction. The [count bound alone](path.md) stops growing at quadratic size. The new proof does not require [short-equation hypotheses](slices.md). It does not reach $`\Omega(n/\log n)`$ in general.

## 1. Reduction to systems of bounded rank

Put $`l=\lceil n^g\rceil`$. By (1) of [the adaptive reduction](path.md), it suffices to prove for a single nonempty affine history $H$ of codimension at most $`\kappa n`$ that

```math
\left|\mathbb E_H \sigma F\right|\le O(\exp(-4l)).
```

Here $`\sigma=(-1)^{x\cdot y}`$ and $F$ is a product of the zero-answer CNFs. It has one common required system of literals and at most $`M=O(n^{s+g})`$ forbidden patterns, each a conjunction of literals. Increase $M$ to an integer at least two if needed. The requirement on original literals is used below when exposing coordinates.

Choose fixed $`u,\beta,\kappa'`$ with

```math
\kappa\lt\kappa'\lt 2u\lt1,\qquad\space
0\lt\beta\lt1-g,\qquad\space
s+2g-\beta\log_2 c\lt2,\qquad c=(1+1/u)/2 .
```

Such choices exist by the strict inequality in (6), taking $u$ near $`\kappa/2`$ and $`\beta`$ near $`1-g`$. We first spend at most $`(\kappa'-\kappa)n`$ additional rank, except for exponentially small signed contributions. On an affine space, the rank of a consistent pattern means the dimension of the span of its coordinate functionals on the direction space. Imposing it costs this rank and retains a fraction two to the negative of that rank. An independent subset of those original literals specifies the same event there when it spans the pattern. Remove impossible forbidden patterns and return zero if a forbidden pattern has rank zero.

Intersect with the common required system, charging its relative probability and discarding an empty intersection. If the rank budget above is exceeded stop and bound the remaining conditional expectation in absolute value by one. Otherwise, as long as there is a forbidden pattern $A$ of rank greater than $`W=\lceil 2\log_2(4M)\rceil`$, use

```math
(1-1_A)G=G-1_A G
```

where $G$ is the product for all remaining patterns. Recurse on the current space and on its intersection with $A$, in both cases deleting $A$. Use a deterministic choice rule. Again stop any branch that exceeds the extra rank budget.

For $j$ intersections with forbidden patterns there are at most $`\binom Mj`$ terminal records. Indeed encode the decisions as $M$ bits, padding with zeros after stopping. Each record has absolute weight $`2^{-b}`$ for total added rank $b$, including the common requirement, and $`b\ge jW`$. Thus the weights sum to at most $`(1+2^{-W})^M=O(1)`$. Those exceeding the budget sum to at most

```math
2^{-(\kappa'-\kappa)n/2}(1+2^{-W/2})^M=2^{-\Omega(n)}.
```

It remains to bound a product of at most $M$ forbidden-pattern complements on an affine space $`H'=a_0+V`$ of codimension at most $`\kappa'n`$. Each pattern now uses at most $W$ original coordinates after replacing it by an independent subset. From here on only the proof exposes extra coordinates. All such exposures are accounted for in the analysis.

## 2. A sequence of random restrictions

Initially all $`2n`$ coordinates are marked live. In several stages independently keep a fraction of the marked coordinates, revealing the others from a uniform input on $`H'`$. The final set $J$ includes every coordinate independently with probability $u$. Independently here refers to the coins choosing the sets. The values exposed are generally dependent. The proof also reads a small number of coordinates adaptively for a separate purpose. Those reads do not change the marks. They will cost ordinary polynomial degree on $J$.

Write $`c_0=1\lt c_1\lt\cdots\lt c_m=c`$, $`u_i=1/(2c_i-1)`$. Choose a constant number $m$ of stages, depending only on the fixed parameters and the size bound, with

```math
(c_i/c_{i-1})^W\le R=n^{(1-g)/2}.
```

This is possible by geometric spacing since $`W=O(\log n)`$. One may take rational $u$ and rational intermediate values by using slack in the spacing, and round $R$ up. At stage $i$ each currently marked coordinate survives independently with probability $`p=u_i/u_{i-1}`$, so

```math
(1-p)/2+p c_i=c_{i-1}.\qquad (7)
```

On the affine space left by the record so far, remove inconsistent patterns and choose a new independent subset of the literals of each other pattern when necessary. If a pattern is forced true the product vanishes. All the chosen literals use marked coordinates, since exposed literals are constant. Use the weight $`c_i^t`$ for a pattern of residual rank $t$ just after stage $i$. We show that except on probability $`O(\exp(-6l))`$ the sum of these weights never exceeds $`A_i=4^i M`$ after a stage. The initial sum is at most $M$.

### Preparing a stage

Let $`q=10l`$. Before the random step of stage $i$, use weights $`v_j=c_{i-1}^{t_j}`$ on the current patterns, whose ranks are $`t_j`$. Let $`A=A_{i-1}`$. The total is at most $A$. All spans in this step are in the dual of the current direction space. For each pattern take the span of its coordinate functionals, including no affine offsets.

Whenever a span of at most $`qW`$ original coordinate functionals meets the pattern spans nontrivially for a collection of patterns of total weight greater than $`A/R`$, read those at most $`qW`$ coordinates. Use a fixed tie rule and restrict to the resulting affine space. This operation drops the rank of each affected surviving pattern by at least one, because restriction to the common kernel quotients out the queried span. Other ranks can only fall. Recompute the spans and weights. The potential

```math
\sum_j t_j c_{i-1}^{t_j}
```

starts at most $WA$ and drops by at least the old total weight of the affected patterns at each operation. Thus there are at most $WR$ operations. The cost in adaptive coordinate reads over all stages is at most $`m q W^2 R=o(n)`$. This is a worst-case bound, including outcomes making many literals dependent.

### Controlling the full distribution in a stage

Condition on any record reaching the random step after preparation. Given all previous coins and exposed values, the input is uniform on the indicated affine space. Every decision about preparation or stopping uses only that record. For pattern $j$ define $`Y_j`$ using its current independent subset of $`t_j`$ literals. Set $`Y_j=0`$ if an exposed literal in the subset is false. Otherwise set $`Y_j=c_i^b`$, with $b$ the number in the subset left marked. The actual new weight, counting deleted patterns as zero, is at most $`Y_j`$ because additional dependencies may appear. The individual bits in this subset are independent fair bits on the current space. By (7),

```math
\mathbb E Y_j=v_j,\qquad 0\le Y_j\le R v_j .
```

For patterns whose spans form a direct sum these variables are jointly independent. Indeed all their chosen literals together have independent linear parts and use distinct coordinates, with independent survival coins.

Expand the moment of order $q$ of $`\sum_j Y_j`$ over ordered index tuples, allowing repeats. In each tuple select an index when its pattern span meets the sum of the previously selected spans only at zero. For selected indices use independence. For every skipped index use the deterministic upper bound $`R v_j`$. Thus a tuple contributes at most the product of weights $`v_j`$ with one extra factor $R$ per skip. At each prefix the span accumulated so far is generated by at most $`qW`$ coordinate functionals. The sum of extension factors for selected choices is at most $A$, and for skipped choices it is at most $`R(A/R)=A`$ by preparation. Summing from the last position backwards proves

```math
\mathbb E\left(\sum_jY_j\right)^q\le(2A)^q,\qquad\space
\Pr\left[\sum_jY_j\gt4A\right]\le2^{-q}.
```

[Moment.lean](Moment.lean) checks the moment bound for finite uniform samples with rational data. It assumes the stated budget, pointwise cap and expectation identity when extending a direct sum. Rational coins can be represented by repetitions in a uniform sample.

Test the actual weights after each stage, terminating the approximation with value zero on overflow. A union bound over $m$ stages gives the claimed exceptional probability. Marked sets can always be drawn to completion, even on branches stopping early.

## 3. A polynomial after fixing the outside bits

Put $`w=\lfloor\beta\log_2 n\rfloor`$. After the last stage, while some surviving forbidden pattern has rank below $w$, test its independent literals, returning zero if it holds. If it fails, delete it, update all ranks and continue. Condition on the full record of exposed coordinates each time. Every such test has probability at least $`2^{-w}`$ of forcing the answer zero. Stop with approximation zero also if more than $`T=\lceil 6l\,2^w\rceil`$ tests would be needed. The probability of reaching this cutoff is at most $`(1-2^{-w})^T\le\exp(-6l)`$. This uses at most $`Tw=o(n)`$ further adaptive reads, by $`g+\beta\lt1`$.

On every remaining branch the weight sum is still at most $`4^m M`$, since further restrictions never increase it. There are at most

```math
M'=4^m M c^{-w}=O(n^{s+g-\beta\log_2 c})
```

patterns left. For a nonempty list use the [discrete zero polynomial](path.md#the-coefficient-bound-for-the-discrete-zero-test) on the fraction of these patterns holding, with accuracy $`\exp(-6l)`$. For an empty list use one. Only the degree and grid bound of that lemma are needed here. Each pattern is a product of at most $W$ literal indicators. The resulting polynomial has degree at most $`O(W\sqrt{M'l})=o(n)`$ by the choice of parameters, and absolute value at most one at all Boolean arguments.

Fix all survival coins and all bits outside $J$. The preceding construction is then a decision tree on $J$ with polynomials at the leaves. At any stage automatic exposures come only from outside $J$. Choices of new independent subsets, tests for inconsistency, rank, preparation and overflow are functions of the current record. Assign zero to branches with impossible records. Multiply each leaf polynomial by its path indicator and sum. We have a polynomial $P$ of degree at most

```math
d= m q W^2 R+Tw+O(W\sqrt{M'l})=o(n)
```

on the live bits, bounded by one on their full Boolean cube. The degree bound can be rounded up uniformly. The parameters of $P$ can vary arbitrarily with the coins and outside values. On averaging over the coins and uniform input on $`H'`$,

```math
\mathbb E|F'-P|\le m2^{-q}+2\exp(-6l),
```

where $`F'`$ is the product under consideration on $`H'`$. The error estimate covers all stopping rules and all low-rank effects on the actual input law.

## 4. Recovering cancellation even on dependent slices

Let $B$ be the polar form in [the translate argument](slices.md#averaging-the-sign-over-translates). Write $`E_J`$ for the coordinate subspace supported on $J$, $`U=V\cap E_J`$, $`C=V^\perp`$ for the ordinary dot-product dual, and $`D=\{v\in V:B(v,V)=0\}`$. Exchanging pair members sends $D$ into $C$. With $`\bar J`$ the complement, the rank $h$ of $`B(U,V)`$ satisfies

```math
\begin{aligned}
h&=\dim U-\dim(D\cap E_J) \\[0pt]
&=|J|-\dim C+\dim(C\cap E_{\bar J})-\dim(D\cap E_J).
\end{aligned}
```

Indeed restricting the equations of $C$ to $J$ loses exactly those supported on the complement. The expected third term dominates the expected dimension subtracted last. The swapped $J$ has the same law as $J$, and an independent-coordinate set of density $u$ can be coupled inside one of density $`1-u`$. Thus $`\mathbb E h\ge(2u-\kappa')n`$. Since $`h\le2n`$, a constant fraction of the coins have $`h\ge(2u-\kappa')n/2`$. Choose such coins with $`\mathbb E_{H'}|F'-P|=O(\exp(-6l))`$ by the preceding average.

For clarity, average on $`H'`$ by taking a uniform $a$ there and an independent uniform $`z\in U`$, then using $`a+z`$. The outside values and hence the polynomial are fixed when varying $z$. For each live mask $`\omega`$ the signed coefficient

```math
b_a(\omega)=\mathbb E_{z\in U}\sigma(a+z)(-1)^{\omega\cdot(a+z)}
```

has $`\mathbb E_a b_a(\omega)^2\le2^{-h}`$. In the square take the two samples to be $z$ and $`z+v`$. Averaging over $a$ cancels unless $`B(v,V)=0`$, which happens for a fraction $`2^{-h}`$ of $v$ in $U$.

The live Fourier expansion of $P$ on independent bits has squared coefficient sum at most one and uses at most $`\sum_{i\le d}\binom{2n}{i}=2^{o(n)}`$ possible masks, because each monomial of degree at most $d$ uses at most $d$ coordinates. Cauchy–Schwarz over masks and then over $a$ gives

```math
|\mathbb E_{H'}\sigma P|\le\left(2^{-h}\sum_{i\le d}\binom{2n}{i}\right)^{1/2}=2^{-\Omega(n)} .
```

Adding the approximation error, restoring the bounded sum of absolute weights from Section 1, and multiplying by at most $`3^l`$ from the adaptive reduction proves (6). The proof allows different coins for different products and spaces in the analysis. It never applies an independent-bit switching estimate to a conditioned affine history.

## Cost still missing

The factor $`c^{-w}`$ bounds how many residual patterns need the final polynomial, while $`2^w`$ multiplies the number of direct tests of short patterns. The final zero test uses degree $`O(\sqrt{M'l})`$ in the count. At half rank, the argument for cancellation here requires $`u\gt1/4`$, so $`c\lt5/2`$. At the requested scale $`r\asymp n/\log n`$ even $`w=\Theta(\log n)`$ with a positive fixed multiplier is too costly for the direct tests. Further control of the residual product would be needed. None of these losses is a counterexample to the proposed extension.
