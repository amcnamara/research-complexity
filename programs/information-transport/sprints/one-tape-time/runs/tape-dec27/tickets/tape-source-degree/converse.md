# A fixed source forces a price when the degree grows

The [charged history bound](tape.md) permits any fixed binary degree at linear cost. Its dependence on degree cannot be replaced by an absolute constant. Here is a lower bound in the same local model for **any** sound machine, even one with nondeterministic paths. The extension from uniform projections to partial projections is important. Full uniformity can already fail on one aligned block.

## Finite statement

Take the [original order and row family](rows.md), $`N=2^n=n2^d`$ with $n$ dyadic and at least 64. Draw one table uniformly from the **distinct** words of $`\mathcal R(d,k)`$, before any machine or path choice. Fix any machine with at most $N$ states in [Khanukov's local model](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Machine.lean#L22-L57). Suppose every word accepted at this length belongs to a set $A$ of size at most $`2^H`$. No completeness is needed for the probability bound.

Choose $`k\le m\le d`$ and set $`P=2^m`$, $`R=B(m,k)=\sum_{j=0}^k\binom mj`$. For a nonnegative integer $L$, assume

```math
1024\le R,\qquad 2PH\le RN,\qquad
32768P(L+N)\le NR^2 .
\qquad (1)
```

Then

```math
\Pr_{x\in\mathcal R(d,k)}
[\text{some accepting history on }x\text{ has length at most }L]
\ \le\ 1/N .
\qquad (2)
```

The exceptional words may depend on the machine. With completeness on the whole family, every other word has a finite accepting history and **all** its accepting histories take longer. An acceptance event at the end of a full scan is allowed. For (2), even an earlier visit to a final state counts.

## Uniform bits in a correlated projection

First work in one lane. For a set of $q$ distinct row addresses call a subset free if degree at most $k$ permits prescribing all binary values on it simultaneously. When $`q\le P`$ there is a free subset of size at least $`qR/P`$. One aligned $P$-row block shows the ratio at $`q=P`$ is exact. The low $m$ variables are free there, and all other variables are fixed.

Here is a direct proof that gives the needed ratio at every smaller size. Define a family of piecewise linear functions on nonnegative reals by

```math
\begin{aligned}
F_{0,k}(x)&=x,\\[0pt]
F_{d+1,0}(x)&=\min(x,1),\\[0pt]
F_{d+1,k+1}(x)&=F_{d,k+1}(x/2)+F_{d,k}(x/2).
\end{aligned}
```

Each is concave, is the identity through one and vanishes at zero. Induction gives $`F_{d+1,k}(x)=F_{d,k}(x)`$ up to $`2^d`$, by halving the argument in the last line. Pascal's recurrence gives $`F_{d,k}(2^m)=B(m,k)`$ for $`m\le d`$. Concavity on $`[0,P]`$ supplies the ratio once we prove at least $`F_{d,k}(q)`$ positions can be prescribed.

Split the address set along one bit into sizes $`a\ge b`$, $`a+b=q`$, each at most $`2^{d-1}`$. When $`k\ge1`$, prescribe a free subset on the larger side using degree $k$ in the remaining variables. On the smaller side use a free subset for degree $`k-1`$ and correct for the first contribution by adding a polynomial of degree at most $`k-1`$ times the literal selecting that smaller side. Its values on the larger side vanish. The two choices can now be prescribed jointly. They suffice since

```math
F_{d-1,k}(a)+F_{d-1,k-1}(b)\ \ge\ F_{d,k}(q).
\qquad (3)
```

Indeed, consider $`F_{d,k}(q-z)+F_{d,k-1}(z)`$ for $`0\le z\le q/2`$. This concave function equals $`F_{d,k}(q)`$ at both endpoints, by stability and the recurrence. At $`z=b`$ stability identifies it with the left side of (3). The argument includes an empty smaller side. At dimension zero or degree zero a single value on any nonempty set suffices for the claimed bound. This proves the assertion by induction.

For an arbitrary **bit** set $J$ meeting at most $P$ rows, do this separately in each lane. There is a subset $`I\subseteq J`$ with $`P|I|\ge R|J|`$ on which all values are free, because lane coefficients are independent. No complete-row assumption is needed. Translating by a donor achieving a prescribed binary shift on $I$ bijects the different fibers of projection. Thus the uniform donor law gives exactly $`2^{-|I|}`$ to any prescribed pattern there. The law on the original words is used before restricting to fast paths.

## Keeping the original splicing obligations

We use Dmitry Khanukov's *Adaptive splicing and one-work-tape time lower bounds for MCSP*, [v1.0.1, 14 December 2026](https://doi.org/10.5281/zenodo.25208675), in particular [the finite tail proof](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/paper.tex#L57-L127) and [the row argument](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/paper.tex#L181-L208). The original tail statement asks for uniformity on entire projections within the cap. We modify its counting argument. The distinction between the uniform subset and the full set is needed at the splicing step.

For each fast donor choose one accepting path and drain it after acceptance to length $`T=L+N`$. Use the original partition into work regions of width $`b_0=nR/64`$ with a low-crossing offset chosen separately on each path. In a region a new color begins after each $`u=nP/2`$ input bits consumed there. Use the original time, head, state, cursor and next-symbol records at changes, and the charged snapshots at color changes within a region. Thus a stationary input symbol still has to agree across a switch. With record field width $`W=3n`$ all entries fit by (1) and $`R\le P\le N/n`$. The consumed sets $`J_z`$ of the colors on one path partition the input. For a color with record price $`c_z`$ and $`c_z\lt |J_z|`$, [the aligned row lemma](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Grid.lean#L93-L110) ensures at most $P$ rows meet $`J_z`$, since $`2u=nP`$.

Suppose more than $`1/N`$ of the donors are fast. For each such cheap color on each chosen path select $`I_z\subseteq J_z`$ as above. For other colors set $`I_z=J_z`$. In all cases $`P|I_z|\ge R|J_z|`$. A uniform marginal is needed only when $`c_z\lt |I_z|`$, which implies the color was cheap. With the original allowance $`w=3W+n`$ apply [`Adaptive.choose_good`](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Counting.lean#L71-L121) to these smaller sets and the unchanged records. This lemma permits the coordinate sets to depend on the chosen paths. It applies the unconditioned marginal to the set fixed at a candidate reference. The bad-record union is over colors, prices and codes. It does not need a union over the subsets too.

There is one fast reference path such that for each color $z$, writing $`V_z`$ for the set of **full** projections on its $`J_z`$ of fast donors matching that reference record,

```math
2^{|I_z|}\le |V_z|\,2^{e_z},\qquad
e_z=\begin{cases}
c_z+w & |J_z|\gt0,\\[0pt]
0 & |J_z|=0 .
\end{cases}
```

Indeed the number of distinct smaller projections is at most $`|V_z|`$, and the price on the smaller set is at most $`e_z`$. Take a separate matching donor for each chosen full projection. [The original splice](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Machine.lean) applies with these full data. It supplies accepting paths for all pasted words, and the complete partition makes the product injective. Therefore $`\prod_z|V_z|\le |A|`$. Taking logarithms gives

```math
RN/P\le\sum_z |I_z|\le H+\sum_z e_z .
\qquad (4)
```

Splicing only the uniform bits would leave unspecified data in the rest of each consumed set. The replacement by full projections avoids that gap.

## Cost on the reference path

Let $`U=\lfloor T/b_0\rfloor`$ and $`V=\lfloor N/u\rfloor`$. With the original headers, ports and marks, [the total cost lemma](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Finite.lean#L10-L46) gives

```math
\sum_z e_z\le19n+68nU+74nV+2b_0V .
```

We have $`nP\le N`$, $`nPV\le2N`$ and $`512nPU\le RN`$ by (1). Also $`64Pb_0V\le2RN`$. Hence

```math
P\left(H+\sum_z e_z\right)
\le RN\left(\frac12+\frac{167}{1024}+\frac{68}{512}+\frac1{16}\right)
\lt RN .
```

This contradicts (4). The proof of (2) pays the crossing and snapshot costs of a single path. It never charges different paths for different cuts in the sum.

## Consequences for growing degree

**Full window.** Assume $`2^{21}n^3\le S\le N/(64n)`$ and soundness for the whole circuit catalogue $Y$. Use $`H=(2\lfloor\log_2 S\rfloor+6)S+\lfloor\log_2 S\rfloor+2\le3nS\le3N/64`$. For $`1\le k\le d/2`$, at most a fraction $`1/N`$ of the degree family can have any accepting path by

```math
L=\left\lfloor N4^k/2^{18}\right\rfloor .
\qquad (5)
```

For $`k\ge9`$ take $`m=2k`$. Then $`P=4^k`$ and $`R\ge P/2`$ by symmetry. Thus $`R\ge1024`$, $`2PH\le RN`$ and $`L+N\le NP/2^{17}\le NR^2/(32768P)`$. For $`k\le8`$, $`L\le N/4`$. Any path accepting by then sees at most the first $L$ input bits. All $`2^{N-L}`$ completions of that prefix admit the same path, contradicting $`|Y|\le2^H`$. If $`k\ge d/2`$, the entire family cannot be contained in $Y$ by [the count](rows.md#raising-the-degree-through-the-full-source).

In particular when completeness is required on all these donors, any unbounded sequence of feasible degrees rules out a single linear time factor on that sequence. The conclusion holds even for shortest accepting paths and even when other YES inputs can be ignored. With fixed $k$, [the upper bound](tape.md) gives a linear clock. The two statements locate the change between bounded and unbounded degree.

**Matching exponential base.** Set $`\beta=3+2\sqrt2`$. For growing $k$ take $`m=\lfloor(2+\sqrt2)k\rfloor\le d`$. Stirling's formula gives

```math
\frac{R^2}{P}\ge\frac{\binom mk^2}{2^m}
=\Theta\!\left(\frac{\beta^k}{k}\right).
\qquad (6)
```

Indeed at $`c=2+\sqrt2`$ the exponential base is $`c^{2c}/(2^c(c-1)^{2(c-1)})=(c-1)^2`$, since $`c/(c-1)=\sqrt2`$. Rounding $`ck`$ changes the estimate by a bounded factor. Whenever $`2PH\le RN`$, the nonexceptional accepting paths thus cost $`\Omega(N\beta^k/k)`$ using $`L=\lfloor NR^2/(32768P)\rfloor-N`$. The upper bound is $`O(N\beta^k/\sqrt{k+1})`$ for $`k\le n/32`$. The multiplicative gap is $`O(\sqrt k)`$ for increasing degrees.

Here are two sufficient regimes in that range.

1. For exact acceptance of $`\mathcal R(d,k)`$ take $`A=\mathcal R(d,k)`$ and $`H=nB(d,k)\le n2^{n/4}`$ by [the label count](tape.md#counting-states-including-addresses). Since $`P\le 2^{4k}\le N^{1/8}`$, the catalogue condition holds for all sufficiently large $n$.
2. For soundness with $`A=Y`$ in the original window, $`S\le N^{7/8}`$ suffices eventually. Indeed $`R\ge2^k`$ using just the first $k$ coordinates, so $`P/R\le2^{3k}\le N^{3/32}`$. Thus $`2PH/(RN)\le6n N^{-1/32}`$. More generally any fixed exponent below one suffices when $`k=o(n)`$. The threshold must still cover the family if completeness is required. Such choices exist by (3) of [the circuit proof](rows.md#charging-the-original-catalogue).

This is a limitation on a donor-based argument. When using the full gate catalogue, $`4^k`$ in (5) is a lower bound on the time factor. The larger exponential base in (6) requires the extra size condition. Neither result proves a threshold-independent polynomial gain for general circuit decision.

## Formal scope

[DegreeTail.lean](DegreeTail.lean) proves `DegreeVolume.degreeTail`, the finite statement (1)–(2) on actual bit positions for a syntactic family in the imported machine model. It uses explicit integer parameters with $`64b_0=nR`$ and $`2u=nP`$. Both exist for the given lengths. A lane is generated by constants, XOR and multiplication by a literal at a cost of one degree. These clauses give multilinear functions after reducing squares, and every monomial through degree $k$ can be generated by successive literals starting with a constant at the appropriate residual degree. XOR generates every polynomial.

* [Profile.lean](Profile.lean) and [Projection.lean](Projection.lean) give the exact rational inequalities and extraction of freely prescribable coordinates. [Lanes.lean](Lanes.lean) counts the disjoint lane subsets and proves uniformity by a translation injection.
* [Volumes.lean](Volumes.lean) and [RowDensity.lean](RowDensity.lean) extend the v1.0.1 counting and aligned-row proofs. The original code is by Dmitry Khanukov under the MIT license, with [notice](RowDensity.lean). [Price.lean](Price.lean) proves the numerical loss comparison and width bound. The [upstream argument](https://github.com/khanukov/mcsp-adaptive-splicing/tree/0e8c140844593eb0e6e868521a9842d5d59e494f) is used at this specific release. The written adaptation changes the projection requirement and the parameters. The source text has a [CC BY 4.0 license](https://creativecommons.org/licenses/by/4.0/).

For replay use Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Build the upstream dependencies as in [the prior replay](../tape-source/source.md#replay), stopping at RowTail. Include these and the scratch directory on `LEAN_PATH`. Compile Initials and Travel, then Profile, Projection, Volumes, RowDensity, Price, Lanes and DegreeTail with [the stated flags](rows.md#verification). The seven additional modules gave 22 axiom reports, all subsets of `propext`, `Classical.choice` and `Quot.sound`. The identification of the syntax, the external catalogue substitution and the growth corollaries are hand deductions.
