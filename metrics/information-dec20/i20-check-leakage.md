# Correcting forbidden entries by strictly positive fields

CHECK · `i20-check-leakage` · 20 December 2026 · start `7e8ec961b`. I confirm [SYNTH (1)](i20-synth-leakage.md) `592e3f24a`. Prior exposure included my reviews of the Gaussian, capped and six-letter arguments. I flagged negative cycle terms, centering at biased inputs, premature normalization and use of a signed norm in an absolute estimate. The proof below uses an elementary partition and realizes the sign correction by finite positive unary fields directly.

## Setting and conclusion

At each vertex use a fixed strictly positive sign-pair law with log mass $`\mathrm{const}+hx+ky+Jxy`$, $`J\ne0`$. The target $P$ is the independent product. One label selects a positive law allowing arbitrary linear fields and only pair interactions between different vertices joined by the prescribed graph. Label weights and sampling randomness are free. Let $G$ be a real unit Gram matrix, $D$ its restriction to distinct nonadjacent entries with all other entries zero, $`L=\ln\det(I+G)`$ and $`A\ge\||D|\|_{\rm op}`$ where absolute values are entrywise. At whole-word TV $`0\lt\eta\lt1`$ a legal mixture exists with

```math
\ln M\le O_{p,A}(1+L+\|D\|_F^2)+2\ln(1/\eta).
```

Thus logarithmic determinant and logarithmic **squared** Frobenius norm suffice for polynomial count at inverse-polynomial error if $A$ is bounded. This is an existence bound. All cross coefficients on forbidden entries are exactly zero in every component.

## Partition with positive weights

Put $`B=|D|`$, $`b=4\sqrt{|J|}`$. For $`A\gt0`$, $`z=(I-B/(2A))^{-1}\mathbf1`$ is positive by its geometric series and satisfies $`Bz\le2Az`$. Among all colorings with $r$ colors minimize the sum of $`B_{ij}z_i z_j`$ on monochromatic unordered pairs. Recoloring a vertex cannot improve its incident sum, so this sum is at most its average over colors. Thus the matrix $`B'`$ retaining only same-color entries satisfies $`B'z\le(2A/r)z`$. Its operator norm is at most $`2A/r`$, by the row sums after diagonal similarity or by summing

```math
2|v_i||v_j|\le(z_j/z_i)v_i^2+(z_i/z_j)v_j^2.
```

Replace $G$ by the direct sum of its principal color blocks, which preserves unit diagonal, decreases squared leakage and costs at most $`rL`$ in log determinant by eigenvalue interlacing. Take $r$ large enough in terms of $`A,b`$ that with the new $D$,

```math
W=16b^2|D|,\qquad \|W\|_{\rm op}\le1/8.
```

Zero leakage needs no partition. Below $L$ refers to the new Gram. This argument avoids any external paving result.

## An inverse expansion including odd cycles

Put $`s_i=\sqrt{|J|}(x_i+\mathrm{sign}(J)y_i)`$, $`u_i=s_i-\mathbb E_P s_i`$. These are independent centered variables $`u_i`$ of magnitude at most $b$. For a set $S$ of vertices use independent fair signs $`\sigma_i`$ and let

```math
Q_{\sigma,S}=\sum_{i\lt j\ \mathrm{in}\ S}D_{ij}u_i u_j\sigma_i\sigma_j,\qquad Z_S=\mathbb E_\sigma e^{Q_{\sigma,S}} .
```

Write $Q_\sigma$ for the full exponent. Here and below each expansion is an identity of functions of the visible word. Expand each edge with $`a=D_{ij}u_i u_j`$ by

```math
e^{a\sigma_i\sigma_j}=1+(\cosh a-1)+\sigma_i\sigma_j\sinh a .
```

Choose zero, two or one copies of the edge respectively. Sign averaging keeps exactly even degrees. The odd-length cycles survive, and their signed weights matter. Each choice has a unique decomposition into vertex-disjoint connected nonempty parts. Call a part $H$, its support $U$ and its product weight $`f_H`$. The expansion here is finite. On $`|a|\le1`$, $`|\sinh a|\le2|a|`$ and $`\cosh a-1\le a^2`$ by the series. A part with $k$ copies satisfies $`|U|\le k`$ and has an Euler tour from any vertex in it. Choose one tour for each part containing $i$. The walk identifies the edge multiplicities, so these choices are injective. Hence

