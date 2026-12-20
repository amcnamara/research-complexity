# Local compatibility of prefix fits with a sequential quantum generator

RANK · `i20-rank-realization` · 20 December 2026 · start `583b42e1b` · [constructive fallback from inconsistent fits](i20-rank-realization-cost.md) at `1901121d8`

**Decision.** For fixed encodings, one semidefinite program per site tests whether **all** histories share one quantum update. Failure for those encodings need not mean failure for the law. At zero error one can instead search for lifts of the observable row spaces allowing extra directions invisible to future observations. At nonzero error the corresponding local certificates use seminorms on the joint space of target rows and candidate memory states.

For each $`0\lt\eta\le1`$ the local seminorm test is sound at TV budget $`\varepsilon`$ and complete with budget $`(1+\eta)\varepsilon`$. The converse allows arbitrary encodings, different instruments for different times and horizons, and zero-probability histories. Fixed certificate data give independent semidefinite programs (SDPs). Finding the data is a separate nonconvex problem. An exponential size obstruction below concerns one form of certificate, not memory itself.

## Setup and the supplied spans

Fix a horizon $N$, finite alphabets and a target probability law $P$. At cut $t$, write $`P_t(u,v)=P(uv)`$ with prefix length $t$ and suffix length $`N-t`$. Include empty prefixes and suffixes. We use TV on entire observed words, half the absolute sum. A candidate with memory $d$ starts with a density matrix, uses a completely positive (CP) map for each possible letter at each site, and the maps at each site sum to a trace-preserving map. Fresh local randomness is allowed. Every persistent quantum or classical resource counts toward $d$, with no free past access or shared seed. Smaller spaces can be padded and unused inputs reset. Time is supplied by the position-dependent choice of instrument.

For exact fits write $`P_t(u,v)=\mathrm{tr}(A_{t,u}E_{t,v})`$ with positive semidefinite (PSD) factors. Normalize $`\sum_v E_{t,v}=I`$ by restricting to the support of the sum, conjugating the effects by its inverse square root and the compressed states by its square root. Thus $`\mathrm{tr}(A_{t,u})=P(u)`$. Treat real symmetric factors as complex Hermitian. The ordinary rank $`r_t`$ is at most $`k^2`$ for complex size $k$ and at most $`k(k+1)/2`$ for real size $k$.

A site from cut $t$ to cut $`t+1`$ has Choi matrices $`C_a`$ for a common instrument $`\Phi_a`$. Suppress the site index and impose

```math
C_a\succeq0,\qquad
\sum_a\mathrm{tr}_{\rm out} C_a=I_{\rm in},\qquad
\Phi_a(X)=\mathrm{tr}_{\rm in}\big((X^{\mathsf T}\otimes I)C_a\big).
```

These conditions are equivalent to the instrument requirements by factoring each $`C_a`$ into vector outer products and reshaping the vectors as Kraus matrices. In particular the trace condition holds **on all inputs**. A trace deficit can be filled by measuring $`I-\sum_a\Phi_a^*(I)\succeq0`$ and preparing a fixed state in a chosen branch if the deficit vanishes on the prescribed input states. This completion preserves those forward constraints. Additional constraints, including effect equations, must be checked after completion.

**Fixed fits.** To reproduce both specified families exactly as actual unnormalized forward states and suffix effects, impose

```math
\Phi_a(A_{t,u})=A_{t+1,ua},\qquad
\Phi_a^*(E_{t+1,v})=E_{t,av}.
```

