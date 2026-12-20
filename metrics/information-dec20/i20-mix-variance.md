# The exact rate for every fixed group size

MIX · i20-mix · Handwritten extension of the [bounded-group formula](i20-mix.md). SYNTH suggested the Gaussian test below and identified the memoryless-channel comparison. All notation is as in that formula. The group size bound $k$ is fixed before $n$ tends to infinity. Groupings remain component-dependent.

Put $`V=p(1-p)`$ and $`v_*=4+2\sqrt3`$. For each $`1\le j\le k`$ and $q$ in the closure of the visible pairwise family on $j$ triples, take the point

```math
 \frac{1}{j}\left(\mathbb E_q S,\ \mathrm{Var}_q(S),\ H(q)\right).
```

In their convex hull let $`E_k`$ be the maximum last coordinate at first coordinate $p$ and second coordinate at most $`v_*V`$. The set is compact and feasible. For example one may use singleton point masses. The variance coordinate averages the variances **within** the chosen groups. Variation of their means is excluded.

**Theorem.** With $`R_k`$ defined by (1) in the earlier note, the limiting minimum log count per triple at global reverse second moment at most two is

```math
 \max\{R_k,\ F(p)-E_k\}.
```

For $`k\le7`$ the variance constraint is automatic as shown in the packet calculation, and the first term already includes the unrestricted zero-budget entropy test at $p$. Whether either term drops enough under coupling to give a strict gain over $`R_1`$ remains open.

## Upper bound

In the earlier proof keep the far-slice lists unchanged. For the central packet choose the combination defining $`E_k`$. Mix in a sufficiently small positive fraction of singleton point masses of the same average parity to make the variance constraint strict while retaining strict rate slack. In the deterministic packet, round the group counts after reserving a sufficiently small fixed fraction of singletons for mean correction, as before. The variance per triple differs from the chosen convex average by an arbitrarily small amount since $k$ is fixed and each reserved triple adds at most $`1/4`$. Hence the ratio remains strictly below $`v_*`$. If it falls below one, the packet selector of the earlier proof raises it to one at arbitrarily small entropy loss. The Gaussian integral for the central cost now gives a strict bound below two since

```math
 1\le v\lt v_*\quad\Longrightarrow\quad v/\sqrt{2v-1}\lt2 .
```

## Lower bound

The posterior converse for $`R_k`$ needs only fixed $k$. Suppose along a subsequence the log count is at most $nR$ with $`R\lt F(p)-E_k`$. Choose $`\delta>0`$ such that $`F(p)-R-3\delta>E_k`$. For each component $q$ of entropy below $`n(F(p)-R-3\delta)`$ take the set of words of surprisal under $q$ at most $`n(F(p)-R-2\delta)`$. Let $B$ be their union. It has at most $`\exp(n(F(p)-2\delta))`$ elements, so $`P(B)=o(1)`$ by concentration of iid target surprisal. Each such low entropy component gives $B$ mass $`1-o(1)`$ uniformly. Indeed the surprisal variance is $`O_k(n)`$ by independence and the boundedness of $`x\log^2 x`$ on the unit interval with its continuous extension at zero.

For the remaining components with mean count sufficiently near $np$ on the linear scale, there exists a fixed $`w>v_*`$ with $`\mathrm{Var}_q S\ge nwV`$. Otherwise a converging sequence of the three normalized coordinates would contradict $`E_k`$, by compactness and additivity over independent groups. If there are no such components take any fixed $`w>v_*`$.

Write $`\phi_v`$ for the centered normal density of variance $v$. Put $`Z=(S-np)/\sqrt{nV}`$ and $`g(z)=\phi_1(z)/\phi_w(z)`$. Take $`f=\mathbf1_{B^c}g(Z)`$. Since $g$ is bounded, the target central limit theorem gives

```math
 \mathbb E_P f\to\int \phi_1^2/\phi_w
 =w/\sqrt{2w-1}=:C_w>2.
```

We claim $`\mathbb E_q f^2\le C_w+o(1)`$ uniformly. For low entropy components this follows from exclusion of $B$. On any remaining sequence take subsequences where the standardized means converge in the extended line and the variance ratios converge, using $`\mathrm{Var}_q S\le kn/4`$. For infinite limiting mean in absolute value, Chebyshev and decay of $g$ give limit zero. Otherwise the limiting variance ratio $v$ is at least $w$ and the centered group counts are independently bounded by $k$. The triangular array central limit theorem applies by the Lindeberg condition. For limiting mean $m$ the upper limit is bounded by

```math
 \mathbb E_{N(m,v)}g^2
 =\frac{w}{\sqrt{1+2(1-1/w)v}}
 \exp\left(-\frac{(1-1/w)m^2}{1+2(1-1/w)v}\right)
 \le C_w.
```

This proves the uniform claim by subsequences. Averaging over components and completing the square yields $`\sum P^2/Q\ge2\mathbb E_P f-\mathbb E_Q f^2\ge C_w-o(1)`$, a contradiction.

## Source comparison and scope

[Lei Yu, arXiv:2402.07660v5, Theorem 3 part 2, equation (24)](https://arxiv.org/pdf/2402.07660v5#page=12) equates normalized and unnormalized vanishing thresholds for reverse Rényi resolvability of a fixed memoryless channel. For a fixed finite menu on a fixed group, requiring the entire output distribution averaged over labels to equal the target group law forces average count variance at most $jV$ by total variance. The permutation construction across changing groups only needs the mean and the looser variance bound above at the center. I adopted SYNTH's dual test for that difference. The theorem here does not assume that the constraint ever binds at an optimum. The source is background, with no independent audit or priority claim. The proof uses fixed $k$ in both the entropy concentration and the count central limit theorem. It leaves growing groups outside its scope.
