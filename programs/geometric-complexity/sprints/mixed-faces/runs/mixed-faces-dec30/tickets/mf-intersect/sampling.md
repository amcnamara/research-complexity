# Sampling the inequalities needed at opposite fibers

**INTERSECT · author candidate · 30 December 2026.** [Brief](../../../../SPRINT.md) · [Faces obligation](../../../../../../OBLIGATIONS.md). Starting main `e16dfe27e4381caf7f2288874369fc4edd03fa10`. The earlier [one-block argument, sections 1–4](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-181502-two-banks.md) at `8e7b3be30e7f21f022d82383f89a891b633d44c5` gives a denominator of $`1024\sqrt{\log_2(2b+2)}`$. Sampling with a separate probability per inequality removes this logarithmic loss. The proof uses no regularity of the lift, section or multipliers.

## Result

Use precisely the projected experiment in the brief. For integers $`p\ge 1`$, $`m\ge 128`$, write

```math
 d=m^2,\qquad N=d+2pm+2m+p(p+1)/2,\qquad
 a=N-p(m+1)+1,\qquad
 T=\frac{(\ln 2)(m/2-1)}{2\sqrt{2^{1/(2m)}-1}}.
```

For **every** admissible outer polytope and **every** real polyhedral lift with $b$ inequalities, free equations, affine output and possibly unbounded fibers,

```math
 b\ \ge\ \max\{a+pT,\ e pT\},\qquad T\gt m^{3/2}/5.                 \qquad (1)
```

In particular $`p=m`$ gives $`\Omega(D^{5/4})`$ for $`D=(p+2m)(p+2m+1)/2`$. Indeed convexity gives $`2^u-1\le u`$ on $`[0,1]`$, and $`\ln 2\ge 2/3`$ by integrating the tangent to $`1/x`$ at $`3/2`$ from one to two. Thus $`T/m^{3/2}\ge (1/2-1/m)\sqrt{2}/3\gt 1/5`$. This also reproduces the earlier strict inequality and its asymptotic consequence, even for lifts much larger than polynomial size. The existing $`O(N+pm^2)`$ upper bound still leaves a gap.

## What one fixed test supplies

The $N$ retained coordinates are the singles of $`(s,X,Y)`$, the distinct selector products, all selector-bank products and every $`X_aY_b`$. There are no other coordinates in the output. Write $P$ for the hull of these binary lifts. The prescribed affine penalty, with squares of bits replaced by singles, is

```math
 L=(\textstyle\sum_j s_j-1)^2+
       \sum_{j,a}s_j\big(q_{ja}+(1-2q_{ja})(B_j)_a\big).
```

Each test independently specifies a bank $`B_j`$ and word $`q_j`$ per label. The minimum is zero. Equality on binary words forces exactly one selector and at that label exactly the specified word on the chosen bank. The entire opposite bank is free. All mixtures of those winners, and only those mixtures, form the minimizing face. Require $`K\supseteq P`$ to have exactly this face at every test.

For the first experiment, take $`p=2,m=1`$, fixing $`X=0`$ at label one and $`Y=1`$ at label two. The four winners in order $`(j,x,y)=(1,0,0),(1,0,1),(2,0,1),(2,1,1)`$ have mixed readings $`0,0,0,1`$. Every mixture with respective weights $`u,v,w,t`$ has $`XY=s_2 X=t`$. Replacing just the second atom's mixed product by one, or making this replacement in a mixture with $`v\gt0`$, leaves the penalty zero but violates that equation. The face requirement excludes both.

Choose one preimage for each binary projected atom before any test. Let $`z_i(j,x,y)`$ be the slack of inequality $i$ there for selector $`s=e_j`$ and bank words $x,y$. For a fixed test let $I$ consist of the slots zero on all these chosen winning preimages. For every label and **every** pair of words, the same list of vectors $`v_i\in\mathbb R^d`$ satisfies

```math
 \sum_{i\in I} z_i(j,x,y)v_i=A_j(x,y)=
 \begin{cases}
 (x-q_j)y^\top & B_j=X,\\[0pt]
 x(y-q_j)^\top & B_j=Y .
 \end{cases}                                                       \qquad (2)
```

Indeed the output reading for entry $`(a,b)`$ is

```math
 X_aY_b-\sum_{j:B_j=X}q_{ja}s_jY_b-\sum_{j:B_j=Y}q_{jb}s_jX_a .
```

