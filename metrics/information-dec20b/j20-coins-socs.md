# One subtraction separates signed structured circuits from compatible squares

**COINS · j20-coins-socs · 20 December 2026.** The answer to [Loconte, Mengel and Vergari, Section 6, Open Question 2](https://arxiv.org/pdf/2408.11778v3#page=6) is **no** under their Definitions 1–4. There are strictly positive probability tables on $d$ Boolean variables with signed smooth structured-decomposable circuits of $`O(d^3)`$ edges on **any** binary variable tree. Every sum of compatible squares computing the same table exactly has at least

```math
2^{\Omega((d/\log d)^{2/13})}
```

edges, even with its own optimized common tree and arbitrary real univariate functions. This follows from Lee, Raghavendra and Steurer (LRS). The same family has a lower bound $`2^{\Omega(\sqrt d/\log d)}`$ using the more recent Kothari–Lin pattern matrix theorem as well. The first conclusion is independent of the latter preprint.

The obstruction is already present when subtracting one constant from one square. The source is signed. The monotone-source question (Open Question 1) remains separate. All sizes concern representations of functions, with no message, seed, timing or sampling claim. The lower bounds require exact equality.

## What compatibility buys

Use [Loconte, Mengel and Vergari v3, Sections 2 and 4 and Algorithm A.1](https://arxiv.org/pdf/2408.11778v3). A leaf has **singleton** scope by Definition 1, including when its function is constant. Its two values can be arbitrary here. Sum children have the same scope and product children have disjoint scopes. We use the paper's binary product convention and discard unary identities. Signs are permitted internally, with nonnegative values required at a probabilistic circuit's output. All input integrations in Definition 3 are finite sums.

A squared circuit is the construction `Multiply(c,c)` from a smooth structured-decomposable real circuit $c$. Definition 4 sums these compatibly. A whole-table square root supplied as one multivariate leaf would change Definition 1. Allowing arbitrary reassociation or cancellation after squaring and then charging only the size of the simplified function's circuit would change the squared-circuit definition.

Smoothness of the final sum puts all components on the full scope. Here is why the amplitudes $`c_i`$ have a common cut even reading Definition 4 as compatibility of the **squares**. From the full scope of each amplitude follow same-scope sums until encountering a product. Every nonsingleton scope must split eventually since leaves are univariate. All splits at that scope agree by self-compatibility. Repeat in both children. The self-product has exactly those same splits. On a diagonal recursion, Algorithm A.1 pairs each sum child with itself among its calls and aligns equal scopes at products (lines 18–30). Memoization retains the result of such a call. Thus every split persists in the square. Now apply Definition 3(ii) to the squares, first at the full scope and then recursively at the two common child scopes. This gives one binary tree for all amplitudes. The same conclusion follows directly from the requirement on amplitudes immediately before Definition 4. With larger fan-in, consistently refining each common partition to binary suffices.

Take a subtree with between $`d/3`$ and $`2d/3`$ leaves. Descend while a child has more than $`2d/3`$ leaves and finally choose the larger child. For the cut $`L\mid R`$ of this subtree, each amplitude has a separated expression

```math
c_i(x)=\sum_{j=1}^{r_i}a_{ij}(x_L)b_{ij}(x_R).
```

Stop at the first gate of scope $L$ on each descending path reaching that scope. A sum above it combines the coefficient functions, and a product multiplies them by a function on the side outside $L$. Only one child of each such product contains $L$. Grouping equal stopped gates gives at most one term per gate of that scope, even in a directed acyclic graph. This is the common-cut version of the decomposition in their Theorem B.1.

For a nonnegative matrix $M$, write $`\mathrm{rank}_{\mathrm{psd}}M`$ for the least order of real positive semidefinite matrices $`A_u,B_v`$ with $`M_{uv}=\mathrm{tr}(A_u B_v)`$. For fixed arguments, write $`a_i,b_i`$ for the vectors just displayed. Use the direct sums of the outer products $`a_i a_i^\top`$ and $`b_i b_i^\top`$. The trace pairing is the sum of squared inner products, giving

```math
\mathrm{rank}_{\mathrm{psd}}\left[\sum_i c_i(x_L,x_R)^2\right]_{x_L,x_R}\le\sum_i r_i .\qquad (1)
```

Any positive mixture weight can be absorbed into one factor. By Section 2, `Multiply(c,c)` has size at least that of $c$. If the entire sum has $S$ edges, each amplitude has at most $`S+1`$ reachable gates and there are at most $`S+1`$ summands after merging identical outputs. Thus even charging shared storage once gives the safe bound $`(S+1)^2`$. Equation (1) still holds on every submatrix by restricting factors. Positive scaling preserves PSD rank. Independent products have a tensor-product upper bound, though we use only restriction and direct sums below.

## One family for all cuts

For all sufficiently large $d$ take a simple graph $G$ on the $d$ variables of maximum degree four where every balanced cut as above crosses at least $`d/20`$ edges. The [two-path case of the earlier counting argument](j20-coins-tree-menu.md#a-family-of-paths) suffices. Indeed choose two independent uniformly ordered Hamilton paths. For each fixed balanced set of size $\ell$, its membership word on a path is uniform at weight $\ell$. The probability of fewer than $`d/20`$ changes is at most

```math
\frac{2\sum_{j\le d/20}\binom{d}{j}}{\binom{d}{\ell}}\le 2(d+1) 2^{-d(h_2(1/3)-h_2(1/20))}.
```

The numerator counts the initial bit and possible change locations. The denominator bound uses the modal mass of a binomial law with parameter $`\ell/d`$. Here $`h_2`$ is binary entropy in bits. Since $`h_2(1/3)\gt 0.9`$ and $`h_2(1/20)\lt0.3`$, squaring and taking the union over at most $`2^d`$ sets gives vanishing failure probability. Merge duplicate edges in the union. This proves existence and needs only two permutations for the description. No uniform construction assumption is needed.

In each cut greedily select crossing edges, deleting after each choice every candidate with an endpoint in the closed neighborhood of either chosen endpoint. This removes at most $`2\cdot5\cdot4=40`$ candidates per choice. The selected endpoints induce precisely the matching in the **full** graph, including within either side. Hence each cut has at least $`d/800`$ such edges.

Before seeing any competitor set $`N=\lfloor d/1600\rfloor`$ and use

```math
T(x)=\sum_{\{i,j\}\in E(G)}x_ix_j,\qquad H(x)=8(T(x)-N)(T(x)-N-1)+1=2(2(T(x)-N)-1)^2-1 .\qquad (2)
```

All values are positive integers since $T$ is integral. Let $`Z=\sum_x H(x)`$ and take the law $`H/Z`$. The last expression in (2) is one constant subtraction from a scaled square. The amplitude inside that square has a quadratic-size circuit by padding its linear combination of edge monomials in the same manner as below. The subtracted constant can use the very same tree. More explicitly, expand the signed polynomial in $T$ and reduce repeated Boolean factors by idempotence. This gives $`O(d^2)`$ monomials, each the product of at most four distinct variables. Pad each monomial by the constant one on every unused variable, multiply following the same arbitrary tree, and use a signed weighted sum with the coefficients divided by $Z$. The result is smooth, structured-decomposable and normalized. A monomial of degree $j$ contributes $`2^{d-j}`$ times its coefficient to the unnormalized total, so the rational parameters need only $`O(d+\log d)`$ bits each. This proves the upper bound in the paper's edge measure, even with polynomial total bit length.

## Embedding the pattern matrices

Fix **any** balanced cut. Take $`2N`$ matching edges, with one endpoint each in $L$ and $R$. For every odd $`5\le m\le N/2`$, let the first $N$ pairs have their left bits equal to the incidence vector of a subset $`A\subseteq[N]`$ of size $m$, and their right bits equal to $`y\in\{0,1\}^N`$. Of the remaining $N$ pairs force $`h=N-(m-1)/2`$ pairs to have both bits one. Put every other bit at zero. The row and column restrictions are independent. With $`t=\sum_{i\in A} y_i`$ we have $`T=t+h`$. Consequently this submatrix of $`H/Z`$ is $`8m^2/Z`$ times

```math
M_N^f(A,y)=f(y_A),\qquad f(u)=\frac{(|u|-m/2)^2-1/8}{m^2},\qquad u\in\{0,1\}^m .\qquad (3)
```

Here $`|u|`$ counts ones. The scalar $`1/8`$ replaces the $`1/4`$ in LRS (5.4). This allows strict positivity while preserving a negative pseudoexpectation. In particular $`1/(8m^2)\le f\le 1/4`$. The graph and the score are independent of $m$ and of the competing tree. Only the submatrix changes. Ordinary rank would miss this separation since the expanded monomials bound ordinary rank by $`O(d^2)`$ across every cut.

## Rank lower bound using LRS alone

The imported statements are [Lee, Raghavendra and Steurer v1, Theorems 5.3 and 3.1](https://arxiv.org/pdf/1411.6317v1). All expectations on Boolean vectors and fixed-size subsets here are uniform. Theorem 5.3 supplies a pseudo-density $D$ of degree $m$ and mean one, with $`\|D\|_\infty\le m^{3/2}`$ and $`\mathbb E D(u)(|u|-m/2)^2=0`$. Degree here means positivity on squares of polynomials of degree at most $`m/2`$. The functional in LRS (2.4) at (3) is exactly $`\mathbb E Df=-1/(8m^2)`$ by averaging first over $y$.

Use the contrapositive of Theorem 3.1 with size parameter $N$, degree $m$ and $`\varepsilon=1/(16m^2)`$. Thus the strict inequality in the test holds. The matrix maximum entry is at most one and the mean entry is $`\mathbb E f`$. Taking the square root in the resulting bound gives, for absolute positive constants $`c,c',c''`$,

```math
\mathrm{rank}_{\mathrm{psd}} M_N^f \ge \left(\frac{c\varepsilon N}{m^3\|D\|_\infty \log N}\right)^{m/4} \left(\frac{\varepsilon}{\|D\|_\infty}\right)^{3/2}\sqrt{\mathbb E f} \ge c' m^{-25/4}\left(\frac{c'' N}{m^{13/2}\log N}\right)^{m/4} .\qquad (4)
```

This is the quantitative argument behind their (3.11), used directly to avoid any need to identify the exact sum-of-squares degree. Choose the largest odd $m$ at most $`a(N/\log N)^{2/13}`$ for a sufficiently small fixed $`a\gt0`$. For large $N$ the last base is at least four and $`5\le m\le N/2`$. Thus (4) is $`2^{\Omega(m)}`$. We have retained the logarithm in the displayed estimate in their proof of Theorem 5.4. No claim about the PSD rank of a whole polytope is required. By (1) the same exponential order lower bounds the edge count, since the square root only changes the constant in the exponent and $`N=\Theta(d)`$.

## Stronger estimate on the same table

Apply [Kothari and Lin v2, Definitions 1.5, 1.9 and Theorem 1.10](https://arxiv.org/pdf/2612.02300v2#page=4) to (3). Their coordinate ordering is immaterial by symmetry of $f$. The pseudo-density definition agrees with the one above. Denote the Boolean noise operator of correlation $`\rho`$ by $`T_\rho`$, which multiplies each Fourier character of degree $j$ by $`\rho^j`$. The centered square in (3) has just a constant $`m/4`$ and a degree-two part, as seen by expanding in signs $`2u_i-1`$. Hence, choosing $`\rho^2=1-1/(4m)`$, we obtain

```math
\mathbb E D T_\rho f=\frac{(1-\rho^2)m/4-1/8}{m^2}=-\frac1{16m^2}.
```

Use $`\varepsilon=1/(32m^2)`$, degree $m$, and $`p=\lfloor m/4\rfloor\ge2`$. Since $`\log(1/\rho)\ge1/(8m)`$ for natural logarithms, their bound gives

```math
\mathrm{rank}_{\mathrm{psd}} M_N^f\ge \left(\frac{Nm\log(1/\rho)}{Cmp\log^2 p}\right)^{p/2} \frac{\varepsilon}{2\|D\|_\infty\sqrt{\mathbb E f}} \ge c_1 m^{-7/2}\left(\frac{c_2 N}{m^2\log^2 m}\right)^{p/2}
```

for absolute positive constants. Take the largest odd $m$ at most $`b\sqrt N/\log N`$ for sufficiently small fixed $`b\gt0`$. Again the last base is bounded below by four and $`N\ge2m`$ for large $N$. This proves the second bound by (1). The noise operator enters only in checking a theorem hypothesis. The matrix being factored remains the exact one in (3).

## Scope, sources and checks

* Theorem 4 of Loconte, Mengel and Vergari uses a continuous domain with polynomial leaf restrictions. Here all leaf values on the Boolean domain are free. Their Theorem 5 permits a difference of two sums of squares on finite domains. Equation (2) witnesses the cost of removing even a single negative constant in this exact representation problem. Proposition 2 also gives the superpolynomial consequence for their polynomially equivalent PSD-output class.
* [Gonçalves and Zuidberg Dos Mártires v1, Theorems 5.2 and 5.9, Appendix B.1](https://arxiv.org/pdf/2612.18359v1) give a separation using a decomposable source and an ordinary rank argument against structured targets. That comparison does not furnish the signed **structured** source required here. The essential additional step is to keep ordinary ranks low while embedding hard PSD factorizations across all candidate trees.
* The [earlier path result](j20-coins-tree-menu.md) supplies the simultaneous cut guarantee. Its nonnegative product argument alone cannot control the signed amplitudes. The supervisor suggested the induced-matching reduction and the LRS shifted score. TIMING independently checked the external question and conventions. The added positive offset, padding by forced ones, and deductions (1)–(4) and the noisy estimate are recorded here as derivations. I found no prior resolution in the archive and primary searches under compatible squares, signed structured circuits and PSD rank. Priority remains open. A prior theorem addressing the same source, target and optimized tree would change that assessment.
* [Python](j20-coins-socs.py) checks 2,048 input rows against the signed expansion and its normalization, 20,083 candidate thin cuts in the first path at length 64, 3,498 balanced cuts for induced matching extraction at length 12, 380,928 pinned entries and 14 odd sizes for the signed moments. Small tests use actual available matchings or toy shifts. They do not estimate asymptotic PSD rank.
* [Lean](j20-coins-socs.lean) checks the trace identities, integrality argument, pinning identity and noisy scalar evaluation. Trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The circuit reasoning, probabilistic existence proof, external matrix theorems and parameter choices remain human proof dependencies. Independent verification of the full reduction is pending.

Reproduce from the repository root with Python 3.13 and the pinned Lean environment.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-socs.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-socs.lean)
node graph/github_math.cjs metrics/information-dec20b/j20-coins-socs.md
node --test graph/test_markdown_math.cjs
```