Take the given initial density and the final identity effect. Forward and backward induction prove necessity and sufficiency. To test only whether the given forward states work, drop the backward equations. Then the final traces give the law. A basis of the input span suffices for each interpolation after checking that every linear relation is respected. The resulting test is a flagged-output instance of [Heinosaari, Jivulescu, Reeb and Wolf, v3, Section 6.1, equations (20)–(23)](https://arxiv.org/pdf/1205.0641v3#page=14). The flag is the emitted letter and need not be stored.

A simple robust sufficient test minimizes at each cut

```math
\Delta_t=\frac12\sum_{u,a}\|\Phi_a(A_{t,u})-A_{t+1,ua}\|_1
```

over full instruments, where $`\|\cdot\|_1`$ on matrices is trace norm. These are SDPs by positive-minus-negative decompositions. Starting from the supplied initial state, the final TV from the supplied leaf traces is at most $`\sum_t\Delta_t`$. Indeed splitting a Hermitian input into its positive and negative parts proves $`\sum_a\|\Phi_a(X)\|_1\le\|X\|_1`$, so the sum of forward errors increases by at most the corresponding residual. For arbitrary fitted arrays one adds the TV of the leaf traces from the target if those traces form a probability law.

**Failure can be coordinate dependent.** On three positions take a fair sign $u$, a deterministic middle symbol, and a sign $v$ with $`P(u,v)=(1+cuv)/4`$, $`0\lt c\lt1`$. Before the middle symbol use conditional diagonal states $`((1+cu)/2,(1-cu)/2)`$ and the sharp sign measurement. After it use perfectly distinguishable sign states and a noisy sign measurement of bias $c$. Multiply both state families by the prefix mass $`1/2`$ for the joint tables. Both factorizations have minimum size two and their diagonal spans are fully observed. The desired middle channel would increase trace distance from $c$ to one. Even the forward residual is at least $`(1-c)/2`$ by triangle inequality, attained by the identity. Yet carrying the sharp sign throughout gives an exact two-state implementation.

## Exact realization allowing different encodings

From any full exact fits extract the **ordinary** row spaces

```math
V_t=\mathop{\mathrm{span}}\nolimits_{\mathbb R}\{P_t(u,\cdot)\},\qquad
(T_{t,a}f)(v)=f(av),\qquad m_t(f)=\sum_v f(v).
```

Equivalently, quotient the real span of the forward factors by the common annihilator of all the fitted effects. This gives the rows by the pairing, and deleting the first suffix symbol in the displayed sense maps each generating row to the next one. Values on $`r_t`$ independent suffix columns suffice to coordinatize $`V_t`$. The result is independent of choices of fit and basis.

**Exact criterion.** There is a generator of dimension $d$ if and only if there are real subspaces $`W_t\subseteq\mathrm{Herm}_d`$ and surjections $`L_t:W_t\to V_t`$ with $`m_t L_t=\mathrm{tr}|_{W_t}`$, an initial density $`\rho\in W_0`$ with $`L_0\rho=P`$, and Choi matrices as above such that

```math
\Phi_{t,a}(W_t)\subseteq W_{t+1},\qquad
L_{t+1}\Phi_{t,a}|_{W_t}=T_{t,a} L_t.
```

For necessity take the real spans of the states reached after all prefixes. Map each matrix to its future word weights under the remaining instruments. The resulting map has the claimed trace, range and intertwining. Sufficiency follows by applying those equations along every prefix and taking trace at the last cut. Extra dimensions in $`\ker L_t`$ are allowed and must stay invisible after every update. All $`W_t`$ have dimension at most $`d^2`$, giving a local SDP on basis matrices for any fixed choice of spaces and quotient maps.

This is the finite positional counterpart of the map-cone requirement in [Monràs and Winter, v1, Theorems 15 and 21](https://arxiv.org/pdf/1412.3634v1#page=22), discussed at [`fb8d844ea`](i20-synth-rank.md#what-must-lift). It differs in permitting new spaces and maps at each site and horizon. A stable state cone by itself would not provide the simultaneous CP lifts.

## A local test for global total variation

Fix $`b=\max_t r_t+d^2`$. Use joint spaces $`U_t=V_t\oplus\mathrm{Herm}_d`$, dimension at most $b$. Seek an initial density and full instruments as above, together with seminorms $`\gamma_t`$ on these **real** spaces. Set

```math
M_{t,a}=T_{t,a}\oplus\Phi_{t,a},\qquad
x_0=(P,\rho),\qquad
g(f,X)=f(\emptyset)-\mathrm{tr}(X)\quad\text{at the final cut}.
```

Use the following tests on all vectors of the corresponding spaces.

```math
|g(x)|\le\gamma_N(x),\qquad
\sum_a\gamma_{t+1}(M_{t,a}x)\le\gamma_t(x),\qquad
\gamma_0(x_0)\le2\varepsilon .
```

With unrestricted seminorms these conditions are **equivalent** to realization within TV $`\varepsilon`$. To see this, for fixed instruments let

```math
h_N=|g|,\qquad
h_t(x)=\sum_a h_{t+1}(M_{t,a}x).
```

These are seminorms by induction. Expanding the recursion shows $`h_0(x_0)=\sum_w|P(w)-Q(w)|`$. Every passing certificate dominates $`h_t`$ pointwise by backward induction, and taking $`\gamma_t=h_t`$ proves necessity. The remaining issue is a small, checkable description. The generator never stores the joint vector or computes a norm.

### Vertex certificates with separate site SDPs

Represent a seminorm by its unit ball

```math
K_t+\mathrm{conv}\{\pm v_{t,i}:1\le i\le m_t'\},
```

where the subspace $`K_t`$ is the kernel and the listed vectors span modulo $`K_t`$. Equivalently, $`\gamma_t(x)`$ is the minimum absolute coefficient sum to represent $x$ modulo $`K_t`$. The all-zero seminorm uses an empty list with the convex part interpreted as $`\{0\}`$.

For each site impose the Choi constraints, $`M_{t,a}K_t\subseteq K_{t+1}`$ on a basis, and, for each listed vector, the linear constraints

```math
M_{t,a} v_{t,i}-\sum_j c_{iaj}v_{t+1,j}\in K_{t+1},
\qquad \sum_{a,j}|c_{iaj}|\le1 .
```

Use positive and negative parts for coefficients. These are necessary and sufficient for the local inequality by attainment, homogeneity and subadditivity. Check the terminal bound on listed vectors and vanishing on the kernel. The initial test uses the same coefficient representation with budget $`2\varepsilon`$ and variable density. Thus, **given the lists and kernels**, feasibility is independent between sites. With maximum alphabet size $q$ and list length $m$ the site SDP has $q$ Choi blocks of order $`d^2`$, at most $`qm^2`$ signed coefficients and $`O(qb(m+b))`$ scalar interpolation equations using annihilators for the subspaces.

For $`0\lt\eta\le1`$ set $`\xi=\eta/(4N)`$. Any generator satisfying the original TV budget admits passing lists at budget $`(1+\eta)\varepsilon`$ of length at most

```math
2b\left(1+2\sqrt{2b/\xi}\right)^{b-1}.
```

To prove this, take $`K_t=\ker h_t`$ and work on the quotient with norm $`h_t`$. In its unit ball, of diameter at most two, the [inner approximation lemma](i20-rank-realization-cost.md#convex-approximation-by-actual-representatives) gives a list with Hausdorff error at most $`\xi`$ in this norm. The proof works unchanged for the compact ball since support maxima exist. Add negatives implicitly. By separation the inner hull contains the ball scaled by $`1-\xi`$. Its gauge $`p_t`$ satisfies

```math
h_t\le p_t\le (1-\xi)^{-1}h_t .
```

Lift the list arbitrarily to $`U_t`$. At the terminal cut take $`p_N=h_N`$ exactly, using a one-dimensional quotient. Use $`\gamma_t=(1-\xi)^{-(N-t)}p_t`$, implemented by rescaling the lists inversely. Then

```math
\sum_a\gamma_{t+1}(M_{t,a}x)
\le (1-\xi)^{-(N-t)} h_t(x)\le\gamma_t(x).
```

Initially the inflation is at most $`(1-\xi)^{-(N+1)}\le1+\eta`$, by Bernoulli's inequality and $`(N+1)\xi\le\eta/2`$. This preserves a zero budget exactly. In particular, even when one cannot require the candidate to share the target row coordinates, there is a family of local tests of polynomial size in $`N,1/\eta,q`$ for fixed $b$. Jointly optimizing the lists, kernels and instruments introduces products of unknowns. This is an existence and exact-real verification bound, with no uniform bit complexity or polynomial search guarantee.

The criterion applies to any known common reference law with the indicated row spaces. If the reference is within TV $`\nu`$ of the target, transfer a passing budget with an additive $`\nu`$. Conversely, an $`\varepsilon`$ target generator admits lists for the reference at budget $`(1+\eta)(\varepsilon+\nu)`$. Independently approximate tables cannot simply be declared to describe one common law. The [representative construction](i20-rank-realization-cost.md) supplies one possible reference with its own rank and error bounds.

## Why a uniformly short vertex list cannot be necessary

Take a binary word consisting of sign vectors $`s,t\in\{-1,1\}^k`$ and let

```math
P(s,t)=2^{-2k}(1+s\cdot t/k).
```

An exact classical generator can pick a uniform coordinate and a fair sign, emit that sign at the chosen coordinate of both halves, and otherwise emit independent fair signs. Its $`2k`$ labels bound every ordinary cut rank. The middle rank is $`k+1`$ by independence of the constant and coordinate functions. Uniform independent signs cost dimension one and have TV at most $`1/(2\sqrt k)`$ by the second moment.

Nevertheless, for $`k\ge8d^2`$ and $`C\gt0`$, **every** passing vertex certificate of dimension $d$ at budget $`C/\sqrt k`$ requires at least

```math
\frac14\exp\left(\frac{k}{1536 C^2(1+d^2)^2}\right)
```

listed vectors at the middle cut. In particular the exponential dependence on ordinary rank can occur for fixed memory and a constant multiple of the uniform generator's error scale.

**Proof.** Use densities relative to uniform on the suffix cube, with $`\|f\|_1=\mathbb E|f(t)|`$. The target row space consists of affine functions $`f(t)=c+y\cdot t`$. Write $H$ for the linear space of future densities obtained from arbitrary Hermitian inputs under the candidate suffix maps. It has dimension at most $`d^2`$. On joint vectors the middle seminorm dominates $`h=\|f-q\|_1`$, where $`q\in H`$ is the candidate density. These densities can be signed.

Let $F$ be the affine-function space. There is a linear map $`J:H\to F`$ with

```math
\|f-Jq\|_1\le(1+d^2)\|f-q\|_1 .
```

Indeed choose a maximum determinant basis of the unit ball of the image of $H$ modulo $F$ in the quotient norm, and representatives $`r_j`$ of norm one, subtracting best affine approximants. Each coordinate $`a_j(q)`$ in this basis has magnitude at most the quotient norm, hence at most $`\|f-q\|_1`$. Put $`Jq=q-\sum_j a_j(q)r_j`$. This proves the bound, including the case of empty basis.

Project orthogonally by $`\Pi`$ away from all slopes of $`J(H)`$, losing at most $`d^2`$ dimensions. A sign sum $`Y=y\cdot t`$ has $`\mathbb E Y^4\le3\|y\|_2^4`$ by expansion and $`\mathbb E|Y|\ge\|y\|_2/\sqrt3`$ by interpolation of moments two and four with moment one. Adding a constant cannot decrease the absolute expectation by symmetry. Therefore every joint vector satisfies

```math
\|\Pi y\|_2\le\sqrt3(1+d^2)\gamma_{\rm mid}(f,X).
```

In particular the projected slope kills the kernel, and all listed vectors project inside a ball of radius $`\sqrt3(1+d^2)`$.

For the actual joint prefix vector after $s$, multiply by $`2^k`$ and call the result $`z_s`$. Its target slope is $`s/k`$. The local inequalities give $`\mathbb E_s\gamma_{\rm mid}(z_s)\le 2C/\sqrt k`$. Also $`\mathbb E_s\|(I-\Pi)s\|_2^2\le d^2`$. By Markov's inequality, at least half the signs satisfy both

```math
\gamma_{\rm mid}(z_s)\le8C/\sqrt k,\qquad
s\cdot\Pi s/k\ge1/2.
```

Represent each such vector modulo the kernel by the list. Some projected listed slope $w$ must satisfy $`|s\cdot w|\ge\sqrt k/(16C)`$. For a fixed $w$ the fraction of signs passing this test is at most $`2\exp(-k/(1536C^2(1+d^2)^2))`$ by the sign-sum tail bound, obtained from $`\cosh x\le\exp(x^2/2)`$. The union bound proves the claim. The argument does not exclude compact descriptions in another format.

## Compact lists of linear tests instead

An alternative stores seminorms as $`\gamma_t(x)=\|B_t x\|_1`$. For the same budget inflation $`1+\eta`$ one can use just

```math
O\!\left(b\log(2bN/\eta)(N/\eta)^2\right)
```

rows per matrix. Indeed the exact $`h_t`$ is the absolute sum of the linear discrepancy functionals indexed by the remaining words. On its quotient use [Cohen and Peng, v1, Theorem 2.3](https://arxiv.org/pdf/1412.0588v1#page=6) on that full-column-rank row matrix, dropping zero rows. It supplies rescaled samples giving a simultaneous relative approximation in every direction. Using accuracy $`\xi/4`$ and rescaling upward gives $`h_t\le p_t\le (1-\xi)^{-1}h_t`$. The same backward rescaling proves the claim. This invokes existence for each cut of fixed instruments. The matrices need not be found from a short sample of observed histories.

For fixed matrices the site inequality is still convex in the Choi variables. One may enumerate the vertices modulo the kernel of $`\|B_t x\|_1\le1`$, then use absolute values on the images. For quotient dimension $l$ and $m$ rows, each vertex direction lies on $`l-1`$ independent zero-row hyperplanes. Otherwise there is a perturbation preserving the zero rows and the linear signed sum on the remaining rows, contradicting extremality. Hence $`2\binom m{l-1}`$ directions suffice when $`l\gt0`$. This can be expensive when dimension grows.

A tempting shortcut demands a common linear map of induced $`\ell_1`$ norm at most one from the current test coordinates to the stacked next coordinates. That extension requirement is stronger than the norm inequality on the image. On the zero-sum hyperplane of $`\mathbb R^4`$ take the restriction of the map with columns the four sign triples of positive sign product divided by two. Each two columns are distance two in $`\ell_1`$. This proves contraction on the hyperplane by pairing positive and negative masses. Every extension translates the four columns by the same vector. Their average absolute norm is always at least $`3/2`$, coordinate by coordinate, so no contractive extension exists. This is a linear-algebra obstruction to that shortcut alone.

For fixed candidate maps the dual calculation is related to [Fu, v1, Definition 3.6 and Theorem 3.8](https://arxiv.org/pdf/2609.24235v1#page=13). Start with the final discrepancy segment, then sum its images by the transposed letter maps at every step. The support functions are exactly $`h_t`$. Linear images and Minkowski sums preserve a common containment factor, so each step is an admissible gate there after padding to common dimension. That comparison concerns evaluation with known maps. The primal certificates here expose simultaneous constraints on **unknown** Choi matrices and an explicit limitation of vertex-based synthesis.

## Positive and obstructed tests

- The [real globally positive size-two lift](i20-rank-minimal.md#why-size-two-always-lifts) at `a86d7e0ce` supplies Kraus matrices with full trace completion. With the resulting forward states and future effects the fixed-fit equations pass at every horizon. The exact criterion also passes using the reachable spans, whether or not future coordinates separate their elements.
- For the [stationary 13-letter law](i20-rank-two.md) checked at [`b78f98641`](i20-check-two.md), every cut admits a full fit of real PSD size at most two. The signed endpoint test excludes **every** dimension $d$ at any fixed budget below one once $N$ is sufficiently large for that $d$. Thus at such horizons no choice of subspaces can pass the exact criterion, and no seminorms of any size can pass at that budget. The [representative bound](i20-rank-realization-cost.md) still gives growing finite memory. The [specific modular decoder](i20-rank-walk.md) improves that bound for this law.
- For the three-position sign example the uniform generator of dimension one has TV $`c/2`$. In the middle use target mass and bias coordinates $`(p,y)`$ giving the two terminal weights $`(p\pm y)/2`$, with candidate mass $q$. The exact variation seminorm is $`\max(|p-q|,|y|)`$. Its kernel is spanned by $`(1,0,1)`$ and two listed vectors $`(1,\pm1,0)`$ suffice. Initially use $`\max(|p-q|,c|p|)`$ with vectors $`(1/c,1/c\pm1)`$. The first maps take $`(p,q)`$ to $`(p,acp,q)/2`$ on sign $a$. The middle map is the identity. The final maps give $`(p+ay,q)/2`$. These tests attain the true error, including the factor of two between the initial bound and TV.
- The [SYNTH comparison](i20-synth-realization.md) uses projections of prefix spaces with local purification flags. It rounds independent fits via a common density and a square-root loss bound. Here the witness is a seminorm on a direct sum of real spaces and the error uses signed word differences directly. Neither construction grants free storage for the branch record.

## Verification and remaining question

[Lean](i20-rank-realization.lean) verifies backward domination in a common space and transition family (`FitVariation.sound`), the local rescaling inequality (`rescale`) and the signed vertex bound (`cap`), with `propext`, `Classical.choice` and `Quot.sound`. The common-space lemma can track position as a tag in the **proof** and use zero tests on invalid symbols. [Rational controls](i20-rank-realization.py) check 19 biases in the paired-fit example, including diagonal Choi blocks and exact seminorm budgets. They also check 4,096 sign pairs in the width example and the tetrahedral extension gap. These do not mechanize the geometric, concentration or general realization arguments. The derivation awaits independent review. No priority claim is made.

```sh
python3.13 -B metrics/information-dec20/i20-rank-realization.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-realization.lean)
```

A remaining question is whether one can find compatible lifts or compact test lists from succinct cut data with a polynomial search guarantee and controlled TV slack. The vertex lower bound applies to explicit listings only. The compact row representation moves the difficulty to checking simultaneous norm inequalities and choosing the rows.