For **any** affine reading $f$ vanishing on the common face, both $`L\pm\epsilon f`$ have minimum zero there for sufficiently small positive $`\epsilon`$ by finiteness of the vertices of $K$. Each pullback is a nonnegative combination of lift slacks on the feasible set by LP duality, with equality terms zero and constant remainder zero at optimum. Positive coefficients can use only slots zero on the whole lifted face, a subset of $I$. Subtract and divide by $`2\epsilon`$. Apply this to all entries and pad by zero vectors. No converse from chosen preimages to the lifted face is needed.

In fact $`|I|\ge a`$. The output is full dimensional since the constant and distinct multilinear monomials are independent on the binary cube (evaluate at zero, singles and pairs). The winning face has dimension $`p(m+1)-1`$. It is the hull of $p$ affine images of free $m$-cubes, and the selector weights and free selector-bank readings distinguish all their scaled parameters. Equivalently take one origin and $m$ unit directions per label, with the latter independent by their selector-bank coordinates and the origins affinely independent by selectors. The space of affine readings vanishing there has dimension $a$. Their pullbacks remain independent as functions on the lift since its image contains $P$. All are spanned by the slacks in $I$.

## An author reproduction by counting small spans

For independent uniform words the matrix in (2) is a binary outer product up to fixed sign changes on rows or columns. In fact subtracting a specified bit either leaves the bit or negates its complement. For every linear subspace of dimension $r$ the probability of membership is at most

```math
 2^{1-m+\sqrt r}\ \le\ 2^{1-m/2+r/(2m)} .                           \qquad (3)
```

To see this, for each left word take the subspace of right vectors whose products land in the given space, after absorbing the sign changes. Left words with slice dimension above $`\sqrt r`$ span at most $`\sqrt r`$ dimensions. Indeed the product subspaces of independent nonzero left words add directly by applying their dual functionals. A real subspace of dimension $l$ contains at most $`2^l`$ binary words by projection on pivot coordinates. This bounds the exceptional fraction of left words, and outside this set the same bound applies to the conditional right probability. The last inequality uses $`(\sqrt r-m)^2\ge0`$.

At any prefix discard the slots positive somewhere on its specified winning fibers. At the next label let $`S(x),U(y)`$ be the surviving slots positive somewhere when respectively fixing $`X=x`$ or $`Y=y`$. One completion supplies (2) **before** these two proposals. Pad its vectors by zeros. At their meeting word only $`S(x)\cap U(y)`$ is needed.

Set $`\ell=\log_2(2b+2)`$. If every proposal costs at most $`t=m^{3/2}/(1024\sqrt{\ell})`$, put the most frequent $`s=\lfloor d/16\rfloor`$ slots of $`S(x)`$ into a common space, or all if fewer. Each other slot has frequency at most $`t/(s+1)`$. Independence gives expected remaining intersection size at most $`t^2/(s+1)\le m/(128\ell)`$. At least half the pairs use at most $`h=\lfloor m/(64\ell)\rfloor`$ additional vectors. But the at most $`(b+1)^h`$ spans (encode by padded lists) have dimensions at most $`s+h\le d/4`$. By (3) their union has probability at most $`2^{m/64+1-m/2}\lt 1/2`$. So some fiber costs more than $t$. Specify it, delete those slots and repeat. The same physical preimages work through all $p$ choices, giving $`b\gt pt`$.

## Sampling instead of listing the spans

Fix **one** test and its vectors in (2). Let $J$ be any set of $k$ labels, $`1\le k\le p`$. At each draw a fresh independent uniform pair $`(x_j,y_j)`$. These are hypothetical intersections, independent of the test. Pick any $`H\subseteq I`$ to put in a common space and write $r$ for the rank of its vectors. For each $`i\in I\setminus H`$ let $`c_i`$ be the probability that the slot is positive at one or more of these $k$ meeting words. The following simultaneous test is necessary:

```math
 k(\ln 2)\left(\frac m2-1-\frac r{2m}\right)
 \ \le\ 2\sum_{i\in I\setminus H}\sqrt{\lambda c_i},
 \qquad \lambda=2^{k/(2m)}-1.                                      \qquad (4)
```

The rank $r$ is paid once in the common space. One can use all remaining labels of a prefix, and $H$ can include frequent slots from any of them. The union frequency is $`c_i=1-\prod_{j\in J}(1-\Pr[z_i(j,x_j,y_j)\gt0])`$. The inequality uses one vector per slot even when different labels need it.

