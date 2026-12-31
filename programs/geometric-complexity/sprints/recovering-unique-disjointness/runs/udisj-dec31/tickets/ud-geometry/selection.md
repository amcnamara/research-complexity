# A correlation face avoiding many prescribed spaces

GEOMETRY · [Sprint](../../../../SPRINT.md) · [Pin obligation](../../../../../../OBLIGATIONS.md) · Author argument, independent review and priority open.

**Finding.** A single exposed face can keep a principal projection onto a copy on $k$ bits while its entire direction space avoids $M$ prescribed real spaces of codimension at least $`C n(k+\log(2M))`$. Here $C$ is an absolute constant. Both terms have the right order for this avoidance question at the sprint scale. In particular, a fixed fractional codimension permits **both** linearly many retained bits and exponentially many spaces. A common price then removes every covered direction from the negative face, including motions changing singles and pairs together.

This gives a zero-residual certificate if those spaces cover the eligible negative edges. A small inequality count alone has yet to supply such a cover.

## 1. Selection and use

Write $`C_n`$ for the hull of $p(x)$ listing $n$ bits and their distinct unordered products, $`D_n=n(n+1)/2`$, and $`D=D_n`$. Use base-two logs. Fix $`M,k\ge 1`$ and a list of linear spaces $`V_l\subseteq\mathbb R^D`$, chosen before the exposure. Set

```math
 h=\min_l\mathrm{codim}\,V_l,\qquad t=\lfloor h/(4n)\rfloor,\qquad
 t\ge 2^{34}(k+\log(2M)).                                      \qquad (1)
```

There is a face $F$ of $`C_n`$ and a coordinate selection $P$ of $k$ bits and all their products with

```math
 P F=C_k,\qquad W=\mathrm{span}(F-F),\qquad
 W\cap V_l=\{0\}\quad(1\le l\le M),\qquad
 \dim W\le (16k+1)(16k+2)/2.                                    \qquad (2)
```

The constant in (1) is deliberately loose. Sections 2–4 prove (2). The face uses square penalties on linear equations among bits, then pins, copies and complements. The equations allow several completions per selected word. Every bit is one of the original $n$.

**Price invisible on the face.** For the application, first fix any nonempty real polytope $Q$ and $`R=C_n+Q`$ with lifts costing $`a,b`$ inequalities respectively. Choose the list using both bodies and lifts, then apply (2). Use one price $u$ exposing $F$ in $`C_n`$, chosen generically in $`W^\perp`$ among these prices. This is possible since the penalty price has strict gaps to every outside word and small perturbations in $`W^\perp`$ preserve all ties in $F$. Avoid each tie hyperplane of two vertices of $Q$ whose difference is outside $W$. Each forbidden hyperplane is proper there, and the list is finite. With $`F_X(u)`$ the whole maximizing face, set $`H=F_Q(u)`$. Then

```math
 F_R(u)=F+H,\qquad \mathrm{span}(H-H)\subseteq W.
```

The first equality follows by adding nonnegative support deficits. The second follows by the vertex comparison. In particular the **entire span** of the surviving negative directions meets each listed space trivially.

If every edge of $Q$ lies parallel to some listed space, $H$ is a point $q$. Indeed a positive-dimensional face contains an edge of $Q$. It suffices to cover edges in faces exposed together with a target face of the type constructed below, with the list fixed before selecting that face. Different edges may use different spaces. An arbitrary sum of polytopes each moving in one listed space satisfies the global hypothesis, by applying face addition at a price exposing an edge.

**One certificate.** With $`H=\{q\}`$, adding the attained face equation to any lift of $R$ and selecting $P$ gives exactly $`C_k+Pq`$ with at most $b$ inequalities. Use free equations, affine outputs and possibly unbounded fibers. Pick one preimage per $`p(1_B)+Pq`$, for every $`B\subseteq[k]`$, shared across all rows. For nonempty $`A\subseteq[k]`$ the row $`w_A`$ gives weight one to singles of $A$ and minus two to its internal pairs. Its score on a word is $`2j-j^2`$ for intersection size $j$. The maximum is one on **all** of $`C_k`$. Simultaneous tightening retains all selected points and stays inside this translated body, so it preserves the exact support on each row. Thus $L=1$, $`\lambda_A=1`$ and $`\delta_A=0`$ with slack $`(1-j)^2`$ everywhere, for any choice of these preimages. In the original space, for sufficiently large $N$ all rows $`Nu+P^\top w_A`$ first select the maximizing faces at $u$ on both summands, by the finitely many strict vertex gaps. The common term is constant on $F$, so these are true whole-body supports with the same slacks.

