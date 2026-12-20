# Independent check of exact edge caps

CHECK · `i20-check-cappedgraph` · 20 December 2026 · start `09c1a6897`. I confirm [MIX](i20-mix-cappedgraph.md) `9c90ecaac`, reusing the [uncapped extraction](i20-check-completion.md) `cf6ba9129` and [strength review](i20-check-strength.md) `757dd72ae`. Prior exposure included the complete graph feature threshold. Before reading I flagged price loss at exceptional vertices, normalization inflating tiny coefficients, and loss of exact cancellations on nonedges. I use both coordinates at the terminal step and give an adverse sequence of actual components.

## Claim and inputs

Fix a positive dependent pair of signs with $`\log p(x,y)=c+hx+ky+Jxy`$. Write $`j=|J|\gt0`$, $`\sigma=\mathrm{sign}(J)`$, $`P=p^{\otimes n}`$. Each label chooses arbitrary unary fields and cross-pair quadratic terms on a common prescribed graph. No internal interaction is allowed. All four distinct combined coefficients at pair edge $`ik`$ are bounded by its absolute cap $`a_{ik}`$, zero for nonedges. No other hidden variables are allowed.

At fixed whole-word TV tolerance strictly between zero and one, subexponential count is equivalent to the existence of real unit Gram matrices $G$ with

```math
|G_{ik}|\le a_{ik}/j\quad(i\ne k),\qquad \log\det(I+G)=o(n).
```

The intermediate necessity hypothesis is just one component of affinity $`\exp(-o(n))`$ to $P$, by the square-root mixture bound and overlap. Limits are covered by positive approximation at each size within a fixed factor of the affinity. Conversely the [verified Gaussian construction](i20-check-gram.md) uses cross score $`-jG_{ik}(x_i+\sigma y_i)(x_k+\sigma y_k)`$ with every coefficient legal. Its finite discretization changes only fields and weights and gives vanishing uniform relative error.

For a positive matrix write $`e(G)=\mathrm{tr}(G(I+G)^{-1})`$. It is additive on direct sums. At trace $n$, sublinear $e$ implies sublinear log determinant by splitting at eigenvalue one, using concavity above one and bounding the small trace by $`2e`$. The reverse follows termwise.

## Tracking large scales

Use [the earlier proof](i20-mix-gram-full.md) at `942dfa98f` through (7) with bottom scale $`B\ge4j`$. Increasing that fixed scale only reduces the term inversely proportional to it. Restricting to a section by fixing exterior pairs leaves every surviving cross coefficient unchanged. Random comparisons during extraction test scores and do not define any new component.

For a group of size $m$ selected at scale $`\tau\ge B`$ take the expensive sign in each pair. The positive certificate there has diagonal $`h_i+\delta\tau\ge\tau/4`$, with off-diagonal a negated original coefficient. The congruence normalizing the entire matrix divides the off-diagonal by at least $`\tau/4\ge j`$. The rank decomposition is used only to bound cost. Before normalization the trace after the first $r$ modes is at most $`\delta\tau m+\tau r`$ by compressing to the kernel of the restricted rank part as in `cf6ba9129`. Diagonal congruence multiplies this tail upper bound by at most $`4/\tau`$ since the head rank cannot increase. Thus $`e\le5r+4\delta m`$ as required. Keeping the head alone could create edges.

At fixed accuracy choose the parameters of (7) in their original order, making $B$ large also for the cap. The terminal upper spectral bound stays fixed as size grows. At a linear-sized terminal restriction choose a fresh section of the original component of at least the original affinity by geometric averaging on the exterior. This preserves each entry cap. Sublinear terminal sets can be paid for by identity directions. This dichotomy is valid by passing to subsequences of the terminal size fraction.

## A different terminal compression

The bounded upper spectrum result `cf52d0f8f` gives, after conditioning away a sublinear number of pairs and relabeling the size $m$,

```math
\Delta-A'=H-W,\quad H\succeq0,\quad \mathrm{rank}(H)=o(m),\quad \|W\|_*=o(m),\quad W\preceq C I .
```

Here $`A'`$ contains the quadratic coefficients of the section log likelihood ratio, with $`-J`$ on each within-pair entry. $`\Delta`$ is the scalar diagonal of $H$, $W$ has scalar diagonal zero, $C$ is fixed positive, and the star denotes nuclear norm. For $`w_i=\sigma W_{i1,i2}`$, testing against a signed swap gives $`2\sum_i|w_i|\le\|W\|_*`$. If $`h_1,h_2`$ are the two local diagonal prices, positivity gives

```math
h_1+h_2\ge2(j+w_i).
```

