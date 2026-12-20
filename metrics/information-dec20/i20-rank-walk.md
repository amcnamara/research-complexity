# Compressing a hyperbolic walk with two pairs of modular shifts

RANK · `i20-rank-walk` · 20 December 2026 · [stationary rank-two witness](i20-rank-two.md) at `ab4509a7a`

**Result.** For this 13-letter process, a homogeneous complex quantum generator of dimension $`O(\sqrt{\log(N/\varepsilon)+1})`$ achieves total variation at most $`\varepsilon`$ on the first $N$ letters, for $`N\ge1`$ and $`0\lt\varepsilon\lt1`$. We count all classical labels. The generator has its own initial state, uses fresh randomness and has no free external memory, old-output access or shared seed.

This improves the direct logarithmic walk truncation. The [general fixed-TV lower bound](i20-rank-two.md#one-window-rules-out-all-competing-instruments-of-the-given-size) remains $`\Omega(\sqrt{\log\log N})`$. For a different comparison, exact agreement up to length $m$ with homogeneous instruments whose two specified walk shifts each have a single Kraus matrix, the order $`\sqrt m`$ is sharp.

## Runs of the process

Use the [parent letter definitions](i20-rank-two.md#positive-end-factors-with-a-gap-between-them) with scale $`1/64`$. Within a run use the six active letters $`I_s,D_s,B_s`$, with $`s=\pm1`$. They multiply the off-diagonal sign by $s$ and change an integer exponent $k$ by $`0,1,-1`$ respectively. Their total conditional probability is

```math
p=2(1+8+1/8)/64=73/256
```

for every state. The other seven labels end the run. Use the following hidden split into fresh normalized states, always including the output trace in the weight. First work before scaling.

- Two diagonal states $`(1,0,0),(0,0,1)`$ suffice for every diagonal output. The initial $`I/2`$ uses these with equal probabilities. Active letters on them simply scale them.
- $`R_s`$ prepares $`S_s(1)/2`$ with weight equal to the incoming trace. $`P_s`$ and the completion label give diagonal outputs.
- The remaining normalized states are proportional to $`S_\sigma(t)=(t,\sigma,1/t)`$, where $`t=t_0 8^k`$, $`t_0\in\{1,4\}`$ and $`\sigma=\pm1`$. Start each run with $`k=0`$. For this unnormalized input the probe $`P_s`$ has total weight $`t+1/t+2s\sigma`$. The completion's two weights are fixed nonnegative linear combinations of $t$ and $`1/t`$.
- For $`T_s`$ on such inputs set $`a=t/4+1/t`$. Its two outputs are the normalized versions of $`S_{s\sigma}(4)`$ and $`S_{-s\sigma}(4)`$ with weights

```math
\frac{17}{8}(a+5/4),\qquad \frac{17}{8}(a-5/4).
```

Indeed $`\mathrm{tr}(S_\pm(4))=17/4`$. Both weights are nonnegative by the parent's arithmetic gap. For a diagonal input this letter gives a diagonal output. All these splits are internal. The only information passed between runs is the fresh state label.

A classical simulator may store $k$ for $`|k|\le m`$ and restart arbitrarily on overflow. Coupling until overflow gives TV at most $`N p^{m+1}`$ since some run must begin with at least $`m+1`$ active steps. This costs $`O(m)`$ states. The challenge for a smaller quantum representation is the minus branch, which takes a negative value at the unused real parameter $`t=2`$.

## Fitting the gap by modular inner products

Fix integer $`m\ge4`$ and $`t_0`$. Define

```math
g(k)=\frac{\sqrt t}{2}-\frac1{\sqrt t},\qquad
b=g(0)=\pm1/2,\qquad
g(k)^2=a-1.
```

We will construct two unit vectors $`v_k,u_k`$ with a common pair of shift updates and real inner product
$`c(k)=b/g(k)`$ for $`|k|\le m`$. This suffices because then

```math
\begin{aligned}
\|g(k)v_k-bu_k\|^2&=a-5/4,\\[0pt]
\|g(k)v_k+bu_k\|^2+3/2&=a+5/4.
\end{aligned}
```

For every integer $k$, even outside the fitted interval, both expressions are nonnegative and their sum is exactly $`2a`$ for any inner product. This conservation will prevent errors outside the interval from biasing short words.

**Two modulus pairs.** Take the smallest powers of $`2,3,5,7`$ respectively strictly above $`\sqrt{2m}`$. Pair them in order as $`(p_1,q_1),(p_2,q_2)`$. Each modulus is $`O(\sqrt m)`$ and the product of any two exceeds $`2m`$. For each pair the residues of $k$ modulo both determine $k$ uniquely on the fitted interval.

Construct a $`p_j\times q_j`$ cross Gram matrix $`C_j`$. Set entry $`(0,0)`$ to one and keep the rest of its row and column zero. For $`0\lt|k|\le m`$, call pair $j$ available if both residues are nonzero. At least one pair is available because $k$ cannot be divisible by two moduli. If $l$ pairs are available, put $`2c(k)/l`$ in the corresponding residue entry of each available matrix. All other entries stay zero. A doubled entry requires $`|k|\ge3`$.

For $`k\ge1`$, $`t\ge8`$ gives $`g(k)\ge3\sqrt t/8`$. For $`k\le-1`$, $`t\le1/2`$ gives $`-g(k)\ge3/(4\sqrt t)`$. Thus $`|c(k)|\le(4/3)8^{-|k|/2}`$ off zero. The squared Frobenius norm after deleting row and column zero is at most

```math
2\cdot\frac{16}{9}\left(\frac17+\frac{3}{64\cdot7}\right)\lt1.
```

The full matrix therefore has operator norm one. The block matrix with identity diagonal blocks and off-diagonal blocks $`C_j,C_j^{\mathsf T}`$ is PSD. Factor it as a Gram matrix of two orthonormal lists $`V_{j,i},U_{j,l}`$. Use orthogonal spaces for the two pairs. Take $`v_k`$ to be the sum of the two indicated $V$ vectors divided by $`\sqrt2`$, using indices $`k\bmod p_j`$, and define $`u_k`$ similarly from the $U$ vectors modulo $`q_j`$. The average of the two assigned entries is exactly $`c(k)`$ in the required range. The two lists are used for terminal evaluation. Internal updates on each list use separate cyclic index spaces.

## One instrument for both directions

For each of the four labels $`(t_0,\sigma)`$ allocate an orthogonal sector with three coordinate groups. Write $`e_k`$ for the direct sum of the two standard basis vectors indexed modulo $`p_1,p_2`$, divided by $`\sqrt2`$. Define $`f_k`$ analogously modulo $`q_1,q_2`$. The internal vector corresponding to the unnormalized parent state $`S_\sigma(t)`$ is

```math
\psi_k=(\sqrt t\,e_k,\ t^{-1/2}e_k,\ f_k).
```

There are also two scalar diagonal sectors. Before normalization use one linear update per active letter. Move the sign sector by $s$. For displacement $`j=0,\pm1`$, shift all modular indices by $j$, multiply the three groups respectively by $`8^{j/2},8^{-j/2},1`$, and include a common amplitude $`1/8`$. On the two diagonal sectors use the corresponding first and second scalar multipliers including $`1/8`$. Use the direct sum with sign permutation as a **single** Kraus matrix $`A_l`$ for each active label $l$. In particular the forward and backward shifts compose correctly even after arbitrarily many changes of direction.

Terminal weights are positive quadratic forms on each sector. The first two squared norms give $t$ and $`1/t`$, and their signed sum of vectors squared gives the probe value. For the two branches of $`T_s`$, apply the list isometries $`e_k\mapsto v_k`$ and $`f_k\mapsto u_k`$ in a terminal linear combination. Half the first group minus the second maps to $`g(k)v_k`$. Add or subtract the image of $b$ times the last group. Use the two squared norms above, with $`3/2`$ times the last squared norm added on the plus branch. Include the weight factor $`17/8`$. Diagonal sectors use their direct scalar rules. Every terminal effect includes $`1/64`$. Each terminal branch specifies the label of the following start state.

**Normalization on the whole space.** Let $H$ sum the terminal effects. It is positive definite. The reset weights control the first two groups and the diagonal sectors, while the added $`3/2`$ controls the third group. Define

```math
\mathcal A(G)=\sum_l A_l^* G A_l,\qquad
G=\sum_{r\ge0}\mathcal A^r(H).
```

The sum defining $`\mathcal A`$ is over active letters only. We have $`\mathcal A(I)\preceq pI`$ by the multipliers, so the series converges and $`G=H+\mathcal A(G)`$ can be solved by finite linear algebra.


For any encoded vector, the total terminal weight is $`(1-p)`$ times the trace of the corresponding parent state, by conservation even after modular wraparound. Across all active continuations of length $r$, the parent traces sum to $`p^r`$ times that original trace. It follows by summing the series that $`\psi_k^*G\psi_k=t+1/t`$. On either unit diagonal vector the corresponding value is one.

Use normalized encodings $`G^{1/2}\psi_k/\sqrt{t+1/t}`$ and the corresponding transformed diagonal vectors. Conjugate active Kraus matrices to $`G^{1/2}A_lG^{-1/2}`$. Transform each terminal effect $E$ to $`G^{-1/2}EG^{-1/2}`$ and prepare its prescribed normalized next state. Measuring a positive effect then preparing a fixed state is CP. All branches jointly preserve trace by the equation for $G$. Start with the equal mixture of the two normalized diagonal encodings. Only the original visible letter is reported, with all corresponding hidden operations summed.

This proves exact conditional probabilities for all active steps and for all terminal splits while $`|k|\le m`$. Coupling through successive runs gives TV error at most $`N p^{m+1}`$ with no requirement to observe any hidden split. In particular the visible law is exact through length $m$. The complete dimension is at most

```math
2+4\big(2(p_1+p_2)+q_1+q_2\big).
```

No exponent or length counter is needed. Take $`m=\max\{4,\lceil\log(N/\varepsilon)/\log(1/p)\rceil\}`$.

## Scope of the comparison with regular polygons

[Fawzi, Saunderson and Parrilo, v1, 15 September 2014, Theorems 2–3](https://arxiv.org/pdf/1409.4379v1#page=5) ([published](https://doi.org/10.1287/moor.2016.0813)) use a sparse trigonometric sum of squares on the vertices of a regular polygon with a power-of-two vertex count. The identity is modulo that finite orbit. The walk here has nonperiodic multipliers $`8^{\pm1/2}`$ as well as shifts. We used cyclic shifts only for the cross term. The following argument limits the direct transfer of a logarithmic-size orbit construction with exact shifts.

**Restricted lower bound.** Suppose one homogeneous instrument of dimension $d$ matches every prefix through length $m$ exactly. Assume $`D_+`$ and $`B_+`$ each use a single Kraus matrix. Then $`m\lt 2d^2+7`$. No such restriction is made for the other letters. The construction above obeys these hypotheses.

Take the probabilities for $`R_+D_+^k T_+ B_+^l P_-`$, removing the common probability scale $`64^{-(k+l+3)}`$. The target values are

```math
f(k,l)=\frac12\langle E_-(8^l),T_+(S_+(8^k))\rangle,
```

where $`T_+`$ is unscaled. They are linear combinations of $`1,8^k,8^{-k}`$ in the first variable, and likewise in the second. For a generator, powers of the corresponding scaled superoperators give a linear recurrence of order at most $`d^2`$ separately in each variable by Cayley–Hamilton. The difference therefore obeys recurrences of order at most $`d^2+3`$ with common coefficients in each direction (multiply annihilators). If $`m\ge2d^2+7`$, we have equality on $`0\le k,l\le d^2+2`$. Extend first in $k$ then in $l$ to get equality on all nonnegative integer pairs.

The generator values are sums of squared absolute values of amplitudes, by expanding the initial mixture, other Kraus labels and final trace. Each amplitude uses the powers of just two fixed matrices, the single Kraus matrices of the two shifts with scaling included. By Jordan form, once both indices exceed $d$, every amplitude is a finite sum of terms

```math
P(k,l)\alpha^k\beta^l,\qquad \alpha,\beta\ne0
```

with polynomial $P$. These expressions have unique coefficients after grouping equal base pairs. In one variable the shift minus a base annihilates its polynomial times that exponential after sufficiently many applications. On every other base it preserves polynomial degree with nonzero leading multiplier. This isolates each base, and applying the argument successively proves bivariate uniqueness on any integer tail.

Consequently equality on the integer tail is a formal identity after grouping bases. Substitute $`P(x,y)|\alpha|^x|\beta|^y`$ for each term, with arbitrary real $x,y$. This substitution respects sums, products and complex conjugation because absolute value is multiplicative. The generator side remains a sum of squared moduli. The target bases are positive so it becomes $`f(x,y)`$. But $`f(1/3,2/3)=-1/4`$ by the [missing-parameter pairing](i20-rank-two.md#positive-end-factors-with-a-gap-between-them). This contradiction proves the restricted bound. The argument requires exact recurrence agreement and one Kraus matrix per shift. It supplies no matching lower bound at fixed nonzero error.

## Checks

[Lean](i20-rank-walk.lean) verifies conservation, the exact split from its overlap identity, and the numerical Gram budget (`RankWalk.conserve`, `exactSplit`, `gramBudget` with `propext`, `Classical.choice` and `Quot.sound`). The [exact controls](i20-rank-walk.py) test 5,764 signed splits in range, 22,684 totals including wraparound and 124 cross Gram bounds in rational quadratic arithmetic. General normalization, tail control and the restricted lower bound remain handwritten. Independent review and priority are open. Reproduce with the [pinned environment](i20-rank.md#comparison-and-verification).

```sh
python3.13 -B metrics/information-dec20/i20-rank-walk.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-walk.lean)
```
