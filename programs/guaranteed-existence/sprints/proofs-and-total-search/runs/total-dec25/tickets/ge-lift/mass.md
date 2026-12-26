# Which coefficient bound reaches communication?

Keep the full two-party Index relation and label conventions of [the rank comparison](transfer.md). All sums are exact on every input. The transfer here concerns real absolute weights on monochromatic **indicator** rectangles. Their optimum $R$ can be much smaller than both the number of arbitrary rank-one terms and the mass of integer rectangles. This is a different optimization even over the same field.

## A two-sided bound

Let $A$ range over violated-clause subcubes, with fixed positions $`I_A`$ and width $`w_A`$. Use signs for bits. Write the same certificate on outer assignments as

```math
1=\sum_A 1_A(z)f_A(z_{\overline{I_A}}),\qquad
f_A=\sum_{S\subseteq\overline{I_A}} c_{A,S}\prod_{i\in S}z_i .
```

These expansions exist by Walsh inversion and by totality. For any positive label prices $`q_A`$, let $R(q)$ minimize $`\sum_j q_{A_j}\lvert\lambda_j\rvert`$ over all exact rectangle sums with weights $`\lambda_j`$ and valid labels $`A_j`$. Let $R=R(1)$. For even $m\ge2$ define

```math
P(t,q)=\min_{(f_A)}\sum_A q_A m^{w_A}\sum_S t^{\lvert S\rvert}\lvert c_{A,S}\rvert,
\qquad \rho=\sqrt{m-1}.
```

**Claim.** With no bound on clause widths or on interactions among blocks within either player's rectangle side,

```math
P(\rho,q)\ \le\ R(q)\ \le\ 4\sqrt3\,P(\sqrt m,q). \qquad (5)
```

The upper bound holds also for odd $m$. When $m\ge N+1$ the two outer costs differ by at most $`4\sqrt{3e}`$ including the prefactor, since $`(m/(m-1))^{N/2}\le\sqrt e`$. The constants do not give a fixed-factor equivalence by this reasoning for small fixed $m$.

**Literal consequence.** Let $L$ be the minimum real total absolute coefficient over literal refinements, counting no Boolean side terms. At $m\ge6$ even, choose $`q_A=m^{-w_A}`$. Expand each parity as the signed sum of all $`2^{\lvert S\rvert}`$ settings on its positions. As $`\rho\ge2`$, every rectangle identity then satisfies

```math
L\le R(q)\le\sum_j m^{-w_{A_j}}\lvert\lambda_j\rvert . \qquad (6)
```

In particular any signed dual feasible on **every** literal refinement lower bounds even this discounted communication cost. One can apply the same conclusion to deterministic leaves of unit weight, or to the endpoint leaves in [the protocol calculation](transfer.md) with absolute weights at most two. For example, with $w$ the smallest axiom width, $`m^w L\le R\le 2\lvert V\rvert 2^{3q'}`$ for a PPAD protocol with local bit cost $q'$. Conversely a supplied literal proof lifts with mass at most $`\sum_W m^{\lvert W\rvert}\lvert c_W\rvert`$ by address splitting. That direction alone would not transfer a proof lower bound. Projection uses real averaging. An integer-only lower bound has no such implication here.

## Proof of (5)

**From rectangles to coefficients.** Independently per coordinate take a uniform address and a uniform table of $m/2$ signs of each kind, independently of the address. This distribution is only a test of an identity already required on the full domain. The selected signs $z$ are independent fair signs. Project any rectangle indicator to its conditional expectation given $z$. This sends the constant one to one and preserves validity of every output on the same assignment.

First ignore forced positions. For a rectangle $a(x)b(y)$ of indicators on a product of address and table blocks, let $f(z)$ be this projection. Its coefficient at $S$ is

```math
\widehat f(S)=\mathbb E_{x,y}\, a(x)b(y)\prod_{i\in S}y_i(x_i).
```

Use normalized $`L^2`$ norms. On one block the operator $`T b(x)=\mathbb E_y y(x)b(y)`$ kills constants and has centered range. The covariance of two distinct entries is $-1/(m-1)$ since the sum across addresses in each table is zero. Thus

```math
TT^*a(x)=\frac{a(x)-\mathbb E a}{m-1}.
```

On a position outside $S$ the operator instead averages to a constant. Decompose each player's function orthogonally according to the positions using mean-zero factors, with constants elsewhere. Only components $`a_S,b_S`$ with that exact set $S$ contribute. The tensor operator norm is at most $`\rho^{-\lvert S\rvert}`$. By Cauchy–Schwarz and orthogonality,