```math
\sum_{H:\ i\in U}8^{|U|}\|f_H\|_\infty\le d_i:=\sum_{k\ge2}(W^k)_{ii}\le1/56,\qquad \sum_i d_i\le\tfrac87\|W\|_F^2.
```

Indeed the factors of eight fit one per edge copy and the power sums follow from the norm bound. The same walk bound with **no** support multiplier holds when the exponent is quadrupled, since $`|4a|\le1`$ and each copy costs at most $`8b^2|D_{ij}|`$. Dropping disjointness after taking absolute values, the sum over collections is at most the exponential of the sum over parts. Thus $`\mathbb E_\sigma e^{4Q_\sigma}\le\exp(\sum_i d_i)`$.

For an expansion into terms $g$ supported on sets $U$ sum the costs $`4^{|U|}\|g\|_\infty`$. This dominates absolute uniform convergence and is submultiplicative by using unions of supports. Set $`F_{S,i}=Z_{S\setminus\{i\}}/Z_S`$. The part containing $i$ is either absent or unique, giving

```math
F_{S,i}^{-1}=1+\sum_{H:\ i\in U\subseteq S}f_H\frac{Z_{S\setminus U}}{Z_{S\setminus\{i\}}}.
```

For singletons $`F_{S,i}=1`$. Inductively the inner ratio telescopes into $`|U|-1`$ smaller deletion ratios, each costing at most two. The sum after one costs at most $`d_i`$ by the walk estimate. Expanding the reciprocal geometrically therefore writes $`F_{S,i}=1+\sum_j g_j`$ with total nonconstant expansion cost at most $`d_i/(1-d_i)\le2d_i`$. A term's designated support can retain unused indices. All terms after one may be assigned nonempty supports. This justifies the infinite inverse even for frustrated signs and overlapping products of parts.

## Exact positive correction

For each nonzero term put $`p_j=\|g_j\|_\infty`$, $`h_j=2|U_j|`$ bits and $`k_j=2^{h_j}`$. Use a symmetric stochastic matrix $`L_j`$ independently flipping each of the bits with probability $`1/(8h_j)`$. Its inverse has absolute row sum $`(1-1/(4h_j))^{-h_j}\le4/3`$ by the two-by-two inverse, tensor multiplication and Bernoulli's inequality. Thus $`v_j=L_j^{-1}g_j`$ has norm at most $`4p_j/3`$.

Choose term $j$ with probability $`2p_j`$, valid since their sum is at most $`4d_i`$. Otherwise output one. If selected, choose an assignment $a$ uniformly on its support and output the function

```math
k_j\left(1+\frac{v_j(a)}{2p_j}\right)L_j(w_{U_j},a).
```

Every such function is a **strictly positive** multiple of a product of single-sign factors. Its conditional mean is $`1+g_j(w_{U_j})/(2p_j)`$ and second moment at most $`4k_j`$ by summing squared stochastic entries. Including the constant choice gives mean exactly $`F_{S,i}`$ and second moment at most $`1+8\sum_j k_jp_j\le1+16d_i`$. This replaces the hard assignment limit of the pin. Independently multiply one draw for each step of a full deletion order to get $`H_0`$ with

```math
\mathbb E H_0=1/Z_{[n]},\qquad \mathbb E H_0^2\le\exp(16\sum_i d_i).
```

Every draw is a finite product even though the sampling distribution may have countable support. The pin's hard version also works, with selection probabilities $`p_j`$, bounded second moment $`1+8d_i`$ and possible zero tables removed at the end.

## Gaussian fields and unnormalized sampling

Let $`G=C^\top C`$, $`v_i=\sigma_i u_i`$, $`c=\max(1,4b^2)`$. Use the density $`\phi_v`$ of a standard Gaussian shifted by $`Cv`$ and the proposal $`q=N(0,I+cCC^\top)`$ in the row dimension of $C$. For independent correction, signs and proposal draw $z$, the multiplier

```math
U=H_0 e^{Q_\sigma}\phi_v(z)/q(z)
```

