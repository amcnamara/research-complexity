# Sharp unsigned costs for a sparse parity test

The [printed comparison](counts.md) gives Few hardness by polynomially many promised threshold queries. Can a **single** board do this? Here is a precise obstacle for relativizing reductions. The charges are signed unit counts. We measure how many terms are actually nonzero. The argument also tests the cost of imposing geometric coverage.

## Model and result

Fix $n$ and a universe of $`M=4^n`$ addresses. The input is membership in an arbitrary set $X$ of at most $n$ addresses. The required bit is $`|X|\bmod 2`$. Allow deterministic adaptive membership tests, with arbitrary computation independent of the remaining unknown bits. In the signed comparison each candidate word has output in $`\{-1,0,1\}`$. Test positivity of the sum. On a board use the [same signs, exterior and two half promises](counts.md#geometry-and-signs). Correctness is required throughout the sparse domain.

In either case take a finite set of possible output addresses, padding unused ones with zero. A single address inspection, including any preprocessing, uses at most $`q=q(n)`$ queries, polynomial in $n$. On a board the output at a face is its signed contribution, with its half determined as well. The size, seam, address range and any supplied triangle may themselves depend on queries. A polynomial-time oracle reduction producing a polynomial-size circuit with oracle gates satisfies this hypothesis. Take a common polynomial bit bound for canonical face addresses and require unique padding. Recompute the reduction and decode the face, with zeros for invalid addresses. It costs polynomially many queries to evaluate the gates for its three vertices. This reasoning also covers shared gates and reconvergent wiring. It confers no efficiency guarantee for enumerating the addresses.

For each polynomial query bound, the lower bounds hold for all sufficiently large $n$. Matching constructions also have polynomial query cost. Each lower bound is reached or exceeded **on some set of size exactly** $n$.

| Required output format | Minimum worst-case number of active words or full faces |
|---|---:|
| One strict signed comparison | $`(3^n-1)/2`$ |
| Same exterior and sign agreement, dropping only coverage | $`3^n`$ |
| Board with sign agreement and coverage, even with a supplied face | $`3^{n+1}-2^{n+1}`$ |

The upper constructions use polynomially many queries per address and polynomial-size descriptions with oracle gates. The numbers in the table can exceed the proposed face cap. That is the obstruction. The bounds make no claim that ordinary circuits given as explicit strings must be read like oracles.

## A single signed test on each restriction

For a uniform $n$-subset $A$ use the linear functional

```math
 T_A f=\sum_{B\subseteq A}(-1)^{|B|}2^{n-|B|} f(B).
 \qquad (1)
```

Its weights sum to one and have absolute sum $`3^n`$. A consistent query transcript requires positives $U$ and negatives $V$, with $`U\cap V=\varnothing`$. Let $C$ be its indicator. If $`U\not\subseteq A`$ then $`T_A C=0`$. Otherwise

```math
 T_A C=(-1)^{|U|}2^{|V\cap A|}.
 \qquad (2)
```

Indeed each positive must be present with weight $-1$, each negative inside $A$ absent with weight $2$, and each free bit contributes $`2-1=1`$. The factor for negatives is essential. Charging a unit per transcript without it would give a false bound on a fixed restriction.

Put $`\epsilon=nq/(M-n)`$ and assume $`\epsilon\lt1`$. Condition on $`U\subseteq A`$, ignoring impossible cases. The probability of also containing any specified $j$ elements of $V$ is at most $`(n/(M-n))^j`$, by sampling without replacement. Consequently

```math
 \begin{aligned}
 \mathbb E[2^{|V\cap A|}\mid U\subseteq A]
 &=\sum_{J\subseteq V}\Pr[J\subseteq A\mid U\subseteq A]
 \le \sum_{j\ge0}\epsilon^j=(1-\epsilon)^{-1},\\[0pt]
 \Pr[V\cap A=\varnothing\mid U\subseteq A]&\ge1-\epsilon .
 \end{aligned}
```

The second bound is a union bound. Combining gives $`\mathbb E|T_A C|\le(1-\epsilon)^{-2}\mathbb E C(A)`$.

Each address inspection has a decision tree. Remove impossible transcripts and repeated tests, and keep its nonzero leaves with signs. For a fixed address their indicators are disjoint. Thus for a signed sum $f$ with $`H(X)`$ active addresses on $X$,

```math
 |\mathbb E T_A f|\le\mathbb E|T_A f|
 \le(1-\epsilon)^{-2}\mathbb E H(A).
 \qquad (3)
```

This controls even an exponentially large collection of transcripts by the actual unsigned cost on the largest layer. No independence between different address computations is used.

## One strict comparison

If $g$ is its integer sum, $`g(B)\ge1`$ on odd sets and $`g(B)\le0`$ on even sets. Hence $`-T_Ag\ge(3^n-1)/2`$, the total absolute odd weight. By (3),

```math
 \mathbb E H(A)\ge(1-\epsilon)^2(3^n-1)/2.
```

The loss from $`(3^n-1)/2`$ is $`O(nq(3/4)^n)=o(1)`$. Since the maximum is an integer, this gives the first lower bound exactly for large $n$.

For equality, each nonempty marked subset of size $j$ contributes $`2^{j-1}`$ copies with sign $`(-1)^{j+1}`$. On $k$ marks the signed sum is $`(1-(-1)^k)/2`$ and the unsigned sum is $`(3^k-1)/2`$ by the binomial theorem. Use a size field, a sorted strict list of at most $n$ addresses and a copy number, with unique padding. Check all marks on the list. The necessary fields have $`O(n^2)`$ bits. All lists and copy numbers have polynomial-size validity tests. The circuit describes one contribution, with no enumeration of the subsets in its print.

## What the exterior forces without coverage

Take $`D=1-2d`$, the left charge minus the right charge, by negating right face signs. Then $`(-1)^{|B|}D(B)\ge1`$ gives $`T_A D\ge3^n`$. By (3) and integrality the maximum number of full faces is at least $`3^n`$ for large $n$. For a match, put one seam pair per active copy in the preceding construction with the copy's sign on the right. Include the fixed left exterior face. Use separated slots as in [the comparison](counts.md#to-a-board), without tripling or bias. Now $`F=1+2(3^k-1)/2=3^k`$, and $d$ is the parity bit. There is at most one occupied box per half, but at positive $k$ there is always an occupied half of charge zero. This deliberately fails coverage.

## The stronger price forced by coverage

Let $`D=1-2d`$, the left charge minus the right charge. Sign each left face as usual and each right face oppositely. This puts $D$ in the form (3) with $H=F$ exactly. Every set $B$ satisfies

```math
 (-1)^{|B|}D(B)\ge1.
```

If both halves are occupied, [agreement and coverage](counts.md#geometry-and-signs) strengthen the lower bound to three. For a uniform set of any size $`1\le k\le n`$, the probability that the improvement fails is at most $`q/(M-n)`$.

To see this, take a uniform set of size $`k-1`$, then add one uniform fresh address. If $k$ is odd, the previous right sum was nonpositive and the left sum was positive. Choose any full left face at that setting. If $k$ is even, the previous right sum was positive. Choose any full right face. This choice is existential and can depend on the whole previous input. **After** choosing the face, the fresh address is still uniform. The face inspection on the previous input made at most $q$ queries. Unless one hit the new address the very same face, including its half, survives. The new answer forces occupation of the other half. The probability bound follows. The argument even permits a variable board because the reduction is part of the inspection.

Averaging (1) over $A$ uses this uniform distribution separately at each subset size. Only the empty layer gets the weaker estimate unconditionally. With $`K_n=3^{n+1}-2^{n+1}`$, this gives

```math
 \begin{aligned}
 \mathbb E T_A D
 &\ge 3\cdot3^n-2\cdot2^n-
          2(3^n-2^n)\frac{q}{M-n},\\[0pt]
 \mathbb E F(A)
 &\ge(1-\epsilon)^2
 \left(K_n-2(3^n-2^n)\frac{q}{M-n}\right).
 \end{aligned}
```

Again the total loss from $`K_n`$ tends to zero, proving the exact lower bound on the maximum.

### Matching board

Keep one exterior face. For each nonempty marked subset of size $j$, use

```math
 c_j=3\cdot2^{j-1}-1
```

separated [seam pairs](counts.md#to-a-board) of right sign $`(-1)^{j+1}`$, each pair having two full faces. These are **single** pairs, without the tripling or bias in (1) of that note. For $k$ marks the sums are

```math
 \begin{aligned}
 d(k)&=\sum_{j=1}^k(-1)^{j+1}\binom{k}{j} c_j
      =3[k\text{ odd}]-[k\gt0],\\[0pt]
 F(k)&=1+2\sum_{j=1}^k\binom{k}{j}c_j
      =3^{k+1}-2^{k+1}.
 \end{aligned}
```

At the empty input the only face is the left exterior one. At odd inputs $d=2$, and at positive even inputs $d=-1$. The two bottom boxes are then charged. Thus all promises hold at $`R=0,t=2`$. The same exterior face works as the supplied answer. In particular the entire family has $`|d|\le2`$.

Use a fixed $r$-bit encoding of the subset and copy number as above, allowing $`n+1`$ bits for the number. Take $`S=36\cdot2^r`$ and slot indices $`0\le i\lt2^r`$. Test the slot word at its two heights, leaving it inactive for invalid fields or any failed mark test. Slots are inside the bottom boxes. Comparison, sortedness, query addresses and copy multiplicity cost polynomially many gates and wire bits since $`r=O(n^2)`$. The labeling circuit needs at most $n$ oracle calls per vertex. This proves sharpness within the polynomial-query model. The ratio to the signed comparison cost tends to six. Relative to the same exterior and agreement alone, coverage costs a factor tending to three. The matching constructions use symmetric subset weights. The lower bound shows that even unrestricted adaptive inspections cannot improve these counts under the query bound.

## Sharp range for arbitrary predicates of a count

The same worst-case board bound suffices for **every** prescribed bit $`f(k)`$ on $`0\le k\le n`$. This also yields an ordinary printed reduction for logarithmic ambiguity. First assume $`f(0)=0`$. For every nonempty subset size $j$ use the signed number of seam pairs

```math
 a_j=3\sum_{i=0}^j(-1)^{j-i}\binom ji f(i)+(-1)^j.
```

Use $`|a_j|`$ pairs with the indicated sign, omitting zero. Summing over marked subsets gives $`d(k)=3f(k)-[k\gt0]`$. In the double sum a fixed $i$ occurs with multiplier $`\binom ki (1-1)^{k-i}`$ before tripling. The two signs of the inner binomial sum have equal available weight $`2^{j-1}`$ before fixing $`f(0)`$. The sign $`(-1)^j`$ has lost one unit because the empty term is unavailable. Thus $`|a_j|\le3\cdot2^{j-1}-1`$ on both sides. The bound on $F$ from the matching parity example still holds.

When $`f(0)=1`$, do the calculation for $`1-f`$ and reverse every slot sign. Move the initial positive face to the right by giving $`(W,1)`$ label zero. For this variant start the pairs at $`4i+4,4i+5`$, leaving a gap. The former full bottom triangle now has word $010$. The upper triangle of cell $`(W,0)`$ has word $120$, and the new vertical binary edge has no other full face. This adds one to the right charge in place of the original unit on the left. The new right charge is one minus the previous right charge for the complement. Supply that fixed upper triangle. For either value at zero the only occupied half at zero has charge one, and at positive counts both halves are charged. Even the supplied address only needs the known bit $`f(0)`$.

For a Few predicate at input $x$, let the witness count be at most $`n=O(\log(|x|+2))`$. Compute its predicate at every integer from zero through $n$ in polynomial time. Use sorted lists of actual candidate strings, with verifier copies instead of membership queries. Invalid lists give no pair. The coefficients need $`O(n+1)`$ bits each and there are only $n$ nonempty sizes. The printed layout is polynomial in $`|x|`$, and $`3^{n+1}-2^{n+1}`$ is polynomial too. Pad as in [the count comparison](counts.md#to-a-board). A single promised board suffices at this ambiguity for every such predicate. In particular this proof bounds the number of active slots using only the promised number of **valid** witnesses, without needing to compute that number.

## Consequence for the named class

There is one membership oracle relative to which a total language in Few has **no** polynomial-time many-one reduction to the polynomial-face board promise, with or without a supplied answer. The same witness separates Few from the single comparison of two polynomially bounded counts.

Use disjoint blocks indexed by positive $n$, each with addresses $`0\,1^n0x`$ for $`|x|=2n`$. Keep at most $n$ marked in each. On $`1^n`$ ask the parity of that block's count, rejecting other strings. This is in relativized Few by guessing $x$ once per word. Enumerate deterministic oracle reductions with polynomial clocks and candidate polynomial caps, or pairs of clocked counting verifiers with polynomial bounds. At a stage choose $n$ large enough that its block is beyond all earlier commitments and the corresponding lower bound exceeds the cap at every allowed output length. Fix all other fresh addresses through the maximum query length to their defaults. Include the lengths used in all face evaluations or verifier computations.

If a proposed reduction is invalid or wrong for some allowed filling of the fresh block, choose that filling. Otherwise the bound forces a filling exceeding the cap. Fix the entire block and all addresses through that stage's length bound, increasing the bound to include the whole block. No later choice can change the failure. The finite strict inequalities in (3) and its applications can be checked to choose the length. This is a relativized obstruction, leaving the ordinary many-one inclusion open. In this model the change from **one** valid comparison to a list of individually valid queries is substantive.

More generally for any polynomial-time computable, polynomially bounded ambiguity $`n=n(m)=\omega(\log m)`$ on unary inputs of length $m$, use blocks $`0\,1^m0x`$ of address width $`2n(m)`$ after the prefix. Then $`q=\mathrm{poly}(m)`$ can be larger than a polynomial in $n$, but $`nq(3/4)^n=o(1)`$ still holds and the sharp bounds exceed every polynomial in $m$. The same stage construction works. Thus the logarithmic range is sharp for reductions valid relative to all such oracles.

## Formal boundary

[Weights.lean](Weights.lean) checks the signed and unsigned weight sums, factorization on a fixed restriction, the transcript absolute factor, and the lower estimate on that restriction given per-subset sign and defect bounds. It also checks the formula used in the monochromatic comparison for small boxes, the half vote and the integer bias inequalities. The uniform averaging, defect probability, implementation, integrality limits and oracle arguments are hand proofs.

[checks.py](checks.py) enumerates fixed transcripts on an eight-address universe, tests all symmetric predicates through nine possible marks and checks the exact cost identities through forty. Its cell checks omit unused blank slots and retain separating gaps. The finite checks do not decide any oracle separation.
