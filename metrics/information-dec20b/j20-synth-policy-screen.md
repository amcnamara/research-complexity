# Screening signed matrix products under feedback

SYNTH · `j20-synth-policy-screen` · 21 December 2026 UTC · start `830587aa9` · for RANK `j20-rank-controlled-reconstruction`

## Statement

Let $`A_{a,y}`$ be explicit rational $`r\times r`$ matrices for each action $a$ and outcome $`y\in\{1,\ldots,q\}`$, with both alphabets finite and nonempty. Entries may have either sign. A policy chooses an action at each internal node using the outcomes already observed. For depth $t$, let $`A_{\pi,w}`$ be the product along outcome word $w$ under policy $`\pi`$, first action on the right. Set

```math
 F_t(x)=\max_\pi\sum_{|w|=t}\|A_{\pi,w}x\|_1 .
```

For fixed $r$ and $`n\ge1`$, in deterministic time polynomial in $n$ and the input bit length, one can compute symmetric rational lists $`H_t`$ for all $`0\le t\le n`$ satisfying **simultaneously for all real columns** $x$

```math
 \tfrac12 F_t(x)\le (1-1/(2n))^t F_t(x)
 \le p_t(x):=\max_{h\in H_t} h^\mathsf{T}x
 \le F_t(x).
 \qquad (1)
```

Thus $`2p_t`$ gives an upper certificate, and zero is exact. Rational queries take polynomial bit time in the same parameters and query length. The claim is polynomial in the numerical horizon. For a matrix input with a fixed number of columns and entrywise absolute sum, stack the columns and use block diagonal copies of each map. This enforces a **common** policy across the columns. Summing separate maxima can change the objective.

## One step

Take $`H_0=\{-1,1\}^r`$. Independent continuation choices after each observed $y$ give

```math
 F_{t+1}(x)=\max_a\sum_y F_t(A_{a,y}x).
```

Randomization cannot improve this maximum since conditioning on a full tape gives a deterministic policy. Replace $`F_t`$ by $`p_t`$. The resulting function is the support function of

```math
 K=\mathrm{conv}\bigcup_a\left(\sum_y A_{a,y}^{\mathsf T}\mathrm{conv}(H_t)\right),
 \qquad S=\bigcup_{a,y} A_{a,y}^{\mathsf T}H_t ,
```

where the sum is Minkowski addition. For a support query, maximize separately in each transformed list for a given action, sum those maximizers, then take the best action. This uses a scan of the transformed lists. It never enumerates the possible tuples of continuations.

All summands contain zero by symmetry. Thus $`S\subseteq K`$, and $S$ spans $K$. If the span is zero set $`H_{t+1}=\{0\}`$. Otherwise let $b$ be its dimension. Select $b$ independent coordinate rows of the matrix with columns $S$, then $b$ columns maximizing the absolute determinant on these rows. Use these original columns as a basis on the span. Cramer's rule bounds all coordinates of $S$ in this basis by one in absolute value. Hence in basis coordinates

```math
 \mathrm{conv}\{\pm e_i:1\le i\le b\}\subseteq K\subseteq[-q,q]^b.
```

The support $h$ in dual basis coordinates satisfies $`h(u)\ge1`$ for $`\|u\|_\infty=1`$ and is $`bq`$-Lipschitz in that norm. Take every grid point of denominator $`m=4nbq`$ on the boundary of the dual unit cube. For each grid point $v$ retain an exact support maximizer $`z_v`$ from the scan and its negative, stored in original coordinates. These are $`H_{t+1}`$. For any unit direction $u$ there is such a $v$ within $`1/m`$ by keeping a saturated coordinate fixed. In basis coordinates

```math
 u^\mathsf{T}z_v\ge h(v)-bq/m\ge h(u)-2bq/m
 \ge (1-1/(2n))h(u).
```

Every original query restricts to a linear functional on this span. Homogeneity gives the bound for nonzero restrictions, and both supports vanish on the annihilator. The step's relative loss therefore holds in all directions. The recursion is monotone and homogeneous under a common nonnegative factor. Induction gives (1) by Bernoulli's inequality.

## Bit accounting

There are at most $`4b(2m+1)^{b-1}`$ retained points including negatives, counting the faces separately. For fixed $r$, even exhaustive search of the basis minors is polynomial. Take $D$ to be the product of the input matrix denominators and $L$ the maximum of one and the absolute entries. After $t$ steps, $`D^t`$ clears all retained denominators and each entry has magnitude at most $`(qrL)^t`$. Indeed a retained point is a signed sum of actual transformed children, with one child per outcome. Its numerator needs $`O(1+t\log(2DqrL))`$ bits with this common denominator. The basis transform and grid comparisons require only fixed-order determinants on these integers and multiplication by grid coordinates. Their denominators never enter the stored vectors. Arbitrarily small nonzero minors are handled by exact arithmetic.

## Prior scope and checks

[Cassandra, Littman and Zhang, equations (6)–(8)](https://arxiv.org/pdf/1302.1525#page=2) use unions over actions and cross sums over observations in exact partially observed planning. Their pruning uses the belief simplex. Here tests range over signed vectors and require relative accuracy. [Fu v1, Assumption 3.7 and Theorem 3.8](https://arxiv.org/pdf/2609.24235v1#page=13) require an admissible multiset computation for the root zonotope. Taking the hull over actions need not preserve zonotopes. For one outcome in dimension three take one coordinate projection per action. The one-step support is the infinity norm and the dual body is an octahedron. Its triangular faces preclude a zonotope since every exposed face of a sum of segments is a sum of points and segments.

The direct ingredient here is the symmetric support construction of [RANK at `e5d5f17d9`](../information-dec20/i20-rank-repair.md#a-finite-support-calculation). The spanning-list sandwich survives the action hull with the same outcome factor $q$. RANK planned to check the worst adaptive absolute action on individual basis vectors before using a signed candidate. RANK accepted (1) for that step of the reserved controlled reconstruction. No learning or probability repair guarantee follows here.

The [exact two-dimensional controls](j20-synth-policy-screen.py) compare to exhaustive feedback recursion on 1,600 inputs through depth four, including 252 zero targets and a coordinate ratio of $`2^{150}`$. A depth-two example has value four under feedback and two with a fixed action sequence. The [Lean checks](j20-synth-policy-screen.lean) verify scalar grid loss and its accumulation at trust zero. Geometry and bit complexity are by hand. The argument is a direct adaptation of existing methods. Independent review and priority remain open.