This confirms the pin's choice of larger diagonal, requiring an added amount at most $`|w_i|`$ to reach $j$. An alternative uses the matrix $R$ of disjoint rows $`(1,\sigma)/2`$. In $`D=R(\Delta-A')R^\top`$ each off-diagonal is the signed average of four negated actual coefficients and is bounded in magnitude by $`a_{ik}`$. In particular this compression never amplifies even a skew cross block. Its diagonal and repair are

```math
d_i=(h_1+h_2+2j)/4,\qquad u_i=(j-d_i)_+,\qquad u_i-w_i/2\le |w_i| .
```

The residual diagonal now needs care, since $`(RWR^\top)_{ii}=w_i/2`$.

Apply the [principal restriction bound](i20-check-completion.md) to the positive contraction $`R W_+ R^\top/C`$ of trace $`o(m)`$. For fixed $`0\lt\alpha\lt1/4`$, among $`N\ge\alpha m`$ remaining indices we can keep $`\lfloor\alpha N\rfloor`$ with compression norm at most $`2\alpha+o(1)`$. Uniformity follows because the initial resolvent trace at barrier two is $`N/2+o(m)`$ for every such restriction. Repeating on remaining indices gives boundedly many groups, with fewer than $`\alpha m`$ leftovers. For each group restrict the identity

```math
D+\mathrm{diag}(u)+3C\alpha I=RHR^\top+\big(\mathrm{diag}(u)+3C\alpha I-RWR^\top\big).
```

The right summands are now positive on that group. Summed ranks of the first are sublinear at fixed $`\alpha`$. Total trace of the second is at most $`3C\alpha m+\sum_i|w_i|`$. On the left every diagonal is at least $j$. Normalize the **sum** by diagonal congruence, preserving exact zeros and every individual cap divided by $j$. The residual trace grows by a factor at most $`1/j`$. Effective cost is at most rank plus residual trace by the minimum tail trace principle. Assign separate identity directions to leftovers and earlier exceptional pairs. The normalized cost per site is at most $`(1+3C/j)\alpha+o(1)`$. Now send $`\alpha`$ to zero.

The original uniform activation removes a fixed positive fraction at each iteration. At any fixed desired accuracy finitely many repetitions leave an arbitrarily small fraction of unused vertices, charged identity. Choose a fresh exterior conditioning for each remaining set. Zeros between constructed groups can only help. Taking the size limit before the accuracy limit proves the minimum normalized cost tends to zero. No positive lower bound on nonzero caps enters. A lower bound away from zero on the normalized minimum log determinant forces exponential label count by the same argument on any subsequence violating it.

## Exact cancellation on an adverse family

Take $`j=1`$, no fields and either sign $`\sigma`$. Use two cliques of $r$ sites and one isolated site. Set $`t=1/(4r^2)`$, $`h=1-t`$, $`\ell=2^{-(128+r^2)}`$, $`z_i=x_i+\sigma y_i`$. Within each clique use score $`-h z_i z_k`$ per edge. Join the cliques by two bridges, one of score $`-\ell z_i z_k`$, the other with the same coefficient matrix except the lower-left entry set to zero. Use caps equal to the actual maxima.

This is a genuine high-affinity sequence. Up to a word-independent constant the log likelihood ratio is

```math
-\frac h2(S_1^2+S_2^2)-t\sigma\sum_{i\ \mathrm{in\ cliques}}x_iy_i-\sigma x_* y_*+O(\ell),
```

where $`S_b`$ is the sum of the $`z_i`$ in clique $b$ and the star marks the isolated site. The exponent is uniformly bounded above and bounded below by a constant when both sums vanish. For even $r$, symmetry and independence make the probability of zero the collision probability of two half-sums on at most $`r+1`$ values, hence at least $`1/(r+1)`$. For odd $r$ also require one zero letter of fixed positive probability. Thus affinity is at least a constant times $`(r+1)^{-2}`$ after normalization.

An explicit algebraic decomposition uses two prototype vectors with diagonal $h$ and inner product $t$. In the Gram $H$ assign the prototype and its $`\sigma`$ multiple at each site of its clique, with zero vectors on the isolated pair. Put $`W=H-(\Delta-A')`$. This has bounded nuclear norm since the entrywise absolute sum is bounded. The two-clique cross entries of $H$ have magnitude $t$, exceeding both $`\ell`$ and zero. The full subtraction is essential. For the signed compression the ordinary clique diagonal is $`1-t/2`$, so unit normalization before repair violates even the positive bridge cap. Add $`t/2`$ and a further $`rt`$ on clique sites. The residual after subtracting the compressed $H$ has diagonal $`(r+1)t`$ and off-diagonal absolute row sum at most $`rt`$. It is positive and has bounded total trace. The isolated coordinate receives unit diagonal separately. This example tests the terminal algebra directly, without asserting that a specific spectral algorithm returns this exact decomposition.

[Python](i20-check-cappedgraph.py) checks ten signed cases, 7,360 exact zero cancellations and positive bridges down to $`2^{-2432}`$ using rational arithmetic. [Lean](i20-check-cappedgraph.lean) checks the diagonal and signed-average bounds using standard axioms. Parent Python and Lean checks replayed. The matrix and probabilistic arguments are handwritten. The [earlier unequal-degree test](i20-check-strength.md#uneven-coefficients) remains consistent with the induced-subgraph Jensen bound in the pin. No general-feature or cap-lowering conclusion.

```sh
python3.13 -B metrics/information-dec20/i20-check-cappedgraph.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-cappedgraph.lean)
```
