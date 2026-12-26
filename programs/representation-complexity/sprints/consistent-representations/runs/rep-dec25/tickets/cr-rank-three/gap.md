# A linear joint-rank cost at ordinary rank three

TIMING · `rep-dec25/cr-rank-three` · 26 December 2026 UTC · [witness and simulation](../../../../../../OBLIGATIONS.md) · candidate

**Result.** There are pairs of strictly positive Boolean-input tables on $n$ bits, for arbitrarily large $n$, with identical ordinary ranks at **every bipartition**, all at most three. Their pointwise relative difference is at most $`2^{-n}`$. Both have polynomial-bit monotone structured sources and polynomial-size explicit compatible real squares. Yet

* one has a two-component witness of joint rank at most two everywhere,
* for the other, **every** exact real witness of **any** finite length on **every** tree has joint rank $`\Omega(n)`$ at some edge and $`\Omega(n\log n)`$ summed over the edges.

The second table also rules out polynomially described semialgebraic positive cones of bounded dimension even with projections. This extends [the polyhedral obstruction](distance.md) at `bda708e36565056dd9aa37168fa884157225d7c5`. The direct rank lower bound places no cone, locality or precision constraint on the amplitudes. Its order at a single balanced split is sharp. It is compatible with polynomial simulation.

## A matrix test with no limit on output length

For distinct integers $`t_1\lt\cdots\lt t_N`$ and $`T\gt4`$, consider

```math
M_{ij}=g(t_i-t_j),\qquad g(x)=1+Tx(x-1).
```

Suppose real vectors $`v(i,j)`$ have squared lengths $`M_{ij}`$. Let $r$ be the joint rank, the matrix rank with row $i$ and column $`(j,\ell)`$ indexing the column input and the output coordinate. A rank factorization gives one $`a_i\in\mathbb R^r`$ for each row and a linear map $`B_j`$ for each column with $`v(i,j)=B_ja_i`$. Consider the common real zero locus in $`(a,t)\in\mathbb R^{r+1}`$ of the following **quadratic** equations, one per column.

```math
\|B_j a\|^2=g(t-t_j). \qquad (1)
```

