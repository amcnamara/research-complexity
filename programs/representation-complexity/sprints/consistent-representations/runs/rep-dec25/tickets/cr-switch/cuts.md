# A sign test on arbitrary target vectors

**COINS · cr-switch · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC · candidate.** For a particular optional-switch source, every small target needs quadratic identities of large rank on its reachable vectors. The identities compare weighted sums of the actual squared output energies at different futures. Each comparison holds on every actual prefix and fails by a definite amount in a positive fraction of independent directions of the prefix span. No local rule for choosing the amplitudes is assumed.

This yields a **restricted** lower bound. It also shows exactly why extending each energy comparison from reachable rows to their whole span would be unsafe. Even an easy subfamily with a fixed menu of weights requires the identities.

## Source, rank and conclusion

Use $n$ data bits and $`n-1`$ switch bits. Start and end with all-ones boundary vectors. From left to right use the tables

```math
D_i(x_i)=\begin{pmatrix}1&0\\[0pt]0&R_i^{x_i}\end{pmatrix},
\qquad R_i\ge 8,\qquad
S_j(0)=I,\qquad S_j(1)=M=\begin{pmatrix}1&1\\[0pt]1&2\end{pmatrix}.
```

Every gap has its own switch. The $`R_i`$ can be unrelated and arbitrarily large. Let $P$ be the resulting scalar. Use any one full binary tree for compatible signed real amplitudes $`F=(f_1,\ldots,f_m)`$ with $`\lVert F\rVert_2^2=P`$ pointwise. Charge $S$ edges for the expanded squares and sum, including sharing.

The following restriction will be chosen using only the tree. It retains $`3h+1`$ data bits for $`h=\lfloor(\lceil\sqrt n\rceil-1)/3\rfloor`$. After the first $`3i`$ of these, let

```math
v_i(x)=(F(x,y))_y,\qquad V_i=\mathop{\mathrm{span}}\nolimits_x v_i(x),\qquad
r_i=\dim V_i,\qquad 0\le i\le h .
```

Each row is indexed by **all** remaining words $y$ and output coordinates. The last data bit is still free at $`i=h`$. Let $`H_y`$ on $`V_i`$ be the squared Euclidean norm of the coordinates selected by $y$, so $`H_y(v_i(x))=P(x,y)`$ on this restriction. Call a real linear combination of the $`H_y`$ a relation when it vanishes on every $`v_i(x)`$.

For each $`i\lt h`$ we construct a positive definite form $`G_i`$, a positive mixture of the $`H_y`$, and two relations $`E_{i0},E_{i1}`$. Let $`e_{id}`$ count the eigenvalues of $`E_{id}`$ relative to $`G_i`$ which are at most $`-1/4`$, with multiplicities. Then

```math
2 r_i\le r_{i+1}+e_{i0}+e_{i1},\qquad r_i\le 8 r_{i+1} . \qquad (1)
```

Let $J$ count steps where at least one relation has $`e_{id}\ge r_i/4`$. Put $`N=2n-1`$. The result for the explicit target is

```math
J\ge \frac{h\log(3/2)-(1+\lfloor\log_2 N\rfloor)\log(S+1)}{\log 12}. \qquad (2)
```

In particular $`S=\mathrm{poly}(n)`$ forces $`J=\Omega(\sqrt n)`$. If all such energy relations extend to the entire span, or even if their ranks are all less than $`r_i/4`$ at each tested step, then $`S+1\ge \exp(\Omega(\sqrt n/\log n))`$. The rank condition only concerns two specified relations per step on a single restriction. It is sufficient, for example, that the outer products of the reachable rows span the symmetric matrices on each $`V_i`$. This is an extra hypothesis.

## Choosing the restriction after seeing the tree

Order the leaves recursively, visiting the child with more leaves first, breaking ties arbitrarily. At any proper prefix the completed leaves are a disjoint union of whole subtrees, one for each right turn on the path to the next leaf. Each such turn enters a subtree of at most half the previous size. At most $`\lfloor\log_2 N\rfloor`$ subtrees are needed.

The order on the data indices has an increasing or decreasing subsequence of length at least $`\lceil\sqrt n\rceil`$. Indeed, label each position by the longest increasing and decreasing lengths ending there. No pair of positions gets the same two labels. Use the first $`3h+1`$ entries of such a subsequence. Reversal is harmless since all matrices are symmetric and the boundary vectors agree. Set all unused data to zero. Use identity switches except for one $M$ between retained positions $`3i+2`$ and $`3i+3`$ for each $`0\le i\lt h`$. The gaps are disjoint and this leaves one restriction for the whole proof.

