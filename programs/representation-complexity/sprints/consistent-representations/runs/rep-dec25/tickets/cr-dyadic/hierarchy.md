# A dyadic hierarchy of lower bounds for visible quadratic mixtures

DEPEND · `cr-dyadic` · `reuse` · candidate hand proof. This extends the [four-block result](../cr-four-marks/result.md) at `01be47024a5912f939d1b63b8f93ce74fcd00561`. The [matched-cell estimate](matched.md) at `707eaa06435924dec1fa0acb4b74986282e55070` supplies the new product step.

## Claim and scope

Fix integers $`m\gt s\ge1`$ and constants $`\epsilon,\gamma\gt0`$. There are $m$ blocks of $n$ visible signs each. Encode each negative sign as a one and write $`G=\mathbb F_2^m`$ for the possible parity vectors. A cell fixes this vector. Let the target $P$ at each $`n\ge1`$ be uniform inside every cell of positive mass. Suppose some cell $c$ has mass

```math
 \rho\ge 2^{-s}+\epsilon+\gamma.
```

A single hidden label drawn with fixed probabilities from a prechosen list of length $K$ selects a normalized exponential of a real quadratic on **all** visible signs, or a limit of such laws. All fields and pair strengths, including all cross interactions, may be redesigned for each label. No other sites, observations or free shared randomness are given. Require whole-law total variation at most $`\epsilon`$. Define

```math
 p=2^s,\quad h=p/2,\quad B_r=\binom r{\lfloor r/2\rfloor},\quad
 b_r=2^{-r}B_r,\qquad H_s(N)=\max(1,N-1)^{(s-1)/2}.
```

Then

```math
 K\ge \frac{p\rho-1-p\epsilon}{(p-1)2^m\rho\, b_n^m H_s(mn)}
 \ =\ \Omega_{m,s,\gamma}\!\left(n^{(m-s+1)/2}\right). \qquad (3)
```

The power is sharp as a consequence of this cell-mass hypothesis alone. For $`s\gt1`$ and small enough error, a single occupied cell requires more by the case $`s=1`$. In particular **six separate half tilts at TV $`1/100`$ cost order $`n^2`$**, even with complete freedom in the quadratic list. Only representation size is priced.

## Capped tests

Use arbitrary block sizes $`\mathbf r=(r_1,\ldots,r_m)`$, including zero, with $`N=\sum_j r_j`$. Put $`B(\mathbf r)=\prod_j B_{r_j}`$ and $`M(\mathbf r)=B(\mathbf r)H_s(N)`$. For a finite nonnegative weight $f$, write $`f_i`$ for its total mass in cell $i$. For any $`c\in G`$, ignore a set $`T\subseteq G\setminus\{c\}`$, $`|T|\le p-2`$, and put $`\ell=p-1-|T|`$. For any $`t\gt0`$ define

```math
 J(f;c,T,t)=
 \sum_{x\text{ in }c}\min(f(x),t)
 -\frac{1}{\ell}\sum_{i\notin T\cup\{c\}}f_i .
```

For every unnormalized $`f=\exp(q)`$, with $q$ any real quadratic including a constant, we claim

```math
 J(f;c,T,t)\le M(\mathbf r)t . \qquad (4)
```

To see why this suffices, let $`Q=\sum_{j=1}^K f^{(j)}`$ be an admissible mixture with label weights included in the summands. Apply (4) with $`T=\varnothing`$ and the common cap $`t=2^{m-mn}\rho`$, the probability of each target word in $c$. Zero weights and component limits follow by continuity on this finite set. The sum of the positive terms is at least the overlap of $P$ and $Q$ on $c$ by subadditivity of clipping. The comparison terms add exactly. Thus

```math
 \rho-\epsilon-\frac{1-\rho+\epsilon}{p-1}
 \le\sum_j J(f^{(j)};c,\varnothing,t)
 \le K\,2^m\rho\, b_n^m H_s(mn).
```

This uses only the total deficit and the complement event under whole-law TV. Now $`p\rho-1-p\epsilon\ge p\gamma`$ and $`b_n=\Theta(n^{-1/2})`$, proving (3) from (4).

## Trimming and multiplication

Say $f$ passes the tests at cost $R$ if $`J(f;c,T,t)\le Rt`$ for every choice. Call $f$ balanced if every cell has at most $`1/p`$ of its total mass. A balanced weight has nonpositive test value even without clipping. Indeed at most $`1+|T|`$ cells are absent from the comparison, leaving at least $`\ell/p`$ of the total there.

We can leave $f$ balanced by removing atom fractions $`\alpha_x\in[0,1]`$ supported in at most $`p-1`$ cells, with

```math
 \sum_{x\text{ in }i}\alpha_x\le R\quad\text{in each cell }i . \qquad (5)
```