has pointwise mean one, by integration first in $z$. In the log of $`PU`$, the term $`-v^\top Gv/2`$ cancels the internal interaction because $`s_i^2/2=|J|+Jx_i y_i`$. Centering changes only constants and unary terms here. Every forbidden cross term cancels against $`Q_\sigma`$. The positive correction adds only unary fields. Thus this table has legal score before any normalization.

Put $`K=G(I+2cG)^{-1}`$. Integrating the squared density ratio under the proposal yields the product of factors $`(1+a)e^{t^2/(1+2a)}/\sqrt{1+2a}`$ over singular directions with variance increment $a$ and mean shift $t$, by completing the square. Zero singular directions give one. The product is at most $`\exp(cL+v^\top Kv)`$ by $`1+c\lambda\le(1+\lambda)^c`$.

For each fixed sign pattern, bounded centering gives $`\mathbb E_P e^{w^\top v}\le e^{b^2\|w\|^2/2}`$ by convexity on the symmetric interval followed by $`\cosh t\le e^{t^2/2}`$. Integrate with $`w=2K^{1/2}g`$ for a standard Gaussian $g$. The resulting bound on $`\mathbb E_P e^{2v^\top Kv}`$ is $`\det(I-4b^2K)^{-1/2}\le e^{4b^2L}`$ since $`4b^2K\preceq I/2`$ and $`\mathrm{tr}(K)\le L`$. Cauchy–Schwarz on signs and words now gives

```math
\mathbb E_{P,H_0,\sigma,z}U^2\le\exp\left((c+2b^2)L+\tfrac{33}{2}\sum_i d_i\right)=V .
```

The pin's smaller constant $`17/2`$ follows with its hard factors. Neither proof requires small second moment uniformly over words.

Average $M$ independent unnormalized tables $`PU`$. The mean absolute sum error is at most $`\sqrt{V/M}`$ by variance and Jensen under $P$. Choose $`M=\lceil4V/\eta^2\rceil`$. For a realization with error at most $`\eta/2`$, total mass is within that error of one. Normalizing once costs at most as much again in absolute sum. Equivalently, mix the individual normalized laws **in proportion to their original masses**. The TV bound and displayed log count follow. Uniform weighting after normalizing each sample would lack this argument.

## Controls and scope

- [Exact support](i20-synth-gram.md) `3230bd9e5` needs no sign correction. Its earlier uniform relative guarantee at sublinear log count differs from the target-averaged TV estimate here.
- In [the rank-two deletion example](i20-synth-proportional.md) `395787241` deleting just one pair of off-diagonal rectangles costs bounded squared leakage, yet creates a negative quadratic form of order $n$ on a sign vector, forcing linear diagonal repair. Its nonedge graph is bipartite, so two color blocks also remove the entries directly. It tests that particular repair.
- To distinguish the norms, take $m$ a power of two comparable to $`\log n`$. Use one standard and one normalized Hadamard basis in the same dimension $m$, plus $`n-2m`$ copies of a new orthogonal unit vector. Forbid only edges between bases. Then $`\|D\|_{\rm op}=1`$, $`\|D\|_F^2=2m`$, and $`L=m\ln3+\ln(1+n-2m)`$, but $`\||D|\|_{\rm op}=\sqrt m`$. This violates the absolute premise while admitting a two-color remedy. No necessity follows.
- A biased input can have nonzero mean $s_i$. Across two halves with uniform leakage $`n^{-5/4}`$, the omitted uncentered cross score has fluctuations of order $`n^{1/4}`$ under $P$. Its log normalizer exceeds its mean by order at least $`\sqrt n`$ by conditioning on one half and applying the scalar log moment expansion at zero to the other. Thus the normalized uncentered likelihood tends to zero in probability. The centered calculation above pays for the finite corrections even at inverse-polynomial error.

[Python](i20-check-leakage.py) tests every induced set of a five-cycle with negative cycle weight, 340 exact positive smoothing rows, and numerically checks biased scores of both interaction signs at 30,000 forbidden pairs on three dense classes. [Lean](i20-check-leakage.lean) verifies the weighted quadratic inequality and the selected-field positivity and moment bound at trust zero using standard axioms. The parent checks passed. The partition, expansions, Gaussian integral and sampling argument are hand proofs. No rigidity result is claimed.

```sh
python3.13 -B metrics/information-dec20/i20-check-leakage.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-leakage.lean)
```