For each retained prefix take the corresponding original prefix in the target leaf order, fixing the deleted variables on either side. For one amplitude its row rank is at most $`(S+1)^{\lfloor\log_2 N\rfloor}`$. To see this, stop its computation on the scopes of the completed subtrees. Expanding the remaining sums and products writes the amplitude as a linear combination of products of one gate per completed subtree, with coefficients depending only on the exterior. Smoothness and the prescribed splits give exactly those scopes. A single amplitude has at most $`S+1`$ reachable gates under the explicit multiplication convention. Every reachable gate occurs in a diagonal pair in the compiled square. This is the [same edge convention](../cr-scope/scope.md#edges-and-sharing) at `53fe687748feab72029df70c98ab5ecc5ab58c3d` as in [Loconte, Mengel and Vergari, Definitions 1–4](https://arxiv.org/pdf/2408.11778v3#page=2). The final sum gives $`m\le S+1`$, allowing a single output. Concatenating the $m$ matrices gives

```math
r_i\le (S+1)^{1+\lfloor\log_2 N\rfloor} . \qquad (3)
```

Sharing and fixing variables can only reduce the required expansion count. In particular this argument does not assume a prefix target or a small rank on the original chronological cuts.

## A signed readout of the next block

Fix one step. Write $`(p,q)`$ for the exact row arriving at the next triple on a given prefix. Name the three strengths $`A,B,C`$ and that of the following probe bit $L$. Thus the triple gives $`D_A(a)D_B(b)M D_C(d)`$ in the evident strength notation. For each $d$ let $`K_d:V_i\to V_{i+1}`$ select the suffix slice with triple $`10d`$. It is linear and sends every actual row to the corresponding extended row. After the triple the exact state is

```math
(X,C^dY),\qquad X=p+Aq,\qquad Y=p+2Aq .
```

Read the next bit, fixing every bit after it to zero. The positive column after that bit is $`a_0(1,r)^\top`$ with $`a_0,r\gt0`$. On $`V_{i+1}`$ let $`U_0,U_1`$ be the two indicated future energies divided by $`a_0`$. On an actual extended row the values are $`X+r C^dY`$ and $`X+rL C^dY`$. Define the same signed quadratic form for both choices of $d$,

```math
H=\frac{U_1-U_0}{r(L-1)}-4\frac{L U_0-U_1}{L-1} .
```

On actual rows this reads $`C^dY-4X`$. Therefore the two forms $`N_0=-H\circ K_0`$ and $`N_1=(H\circ K_1)/C`$ on $`V_i`$ have values

```math
N_0=3p+2Aq,\qquad
N_1=(1-4/C)p+(2-4/C)Aq . \qquad (4)
```

The equality here and in the following comparisons is initially **only on reachable rows**. The next step quantifies the cost of treating it as an identity of quadratic forms.

## A comparison using positive mixtures

Each suffix $y$ has a positive coefficient pair $`(a_y,b_y)`$ giving $`P(x,y)=a_y p+b_y q`$. Two such pairs are obtained by using respectively $00$ and $11$ as the first two bits, with every other remaining bit zero. Up to a common positive factor the pairs are

```math
(1,\theta),\qquad (1,AB\theta),\qquad 1\le\theta\le2 .
```

Indeed the common column begins with the full-rank switch $M$, which sends any positive column to one with second coordinate between the first and twice the first. Write $`J_0,J_2`$ for the two corresponding forms divided by that common factor.

The pair $`(1,A)`$ lies strictly between the two rays. Thus there is a combination $G$ of the $`H_y`$ with **every coefficient positive**, giving $X$ on actual rows. Explicitly, subtract a sufficiently small positive multiple of the sum of all pairs from $`(1,A)`$. The remainder is still strictly inside. Express it as a positive combination of the displayed pairs, use those coefficients on $`J_0,J_2`$ and restore the multiple of the sum of all $`H_y`$. This $G$ is positive definite since the slices cover every row coordinate. One can use any such choice.

Both $`N_d-G/4`$ on actual rows are also strictly inside these rays. After multiplying by $4$ and $`4C`$ respectively their coefficient pairs are

```math
(11,7A),\qquad (3C-16,(7C-16)A).
```

The first slope is $`7A/11`$. The second lies between $`A`$ and $`5A`$ for $`C\ge8`$. Both slopes are strictly between $`\theta`$ and $`AB\theta`$ since $`A,B\ge8`$. Hence on the actual rows $`N_d-G/4`$ equals a nonnegative combination $`T_d`$ of $`J_0,J_2`$. Using the unique coefficients from the two rays defines $`T_d`$ on the entire space, where it is positive semidefinite. Set

```math
E_{id}=N_d-G/4-T_d,\qquad G_i=G . \qquad (5)
```

All the forms in (5) are linear combinations of energies of specific futures at this cut. By construction $`E_{id}`$ vanishes on every reachable row. There is no assertion that a null quadratic value makes the vector a kernel vector.

## Paying for the two signs

Use $G$ as the inner product, and project onto the eigenspaces of $`E_{id}`$ with eigenvalue at most $`-1/4`$. Call the projection $`D_d`$, of rank $`e_{id}`$. On nonzero vectors in its kernel the corresponding $`N_d`$ is strictly positive by (5). Thus $`H(K_0 v)\lt0`$ on nonzero vectors in the first kernel, while $`H(K_1 w)\gt0`$ on nonzero vectors in the second kernel. Consequently

```math
(v,w)\longmapsto (K_0v-K_1w,D_0v,D_1w)
```

is injective. Equality of the first two images under $`K_0,K_1`$ in the kernel would contradict the signs, including the case of just one nonzero vector since $`H(0)=0`$. This gives the first inequality of (1). The second holds because keeping all eight triple slices embeds $`V_i`$ into eight copies of $`V_{i+1}`$.

Since $`r_0=1`$, applying (1) gives $`r_h\ge(3/2)^{h-J}8^{-J}`$. Combining with (3) proves (2). If all relations in (5) are identically zero on the span, the stronger growth $`r_h\ge2^h`$ holds. All statements concern the intrinsic vectors of future outputs. Adding unreachable internal coordinates cannot change the test.

## What the extra premise costs

The test concerns only the **linear extension of future energy identities**. In model terms, suppose two nonnegative mixtures of suffix energy tests that agree on every prefix must give the same value on every vector in the row span. Splitting a signed relation into positive and negative parts shows this implies zero defects in (5). Even allowing errors greater than or equal to one quarter of $G$ in fewer than a quarter of the independent spectral directions per test forces the restricted size lower bound. More precisely, it suffices to exclude $`r_i/4`$ eigenvalues at or below $`-1/4`$ in each step and sign. The intrinsic conclusion (2) needs no such premise.

For a direct control take $`R_i=8`$ for all $i$. The entire optional-switch source then has a polynomial-size compatible list by the [fixed-menu argument](../cr-words/ratios.md#counting-directions-without-a-magnitude-bound) at `8b6d0ca50bb5abd4022065a69bf398527d230ee3`, or the [independently reviewed bounded-range theorem](../cr-joins/review.md) at `c81ba0cdc223e095732b1c2371513354502855a9`. In particular these large defects must occur in small targets. This control prevents using (2) as an unrestricted lower bound.

There is also a control specific to the restriction. On the retained inputs the stretches between consecutive nonidentity switches have bounded length. In either direction each such switch puts the ratio of the two maximum path weights in $`[1/2,2]`$, by comparison of the entries in its rows or columns. A stretch of at most three bits then has at most eight possible multiplicative changes to this ratio. There are only constantly many occupied dyadic bins at each cut, even for unrelated strengths. Thus [the direction criterion](../cr-words/ratios.md#counting-directions-without-a-magnitude-bound) gives a polynomial-size exact list on that restriction alone. This is an intrinsic limitation of deriving an unconditional separation from this pattern. No efficient simultaneous treatment of all optional unbounded stretches follows.

**Attribution.** The [rectangular composition test](../cr-build/defect.md#when-only-reachable-states-obey-the-norm-law) at `9c79bbde58e6ae68cf9070860b9518946ee1fc87` also prices large quadratic defects, for repeated multiplication by raw additive choices. [The orthogonal transport criterion](../cr-joint/train.md) at `efa1be87be07838a5b4024691bf266f7836f8a6f` uses uniformity over weights and incoming vectors. Here the two signed comparisons concern the fixed matrix $M$, actual amplitudes after arbitrary redesign and tests of the outputs alone. The restriction, sign argument and interpretation above are hand deductions.

## Verification and a finite failure of extension

For the seven retained data bits with strengths eight, let the vector be the scalar positive root, with no size claim. At the first cut after three bits and the second after six, the rows obtained by varying bit three are independent. Indeed, fix all other bits except bit seven to zero. The table **before** taking roots is

```math
\begin{pmatrix}13&69\\[0pt]76&426\end{pmatrix}.
```

Its determinant is $294$, so the two rows remain nonproportional after positive entrywise roots. The second cut has just two suffixes, hence $`r_2=2`$ and $`r_1\ge2`$. Formula (1) forces $`e_{10}+e_{11}\ge2`$. Even this finite exact list violates extension. It can be written as a structured table on any tree by a sum over complete assignments.

[The exact replay](cuts.py) run here with `python3 -B cuts.py` checks the table, 256 order and pinning cases and 3,584 cut-word pairs for constant, rational and widely varying strengths. It constructs the positive reference mixture and the two nonnegative residual combinations, and checks (5) using direct multiplication. These are finite examples.

[Cut.lean](Cut.lean) checks the readout equation after clearing denominators, the strict cone inequalities and the injection bound given the two kernel signs. From the repository root with Lean 4.19.0 and the built sibling Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b` run

```sh
ticket=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-switch
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Cut.lean")
```

All three axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. The tree reduction, choice of energy forms and spectral projections, growth and application to circuit size remain hand proofs. Pending independent review. No priority conclusion.