It contains $`(a_i,t_i)`$ for every $i$. It contains no point at $`t=t_i+1/2`$, since the corresponding right side is $`1-T/4\lt0`$. Projection to the line is continuous. No connected component can contain two of our points, since it would project onto an interval crossing a forbidden value. [Milnor, Theorem 2](https://www.math.uchicago.edu/~shmuel/QuantCourse%20/Milnor%2C%20betti%20numbers%20of%20real%20varieties.pdf#page=1) bounds the sum of Betti numbers of a real algebraic set in $m$ variables defined by any finite number of equations of degree at most $d$ by $`d(2d-1)^{m-1}`$. In particular

```math
N\le 2\cdot3^r . \qquad (2)
```

The individual amplitude ranks can be smaller. The test uses the span of **all** coordinate columns. The same argument gives $`N\le 2\cdot3^{rq}`$ for a real positive semidefinite factorization of size $r$ with row factors of rank at most $q$. Use a variable $`r\times q`$ factor $X$ and equations $`\mathrm{tr}(X^\top H_jX)=g(t-t_j)`$ with the fixed positive semidefinite column factors $`H_j`$. Taking $`q=r`$ gives a square-root logarithmic bound for ordinary positive semidefinite rank. In (1) the row factors have rank one. A nonnegative factorization of inner size $r$ also supplies (1), by taking entrywise square roots of the row features and diagonal column maps with square-root entries.

This test needs exact equalities. Changing the quantifier to a separate choice of row features **for each column** would also lose (1).

## Lifts with inequalities and signed coordinates

More generally, suppose the rows are evaluations on a set described with $b$ real variables, including auxiliary variables, by a Boolean combination of signs of $s$ polynomials of degree at most $d$. Allow polynomial column readouts of degree at most $d$ that are nonnegative throughout the described set. It is enough that each row has a realizing point there. No convexity, fixed parametrization of the points, or sign on their coordinates is needed. Take $`d\ge2`$. Add $t$ and impose that each readout equals $`g(t-t_j)`$. All these equalities can be put into **one** equation of degree at most $`2d`$ by summing their squared residuals. The same projection argument forces at least $N$ components.

Use [Basu, Pollack and Roy, (3.3)](https://arxiv.org/pdf/math/0603256#page=5), with Betti index zero and ambient variety the entire space. Summing over all realizable sign conditions bounds the number of components of any union of them. With $`p=b+1`$ this gives

```math
N\le 2d(4d-1)^{p-1}\sum_{i=0}^p\binom{s+1}{i}4^i
\le \big(4d(1+4(s+1))\big)^p . \qquad (3)
```

In particular for $`N=2^{\Omega(n)}`$ and polynomial $s,d$, one needs $`b=\Omega(n/\log n)`$. A positive bilinear tree with such domains at its edges gives linear readouts, since fixing the sibling messages makes all the updates toward the root linear. One can restrict to an actual message span by linear substitution. Extra existential coordinates used by a description count in $b$. In dimension three with no lifts, intersecting the observable domain with the row parabola already shows the need for exponentially many sign tests or exponential degree by univariate root counting. No bound is asserted for representations with unrestricted auxiliary dimension, or for negative readouts away from the actual messages.

## A hard cut at every scale

Use the graph, variables and integer linear form $`D=A-B`$ of [the distance construction](distance.md#the-table). We choose its 64 permutations to have an additional property. Every vertex set of size $`1\le a\le h/2`$ on either side has at least $`3a/2`$ neighbors. For fixed $a$ put $`b=\lfloor3a/2\rfloor`$. The probability of violating the property in one orientation is at most

```math
\binom ha\binom hb(b/h)^{64a}
\le\left[\mathrm e^{5/2}(3/2)^{64}(a/h)^{64-5/2}\right]^a .
```

The bound uses $`b\ge a`$ and the chance of mapping the chosen set into a specified set without replacement. At $`a/h=1/2`$ the bracket is less than $`10^{-5}`$. Summing geometrically over both sides leaves room for the additional failure probability $`4^h\exp(-64h/36)`$ from the earlier property for sufficiently large $h$. We take $h$ divisible by six as before.

On an arbitrary bipartition let $c$ count the marked cores on the smaller side by that measure, so $`c\le h`$. Of those cores let $a$ be the larger color count. If $`a\le h/2`$, at least $`3a/2-(c-a)\ge c/4`$ neighbors lie across the cut. If $`a\gt h/2`$, take $`h/2`$ of those vertices. At least $`3h/4-(c-a)\ge h/4`$ neighbors lie across. A maximal matching into these outside neighbors has size $`k\ge c/256`$. Every outside neighbor is adjacent to a matched inside vertex, since an unmatched outside neighbor cannot have an unmatched inside neighbor. A matched inside vertex has at most 64 neighbors.

Let $`L=2^n`$. Set

```math
P_0=1+T(LD)^2,\qquad P_1=g(LD).
```

One may take $`T=8`$. On every split the ordinary ranks agree. The coefficient matrix of either output polynomial in the two partial sums is invertible in the degree zero through two bases, by its nonzero antidiagonal and zeros beyond. Each side with at least two bits supplies at least three distinct partial sums because the coefficients of all bits are nonzero. A singleton side gives rank two against such a side. The empty split has rank one. At $`D=0`$ the tables agree, and otherwise

```math
\frac{|P_1-P_0|}{P_0}=\frac{T|LD|}{1+T(LD)^2}\le 1/L .
```

Use the [paired diagonal assignments](distance.md#an-integer-distance-matrix-on-every-tree) with the new matching. Their verification used only disjoint crossing pairs and works even if the row side has the right cores. The selected digits then have negative instead of positive sign. Taking $`t_i`$ to be the row partial sums times $L$ gives exactly $M$ on $`N=2^k`$ rows and columns after sorting. The statement works in either orientation, negating and reordering the points if needed. Restriction cannot increase joint rank. Hence (2) yields $`r\ge(k-1)/\log_2 3`$. Together with $`r\ge1`$ this is $`\Omega(c)`$ even at small $c$. At a balanced core cut $`c\ge 2h/3`$ with $`n=130h`$. In contrast $`(1,\sqrt T\,LD)`$ serves all splits of $`P_0`$ with rank at most two.

For the summed bound, root the underlying undirected tree at a centroid of the marked leaves. Such a vertex exists by moving toward any component containing more than half the marks until there is none. The smaller mark count on each edge now equals the number of marked descendants. Summing counts gives the sum of depths of the $`2h`$ marked leaves. This is at least $`2h\log_3(2h)`$ by the ternary prefix inequality and convexity, since even the new root has at most three children. The rank bound applies to either choice of lower side, so summing in the original tree costs $`\Omega(n\log n)`$.

At each lower scope the reachable gates across a shared amplitude DAG span the joint columns by linear expansion. Distinct edge scopes count disjoint sets of gates. Under the [explicit shared multiplication convention](../cr-scope/scope.md#edges-and-sharing) at `53fe687748feab72029df70c98ab5ecc5ab58c3d` the distinct diagonal gate pairs survive in the common cache and the final sum connects the outputs. Thus even with shared pairs one needs $`\Omega(n\log n)`$ edges under this convention. The same order is necessary for monotone sources by the nonnegative factorization observation after (2). This is a polynomial bound on **both** sides.

## Opposite parity supplies the upper bounds

Write $`X=2LA`$ and $`Y=2LB+1`$, both in $s$ bits with $`s=O(n)`$. Then

```math
4(LD)(LD-1)=(X-Y)^2-1 .
```

At width $b$ from $s$ down to one replace both current integers $u$ by $`|u-2^{b-1}|`$. The new interval is $`[0,2^{b-1}]`$, with both endpoints allowed. This preserves **opposite** parity since both numbers have the same center subtracted. The last center reverses the two parities. At the end the integers are zero and one in some order. By [reflection](distance.md#a-small-monotone-source), subtracting the final squared difference and dividing by four gives a sum of two nonnegative rectangles per step. Use the positive and negative parts of the centered first number times the opposite parts of the second.

For clarity, just before a step the current value for an original integer $a$ equals its low $b$ bits if original bit $b$ is one, and $`2^b`$ minus those low bits otherwise. The first step uses virtual bit $s$ equal to one. Folding ignores reflection, so the formula follows inductively. A nonnegative sign can be assigned when bits $b$ and $`b-1`$ agree, and a nonpositive sign otherwise. Zero contributes nothing. The magnitude equals the low $`b-1`$ bits when bit $`b-1`$ is one, and **one plus their bitwise complement** otherwise. This differs by a unit from the half-integer reflection. It avoids a subtraction of two unsigned functions in the circuit.

Three consequences use distinct resources.

1. **At an arbitrary split**, write $`LD=a+b`$ in its signed partial sums. Choose a common positive integer offset $C$ exceeding the sum of absolute coefficients of $`LD`$. Use $`X=2(C+a)`$ and $`Y=2(C-b)+1`$. The same argument gives $`O(n)`$ nonnegative rectangles including the constant, hence a separate joint witness of rank $`O(n)`$ by taking factorwise square roots. This matches the balanced lower bound in order. It makes no claim of simultaneous linear rank.
2. **On any one prescribed tree**, use the original $`X,Y`$. Their bits depend on at most two variables each. Expanding magnitudes and signs gives $`O(n^3)`$ positive multiples of predicates on at most twelve inputs, just as in [the earlier expansion](distance.md#a-small-monotone-source). This gives a smooth monotone source with $`O(n^4)`$ edges. The same positive inversion of local tables makes all parameters strictly positive, including leaf values, for polynomial-bit $T$. Each product term is squared by using its positive coefficient's square root and the square roots of its singleton factors. A single full-scope product tree pairs only corresponding nodes in its self-product, so the complete list has $`O(n^3)`$ outputs and $`O(n^4)`$ explicit edges including the sum, even separately compiled. The earlier half-integer construction gives the same source upper bound for $`P_0`$. Its two squares cost $`O(n^2)`$.
3. **On a chosen source tree**, allowing zero parameters, both monotone sizes can be reduced to $`O(n\log n)`$. Separate the two integers at the root. In each half group every core with its 64 private bits and use a balanced binary tree on the groups. Within a group use one fixed tree. Each digit is local to a single group. Keep all prefix sums of low weighted bits and all their weighted complement sums. For each prefix and each node the two basic fields needed for a masked sum are a local indicator $u$ and its product with the local partial sum $v$. At a join the two fields become

```math
(u_1u_2,\ (u_1v_1)u_2+u_1(u_2v_2)).
```

Unmasked fields use the constant one as indicator. Adding a digit to a prefix changes one group and its ancestors. Retain all older versions and share all unchanged subtrees. A group has constant size and can implement its nonnegative fields by tabulation in constant edge count. The sign and choice of magnitude require fixing the two leading control bits in each half in at most four ways. For each such query impose the indicators temporarily on the corresponding at most two groups and recompute only their paths. Constants or fixed padding bits can be assigned to any group. This costs $`O(\log n)`$ new edges per version or query, with $`O(n)`$ versions, queries and terms at the root. Every sum and product uses the designated scopes. All local table values have polynomial bit length. Thus the summed lower bound for monotone sources is attained in order.

Optionally take a common $T$ large enough for the [private-prime proof](distance.md#one-square-and-two), using an integer upper bound $`2^{O(n)}`$ covering both $`(LD)^2`$ and $`(LD)(LD-1)`$. Its polynomial bit bound permits $`T\gt4`$. The same disjoint varying positions and fixed offset work for both tables. For $`P_1`$ even the ambiguity between $z$ and $`1-z`$ at a fixed quadratic value disappears, since all differences here are divisible by $`L\ge2`$. This makes one square exponentially expensive simultaneously for both. The joint-rank argument needs no primes.

## Comparisons and verification

[Small extended formulations for cyclic polytopes, Lemma 1](https://arxiv.org/pdf/1401.8138#page=3) already gives a small extension for the consecutive parabola polygon. Its adjacent-facet slacks are the unshifted consecutive-root quadratics. [Fawzi and Safey El Din, preprint Theorem 1](https://arxiv.org/pdf/1705.06996#page=2) bound positive semidefinite lift size via algebraic boundary degree. Here the matrix is strictly positive. Equation (1) uses rank-one row factors and membership along a curve, with a gap between samples. The transfer to all partitions uses the digit construction and expansion on small as well as large sets. The [fixed-count translation argument](../cr-obstruct/grid.md) at `e3ff0735c322bf1c3e875398019c89a0e9ca652f` instead prices a span of translates of amplitude arrays. Our bound is on the unrestricted joint rank itself. Priority and independent verification remain open.

[Lean](Gap.lean) checks the parity shift identity and, for any continuous real coordinate on a topological space, proves injection of the sample index set into connected components from spacing, feasibility and the gap inequalities. All three axiom reports list `propext`, `Classical.choice` and `Quot.sound` at trust zero. The Milnor and sign-condition upper bounds are external theorems. The reduction to them, graph estimates and circuit accounting are hand arguments. [Python](gap.py) tests all 65,536 opposite-parity pairs of nine-bit words, including the last parity reversal. It checks 3,584 oriented cuts and 6,656 forbidden intervals of the twelve-variable instance at $`T=8,L=1`$, the loss of strict negativity at $`T=4`$ and 21,170 neighborhood inequalities on three seeded graphs. The computations test the ingredients, without optimizing over amplitudes.

```sh
python3 -B "$T/gap.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Gap.lean")
node graph/github_math.cjs "$T/gap.md"
```
