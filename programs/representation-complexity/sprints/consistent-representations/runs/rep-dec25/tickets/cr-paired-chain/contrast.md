# Changing the link strength under a final norm constraint

TIMING · `rep-dec25/cr-paired-chain` · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC

Consider the [assigned chain](chunk.md) with the lower right entry of the common link replaced by $`a^2`$ for some $`a\gt1`$. The following gives a **positive, full-rank homogeneous** family with a conditional superpolynomial output lower bound. There are still just two states and four variables per stretch. All coefficient directions, the tree and the number of outputs can depend on the link. The parameter required by this argument grows very rapidly with length. It leaves $`a=\sqrt2`$ unresolved. In the other direction a solution at $`\sqrt2`$ would give one for a range of nonidentical weak links.

## Passing to exact composition at a strong link

Take $t$ intervals with $q$ prefix choices as in [the coefficient test](profile.md#prefix-restriction-and-a-charge-for-exceptions) at `4948551ca0b389828869b660a573cf6a57ca6baa`. It suffices to have $`k\ge tq-1`$, using $`q-1`$ sites and one fewer gap than intervals. Write $`N=q^t`$. Here is a deliberately loose explicit threshold, using only integers.

```math
H=(N^3+N)^2,\qquad
C=H(4H)^{4N^2+4},\qquad
D=5^{N^2},\qquad J=D!(1+C)^D.
```

**Claim.** If $`a\gt 2^k N J`$, any $m$ real multilinear squares for this chain give the **existence** of $m$ real multilinear squares for $`\prod_{i=1}^t\sum_{j=1}^q y_{ij}^2`$. The implication makes no assumption on rank or cost at internal edges.

For $`m\ge N`$ just use the monomials and pad with zeros. Otherwise take the $N$ normalized unit vectors $`U_{z_\alpha}`$ of the prefix words, in $`\mathbb R^m`$. Every mixed prefix class has coefficient $A$ given by the top-degree coefficient in [profile (1)](profile.md#the-scalar-polynomial-at-a-pair-of-words). At the actual parameter the full polynomial there vanishes. Divide by $`a^{|E|}`$. Each nonleading summand has absolute value at most $`1/a`$ by Cauchy–Schwarz. Thus $`|A|\le 2^k/a`$, including when the tail is empty.

For intuition, fixing $k,m$ and taking a sequence $`a\to\infty`$ would already suffice for a nonexplicit threshold. The unit vectors have a joint convergent subsequence. Its limit cancels every mixed prefix class with unit diagonals. This does **not** require any normalized vector to work at two parameters. The next argument bounds a sufficient value of $a$ for one instance.

Let $X$ be a real $`N\times m`$ array. In $`n=Nm`$ scalar variables form the polynomial

```math
F(X)=\sum_{\mathcal C}
\left(\sum_{(\alpha,\beta)\in\mathcal C}\sum_{j=1}^m
X_{\alpha j}X_{\beta j}-\delta_{\mathcal C}\right)^2 .
```

Here $`\mathcal C`$ groups ordered pairs by unordered local letters, and $`\delta_{\mathcal C}`$ is one for a diagonal class and zero otherwise. The diagonal summands $`(\sum_j X_{\alpha j}^2-1)^2`$ make this quartic coercive. Its coefficients are integers with sum of absolute values at most $`(m N^2+N)^2\le H`$, by the triangle inequality over all ordered pairs. A zero of $F$ gives the required vectors by direct expansion. At the vectors from the chain there are at most $`N^2`$ classes, so

```math
0\le\mu=\min F \le N^2 4^k/a^2\lt 1/J .
```

We show that this forces $`\mu=0`$. The argument uses the deformation and characteristic polynomial method of [Jeronimo and Perrucci, Section 2](https://arxiv.org/pdf/0906.4377#page=3) for bounds on polynomial minima. We give the needed unconstrained version directly. No simplex bound or computational search is required.

* For real $`s\gt0`$ minimize $`F(x)+(1/(6s))\sum_i x_i^6`$ over all real $x$. At a minimizer $`x(s)`$, stationarity gives $`x_i^5=-s\partial_i F`$. Comparing to any fixed minimizer of $F$ yields $`F(x(s))\to\mu`$ as $`s\to\infty`$.
* Use the $`d=5^n`$ monomials with individual degrees at most four. For each such monomial $u$, multiply it by $F$. Repeatedly replace a factor $`x_i^5`$ by $`-s\partial_i F`$, choosing the smallest available index in each term. Total degree in $x$ drops by at least two along every replacement. The resulting row on the list of monomials has entries in $`\mathbb Z[s]`$. The sum of all absolute coefficient values across the row is at most $C$. Indeed the initial degree is at most $`4n+4`$ and each layer of replacements costs at most $`4H`$ in coefficient norm.
* Stack the rows into $`L(s)`$. At $`x(s)`$ the vector of monomial evaluations is nonzero since it contains one. It is a right eigenvector of $`L(s)`$ of eigenvalue $`F(x(s))`$. This step only uses identities at that point, with no independence assumption on the monomials modulo the equations.
* The polynomial $`\det(YI-L(s))`$ is monic in $Y$, and its coefficient norm is at most $`d!(1+C)^d\le J`$ by the determinant expansion. Its leading coefficient in $s$ is a nonzero integer polynomial $`p(Y)`$. Divide the determinant evaluated at $`Y=F(x(s))`$ by the highest power of $s$ and pass to the limit. This gives $`p(\mu)=0`$.
* If $`0\lt\mu\lt 1/J`$, remove any powers of $Y$ from $p$. The remaining constant term has absolute value at least one while the remaining tail has magnitude at most $`J\mu\lt1`$, a contradiction. Thus $F$ has a real zero.

In particular take $`t=\lfloor\sqrt{\log_2 k}\rfloor`$, $`q=\lfloor\sqrt k\rfloor`$ for large $k$ and $`a=2^{k+1}N J`$. Conditional on the [external Euclidean price premise and finite composition bound](profile.md#quantitative-implication-under-euclidean-prices), (5) there with no exceptional classes gives $`m\ge 2^{\Omega((\log k)^{5/4})}`$. This is a separation in **length with real scalars** for a varying family of link weights. It gives no separation in the bit length of the displayed parameters. It says nothing about the cost of evaluating square roots of arbitrary positive Boolean tables.

## A smaller unconditional check

Use just $p$ nested prefix words of consecutive lengths where $`1\le p\le k+1`$. Two different prefixes differ on one interval of length $h$. There are two aligned orientations, and for $j$ internal changes of orientation there are $`2\binom{h-1}{j}`$ choices. Dividing the cancellation by $`2a^{h-1}`$ gives

```math
|\langle U_i,U_j\rangle|
\le (1+1/a)^{h-1}-1 \le 2p/a \quad\text{if }p\le a.
```

The last inequality uses $`e^x-1\le2x`$ for $`0\le x\le1`$. For the $p$ by $p$ Gram matrix $G$, Cauchy–Schwarz on its nonzero eigenvalues gives

```math
m\ \ge\ \frac{(\mathrm{tr}\,G)^2}{\mathrm{tr}(G^2)}
\ \ge\ \frac{p}{1+4p^3/a^2}.
```

In particular $`m\ge p/5`$ for $`p=\min(k+1,\lfloor a^{2/3}\rfloor)`$. This check needs no external premise. It has no growth at the assigned constant.

## Which links would inherit a positive answer at weight two?

For a strictly positive two-state link $B$ let $`R=B_{00}B_{11}/(B_{01}B_{10})`$. A polynomial answer for the assigned $M$ at all lengths implies polynomial cost for a nonuniform sequence of links each satisfying

```math
R\in [8/9,9/8]\ \cup\ \{1/2,2\}.
```

First relabel states successively from the left so every ratio is at least one. A swap of the next site inverts the ratio and leaves previous links alone. For ratio two use one copy of $M$. Otherwise insert one constant stretch with squared norms $`(z,1)`$ between two copies of $M$. The effective link is

```math
M\begin{pmatrix}z&0\\0&1\end{pmatrix}M
=\begin{pmatrix}z+1&z+2\\z+2&z+4\end{pmatrix},
\qquad R=1+\frac{z}{(z+2)^2}.
```

As $z$ varies from zero to two this realizes the whole range from one to $`9/8`$, by continuity. It never exceeds $`9/8`$ since $`(z-2)^2\ge0`$. Two positive links of equal ratio differ by positive diagonal row and column scalings, by matching the top row and the left column first. Fold all such factors and boundary weights into the paired variables at the original sites using their positive square roots.

This uses at most $`2k-1`$ stretches of the assigned chain. Evaluate inserted leaves on $`(\sqrt z,0,1,0)`$ and remove the resulting constant subtrees, suppressing unary nodes of the common tree. Scalar multipliers can be absorbed into weights. All outputs still have one linear factor per original stretch, and the total compiled size stays polynomial. The substitution uses equality on every real input. An identity only for a finite list of Boolean evaluations would not license it.

In particular this insertion cannot realize the strong homogeneous family above. More generally, any sequence of copies of $M$ connected by fixed nonnegative diagonal site matrices has ratio at most two when its entries are positive. Indeed after the first $M$, each output column is $M$ times a nonnegative vector. The ratio of its bottom to top entry lies in $`[1,2]`$. The cross ratio is the quotient of two such ratios. This only tests that series substitution, leaving other transformations open.

## Verification

[Python](contrast.py) checks 804 weak link transformations, 40 ordered orientation tails and 30 coefficient budgets. For $`F(x)=x^4-x^2+1`$ it also checks the five-row deformation against the nonzero minimum $`3/4`$. [Lean](Contrast.lean) checks the interpolation arithmetic, the absolute tail bound and the final small-root inference. Its three axiom reports list `propext`, `Classical.choice` and `Quot.sound`. The general reductions, determinant argument, rank estimate and cost analysis are hand proofs. The superpolynomial step inherits the external premise documented in [profile.md](profile.md).

```sh
python3 -B "$T/contrast.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Contrast.lean")
node graph/github_math.cjs "$T/contrast.md"
```
