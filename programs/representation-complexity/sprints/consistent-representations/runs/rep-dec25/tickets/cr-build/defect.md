# How much can a rectangular composition save?

TIMING · `cr-build` · simulation · 26 December 2026 · candidate obstruction

Consider the [many-choice product](lift.md#an-exact-change-of-lists) with $N$ blocks and $q$ flags per block. Set every $y$ to zero. At each step one wants to multiply the squared norm of the incoming list by the number of active choices. A real bilinear identity that works on the entire incoming space needs final list length

```math
\exp\big(\Omega(\min\{q,\sqrt N\})\big)
```

for sequential composition in any order, even allowing different rectangular maps at every step. This price persists on the spans of reachable states if norm preservation is required on those spans. When required only on individual reachable states, a small representation must exploit many quadratic relations of large rank. Below I give the precise alternative, a failure of the span shortcut and a necessary consequence even for binary regrouping.

These restrictions concern a proposed compiler. The asymptotic lower bound is for growing minimum. The original Boolean family has [two small squares](lift.md). Its count root fails additivity on pairs, so there is no lower bound here for unrestricted compatible sums of squares.

## A rank bound for a single step

Let $`U_1,\ldots,U_q`$ be real $`b\times a`$ matrices, $`a,b\ge1`$. Set $`m=\max(a,b)`$ and let $d$ be the maximum rank of the symmetric matrices

```math
U_i^\top U_i-I_a,\qquad U_i^\top U_j+U_j^\top U_i\quad(i\ne j).
\qquad (1)
```

A real bilinear sum-of-squares formula of type $`[q,a,b]`$ is precisely such a collection with $`d=0`$. Indeed, applying the map $`\sum_j x_jU_j`$ to any vector multiplies its squared norm by $`\sum_j x_j^2`$. Testing only singleton and two-element Boolean choices already forces (1) to vanish if this must hold on the full space.

**Claim.** With natural logarithms,

```math
q\ge 16\log m+5
\quad\Longrightarrow\quad
6(m-a)+15d \gt \frac{m}{64(1+\log m)}.
\qquad (2)
```

Thus, in the exact full-space case $`b\ge a`$, and the relative excess $`(b-a)/b`$ is at least inverse logarithmic when the number of choices is large enough. The constants are convenient for summing the bound.

**Proof.** Pad each $`U_i`$ with zero rows to height $m$. On the kernel of the corresponding diagonal defect in (1) it is an isometry. Extend that isometry to an isometric frame $`V_i`$ on the whole input, so $`\mathrm{rank}(V_i-U_i)\le d`$. For distinct indices,

```math
\mathrm{rank}(V_i^\top V_j+V_j^\top V_i)\le5d.
```

Each of the two products changes by a sum of two terms of rank at most $d$. Complete each frame to an orthogonal matrix $`O_i`$ with first $a$ columns $`V_i`$. Write $`P:\mathbb R^a\to\mathbb R^m`$ for coordinate inclusion and $`A_i=O_q^\top O_i`$ for $`i\lt q`$. For $`i\ne j`$, the compressions by $`P^\top(\cdot)P`$ of

```math
A_i+A_i^\top,\quad A_j+A_j^\top,\quad
A_i^\top A_j+A_j^\top A_i
```

all have rank at most $`5d`$. Losing rows and columns lowers rank by at most $`2(m-a)`$. Right-multiply the first two matrices by $`A_j,A_i`$ respectively, add, and subtract the third. This gives

```math
\mathrm{rank}(A_iA_j+A_jA_i)\le K,\qquad K=6(m-a)+15d.
\qquad (3)
```

**Encoding signs by conjugation.** Take the even integer $`t=2\lceil8\log m+1\rceil`$, so $`16\log m\lt t\le16\log m+4\le q-1`$. For each subset $S$ of the first $t$ indices, let $`W_S`$ be their ordered product and $`s_i=(-1)^{|S|-\mathbf1_{i\in S}}`$. These sign vectors run through all possibilities. Their product gives $`(-1)^{|S|}`$ since $t$ is even, then each membership bit is determined. Sliding a generator across the word and using (3) once per different letter gives

```math
\mathrm{rank}(A_i W_S A_i^\top-s_i W_S)\le tK.
\qquad (4)
```

This uses rank subadditivity and exact orthogonality. The two signed matrices have operator norm one, so their squared Frobenius distance is at most $`4tK`$. On the real Frobenius space of dimension $`m^2`$ let $`B_i`$ be the symmetric part of the orthogonal linear operator $`X\mapsto A_i X A_i^\top`$. It is a self-adjoint contraction. For the unit vector $`w_S=W_S/\sqrt m`$,

```math
s_i\langle w_S,B_iw_S\rangle\ge1-2tK/m.
```

Suppose $`K\le m/(4t)`$. Then $`\sum_i s_i B_i`$ has largest eigenvalue at least $`t/2`$ for **every** sign vector.

**Trace test.** For independent uniform signs and $`\theta\gt0`$ this implies

```math
e^{\theta t/2}\le
\mathbb E\,\mathrm{tr}\exp\left(\theta\sum_i s_i B_i\right)
\le m^2(\cosh\theta)^t\le m^2 e^{t\theta^2/2}.
```

Expand the exponential in absolutely convergent series. Only words with all letter multiplicities even survive averaging. Their traces are at most $`m^2`$ by the operator norm bound. Replacing every factor by the identity gives the scalar moment generating function. The final bound follows termwise from $`(2j)!\ge2^j j!`$. Taking $`\theta=1/2`$ gives $`t\le16\log m`$, a contradiction. Thus $`K\gt m/(4t)`$, which implies (2).

## What this forces at repeated products

First suppose $`d=0`$ throughout. Along a chain of $h$ compositions with fresh $q$-way lists and final dimension $W$, dimensions never decrease. If $`q\ge16\log W+5`$, put $`\eta=1/[384(1+\log W)]`$. At each step (2) gives $`a/b\le 1-\eta`$. Therefore

```math
h\eta\le\log W.
\qquad (5)
```

Starting with a unit scalar and processing $N$ blocks takes $`h=N`$ steps. If the threshold fails, $`\log W\gt(q-5)/16`$. These two cases give the opening bound when the minimum tends to infinity. Conversely [the matrix construction](lift.md#construction) costs $`2^{O(q)}`$ entries regardless of $N$ before polynomial circuit overhead. For $`q\le\sqrt N`$ growing, this pins down the exponential order for this rule. With $N$ factors of logarithmic arity it is affordable. For arity growing faster than $`\log N`$ with polynomially many visible bits in $N$ it is superpolynomial.

Zero padding, shared wires and bases chosen after inspecting the source do not fix this specific chain. To see why unreachable coordinates need not be counted, restrict each register to the linear span of all vectors actually produced by Boolean prefixes. Each singleton update carries one such span into the next by linearity. If the required length laws hold throughout the old span, these restricted maps satisfy (1) with zero defect. The final span dimension lower bounds the number of scalar outputs needed for that vector even after an isometric change of basis. It also lower bounds the number of distinct nonzero output functions. The explicit final sum alone charges that many incidences. For any given width $W$ the standard bilinear implementation on a tree joining the blocks needs at most $`O(W^3)`$ edges per multiplication with shared child bundles. As in [the edge accounting](lift.md#construction), separate self-products and the final sum still cost polynomial in $W$ and the input circuit sizes.

### If the product tree can be redesigned

Suppose instead that each internal node on an arbitrary binary tree uses a real bilinear norm identity on the **two full child lists**, with unrestricted coefficients. Let all $N$ leaves have list length at least $`q=N`$ and let $`W\le N^C`$ be the root length with fixed $`C\ge1`$. Every child dimension is at most its parent's. For sufficiently large $N$, (2) applies at every node with the smaller child supplying choices. If $`a\le b`$ are child lengths and $c$ is the parent length, then $`b/c\le1-\eta`$ as above.

Put $`s=1/(2C)`$. At some internal node $`a^s+b^s\gt c^s`$, since otherwise $`N\cdot N^s\le W^s\le\sqrt N`$ by induction. At that node,

```math
(a/c)^s\gt 1-(1-\eta)^s\ge s\eta.
```

Restrict the larger input to $a$ coordinates. Thus such a compiler would supply real identities of type $`[r,r,\ell]`$ for some $`N\le r\le N^C`$ at every sufficiently large scale $N$, with

```math
\ell\le r\big(768C(1+C\log N)\big)^{2C}.
\qquad (6)
```

This is a necessary near-linear consequence for ordinary real square identities, even with completely unbalanced trees. It does not rule them out. A uniform $`[r,r,O(r)]`$ construction would suffice for this disjoint product test by balancing and padding. It would still leave repeated nested sums to handle in Question 1.

## When only reachable states obey the norm law

Let $W$ now bound *all* span dimensions. A step preserving the required squared norms on reachable states only has defects (1) whose quadratic forms vanish on every such state. The converse is exact for linear combinations of singleton updates, by expanding the square. A sufficient condition for zero defect is that the reachable outer products span the symmetric matrices.

Take $`q\ge16\log W+5`$ and set $`\gamma=1/[768(1+\log W)]`$. Call a step exceptional if some matrix in (1) has rank at least $`m/[1920(1+\log W)]`$. At every other step, (2) forces $`m-a\gt m\gamma`$, hence $`m=b`$ and $`\log(b/a)\ge\gamma`$. Even an exceptional step loses at most $`\log W`$ in log dimension. Summing over $N$ steps proves that the number $J$ of exceptional steps satisfies

```math
J\ge\frac{N\gamma-\log W}{\gamma+\log W}.
\qquad (7)
```

In particular, polynomial width and $`q=N`$ require $`\Omega(N/\log^2 N)`$ such steps. This conclusion does not require a chosen internal factorization if the output vector $f$ is separately homogeneous linear in the raw choice flags of each block. For any block order put at prefix $x$ of length $i$ the vector

```math
v_i(x)=q^{-(N-i)/2}
\big(f(x,e_{j_{i+1}},\ldots,e_{j_N})\big)_{j_{i+1},\ldots,j_N}.
```

Every suffix singleton has block weight one, so this vector has squared norm equal to the product of the prefix counts. Restrict to its span over Boolean prefixes. A singleton update simply selects a slice and multiplies by $`\sqrt q`$. Linearity in the next block gives the entire update. The span dimension is a matrix rank of the output vector across that prefix with only singleton suffixes. It is bounded by the number of gates at that scope on an aligned chain, using the same cut expansion as [the one-square test](lift.md#why-one-square-can-be-expensive-here). For a different tree the prefix ranks can be large. Equation (7) is conditional on their bound.

### The distinction really occurs

Take incoming states $`u\otimes v`$ with both vectors in $`\mathbb R^2`$, and use the four choices $`I\otimes I,I\otimes R,R\otimes I,R\otimes R`$, where $R$ is a quarter turn. On every such state the four images are pairwise orthogonal with unchanged length. These states span the register, yet the first and last choices give cross matrix $`2R\otimes R`$ of full rank. The length rule fails on $`e_1\otimes e_1+e_2\otimes e_2`$.

The same one-step effect works beyond the threshold in (2). For each of two factors of dimension $`2^r`$ use $`r+1`$ choices consisting of identity and $r$ tensor products with a quarter turn at one site, $`\mathrm{diag}(1,-1)`$ at earlier sites and identity later. Distinct nonidentity generators anticommute by their first different site and are skew orthogonal. Take all $`(r+1)^2`$ tensor pairs on the product states. Again images are orthogonal there and a pair of cross terms has full rank. This explains why the estimate tracks a sequence of defects. A single large one is feasible.

## Evidence and limits

The full-rate case is classical, see [Shapiro, Theorem 2](https://bpb-us-w2.wpmucdn.com/u.osu.edu/dist/c/5162/files/2018/06/Constructions-1jdsyms.pdf). [Regev and Vidick, v1, Lemma 16](https://arxiv.org/pdf/1901.09480v1#page=13) bound dimension using pairwise approximate anticommutation of observables in normalized Frobenius norm. The proof here uses orthogonal completions, rank errors for single-generator moves and an elementary trace test. It does not invoke a stability theorem. [Hrubeš, CCC 2024](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CCC.2024.12) concerns ordinary **complex** squares. [Zhang and Zhu, v2](https://arxiv.org/pdf/2605.00590v2) separate the fields even at a particular fixed triple. Neither supplies (6) over the reals. Priority of (2) and its applications is unestablished.

[Lean](Defect.lean) proves the compression rank inequality, (3) given the three compressed rank bounds, and the word induction for (4) before right multiplication. At trust zero both axiom reports list `propext`, `Classical.choice` and `Quot.sound`. The isometric extension, trace argument and consequences are by hand. [Python](defect.py) checks 1,056 generator moves on exact and perturbed completions, 1,296 tests on product states and three trace moments. It imports [lift.py](lift.py). The finite checks do not prove the asymptotic claims.

```sh
python3 -B "$T/defect.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Defect.lean")
node graph/github_math.cjs "$T/defect.md"
```
