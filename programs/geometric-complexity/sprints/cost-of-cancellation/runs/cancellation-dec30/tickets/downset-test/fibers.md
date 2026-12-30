# A uniform bound at one price from sums in Boolean fibers

**Author result, pending review.** Put $`p(x)=((x_i)_i,(x_i x_j)_{i\lt j})`$, listing all singles and all unordered pairs of distinct bit labels. For a nonempty family $W$ of $L$ binary words write $`P(W)=\mathrm{conv}\{p(x):x\in W\}`$ and $`\ell=\log_2 L`$. Denote by $N$ the number of nonempty faces, including the whole polytope. Uniformly in the number of labels and the choice of $W$, as $`\ell\to\infty`$,

```math
\log_2 N(P(W))\ \ge\ (1/8-o(1))\,\ell^2\log_2\ell .
```

Fix any finite real signed affine and binary maximum circuit computing the scalar support of $P(A)$ exactly on all real prices, for any nonempty Boolean family $A$. At any one price let $W$ be **all** its winners. Then the number $k$ of physical maxima tied there satisfies

```math
k\ \ge\ (1/8-o(1))\,\ell^2\log_2\ell .
```

This removes the squared iterated-logarithm loss in [the prior general bound](../identified-inputs/ties.md) at `fe781bf8ad72686a1bca5cf448b479f877d7cfb8`. It gives the order obtained there under a large downset assumption, despite [failure of the proposed extraction](chains.md). The coefficient is a lower bound. For the full cube the [earlier prefix proof](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2` gives the stronger leading coefficient $1/4$.

Here is the reason different payload families suffice. Large groups can be selected by a common quadratic penalty. One fixed quadratic function on the remaining labels gives each group many distinct sets of optimal words as its **linear** coefficients vary. Affine interpolation varies those linear coefficients independently in every group while keeping the entire score quadratic.

## 1. Retain a nearly full logarithm on few labels

All logs below are base two except $`\ln`$. Let $D=\dim P(W)$. We may assume $`D\le\ell^2\log\ell`$. Indeed a polytope of dimension $D$ has at least $`2^D`$ nonempty faces. Induct on a facet. Each of its nonempty faces occurs in the polytope and is also the intersection of the facet with a face going outside it. To see the latter, start with a score exposing the chosen face within the facet, add a large multiple of the facet normal, then decrease this multiple to the first tie with an outside vertex. This doubles the count, starting with a point. Also $`k\ge D`$ by the circuit argument in Section 5.

Use the degree-ordered evaluation basis from [the prior dimension proof](../identified-inputs/ties.md#what-dimension-alone-gives). Order squarefree monomials by degree and then lexicographically by incidence vectors. Keep an evaluation column on $W$ if independent of earlier columns. The retained supports form a downset. A dependence on earlier terms can be multiplied by any missing variable and squares removed, leaving only terms earlier than the enlarged support. The number of retained supports is $L$ since the point indicators are polynomials.

Let the retained singles and pairs be the vertices and edges of a graph. Their total number is $D$ by the rank including the constant. Every retained nonempty support is a clique. Order the vertices by successive deletion of one of minimum degree. Each has at most $`\sqrt{2D}`$ later neighbors, since minimum degree $a$ requires at least $`a(a+1)/2`$ edges.

Group nonempty supports by first vertex. Some group has at least $`(L-1)/D`$ members. Its monomials use just that vertex and its later neighbors. Project onto those $n$ labels, retaining the **whole** projected family $F$. Its number of distinct rows is at least the number of independent columns in the group. Thus

```math
n\le 1+\sqrt{2D}=O(\ell\sqrt{\log\ell}),\qquad \log |F|\ge\ell-O(\log\ell).
```

This step, besides controlling group sizes, keeps the dimension of the final price space small.

## 2. Many large fibers with integral selector coordinates

Take $`t=\lfloor\ell/2\rfloor`$ successive splits. At a node with $R$ remaining words take each label’s majority bit, breaking ties arbitrarily. All but at most one word differ from this vector somewhere. Some label therefore has at least $`(R-1)/n\ge R/(2n)`$ words on its smaller side. Keep its larger side and set the smaller side aside as a group. A new label is used each time. There are at least $`|F|/2^t`$ words left even at the end. This uses the majority path of [Hanneke, Theorem 11, Appendix K](https://proceedings.mlr.press/v247/hanneke24a/hanneke24a.pdf#page=46) with an additional size requirement on the other branch.

Write $y$ for the selected $t$ labels in split order and $x$ for the other $d=n-t$ labels. Let $`y^0`$ be the final path. Among words set aside at step $i$, retain a most frequent pattern on the $t-i$ later selector bits. The resulting pattern $`y^i`$ agrees with $`y^0`$ before $i$ and differs at $i$. For the full fibers $`A_i=\{x:(y^i,x)\in F\}`$, including $i=0$, we obtain

```math
|A_i|\ge\frac{|F|}{n2^t},\qquad \log|A_i|\ge\ell/2-O(\log\ell).
```

For $`i\ge1`$ the three denominators are $`2^{i-1}`$ for following the path, $2n$ for the smaller side, and $`2^{t-i}`$ for the suffix. No condition was imposed on the other fibers of $F$.

The differences $`y^i-y^0`$ form a triangular matrix with diagonal $`\pm1`$. The affine barycentric coordinates $`\lambda_0,\ldots,\lambda_t`$ are therefore integral on all Boolean selector patterns. As in [the selector proof](selectors.md#a-sufficient-condition-on-the-selector-patterns),

```math
B(y)=\sum_{i=0}^t\lambda_i(y)(\lambda_i(y)-1)
```

is nonnegative there and vanishes exactly at the chosen patterns. Indeed its integer terms are nonnegative, and zero requires all coordinates to be bits summing to one.

## 3. Counting cells of a common quadratic lifting

Choose a single real quadratic $q(x)$ such that on **every** affinely dependent subset $T$ of the payload cube, its restriction differs from every affine function on $T$. To justify existence, if all quadratics on $T$ were affine there, the space of restricted affine functions would be closed under multiplication. It would contain all point indicators, contradicting affine dependence. For each such $T$ the bad choices of $q$ thus form a proper linear subspace. Avoid their finite union. In particular we have enough freedom **using just pair coefficients**, since adding affine terms cannot affect this test.

For any nonempty fiber $A$ consider all distinct sets of winners of $`q(x)+u\cdot x`$ on $A$ as $u$ varies. Each set is affinely independent, of size at most $d+1$. Their convex hulls cover $`\mathrm{conv}(A)`$. Indeed for any point of this hull, maximize the average of $q$ among probability distributions on $A$ with that mean. The upper supporting affine function majorizing $q$ at this optimum is given by finite linear programming duality, with equality on the support of an optimal distribution. Its negative linear part gives the required $u$. This also applies in lower-dimensional affine hulls.

Write $T_A$ for the number of these cells, including lower-dimensional ones. Two elementary counting facts give a bound that is uniform in the shape of $A$.

* For $m$ summands the ordinary coordinatewise integer sumset $`mA=A+\cdots+A`$ has size at least $`|A|^{\log(m+1)}`$. This is the classical Boolean sumset inequality of [Hajela and Seymour](https://doi.org/10.1007/BF02579363) and [Landau, Logan and Shepp](https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Hajela-and-seymour.pdf), stated directly in [Gonçalves and Radchenko, Corollary 2, equation (3)](https://arxiv.org/pdf/2607.01458#page=2) with all coordinate bounds one. Section 6 gives a self-contained asymptotic substitute with the same leading term.
* Each cell dilated by $m$ contains at most $`(d+1)^a`$ integer vectors, for $`a=\lceil4m^2\ln(4d)\rceil`$, $`d\ge1`$. Given such a vector $s$, write $s/m$ as a convex combination of the cell vertices. Sample $a$ independent vertices with those probabilities. For each coordinate the probability of empirical error at least $`1/(2m)`$ is at most $`2\exp(-a/(2m^2))`$. For completeness the log moment generating function of a centered bit has value and slope zero at zero and second derivative at most $1/4$ by the tilted Bernoulli variance. Exponential Markov in each direction with parameter $2/m$ gives the stated tails. Their union over $d$ coordinates has probability less than one. Some ordered sample therefore recovers $s$ uniquely by multiplying its mean by $m$ and rounding. This is the sampling argument behind [approximate Carathéodory bounds](https://arxiv.org/pdf/1512.08602#page=2), used here for an integer count.

Every sum lies in the dilated hull. Consequently

```math
\log T_A\ \ge\ \log |A|\log(m+1)-a\log(d+1).
```

Choose $`m=\lfloor\sqrt{\ell}/(\log\ell)^2\rfloor`$. Then $`\log(m+1)=(1/2-o(1))\log\ell`$ and $`a\log(d+1)=O(\ell/(\log\ell)^2)`$. For **each** chosen fiber this gives

```math
\log T_{A_i}\ge(1/4-o(1))\,\ell\log\ell .
```

The sampling is a counting proof. The circuit receives no random input or error allowance from it.

## 4. Realize the product using one direction

Independently choose any counted cell in each $`A_i`$. Fix one witnessing $`u_i`$ for each choice and set $`b_i=\max_{x\in A_i}(q(x)+u_i\cdot x)`$. On all projected words use the score

```math
q(x)+\sum_{i=0}^t\lambda_i(y)(u_i\cdot x-b_i)-P B(y).
```

The entire score is quadratic because $q$ is shared. At $`y^i`$ it is nonpositive and zero exactly on the chosen cell's vertices. Choose $P$ larger than the absolute value of the unpenalized score on all Boolean inputs and the finitely many representative tuples. All other selector patterns lose strictly. In particular no permission to discard the other patterns is needed. The maximizing words recover the full tuple of choices. Pull the scores back to $W$ by ignoring the other labels and dropping additive constants. Projection may duplicate a winner, and two different projected winner sets still have different preimages.

We obtain

```math
\log N(P(W))\ge\sum_{i=0}^t\log T_{A_i}\ge(1/8-o(1))\,\ell^2\log\ell.
```

Furthermore these directions lie in a single linear space of dimension at most $`s=(t+1)(d+1)+2=O(\ell^2\sqrt{\log\ell})`$. Take the images of $q,B$, the $`\lambda_i`$ and their products with individual payload bits. All squares of bits reduce to singles.

**Adverse check.** Separate generic lifts for different fibers would require terms such as $`y_i x_j x_l`$. Even on a square a linear tilt of one fixed lift cannot select both diagonal triangulations, since the alternating sum of the four heights is unchanged. We count only the cells from one common lift, then vary the affine parts. Also, a fixed nongeneric lift, for instance zero, may have an upper cell containing every word. The per-cell sampling estimate requires the bound on its vertex count.

## 5. Distinct physical ties and arbitrary redesign

At the original price take the one-sided directional derivative of every gate. Keep the linear part of each affine operation, the winning slot at a strict comparison and the maximum of slot derivatives at a tie. The resulting single graph computes the support of $P(W)$ for **every** direction. In any given direction a sufficiently small positive displacement excludes every strictly losing word by finiteness. All winners remain in the derivative maximization. Each original gate has been used once, regardless of fan-out, signs, biases, depth or reuse.

For the earlier dimension test, express each of these at most $k$ maxima as one input plus the positive part of the slot difference. Eliminating affine wires gives one direct input row per positive part and one at the output. Every open-branch gradient belongs to the output row plus the span of the other rows. Each vertex wins on an open set containing an open branch, since there are only finitely many affine tests on the various branches. Thus $`D\le k`$.

On the $s$-dimensional direction space use the binary refinement argument of the [prior prefix proof](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md#why-a-single-scalar-circuit-must-pay). A ternary record fixes the exposed face. Along a segment between two directions with the same comparisons, every test stays affine with the same strict sign or equality, even a little past both ends, by induction. Each vertex deficit is nonnegative affine on the extended segment. A zero at either original endpoint forces a zero at both.

Choose one winning slot at ties. Each binary record gives a cone cut out by at most $k$ weak linear inequalities. Its ternary refinements are determined by which rows vanish, and any such set is specified by at most $s$ independent tight rows spanning them. Thus, for the faces constructed in Section 4,

```math
\prod_{i=0}^t T_{A_i}\le 2^k\sum_{j=0}^{\min(s,k)}\binom kj .
```

If $`k\ge\ell^2\log\ell`$ we are done. Otherwise enlarge the binomial budget to $`\lceil\ell^2\log\ell\rceil`$ and the dimension bound to $`\lceil C\ell^2\sqrt{\log\ell}\rceil`$ for a large absolute $C$. The usual binomial sum estimate gives log correction $`O(\ell^2\sqrt{\log\ell}\log\log\ell)=o(\ell^2\log\ell)`$. This proves the circuit claim. Counts from different base prices have never been added.

For bounded absolute error on all real scores, positive scaling to infinity first drops the biases and gives an exact recession graph as in the prior report. The result then counts ties in that graph. It gives no such assertion about the unscaled approximate ties, finite boxes or coefficient costs. The face count also transfers to any Minkowski sum with $P(W)$ and hence to the inequality count of a real lift by the same report's face pullback. No size or construction bound on the other summand is required.

## 6. Independent asymptotic sumset argument

Here is a short way to avoid any exact sumset estimate. We show $`\log|mA|\ge(\log m-O(\log\log m))\log|A|`$ uniformly over Boolean $A$. Entropies are in bits. Write $H$ for Shannon entropy and $h$ for binary entropy.

First, given any $m$ Bernoulli marginals $`p_i`$, put $`a_i=\min(p_i,1-p_i)`$, $`s=\sum_i a_i`$, and $`\bar h=m^{-1}\sum_i h(p_i)\le h(s/m)`$. There is a coupling of the bits whose sum has entropy at least $`(\log m-2\log\log m)\bar h`$ for sufficiently large $m$.

* If $`s\ge m/(\log m)^2`$, take a common uniform $`\theta\in[-1,1]`$ and set $`q_i=p_i+\theta a_i`$. With $`Q_i=\sum_{j\le i}q_j`$, $`Q_0=0`$ and an independent uniform $`U\in[0,1)`$, use bits $`\lfloor U+Q_i\rfloor-\lfloor U+Q_{i-1}\rfloor`$. Their conditional means are $`q_i`$ and unconditional means $`p_i`$. For fixed $U$ the sum is a rounded uniform variable over an interval of length $2s$. Each atom has mass at most $`1/(2s)`$, so entropy is at least $`\log(2s)`$. Use $`\bar h\le1`$.
* Otherwise take independent bits. Up to a fixed flip their parity has parameter $`r=(1-\prod_i(1-2a_i))/2`$, with $`(1-\exp(-2s))/2\le r\le\min(s,1/2)`$. Parity is determined by the sum. For $`1\le s\lt m/(\log m)^2`$, its entropy is bounded below by a positive constant while $`h(s/m)\log m=o(1)`$ uniformly. For $`0\lt s\le1`$ use $`r\ge s/4`$. Then $`h(r)\ge(s/4)\max(1,\log(1/s))`$ whereas $`h(s/m)\log m\le(s/m)\log(\mathrm e m/s)\log m`$ is smaller uniformly for large $m$. At zero the claim is immediate.

Finally draw $m$ words, one column at a time. Conditional on **all** row prefixes, give each next bit its marginal from a uniform word in $A$ given its own prefix. Use the coupling just proved at this column. Each row is uniform by induction, though rows need not be independent. In the chain rule for the vector of column sums, conditioning on all row prefixes instead of previous sums only decreases each conditional entropy. Apply the coupling bound and average. Summing the mean marginal entropies over columns gives exactly $`\log|A|`$ by the chain rule on each row. The sum vector is supported on $mA$, proving the stated substitute.

## Verification boundary

[Sums.lean](Sums.lean) checks uniqueness from the strict half-unit rounding inequalities and the finite bound $`|mA|\le T_A(d+1)^a`$ given distinct target vectors and successful sample witnesses. The axioms for both statements are `propext`, `Classical.choice` and `Quot.sound`. [Selectors.lean](Selectors.lean) checks the integral penalty. Existence of the samples, lifting, selection, asymptotics and gate transfer are hand proofs.

[fibers.py](fibers.py) tests all 255 nonempty three-bit families, with exact upper supporting functions, 434 maximal cells and 5,424 three-fold sums counted across families. It checks triangular splits on all 65,535 nonempty four-bit families. On six labels it tests the complete exposed family with score $`-(\sum x_j-1-y_1-y_2)^2`$. The chosen three fibers have one, four and four maximal cells, giving 16 distinct faces with the fourth selector pattern present as a competitor. These finite checks supplement the proof.