Omit zero frequencies. Independently of the words, include each other slot in $R$ independently with probability $`\pi_i=\exp(-u_i)`$ where $`u_i=\sqrt{\lambda/c_i}`$. Given the words, the chance of including every needed slot outside $H$ is the exponential of minus the sum of their $`u_i`$. By Jensen the unconditional probability is at least

```math
 \exp\left(-\sum_i c_i u_i\right)=\exp\left(-\sum_i\sqrt{\lambda c_i}\right).
```

Conversely, given $R$, success puts **all** $k$ readings in one fixed space of dimension at most $`r+|R|`$. Apply (3) independently and average. The success probability is at most

```math
 2^{k(1-m/2+r/(2m))}\,\mathbb E(1+\lambda)^{|R|}
 = 2^{k(1-m/2+r/(2m))}\prod_i(1+\lambda\pi_i)
 \le 2^{k(1-m/2+r/(2m))}\exp\left(\sum_i\sqrt{\lambda c_i}\right).
```

Here $`\lambda e^{-u_i}\le\lambda/u_i=\sqrt{\lambda c_i}`$. Comparing proves (4). This charges probability of use without encoding a slot index.

## Cost through the sequence

At a fixed test define $`\alpha_{ij},\beta_{ij}`$ as the fractions of left and right words, respectively, whose fibers at label $j$ contain a positive value of slot $i$. The support need only be **contained** in the product of the two projections. Taking $`J=\{j\}`$ and $`H=\varnothing`$ in (4) gives, simultaneously at every label,

```math
 T\le\sum_{i\in I}\sqrt{\Pr[z_i(j,x,y)\gt0]}
 \le\sum_{i\in I}\sqrt{\alpha_{ij}\beta_{ij}}
 \le\sum_{i\in I} h_{ij},\qquad h_{ij}=(\alpha_{ij}+\beta_{ij})/2.     \qquad (5)
```

For any current prefix, complete it once. The surviving set includes this completion's $I$. At the next label a uniform side and word therefore cost at least $T$ in expectation by (5). Choose a proposal costing at least $T$, discard its slots and continue with a new completion. No discarded slot can be charged again. The final test still has $a$ or more available slots. This proves the first bound of (1). More generally one can set aside a fixed pool of $f$ slots for **the entire sequence**, ignore it in each new charge, and use (4) with $`r\le f`$. The same argument then gives

```math
 b\ \ge\ \max(a,f)+
 pT\max\left(0,1-\frac{f}{m(m-2)}\right)
 \qquad (0\le f\le b).
```

Indeed the pool together with final availability occupies at least $`\max(a,f)`$ slots disjoint from the charges. This particular allowance alone gives no improvement at $`f\gt0`$.

For the second bound draw the test uniformly and independently over labels. The fixed section is essential here. With $`s_i=\sum_j h_{ij}`$, a slot survives with probability $`\prod_j(1-h_{ij})\le e^{-s_i}`$. Summing (5) over labels, then averaging, gives

```math
 pT\le\sum_{i=1}^b s_i\prod_j(1-h_{ij})\le b/e.
```

No randomization is charged to the designer. The random choices are only a proof device.

## Boundary and comparison

Equation (4) constrains the joint realization. Bound (1) already follows from its single-label cases, the common preimages and availability. A better exponent would require another constraint or a stronger estimate. For $`K+H'`$ with a varying optimizing translate, the same original atom need no longer have a single slack column across tests. Even if one test gives (2) on its translated atoms, the prefix and survival accounting across those tests then lacks the fixed supports. A common optimizing translate throughout suitable perturbations would restore that argument. No unrestricted positive or signed bound follows.

The [one-bank degree test](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-180002-bank-rows.md) at `63303b0d005cf0c4a10ddb36562960cb22c4cfb1` uses a density hypothesis for its cubic order. Here pointwise recovery on two opposite fibers permits (5) with arbitrary slots. Braun, Fiorini, Pokutta and Steurer, [Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7), relate nested polyhedra to nonnegative factorization. We use ordinary LP duality on a designer-dependent pair of tight perturbations. Natarajan Ramamoorthy and Rashtchian, [Theorems 2–3 and Lemma 14](https://arxiv.org/pdf/1910.11921v1), study rank-one binary queries and cell sampling for systematic structures over the binary field. We pay projected fiber incidences in a real dictionary with no systematic coordinates. The [spanning-tree lower bound, Theorems 4–6](https://hexagonmath.org/pdf/2612.04008v1#page=3) of Pelleriti and Pokutta concerns actual numerical subtour slacks, with different tight rows and columns. These are comparisons only. This hand proof uses no preprint premise and makes no priority or independent-review claim.