Start with $`S=\varnothing`$ and set $`u=\sum_{i\notin S} f_i/(p-|S|)`$. If any unselected cell has mass above $u$, add it to $S$ and recompute. Each such step strictly decreases $u$. When $`|S|=p-1`$ no step is possible. At termination trim each selected cell to $u$, leaving total $`pu`$, possibly zero. In each selected cell $c$ remove the largest atoms first and part of the last if necessary. At the size $t$ of that last removed atom, the clipped mass in $c$ minus $u$ equals $t$ times the sum of its removed fractions. This follows atom by atom, including ties. Taking $`T=S\setminus\{c\}`$ gives comparison term $u$ and proves (5).

Suppose $f,g$ on disjoint sites pass at costs $R$ and $V$ respectively. Their product on word pairs, with cells added in $G$, passes at cost

```math
 h R V. \qquad (6)
```

Write $`f=f^{(0)}+f^{(1)}`$ for the balanced remainder and the fractions removed, and similarly for $g$ with removed fractions $`\beta_y`$. Then $`f^{(0)}g+f^{(1)}g^{(0)}`$ is balanced by fixing one word and translating the other cells. For product weight $`w=f(x)g(y)`$ use

```math
 \min(w,t)\le(1-\alpha_x\beta_y) w+\alpha_x\beta_y\min(w,t).
```

