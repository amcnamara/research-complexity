# One common choice of lifts for the whole fractional block

**Signed circuits · author result.** Start with **any** exact support graph of the complete McCormick body $`B_b`$ on $b$ bits from [the cut comparison](cuts.md). With $`O(b^2)`$ additional binary maxima one can choose an actual incident continuation from price zero to **each** vertex and a single linear section of the raw gradient map with the following guarantees.

* All differences between true binary vertices have zero correction simultaneously.
* All differences between arbitrary vertices, including fractional ones, use a single correction space of dimension at most $b$. This is one rank bound on the concatenation of all the differences.
* For $`b\ge4`$ zero correction on the entire vertex set is impossible in **every** graph, regardless of budget.

The size overhead is within a constant factor of minimum even if the starting graph is minimum. Indeed the dimension $`d=b+\binom b2`$ already requires at least $d$ gates by the raw map argument in [the strict count](cuts.md#a-compulsory-subproblem). The result is about one simultaneous choice of real executions realizing every vertex. It need not control all the different executions that can give the same vertex. The scalar support, hence the set of incident gradients, remains unchanged.

## 1. Sign coordinates and vertex certificates

For singles $`x_i`$ and pairs $`z_{ij}`$ put

```math
t_i=2x_i-1,\qquad C_{ij}=1-2x_i-2x_j+4z_{ij}.
```

This invertible affine change only uses affine operations on prices and the output. We can translate the section back by the inverse linear map on differences. In these coordinates the inequalities become

```math
|t_i|\le1,\qquad |t_i+t_j|-1\le C_{ij}\le 1-|t_i-t_j|.                  \qquad (1)
```

The following vertex criterion specializes [Lindgren, Dimakis and Klivans, ICML 2017, Theorem 5](https://proceedings.mlr.press/v70/lindgren17a/lindgren17a.pdf#page=5), [preprint Theorem 6](https://arxiv.org/pdf/1703.02689#page=9). Their fractional subgraph criterion uses a cycle with an odd number of disagreements in every fractional component. They credit half-integrality to [Padberg, 1989](https://doi.org/10.1007/BF01589101). Here is a direct verification for the complete graph.

All vertex coordinates are in $`\{-1,0,1\}`$. Write $`H=\{i:t_i=0\}`$, the labels with half-integral singles in the original coordinates. Outside the pairs internal to $H$, one has $`C_{ij}=t_it_j`$. Internal pairs take signs. Either $H$ is empty or its complete signed graph contains a triangle with negative product.

Indeed, each pair must be at one of its two bounds, or it could vary alone. Threshold all magnitudes $`|t_i|`$ at one uniform level in the unit interval, keeping the old sign when selected and using zero otherwise. For either sum or difference, the expected new absolute value is the old one. With like signs this follows from nesting for the difference and addition for the sum, and with unlike signs the roles reverse. Set each pair at the same chosen bound of (1) after rounding. This finite convex combination has the original mean. Extremality forces all magnitudes to be zero or one. The pair ranges give the stated possibilities.

If $H$ is nonempty with no negative triangle, choose one root and use signs $`s_i`$ on $H$ with $`C_{ij}=s_i s_j`$, taking the root sign positive and reading the others on its incident edges. This also works on one or two nodes. Move all $`t_i`$ there to $`\pm\lambda s_i`$ with one common choice of sign and $`0\lt\lambda\lt1`$. Keep internal pairs fixed and move crossing pairs to their forced products. The two choices average back to the original point.

Conversely, let $v=(t,C)$ satisfy the stated criterion. At price $v$ itself, matching every nonzero coordinate is feasible and necessary for optimality since all coordinates lie in the unit box with signs. Saturation of a sign edge forces $`t_i=C_{ij}t_j`$ by (1). A negative triangle forces its three singles to vanish and then all of $H$ vanishes. This determines the crossing entries as well. Thus $v$ wins uniquely and the gap to any other vertex is at least one by integrality.

## 2. Certifying open regions in quadratic size

For price $`y\in\mathbb R^d`$ in the sign coordinates let $`\tau=\max_k|y_k|`$ and

```math
e=\max_k\min_{a\in\{-1,0,1\}}|y_k-a\tau|,\qquad T_{ka}=\max(-\tau,\min(\tau,2\tau-4|y_k-a\tau|)).
```

When $`8de\lt\tau`$ each coordinate is within $`\tau/(8d)`$ of exactly one ternary reading in these units. Its tag is $`+\tau`$, the others $`-\tau`$. If the decoded word is a vertex $v$, it wins uniquely at $y$. The loss of the gap from $`\tau v`$ is at most $`2de\lt\tau/4`$.

Use minimum, maximum and negation for conjunction, disjunction and complement on the saturated signs. The vertex criterion costs $`O(b^2)`$ operations. Check all unary and edge cases by constant tables. Choose the first member of $H$ by prefix tests, setting one flag for each possible root. With $`O(b^2)`$ further operations read the root edge signs at all labels, with positive sign at the root. Check all internal edges against the products of their two root signs. If $H$ is nonempty, at least one disagreement is necessary and sufficient for a negative triangle. If $H$ is empty, omit this condition by disjunction. All sign products here mean fixed Boolean tables evaluated by minima and maxima. No multiplication of two input signals occurs.

Let $r$ be the resulting signed acceptance signal and put $`\rho=[\min(r,\tau-8de)]_+`$. Thus $`\rho\gt0`$ certifies a decoded vertex and its unique optimality. Each vertex price lies in an open region with this property. At all other prices the tags need not describe vertices.

## 3. Reading the value with an affine dependence on node flags

On a certified region write $`\theta_i=|t_i|`$. Define amplitudes indexed by all coordinates,

```math
A_i=\theta_i,\qquad A_{ij}=\theta_i+\theta_j-1 .
```

Their absolute values are exactly those of the decoded entries. Choose a sign $`\sigma_k`$ so $`v_k=A_k\sigma_k`$, arbitrary at zero. These signs are available by constant tables on the tags. For an edge the sign agrees with $`C_{ij}`$ at integral endpoints and reverses it at two half endpoints.

Use a shared control signal $g$ in the two positive parts of

```math
S(u,g)=[u+g]_+-[g]_+ .
```

When $`|u|\lt |g|`$ it returns $u$ for positive $g$ and zero for negative $g$. The **net** backward coefficient into $g$ is zero in both cases. The two occurrences must refer to the same subgraph. Use the scaled Boolean signals $`g_k=2\tau\sigma_k`$ and $`a_i=2b\tau(2\theta_i-1)`$ obtained by constant scaling of the tags or their Boolean combinations. Form

```math
u_k=2S(y_k,g_k)-y_k,\qquad F(y)=\sum_i S\left(u_i+\sum_{j\ne i}u_{ij},a_i\right)-\sum_{i\lt j}u_{ij}.                  \qquad (2)
```

On the certified regions the first switches have $`|y_k|\le\tau`$, and the second switches receive values of magnitude at most $`b\tau`$. All choices are strict. Thus $`u_k=\sigma_k y_k`$ and $`F(y)=\sum_k A_k u_k=v\cdot y`$.

Let $h$ be the supplied exact support, taken homogeneous by the recession limit. Return

```math
\min\big(h+\rho,\ \max(h-\rho,F)\big).
```

Where $`\rho=0`$ this is $h$. Where $`\rho\gt0`$ the output selects $F=h$ by strict comparisons. Hence on the entire price space we still compute the same support. The extra maxima and wires have order $`O(b^2)`$, with $`O(\log b)`$ additional depth using balanced reductions and parallel prefix scans. Constants have $`O(\log b)`$ bits. No test of equality with the supplied support is required.

## 4. The common linear section

Use positive parts and the [backward recurrence](../permutation-masks/sections.md#1-fixed-coefficients-and-varying-executions) at `afd67fedbbd6468ca39437bf49dc89e11bb2c117`. The recorded coefficient of a hinge is the one **passed to its gap**, hence zero if inactive. Choose one generic open continuation within each certified region. These give actual executions incident to zero since the graph is homogeneous.

All rows internal to the supplied support and the certificate computation have zero backward coefficient on these executions. The clipping choices are constant. Signals controlling the switches receive net zero as just proved. Ties within these unused computations can be resolved by any compatible execution. For the second switches of (2), the two hinge coefficients are $`\theta_i,-\theta_i`$. The incoming coefficient to $`u_k`$ is $`A_k`$. The first switches thus have hinge coefficients

```math
\pm 2A_k\mathbf1_{\{\sigma_k=1\}}=\pm(A_k+v_k).
```

In particular the whole coefficient vector has form

```math
\delta_v=c+Rv+T\theta(v)
```

for fixed linear maps $R,T$ and a constant $c$. Let $L$ be the raw matrix of the normalized circuit. For binary words the flags are all ones. Their vertex differences span the ambient space, so $`L^\top R=I`$ from $`L^\top(\delta_v-\delta_w)=v-w`$ on those words. This proves that $R$ itself is a section. On **every** difference the correction is $`T(\theta(v)-\theta(w))`$, of collective rank at most $b$ and lying in the raw kernel. Binary differences have exactly zero correction. In fact the displayed corrections span $b$ dimensions for $`b\ge4`$, because the second-switch rows read all flags and the possible changes include the indicators of all triples, which span by subtraction and summation.

In [the independent composition](product.md#optimization-of-corrections), use this modification in each of the two side blocks. Fix these continuations once for every side vertex. A true original difference now contributes **no side correction**, even for right increments after arbitrary other right bits and for changes of several left bits. Across **every** product incidence, including all fractional side vertices and all tested prices together, the extra rank is at most $2b$. This is in addition to whatever the chosen core executions need. It does not say that the core correction space has dimension $2b$.

## 5. Why zero on every fractional vertex is impossible

Suppose all chosen differences on the whole vertex set had zero correction for one section. The entire vector of backward coefficients would then be affine on the vertices, up to a common offset. Take the last gate in a topological order whose coefficient varies. One must exist since the gradients vary. Its incoming coefficient is constant because every later coefficient is constant. The two possible passed coefficients are zero and that constant, by the backward recurrence. Thus a nonconstant affine function on the vertex set takes just two values.

For $`b\ge4`$ such a function cannot exist. In the original coordinates normalize the two values to zero and one, with zero at the empty word. Write

```math
f(x,z)=\sum_i a_i x_i+\sum_{i\lt j} b_{ij}z_{ij}.
```

Singletons give $`a_i\in\{0,1\}`$ and doubletons give integral $`b_{ij}`$. For any triple use the vertex with just those three singles at half and all pairs zero. Thus the sum of the three $`a_i`$ is even. On four indices add the sums on $123$ and $124$, then subtract that on $134$. This makes $`a_1+2a_2`$ even. By relabeling, all singles vanish.

Now every $`b_{ij}\in\{0,1\}`$. On a fractional triangle one may also set any two of its pairs to half with the third zero, keeping all other coordinates zero. The triangle still has negative sign product. Thus any two incident pair coefficients sum to an even number. The binary triangle requires the sum of all three to be at most one. They are all zero, a contradiction. This argument even applies inside a larger product by holding the other factors at fixed vertices. It rules out rank zero under arbitrary redesign, leaving the minimum positive rank open.

## Replay and limits

[gates.py](gates.py) tests all 59,049 ternary patterns on four nodes against the root criterion, obtains 104 vertices, and checks 2,184 exact central or perturbed prices. It verifies the slope, every switch coefficient, the clipping choices and the zero adjoints to the mask and supplied-support ports. The small reference table uses only the 104 fractional-relaxation vertices. Among 1,024 anchored readings specified on singletons and doubletons, only the zero reading stays binary-valued on the whole set.

[Gates.lean](Gates.lean) checks both strict switch cases, the algebra of the two coefficients and cancellation, the last varying gate implication, the parity deduction on four labels, the triangle deduction and the dimension bound given the affine flag identity. The parity lemma uses `propext` and `Quot.sound`. The others also use `Classical.choice`. The graph assembly, ternary criterion, section and general lower argument are hand proofs. The construction uses a supplied support of the **tractable McCormick body** throughout. It neither computes the binary hull support nor changes the set of incident gradients.
