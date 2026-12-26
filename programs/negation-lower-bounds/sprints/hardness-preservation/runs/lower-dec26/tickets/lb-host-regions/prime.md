# Independent clauses of exact prime-field measurements

**HOST · family · estimate for dense interactions.** Use [the fixed seed parameters](reserve.md#target-and-model) and [the unconditioned draw for parity patterns](blocks.md#the-exact-draw-and-the-needed-estimate). In particular the field now has prime order $m$, the actual measurement modulus. Write

```math
 \lambda=\log_2 m,\qquad \nu=\log_2\lambda,\qquad
 w=\lfloor\sqrt{\nu}/16\rfloor,\qquad \alpha=2^{-10w}.
```

Take $`s\ge L\lambda^{1/8}`$ clauses with one through $w$ alternatives each. Every alternative is an exact equation on a linear form in the input bits modulo $m$. Within one clause the alternatives use **distinct** regions of a single partition. In total assume the $`r\le L\lambda^{2/5}`$ coefficient rows are independent over the field. These are the rows across **all** $s$ clauses. There is no restriction on repeating regions in different clauses.

**Claim.** The probability that the word $X$ satisfies every clause is at most

```math
 \exp(-\alpha s/5000).
 \qquad (1)
```

This holds before conditioning the background size. Each target value is prescribed, with a single allowed residue per equation. For a multi-equation alternative that requires all its equations, the bound applies whenever we can select a single equation per alternative meeting these hypotheses.

## First use independent input bits

We will use the following simpler estimate. Suppose all bits are independent with probabilities in $`[\beta,1-\beta]`$, where $`\beta=1/64`$. The probability of passing the system is at most $`\exp(-\alpha s)`$.

Keep clauses of the most frequent length $b$, numbering at least $`s/w`$. Color the regions with $b$ colors so that at least $`s b!/(w b^b)`$ such clauses have one alternative of each color, by independent uniform coloring and averaging. Write $q$ for their number. Thus $`q\ge s/(8^w)`$ by $`b!\ge (b/\mathrm e)^b`$.

In a given color, the probability any specified $j$ equations hold together is at most $`(1-\beta)^j`$. Fix the nonpivot bits. Independent rows determine the $j$ pivot bits uniquely if a binary assignment exists. The bit sets of different colors are independent. To combine the bounds, start with a factor of zero if any kept clause is unsatisfied after all colors. At any step suppose the upper bound on the chance of final success is $`(1-z)^{|D|}`$ for the set $D$ of clauses still needing a success after that color. Initially $`z=1`$, with the empty product interpreted as one. Before this color, let $E$ be the corresponding set. For $`i\in E`$ let $`I_i`$ be its equation's success bit in this color. Averaging the bound for the next step gives

```math
 \mathbb E\prod_{i\in E}(1-z+z I_i)
 \le (1-z+z(1-\beta))^{|E|}.
```

Expand with nonnegative coefficients and apply the bound for every subset of the equations. Repeating gives $`(1-\beta^b)^q\le\exp(-\alpha s)`$, as claimed.

## Separate the true equations according to residual rank

Recall the draw. Independently choose a uniform polynomial image $S$, uniform ordered $k$-set $C$, mask $M$ of inclusion probability $`\theta=m^{-1/8}`$, and background bits outside $C$ of bias $`\rho=(p-k)/(m-k)`$ with support $B$. Set $`P=B\cup C\cup M`$. Use $`K\subseteq S\setminus P`$ chosen by any fixed rule of $`P,S`$ only, and $`C'`$ the first $`k-|K|`$ positions of $C$. The word is $`X=B\cup K\cup C'`$.

Stack the $r$ coefficient rows. Repeat the [column basis construction](blocks.md#separate-the-columns) over the field of order $m$, removing a column basis of the remaining columns in each of $`D=\lceil m^{1/4}\rceil`$ rounds. Let $I$ be the union of removed indices, with $`|I|\le Dr\le m^{3/4+o(1)}`$. Let

```math
 d=\left\lceil\frac{\alpha s}{64\lambda}\right\rceil .
```

The residual rank is the rank of those equations **true on** $X$, after restricting their coefficients to columns outside $I$. The true equations can be chosen by the input. No one has to specify the true alternative for every clause. We use $`d\le c`$, $`d=m^{1/2-o(1)}`$, $`\theta k=o(\alpha s)`$ and

```math
 \log_2\sum_{j=0}^d\binom rj=o(\alpha s),
 \qquad (2)
```

since $`r\le ws`$, so $`\log_2(\mathrm e r/d)=O(w+\nu)=o(\lambda)`$.

### Small residual rank

Except with probability at most

```math
 \binom{|I|}d(2k/m)^d\le 2^{-\lambda d/5}
```

we have $`|(S\cup C)\cap I|\lt d`$. Use [the unconditioned inclusion bound](reserve.md#draw-a-pool-independently-of-the-polynomial) with $`d\le c`$. Fix $`S,C`$ with small intersection. Give all $I$ positions independent background bits of bias $`\rho`$, including fictitious bits at $C$. The actual inside bits of $X$ differ by a vector supported on the indicated intersection with entries in $`\{-1,0,1\}`$. Sum over at most $`3^d`$ choices for this correction.

When the residual rank is less than $d$, choose a basis among the true equations restricted outside $I$. Sum over the possible row indices and the at most $`m^d`$ possible contributions of the outside bits to these rows. This specifies the outside contribution for every row in their residual span. Assign arbitrary fixed contributions to the other rows. For the correct guesses, **every true equation remains true** in the resulting system on the independent inside bits. The guessed contributions and the correction are just shifts of the targets. The rows restricted to $I$ remain independent since the first basis was removed into $I$. All regional supports are preserved. Thus by (2) and the independent-input estimate the good part here costs at most

```math
 3^d m^d\,2^{o(\alpha s)}\exp(-\alpha s)
 \le \exp(-\alpha s/2)
```

eventually. The union bound already allowed dependence of all these choices on the background.

### Large residual rank

Choose $d$ specific rows independent outside $I$. The projection onto these rows of every removed basis spans the full $d$-dimensional space. Indeed each removed basis spans the remaining columns. From each take a projected basis $`V_j`$ of size $d$, keeping column identities distinct. We bound the probability that all $d$ equations hold.

On $M$ outside $C$, generate each background bit as a fresh fair bit with probability $`1/64`$, and otherwise with bias $`(\rho-1/128)/(1-1/64)`$ as in [the conditional generation](blocks.md#condition-and-then-enlarge-the-uniform-space). Off $M$ keep the original bias. Given $`S,C,M`$, marks, and all bits except these fresh fair bits, $`K,C'`$ are fixed. Thus the required sums of the fair contributions have fixed targets, possibly dependent on the mask and marks.

For $`x\in\mathbb F_m`$, use the absolute value $`|\cos(\pi x/m)|`$ with an integer representative. Put $`\tau=\theta/64`$ and $`f(x)=1-\tau+\tau|\cos(\pi x/m)|`$. Fourier inversion for the indicator of a point gives the following upper bound after averaging the mask and marks, given $`S,C`$.

```math
 (1-\tau)^{-k}\,
 \mathbb E_{\xi\in\mathbb F_m^d}
 \prod_{j=1}^D\prod_{v\in V_j} f(\xi\cdot v).
 \qquad (3)
```

Indeed average the additive character of the difference from the target over uniform $`\xi`$ and take absolute values after averaging the independent fair bits. Each fair column contributes the displayed absolute cosine by averaging the two character values. The target phase disappears. Drop all other columns except the chosen bases, increasing the bound. Outside $C$, membership among the fair positions has independent probability $`\tau`$ across indices. At most $k$ chosen indices lie in $C$. Inserting their factors loses at most $`(1-\tau)^{-k}`$. Taking absolute values **before** averaging masks is necessary for this argument.

Apply Hölder with $D$ equal exponents to the $D$ products in (3). Each basis sends uniform $`\xi`$ to $d$ independent uniform coordinates. Thus (3) is at most

```math
 (1-\tau)^{-k}
 \left(\frac1m\sum_{x=0}^{m-1} f(x)^D\right)^d
 \le \exp(O(\theta k))\,m^{-d/17}.
 \qquad (4)
```

For the last comparison, put $`z=\min(x,m-x)/m`$. Then $`1-|\cos(\pi x/m)|=2\sin^2(\pi z/2)\ge 2z^2`$. Bound the sum of $`\exp(-2D\tau z^2)`$ by the first term and twice the integral on the nonnegative half-line with mesh $`1/m`$. Its average is $`O(m^{-1}+(D\tau)^{-1/2})=O(m^{-1/16})`$. This proves (4). This use of independent bases parallels [Ferber, Jain and Zhao, v1, Theorem 1.11](https://arxiv.org/pdf/1808.07222v1#page=5) for real vector sums. We have given the prime-field calculation with randomly available columns and targets fixed after seeing their availability.

Sum (4) over the choices of $d$ rows by (2). Since $`\lambda d\ge\alpha s/64`$, the resulting probability is at most $`\exp(-\alpha s/2000)`$ eventually. Together with the previous case and its exception this proves (1).

## Finite checks

Run `python3 -B prime.py` here. [The script](prime.py) verifies the two-color bound in 11,296 shifted systems over orders three and five, with equality in two cases. It also compares the expected largest point mass after seeing the mask with the two Fourier and Hölder bounds on 108 systems of one through four disjoint bases over orders three, five and seven, for a total of 9,180 masks. The color tests use integer arithmetic and the latter comparisons use tolerance $`10^{-10}`$. The probability and asymptotic arguments are hand proofs. No independent review or priority claim.
