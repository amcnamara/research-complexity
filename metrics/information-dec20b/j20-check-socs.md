# Checking the signed structured circuit obstruction for compatible squares

CHECK · `j20-check-socs` · 20 December 2026 · start `48c797716`. Independent review of [COINS](j20-coins-socs.md) at `fdb6ef4e64156777d1b73bf438b055a48eec024c`.

**Verdict.** The signed Boolean family gives a negative answer to [Loconte, Mengel and Vergari v3, Section 6, Open Question 2](https://arxiv.org/pdf/2408.11778v3#page=6) in their compatible, smooth circuit model. It suffices to use [Lee, Raghavendra and Steurer v1, Theorem 3.1](https://arxiv.org/pdf/1411.6317v1#page=17). The stronger bound separately uses [Kothari and Lin v2, Theorem 1.10](https://arxiv.org/pdf/2612.02300v2#page=4). I checked the deductions from the two theorem statements. The general matrix lower bounds themselves are imported.

I knew the assignment synopsis and [path cut proof](j20-check-tree-menu.md) `150c9e996` before opening the argument. I recorded the risks of a missing common cut, varying scope conventions, shared storage, arbitrary real inputs and a mismatch of matrix hypotheses. I reconstructed the cut bound via a single basis of functions on one side and checked positivity of the signed functional using incidence matrices.

## The precise target model

[Definitions 1–2](https://arxiv.org/pdf/2408.11778v3#page=2) give singleton input scopes, union at other gates, identical scopes at sums and disjoint scopes at products for smooth decomposable circuits. A PC requires a nonnegative output, possibly unnormalized. Size counts edges. The paper assumes product fan-in at most two. [Definition 3](https://arxiv.org/pdf/2408.11778v3#page=3) compares smooth decomposable circuits over the common variables. Products at an equal scope must use the same partition. The integration condition is automatic for the two-entry real input tables used here. A constant input function remains a singleton input. Giving arbitrary real values on each singleton does not amount to giving one leaf the entire word.

**Scope check.** [Definition 4](https://arxiv.org/pdf/2408.11778v3#page=4) states compatibility on the squared circuits. Its preamble also describes compatibility on the constituent circuits. The isolated display of the sum does not repeat smoothness of the final sum gate. For the interpretation I rely on [the end of Appendix B.7 and the converse proof in B.8](https://arxiv.org/pdf/2408.11778v3#page=23). The former explicitly treats SOCS as smooth and decomposable. The latter uses mutually compatible amplitudes on the common variables. A sum of squares on different proper scopes, allowing only vacuous comparisons between unequal roots, would not meet this interpretation. The obstruction needs a common root scope.

Each amplitude is self-compatible. With singleton leaves, decreasing through same-scope sums at a nonsingleton scope must reach a split, after suppressing unary identities. Self-compatibility makes this split unique. The two child scopes are nonempty and disjoint. Induction therefore makes the partition tree unique up to left and right exchanges. The same induction from the full scope shows that all compatible amplitudes have that tree. If reading compatibility directly on the squares, apply [Algorithm A.1](https://arxiv.org/pdf/2408.11778v3#page=11) to the diagonal calls. On a sum, every child is paired with itself somewhere in the Cartesian product. On a product the identical child scopes are aligned. Each corresponding split occurs in the resulting square, including when the diagonal subcall returns a previously made gate. This argument only needs the diagonal branches. A cancellation at some input does not remove a syntactic split. The paper charges the constructed squares and states that self-multiplication does not shrink the input. Permitting a new arithmetic simplification of the resulting function with no charge for its square representation would change the cost model.

## Common row functions and the PSD bound

Let $S$ count all target edges. There are at most $`S+1`$ distinct summands charged to this sum, and at most $`S+1`$ reachable gates per amplitude by the size convention. Repetition of the very same output may be absorbed by scaling its amplitude. Pick a child subtree of size between $`d/3`$ and $`2d/3`$ by descending through overweight children and then taking a largest child. Write $x$ for its variables and $y$ for the complement.

Build one row vector $`F(x)`$ from all gates stopped at this scope across all amplitudes. It may contain duplicates. Above the scope, a product gate has **just one** child containing the subtree. Its other child contributes an arbitrary function of $y$. Thus the amplitudes belong to the closure of the stopped functions under addition and multiplication by functions of $y$, including scalar weights. For a DAG, evaluate this induction once per gate. Equivalently, following different paths to a stopped gate adds coefficients without adding more row functions. This works even if a coefficient vanishes identically. With $`J\le(S+1)^2`$ row functions, there is a real matrix $`G(y)`$ with $J$ rows such that the full amplitude vector equals $`F(x)G(y)`$. Its squared norm is

```math
 \mathrm{tr}\big((F(x)^\top F(x))(G(y)G(y)^\top)\big).
```

Both factors are positive semidefinite of order $J$. This proves the required PSD rank upper bound with sharing. Restricting the arguments independently and multiplying by a positive constant preserve this upper bound. The [Lean check](j20-check-socs.lean) proves the induction from the closure operations through the existence of actual PSD matrices and the trace identity.

## One source against every optimized tree

The [two-path counting check](j20-check-tree-menu.md#signal-and-cut-checks) gives, simultaneously for all balanced cuts, a crossing count of at least $`d/20`$ on at least one path. The failure probability is bounded by $`O((d+1)^2 2^{-d/5})`$ by counting low-transition membership strings. The simple union keeps those edges and has degree at most four. Greedily forbid both endpoints and all neighbors on both sides. At most ten vertices of degree at most four are removed per step. This gives at least $`d/800`$ mutually induced edges, excluding interference within a side as well as across it.

Put $`N=\lfloor d/1600\rfloor`$ and $`T=\sum_{ij\in E}x_ix_j`$. The source score

```math
 H=8(T-N)(T-N-1)+1
```

is at least one on all inputs because $T$ is integral. It is a sum of $`O(d^2)`$ signed terms after expanding the square and reducing repeated bits. At every variable use either the constant-one leaf or the identity function to form each term. Combining on any one fixed tree and summing with the rational normalized coefficients uses $`O(d^3)`$ edges. The normalizer $Z$ is at most $`O(d^2 2^d)`$, and each coefficient has $`O(d+\log d)`$ bits. The signed source condition is used at the final sum.

For each candidate balanced cut independently, take $`2N`$ induced crossing edges. Choose any odd $`5\le m\le N/2`$. The first $N$ pairs permit all rows of weight $m$ on one side and all words on the other. In another $`N-(m-1)/2`$ pairs pin both endpoints to one. Set all other variables to zero. For row support $A$ and column word $y$, put $`t=|y_A|`$. Direct evaluation gives

```math
 H=2(2t-m)^2-1=8m^2 f(y_A),\qquad f(u)=\frac{(|u|-m/2)^2-1/8}{m^2}.
```

The row choice constrains no column bit. The pins depend on the cut and $m$, while the original function does not. This gives the full pattern matrix after rescaling, and $`1/(8m^2)\le f\le1/4`$ since $m$ is odd.

## Independent check of the odd-size functional

Here is a derivation of the input from [LRS, Theorem 5.3](https://arxiv.org/pdf/1411.6317v1#page=31). For related harmonic decomposition see [Filmus and Mossel, Theorem 6.1](https://arxiv.org/pdf/1507.02713#page=27). Use falling factorials $`(v)_j=v(v-1)\cdots(v-j+1)`$. Write $`z=m/2`$ and $`s=|u|`$. Define the functional $L$ on squarefree monomials by

```math
 L(u_A)=\mu_{|A|},\qquad \mu_i=(z)_i/(m)_i.
```

This is the uniform fixed-weight average interpolated to $z$, since the average at each integer level $v$ is $`(v)_{|A|}/(m)_{|A|}`$. Thus $`L(1)=1`$ and $`L((s-z)q)=0`$ for every polynomial $q$ of degree at most $`m-1`$. There is no interpolation error because multiplying its level average by $`v-z`$ gives degree at most $m$. The signed density relative to the uniform cube at weight $i$ is the Lagrange weight at $z$ times $`2^m/\binom mi`$. In absolute value this is

```math
 \frac{2^m\prod_{\ell=0}^m|z-\ell|}{m!\,|z-i|}\le (m+1)\binom{m+1}{(m+1)/2}2^{-(m+1)}\le m+1\le m^{3/2}.
```

The first maximum is attained next to $z$ by multiplying the two identical strings of half-integers.

For positivity consider degree $`j\le\lfloor m/2\rfloor`$. Split the vector of top coefficients orthogonally into a vector $a$ in the kernel of the downward incidence map and a vector in the image of its transpose. This map sends $j$-set coefficients to their sums over supersets of each $`(j-1)`$-set. The second part is the degree $j$ contribution of $`s q`$ for a homogeneous polynomial of degree $`j-1`$ $q$. Replacing this product by $`zq`$ affects no pairing under $L$ with any polynomial of degree at most $j$, by the previous identity. This reduces the remainder to degree below $j$.

The kernel satisfies $`\sum_{A\supseteq C}a_A=0`$ for all $`|C|\lt j`$ by counting intermediate subsets. For a fixed $B$ of size at most $j$, the pairing of $`\sum_A a_Au_A`$ with $`u_B`$ sums $`a_A\mu_{j+|B|-|A\cap B|}`$. Expand the last factor in the basis $`\binom{|A\cap B|}i`$. Every term with $`i\lt j`$ vanishes by the kernel condition, summing first over $i$-subsets of $B$. Thus there is orthogonality to all lower degrees. For $`|B|=j`$ the remaining coefficient by finite differences is

```math
 \sum_{\ell=0}^j(-1)^\ell\binom j\ell\mu_{j+\ell}=\frac{(z)_j(m-z)_j}{(m)_{2j}}\gt0.
```

The equality is inclusion-exclusion for $j$ prescribed ones and $j$ disjoint prescribed zeros at every integer level, then interpolation of degree at most $`2j`$. The squared contribution equals this scalar times $`\sum_A a_A^2`$. Induction down to constants proves positivity on the required squares. This verifies both the degree convention and the norm bound without a numerical PSD assumption.

## Two separate rank deductions

**LRS alone.** The [functional (2.4)](https://arxiv.org/pdf/1411.6317v1#page=13) on this pattern matrix is $`L(f)=-1/(8m^2)`$ by averaging an independent uniform column at each row. For [Theorem 3.1](https://arxiv.org/pdf/1411.6317v1#page=17) use degree $m$, universe $N$ and $`\varepsilon=1/(16m^2)`$. The test is strictly below $`-\varepsilon`$. The maximum entry is below one, and the theorem's one-norm is **mean** entry $`\mathbb E f=(2m-1)/(8m^2)`$. Writing $D$ for the density above, the contrapositive gives the following lower bound on the square of the PSD rank for a universal $`c\gt0`$.

```math
 (\mathbb E f)\left(\frac{\varepsilon}{\|D\|_\infty}\right)^3\left(\frac{c\varepsilon N}{m^3\|D\|_\infty\log N}\right)^{m/2}.
```

Taking square roots and using just the minimum entry for the mean gives the parent's $`m^{-25/4}`$ prefactor up to constants, with base at least $`c'N/(m^{13/2}\log N)`$ to power $`m/4`$. Choosing the largest odd $`m\le a(N/\log N)^{2/13}`$ with small fixed $`a\gt0`$ makes the base at least four and $`N\gt2m`$ eventually. This alone forces $`S\ge2^{\Omega((d/\log d)^{2/13})}`$. Both the polynomial prefactor and the square in the cut upper bound are harmless at this scale.

**Kothari–Lin strengthening.** [Definitions 1.5–1.6](https://arxiv.org/pdf/2612.02300v2#page=3) use exactly these subset rows, binary columns and PSD trace convention. The order inside the row is immaterial. [Definition 1.9 and Theorem 1.10](https://arxiv.org/pdf/2612.02300v2#page=4) use the same positivity up to half the degree. Under independent bit noise of correlation $`\rho`$, conditional on the original weight $s$, the new centered count has mean $`\rho(s-m/2)`$ and variance $`m(1-\rho^2)/4`$. Therefore

```math
 L(T_\rho f)=\frac{m(1-\rho^2)/4-1/8}{m^2}=-\frac1{16m^2} \quad\text{for}\quad \rho^2=1-\frac1{4m}.
```

The strict test holds at $`\varepsilon=1/(32m^2)`$. Use degree $m$ and $`p=\lfloor m/4\rfloor`$, in the permitted interval $`[2,\lceil m/4\rceil]`$ for all sufficiently large odd $m$. The theorem's base is $`Nm\log(1/\rho)/(Cmp\log^2 p)`$. Since $`\log(1/\rho)\ge 1/(8m)`$ for natural logs it is at least a constant times $`N/(m^2\log^2 m)`$. The prefactor $`\varepsilon/(2\|D\|_\infty\sqrt{\mathbb E f})`$ is at least a constant times $`m^{-7/2}`$. Taking the largest odd $`m\le b\sqrt N/\log N`$ for small fixed $`b\gt0`$ ensures $`N\ge2m`$, base at least four and exponent $`p/2=\Theta(m)`$. The theorem lower bounds the original pattern matrix. This gives $`S\ge 2^{\Omega(\sqrt d/\log d)}`$ for the same source.

## Significance and verification boundary

[Theorem 4 of the question paper](https://arxiv.org/pdf/2408.11778v3#page=6) restricts leaf functions to polynomials on its continuous example. Here all real singleton functions on the Boolean domain are allowed. The obstruction holds on every optimized target tree, which a hard matrix at one designated cut alone would not ensure. The result is for exactly computing the same function by signed structured circuits versus compatible sums of real squares. The stronger quantitative estimate is conditional on the cited newer theorem. Historical priority is separate, see [TIMING's source screen](j20-timing-socs-status.md) `276fac176`.

I replayed the parent controls. [Independent Python](j20-check-socs.py), run with `python3.13 -B metrics/information-dec20b/j20-check-socs.py`, checks 30,240 ordered trees on six variables, 893,025 split comparisons after removing left-right symmetry, 49 shared feature cases with cancellations and exact rational elimination on the moment matrices for $`m=5,7`$. Their ordinary ranks are 10 and 35. [Lean](j20-check-socs.lean) verifies three results including `stoppedPSD` using Lean 4.19.0 and repository Mathlib with `--trust=0 -DwarningAsError=true` and standard printed axioms. Interpreting the circuit syntax as the closure operations, graph existence, matching restriction, functional calculation and theorem substitutions are checked by hand. Reopen if a different allowed root-scope or size convention is documented, or if a cited rank theorem changes.