By [Kaibel and Weltge, Theorem 1, v6, 25 February 2016](https://arxiv.org/pdf/1307.3543v6#page=3) ([published](https://doi.org/10.1007/s00454-014-9655-9), program dependency C1), the ordinary copy forces

```math
 b\ge (3/2)^k.
```

Their full symmetric matrix is linearly equivalent by filling both triangles and putting singles on the diagonal. This conclusion bypasses any shifted-matrix theorem. In particular $`k=\lceil24\log D\rceil`$ suffices for the sprint target under the cover hypothesis. Separately the [triangular review](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-triangular/review.md) at `51bd3f021dbd662e7dede1b4febe4adab645cb2a` gives $4(G+1)$ total inequalities from $G$ physical binary maxima with signed affine reuse on all real prices. The same lower bound on that total follows **if** its resulting negative summand meets the hypothesis. This gives no unconditional increase over the counting benchmark.

## 2. An affine slice with many binary words and dense real directions

Put $m=16k$. We need a $k$ by $m$ nonnegative integer matrix $B$ and vector $`b_0`$ such that

* every nonzero real vector in $`\ker B`$ has support larger than $`2^{-12}m`$,
* the binary solutions of $`Bx=b_0`$ realize all patterns on some $k$ positions.

For each column throw eight independent balls uniformly into its $k$ rows, recording multiplicities. A kernel vector supported on $s$ columns requires at most $4s$ occupied rows among their $8s$ balls, since a row with a single ball would force that column's coefficient to vanish. For $`1\le s\le 2^{-12}m`$ the probability of this occurring somewhere is at most

```math
 \binom ms\binom{k}{4s}(4s/k)^{8s}
 \ \le\ \left[e^5 4^4 (m/k)^4(s/m)^3\right]^s
 \ \le\ (1/16)^s .
```

The sum is less than one. Fix a successful matrix. The number of possible $Bx$ on bits is bounded by the product of the row sums plus one in each factor, hence by $`(1+8m/k)^k=129^k`$ by AM–GM. Some fiber has more than $`2^{8k}`$ words. It shatters $k$ positions since a family shattering fewer has size at most $`\sum_{i=0}^{k-1}\binom mi\le (em/k)^k\lt 2^{8k}`$. For the first inequality split the family on its last bit. Its size is the sum of the union and intersection sizes of the two projections. Any set shattered by the intersection extends by the last bit, so induction gives the binomial recurrence, with the empty family and zero coordinates as base cases. The numerical estimate follows by weighting the binomial sum by powers of $`k/m`$.

Use spins $`z_i=1-2x_i`$ and homogenize by $`z_0=1`$. Let

```math
 U=\{(z_0,z)\in\mathbb R^{m+1}:Bz=(B\mathbf1-2b_0)z_0\},\qquad
 E=U^*,\qquad r=\dim E\le16k+1 .
```

Write $`X_0,\ldots,X_m`$ for the coordinate forms on $U$. Independently for each remaining index $i$, choose $`X_i`$ as follows. With probability $`1/2`$ take $`X_0`$, otherwise take a uniform form among $`X_1,\ldots,X_m`$. Multiply the result by a fair independent sign. For any proper affine hyperplane $J$ of $E$,

```math
 \Pr[X_i\notin J]\ge\eta,\qquad \eta=2^{-14}.                    \qquad (3)
```

Indeed its equation evaluates the random form at a nonzero vector of $U$. If the zeroth entry is nonzero the first branch suffices. Otherwise the second branch finds a nonzero entry with probability greater than $`2^{-12}`$ conditional on that branch. When the entry is nonzero at least one sign misses the prescribed value.

Give the last $n-m$ spins the values of these forms on the first spins. The fiber and each new relation are affine equations on the original bits. Maximize minus the sum of their squared discrepancies, reducing bit squares to singles and dropping the constant. All words outside these equations lose strictly. The exposed face $F$ projects by the shattered positions to $`C_k`$. There is no assumption that one chooses a preferred completion when taking the face.

In coordinates $`z_0z_i=1-2x_i`$ and $`z_i z_j=1-2x_i-2x_j+4x_i x_j`$, the affine change has invertible linear part. Transport all direction spaces by that part. Every direction of $F$ belongs to the image of the map

```math
 S\longmapsto \big(S(X_i,X_j)\big)_{0\le j\lt i\le n}
 \quad\text{on symmetric bilinear forms on } E.                 \qquad (4)
```

Indeed an individual spin word $`v\in U`$ gives the form $`(f,g)\mapsto f(v)g(v)`$. This proves the dimension bound in (2). We will make even the larger image in (4) injective modulo each listed space.

## 3. One random vector tests many symmetric forms at once

Let $X$ have the finite law (3). Suppose $K$ is any space of symmetric bilinear forms on $E$ of positive dimension $d$. Fix any injective linear $`J:E^*\to Y`$ and any linear $`A:K\to Y`$. For $`x\in E`$ consider the linear map on $K$

```math
 T_x(S)=A(S)+J(S(x,\cdot)).
```

With $`\gamma=2^{-9}`$ we claim

```math
 \Pr[\mathrm{rank}\,T_X\ge\gamma\sqrt d]\ \ge\ \eta/2.          \qquad (5)
```

The offset $A$ can couple every form to all previous tests. Put $`q_0=\gamma\sqrt d`$. Suppose instead that outcomes of rank below $`q_0`$ have probability greater than $`1-\eta/2`$. By (3) those outcomes affinely span $E$. Choose one such $`x_0`$ and a basis $`v_j=x_j-x_0`$ from them. Each evaluation $`S\mapsto S(v_j,\cdot)`$ has rank less than $`2q_0`$ by differencing $`T_{x_j}`$ and $`T_{x_0}`$ and using injectivity.

Starting with $K$, set these evaluations to zero successively. The ending space is zero. If $p$ steps give a positive dimension drop, then $`d\le 2q_0p`$. For each such step $j$ choose $`S_j`$ killed by every preceding evaluation with $`S_j(v_j,\cdot)\ne0`$. Now evaluate at $`X-x_0`$. By symmetry the functionals $`S_j(X-x_0,\cdot)`$ vanish on earlier basis vectors. Each has nonzero entry on its own basis vector with probability at least $`\eta`$, by (3). The expected number of such entries is at least $`\eta p`$, so with probability at least $`\eta/2`$ at least $`\eta p/2`$ entries are nonzero. No independence between entries is required.

On this event the corresponding functionals are independent by triangularity. Hence

```math
 \mathrm{rank}(T_X-T_{x_0})\ \ge\ \eta p/2
 \ \ge\ \eta d/(4q_0)\ \gt\ 2q_0 ,
```

where $`8\gamma^2\lt\eta`$. Since $`T_{x_0}`$ has rank below $`q_0`$, this contradicts the assumed probability. This proves (5).

## 4. Turning codimension into independent tests

We use a tail estimate twice. In $t$ trials with conditional success probability at least $`p_0`$ at every history, the probability of fewer than $`a_0`$ successes is at most $`\exp(a_0-p_0 t/2)`$. Indeed each conditional expectation of $`e^{-I}`$ for the next success indicator $I$ is at most $`1-p_0(1-e^{-1})\le e^{-p_0/2}`$. Multiply by conditioning successively and use Markov's inequality. Count steps after reaching the goal as successes.

Fix one listed space $V$ in spin coordinates. In its annihilator keep only equations using pairs of the random indices $`m+1,\ldots,n`$. This loses at most $(m+1)n$ dimensions. By (1) at least $3nt$ independent equations remain. Order pairs $`(i,j)`$ with $`i\gt j`$ lexicographically by $i$ then $j$. Take an echelon basis with distinct **last** nonzero entries normalized to one. There are at least $t$ different first indices $i$ each carrying at least $t$ pivots. Otherwise the count is at most $2nt$. Choose $t$ such indices and $t$ pivots per index, all before the draws.

For a fixed chosen $i$, each of its selected equations on (4) has the form

```math
 S(X_i,Y_j)+A_j(S)=0,\qquad Y_j=X_j+\sum_{m\lt l\lt j} c_{jl}X_l ,        \qquad (6)
```

where $`A_j`$ uses only pairs of indices strictly before $i$. In increasing order of the selected $j$, condition on all draws strictly before $j$. Until the $`Y_j`$ span $E$, each new $`Y_j`$ increases the rank with conditional probability at least $`\eta`$ by (3). Thus failure to span has probability at most $`\exp(r-\eta t/2)`$ per chosen $i$.

Next process the chosen $i$ in increasing order, revealing all intervening draws. Just before $`X_i`$ is drawn, the kernel $K$ of all **previously processed** equations and all the $`Y_j,A_j`$ for this row are fixed. If the $`Y_j`$ span $E$, then $`J(f)=(f(Y_j))_j`$ is injective. For $`d=\dim K\gt0`$, (5) gives conditional probability at least $`\eta/2`$ that adding this row of equations reduces $d$ by at least $`\gamma\sqrt d`$. Such a reduction decreases $`\sqrt d`$ by at least $`\gamma/2`$. Initially $`\sqrt d\le r`$.

For the tail estimate count a failed span or an already zero kernel as an automatic success. This avoids conditioning on any future span event. Unless a span fails, $`2r/\gamma`$ successes suffice to reach zero. Thus the chance of a nonzero kernel for this space is bounded by

```math
 t\exp(r-\eta t/2)+\exp(2r/\gamma-\eta t/4).                         \qquad (7)
```

This is less than $`1/M`$ in (1). For example $`\ln t\le 2^{-17}t`$ there, and $`2r/\gamma\le 2^{15}k\le 2^{-19}t`$. A union bound selects one face working for all the spaces. The echelon bases and the argument discarding equations can differ by space. The bits, price, projection, translation and lifted columns in Section 1 are each chosen just once.

## 5. Obstructions to improving the selection order

These lower examples concern **avoidance by the entire face span**. They apply even if the map onto $`C_k`$ is an arbitrary affine projection. Such a face must contain at least $`2^k`$ distinct generating words since each projected vertex needs a preimage vertex.

**One space.** Let $`s=\lfloor k/2\rfloor`$ and suppose $`k\gt 2\log(n+1)`$. Use the space of directions zero on all singles and all pairs touching a fixed set of $s$ bits. This has codimension $`D_n-\binom{n-s}{2}=\Theta(nk)`$ for growing $`k\le n`$. At least $`2^{k-s}\gt n+1`$ face words agree on the chosen bits. Their original bit vectors have an affine dependence. On the correlation vectors the same combination has zero singles and zero incident pairs. To ensure a **nonzero** combination, observe that if every such dependence vanished on all products, the space of functions on these words spanned by one and the bit readings would be closed under multiplication. It would contain every point indicator by multiplying literals. Its dimension would exceed $n+1$, impossible. Thus even one such space hits the direction span. The size condition on $k$ matters when the words can be affinely independent on singles.

**Many spaces.** Take $`3\le s\le n/2`$. For each ordered pair of binary patterns on a fixed $s$ positions, allow the singles and the internal pairs on both parts to vary arbitrarily. On the crossing rectangle require each column on the $s$ positions to lie in the span of those two patterns. These $`4^s`$ spaces have codimension at least $(s-2)(n-s)$. Every difference of two words belongs to one space, as its crossing rectangle is a difference of two outer products. Thus already these spaces hit every positive-dimensional face. One can repeat spaces to fill a larger list. This shows the $`n\log M`$ scale for growing $`\log M=O(n)`$ up to saturation. It also applies to $`Q=C_n`$, whose ordinary lift is itself expensive. Neither lower example rules out arbitrary extraction with tightening.

**Comparison.** The [signed partition bound and hub example](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shallow-image/blocks.md) at `4fb0c1f3ce447158382aca48a71d56ee2f2c2d13` give sufficient codimension of order $`nk\log(kM)`$ and a corresponding obstruction for certain polynomial lists and pure partitions. The [star quotient argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-110827-star-directions.md) at `2a54c4476051ce7bc859d905f1bb15bb99fa2ced` controls free singles modulo one common space plus small exceptions. Its fixing can leave pure internal pairs. Here unrelated spaces can be nearly full, and every motion in each is excluded. The distinction is the added fiber equation on the repeated variables and the symmetric rank estimate with an arbitrary offset in (5). No paper or internal argument is used as a premise for (2).

[Aboulker et al., Observation 5, v2](https://arxiv.org/pdf/1806.00541v2#page=2) already use correlation face projections for graph minors. [Guo, Theorem 1.6, v3](https://arxiv.org/pdf/2105.02908v3#page=4) and [Andrews and Garg, Theorems 1.4–1.5, v1](https://arxiv.org/pdf/2605.05621v1#page=3) treat explicit families of subspaces avoiding varieties. The restriction in (2) is that the subspace comes from a genuine exposed binary correlation face retaining a specified size of correlation image. This proof uses random choices for existence and claims no efficient construction or priority.