The first part with its corresponding full negative terms contributes at most zero. For the second, a possible match consists of removed cells $i$ and $`c+i`$. Write their removed masses as $`a_i,b_i`$. Its positive contribution $`w_i`$ is at most $`a_i b_i`$ and by (5) at most $`L=R Vt`$. There are at most $`p-1`$ matches. With $`D=\{0\}\cup(c+T)`$, the remaining comparison mass includes every product $`a_i b_j`$ for $`i+j\notin D`$. If their sum is $C$, [inequality (2)](matched.md#unequal-masses-and-fractional-contributions) gives

```math
 \sum_i w_i-\frac{C}{\ell}\le h L-\frac{C}{2\ell}\le h L.
```

This proves (6), including repeated differences and arbitrary unequal weights.

## Closing the recurrence

Let $`R(\mathbf r)`$ be the supremum of $`J(f;c,T,t)/t`$ over all exponential quadratics and test parameters. This is nonnegative by scaling toward zero and finite by the largest cell cardinality. For $`N\gt0`$,

```math
 R(\mathbf r)^2\le h
 \sum_{E\text{ even in each block}}
 R(\mathbf d)R(\mathbf r-\mathbf d),\qquad d_i=|E\cap\text{block }i| . \qquad (7)
```

To prove this fix a positive test, with clipped mass $a$ in $c$ and total comparison mass $b$. If a comparison cell has mass greater than $`b/\ell`$, add it to $T$. This strictly reduces the comparison average and increases the test value. The step is impossible at $`\ell=1`$. Use the resulting $`T,b,\ell`$ for all pairs below. The comparison cell masses are now at most $`b/\ell`$, so

```math
 (a-b/\ell)^2\le a^2-(b/\ell)^2
 \le a^2-\frac1\ell\sum_{i\notin T\cup\{c\}} f_i^2 .
```

Expand in ordered word pairs from the same cell. Their disagreement set $E$ is even within each block. Each word $x$ and such $E$ gives one pair $`(x,x^E)`$ by flipping $E$. The two clipped weights multiply to at most the product clipped at $`t^2`$. Thus the right side is at most the sum over $E$ of tests with cap $`t^2`$ on

```math
 f(x)f(x^E)=\exp(q(x)+q(x^E)).
```

At each fixed $E$ all interactions between $E$ and its complement cancel, leaving two exponential quadratics on the two parts. This algebra holds for arbitrary signs and magnitudes of the couplings. Apply (6), divide by $`t^2`$ and take the supremum to obtain (7). No second sample is provided to the representation.

The [central subset identity](../cr-two-marks/product.md#counting-the-cuts-and-closing-the-induction) at `6c8cbb8285bd7143e23ab6545c28192e712507d1` is

```math
 \sum_{E\text{ even in each block}} B(\mathbf d) B(\mathbf r-\mathbf d)= B(\mathbf r)^2 .
```

In each block count ordered pairs of central subsets by their symmetric difference. Choose half of the difference for the first subset and a common central subset of the remaining sites. Multiply the counts over blocks.

For $`N\ge5`$ and $`0\le j\le N`$,

```math
 h H_s(j) H_s(N-j)\le H_s(N)^2 . \qquad (8)
```

Indeed for $`s=2`$, put $`u=H_2(j)`$ and $`v=H_2(N-j)`$. For positive part sizes $`2uv\le u^2+v^2\le N-1`$. For an empty part $`2uv=2\sqrt{N-1}\le N-1`$. Raise this inequality to the integer power $`s-1`$. For $`s=1`$ the bound is an identity for **every** $N$.

Induct on $N$. At $`N=0`$ the claim is immediate. For $`s\ge2`$ and $`1\le N\le4`$ use the largest cell size. Each nonempty block contributes $`2^{r_i-1}`$, equal to $`B_{r_i}`$ through size two. At most one block has size three or four, with ratio $`4/3\le H_s(N)`$ in those cases.

In all remaining cases (8) holds. Suppose $`\lambda=R(\mathbf r)/M(\mathbf r)\gt1`$. Each product in (7) is at most $`\lambda M(\mathbf d)M(\mathbf r-\mathbf d)`$. Proper nonempty cuts have both factors smaller in total size. For the empty and possible full cut exactly one factor has the original size. Thus (7), (8) and the central identity give

```math
 \lambda^2 M(\mathbf r)^2\le \lambda H_s(N)^2 B(\mathbf r)^2=\lambda M(\mathbf r)^2 .
```

This contradiction proves (4), hence (3). The argument covers arbitrary block lengths in (4), even when some parity vectors are unattainable.

## Affine controls and sharpness

Take the uniform law on the cells of an affine subspace of $G$ of dimension $d$ and uniform words inside those cells. Its density relative to fair signs is $`2^{m-d}`$ on its support. Write $`r=m-d`$. Use $r$ independent parity equations defining the subspace. For each equation take the integer count of negative signs in the participating blocks. The counts may overlap. Their parities decide membership.

The [overlap construction](../../reports/2026-12-26-060558-overlap.md#achievability-with-a-common-list) at `2198493fab89bbff9470f241f13eb6dc98616256` gives $`O_{m,\epsilon}(n^{r/2})`$ labels. Indeed under fair signs each count has variance at most $`mn/4`$. Retain tuples within $`A\sqrt n`$ of each fair mean, where $A$ makes $`2^r r m/(4A^2)\le\epsilon/2`$. Chebyshev and a union bound give that truncation price. Use one label per realized retained tuple, with weights proportional to target tuple probabilities. A negative penalty of strength $`mn\ln 2+\ln(2/\epsilon)`$ on the sum of squared count deviations from the tuple is a visible quadratic. Since every outside word incurs at least one unit of deviation squared, the normalized law is within $`\epsilon/2`$ of uniform on the tuple. This handles finite coefficients too.

* For $`d=s-1`$, the largest mass is $`2^{1-s}`$. For $`0\lt\epsilon\lt2^{-s}`$ the lower and upper powers agree. This also rules out any universally larger power at this threshold.
* For $`d=s`$, the largest mass is exactly $`2^{-s}`$ and the construction saves a factor of order $`\sqrt n`$ compared with (3). Hence a bare non-strict cell threshold with no error margin cannot give (3).
* The same upper bound holds for any fixed convex combination of the indicated subspace laws at a given dimension. Flatten all subspace and tuple labels into one list. Convexity keeps the same TV budget.

## Six half tilts

Take $`m=6`$, $`s=3`$ and $`\epsilon=1/100`$. Give the target density $`\prod_{i=1}^6(1+X_i/2)`$ relative to fair signs, where $`X_i`$ is block $i$'s sign product. The all-positive cell has mass $`729/4096\gt 1/8+1/100`$. Then

```math
 \frac{163}{37800\,b_n^6(6n-1)}\le K_{\min}\le64(200\sqrt n+1)^4 . \qquad (9)
```

The lower bound is (3). For the upper bound use the supervisor's [three-block construction](../../reports/2026-12-26-060558-three.md#use-two-parity-cells-per-group) at `2074e0753552c4a63dc9e6a80fa44363ed196a09` twice, each at TV $`1/200`$. In each triple list the eight cells in binary order with $`3^{3-j}`$ copies for a cell having $j$ negative parities. Pair the first 32 positions with the next 32 in order. The largest multiplicity is 27. This yields eight distinct unordered pairs, weighted by multiplicity divided by 32. Within each pair the two cells are equally likely.

A pair is determined by two count parities. Choose a block where its cells differ. For each of the other two blocks add the chosen block to its count if that other parity also differs. Prescribe the two resulting parities according to the first cell. The chosen parity then distinguishes exactly the two solutions. Each count uses at most $`2n`$ signs. The pair density is four relative to fair signs. With window $`100\sqrt n`$ the lost mass is at most $`4\cdot2/20000`$. Strength $`3n\ln 2+\ln 400`$ costs at most another $`1/400`$. The total is below $`1/200`$ per triple.

Use the product label probabilities in a single global list. The sum of the two component scores is a visible quadratic, the two lengths multiply and TV is subadditive on products. This proves (9) and fixed address cost $`2\log_2 n+O(1)`$ bits. Independence is used to construct an upper bound only.