```math
\sum_S \rho^{\lvert S\rvert}|\widehat f(S)|
 \le \sum_S\|a_S\|_2\|b_S\|_2
 \le \|a\|_2\|b\|_2 \le 1 . \qquad (7)
```

Now restore the label $A$. An empty restricted rectangle contributes zero. Otherwise on each forced coordinate suppose the projection of Alice's side uses $k$ indices. Every projected Bob table must have the prescribed sign on **all** those indices, because every cross-pair is valid. Conditional on the required sign, the probability of the two local projections is bounded by

```math
\frac{2k}{m}\frac{\binom{m/2}{k}}{\binom mk}
 \le \frac{k}{2^{k-1}m}\le\frac1m .
```

Intersect these necessary events over the forced coordinates. Their joint probability is at most $`m^{-w_A}`$, independent of the free signs. For each fixed pair of forced tuples passing those tests, the remaining section is a rectangle on the free blocks, possibly empty. Apply (7) to each section and average with its original conditional probability. Hence the projection has form $`1_A f`$ with weighted coefficient sum at most $`m^{-w_A}`$. This is why the argument does not require either player's input set to factor across coordinates. Add all projected rectangles by label and use the triangle inequality.

**From coefficients to rectangles.** Split the forced literals into $`m^{w_A}`$ address rectangles. For the remaining parity on $S$ there are $`M=m^{\lvert S\rvert}`$ rows $x$ of addresses, with column entries $`v_x=\prod_{i\in S} y_i(x_i)`$. For a uniform vector of independent signs $\sigma$ of length $M$,

```math
\mathbb E_\sigma\left[\sigma_x\,\mathrm{sign}\Big(\sum_j \sigma_j v_j\Big)\right]
 = v_x\,\frac{\mathbb E |X|}{M},\qquad X=\sum_j \sigma_j .
```

Indeed the signs $`\sigma_j v_j`$ are exchangeable and summing their correlations gives the absolute sum. Take either fixed sign on ties. Since $`\mathbb E X^2=M`$ and $`\mathbb E X^4=3M^2-2M`$, Hölder gives $`\mathbb E|X|\ge\sqrt{M/3}`$. Each product of two sign functions expands into at most four signed indicator rectangles. Rescaling the average costs at most $`4\sqrt{3M}`$ total mass. Intersect them with the forced rectangles, keeping the label, and sum. No public randomness is used by the identity. This averages a finite list, possibly of length $`2^M`$, and makes no cheap protocol, sparse description or efficient uniform construction claim. The constant parity needs just one term.

The tensor orthogonality is the strongly balanced composition argument of [Lee and Zhang, arXiv:1003.1443v1, 7 March 2010, Definition 5 and proof of Theorem 7](https://arxiv.org/pdf/1003.1443v1). Here the balanced slice, the separate price for a forced answer and the unrestricted-table reverse expansion are used for a signed relation. Compare also [Göös et al., Rectangles Are Nonnegative Juntas](https://doi.org/10.1137/15M103145X), which treats approximation by nonnegative juntas. The calculation above allows signed coefficients and requires exact equality. No priority claim.

## What the ordering control detects

Use $n\ge3$ and write $`B=n m^{n-1}+2\binom n3 m^3`$. Each label has a private point. For stars use a transitive order, and for a triangle put that cycle above a transitive remainder. Even for signed mass, the private point obliges the corresponding $`f_A`$ to be one there. For even $m\ge2$ this gives $R\ge B$. Equivalently use the $`m^{w_A}`$ diagonal inputs of the private-point argument and sum absolute weights, which also covers odd $m$.

If the literal optimum $L$ exceeds $`M_0=n+2\binom n3`$, (5) gives the following more sensitive bound for even $m\ge6$,

```math
R-B\ \ge\ m^{\min(n-1,3)}\frac{\rho}{2}(L-M_0). \qquad (8)
```

To see this, write $a$ for the absolute constant coefficient at one label and let $U$ be the weighted sum of its nonconstant absolute coefficients with weight $`2^{\lvert S\rvert}`$. Plain parity expansion costs $a+U$. Alternatively start at value one on a private point and expand each parity **minus its value there**. For a nonempty set this difference is zero on half the settings and has magnitude two on the others. That expansion costs at most $1+U$. Thus there is a literal expansion of cost at most $u=\min(a,1)+U$, necessarily at least one. The coefficient price in (5) before the width factor is at least $`a+(\rho/2)U\ge 1+(\rho/2)(u-1)`$. Sum over all labels and use $`\sum_A u_A\ge L`$. This proof also works for any family of private labels with corresponding counts, widths and baseline.

There is a competing upper bound. Each of the $`2^n-2n`$ triangle terms of Potechin–Zhang fixes $n-3$ extra literals, of Walsh price $`((1+\sqrt m)/2)^{n-3}`$ by multiplying their two-term expansions. Keep stars at direct address cost. Then

```math
R\le n m^{n-1}+4\sqrt3\,(2^n-2n)m^3
 \left(\frac{1+\sqrt m}{2}\right)^{n-3}. \qquad (9)
```

* For fixed $m\ge3$ and growing $n$, $`R/(n m^{n-1})\to1`$ since $`1+\sqrt m\lt m`$. The dominant term is already required by private stars. This limits what the logarithm of this mass can reveal about cancellation.
* For fixed $n\ge5$ and growing $m$, $`R=\Theta_n(m^{n-1})`$ since $`3+(n-3)/2\le n-1`$. In contrast the real rank-one count and minimum unit signed rectangle count are both $`\Theta_n(m^n)`$ by (3) and its positive integer construction.
* For $n=4$ there are twelve labels of width three. On a tournament with a minimum and a cycle on the remaining vertices, just those two labels apply. One function value is at most $1/2$. Its private value is one, so its unweighted nonconstant Walsh mass is at least $1/4$. Its full unweighted mass is at least one. Thus $`R\ge m^3(12+(\rho-1)/4)`$ for even $m$, matching (9) in exponent. Restricting to the first $m-1$ addresses and fixing unused table bits gives the same asymptotic lower bound for odd $m$. In particular the half-power loss is real even though every label has the same width.

These comparisons are for weighted indicator rectangles. A bound on real mass alone does not control the number of rectangles in the reverse expansion or the cost of converting it into an integer partition.

## Fixed alphabet with equal output widths

One further control tests if the count loss requires that $m$ grow. Set $m=4$. On bits $`x_1,\ldots,x_w`$ and a second word $t$ of $w-1$ bits, $w\ge2$, use violations

```math
A=[x=1^w],\qquad B_{i,b}=[x_i=0,\ t=b]
\quad (i\in[w],\ b\in\{0,1\}^{w-1}).
```

Each is the falsifier of a clause of width $w$. Each has a private input. The first-zero partition has $`1+w2^{w-1}`$ terms, all unit, attaining the outer literal baseline. The number of clauses is exponential in $w$, so the following separation is in the lifted communication input bits for this fixed relation family. It implies no superpolynomial separation in explicit CNF length.

Put $`D=8^{w-1}`$. For any field $K$ and minimum unit signed count $`U_{\rm int}`$,

```math
D4^w\le\chi_K\le U_{\rm int}
 \le 4^w+D\sum_{i=1}^w4^i,\qquad
R=\Theta\left(D(3/2)^w\right). \qquad (10)
```

To prove the count lower bound fix $b$. On the word $t$, let each Bob block return $`b_j`$ precisely at one designated address. For each of the $`4^{w-1}`$ diagonal pairs of address tuples, restrict $t$ to that pair. A rectangle labelled $`B_{i,b}`$ can meet only one such slice, since a cross-pair fails $t=b$. On each slice all summands labelled by this $b$ sum to $`1-[x=1^w]`$. Restrict each Bob block for $x$ to a single one. This gives a matrix $J-I$ of order $`4^w`$, where $J$ is all ones. Its rank can drop by one in some characteristics. To avoid **any** such loss include a column with an all-zero table, giving the all-ones column too. Subtracting individual columns now spans the coordinate vectors. Sum over all slices and words $b$. Integer signed rectangles give field partitions by reduction, and the first-zero expansion lifted by address splitting gives the upper bound.

For the mass lower bound keep the disjoint slices but instead give Bob exactly one **zero** per $x$ block. The matrix to represent on each slice is now $`J^{\otimes w}-(J-I)^{\otimes w}`$ with order-four factors. Pair it by entrywise inner product with $`(J/2-I)^{\otimes w}/4^w`$. Every rectangle pairs in absolute value to at most one by orthogonality of $J/2-I$ and Cauchy–Schwarz. The pairing with the target is $`1-(3/2)^w`$ by multiplication of one-block pairings. This gives the claimed order after summing. For the upper bound keep $A$ at cost $`4^w`$ and expand the earlier ones before the first zero as in (9). The cost is at most $`4^w+4\sqrt3\,D\sum_{i=1}^w(3/2)^{i-1}`$. Thus count versus real mass differs exponentially in $w$ even at fixed alphabet. The two **logarithms** still have the same linear order.

All comparisons in this note are hand derivations. Independent review and priority remain open.
