# A quantitative comparison for many transmissions

**Candidate.** In the [binary model](fibers.md), put $`\delta=\min_j p_j`$. Suppose $L\ge3$, $\delta\gt0$ and

```math
h=\frac{N\delta^2}{32}\ \ge\ K+4\log_2 L+26. \qquad (1)
```

Then $T\ge R$, strictly if at least two receivers have reception probabilities below one. This allows perfect receivers and arbitrarily unequal channels. Together with the trivial zero and equality cases this settles the sign for each fixed choice of $K,L,p_j$ once $N$ is large enough. The constants are sufficient only.

The comparison keeps the same $N$ row positions and the same reception pattern on the two sides. It uses no extra transmissions or feedback. The mechanism is to retain a gain from a pair sharing many packets, and bound possible losses only at pairs that actually share something outside the common set.

## Pattern and rank estimates

Fix the masks. Let $C$ be the set common to all, $\mu$ its size, $m_i$ the counts, $b_i=m_i-\mu$, $I_{ij}$ the size of the pair intersection, and $t_{ij}=I_{ij}-\mu$. Put $S=2^K-1$, $s_d=2^d-1$ and $P=\binom L2$. For a pair define

```math
A_{ij}=\{t_{ij}\ge1,\ \text{all }b_l\ge1,\ \text{all }m_l\ge K\}.
```

If some $m_l\lt K$ both successes are impossible. If some $b_l=0$, joint success in either model is exactly the event that the common rows span. Hence we can discard both kinds of patterns. Call a pair with $t_{ij}\ge1$ an edge.

Condition on the common rows and project away their span, leaving dimension $d$. The other rows are still independent uniform vectors, shared according to the remaining masks in the actual law and independent across occurrences for the redraw. Write $g_l=s(b_l,d)$ for individual success, where $s(b,d)$ is the probability that $b$ fresh rows span. Write $D_d$ for the conditional actual joint success minus $\prod_l g_l$.

For any edge $ij$, we have

```math
D_d\ \ge\ \mathrm{Cov}(\mathbf1_{G_i},\mathbf1_{G_j})\prod_{l\ne i,j}g_l -\mathbf1_{\{d\ge2\}}s_d^2\sum_{ab\ \mathrm{edge}}2^{-b_a-b_b}. \qquad (2)
```

Here $G_l$ denotes actual success in the quotient. To prove this, start with the pair, then add one receiver $v$ at a time. Among the earlier receivers let $U$ be its nonneighbors, $V$ its neighbors. Write $H$ for success of all earlier receivers, $H_U$ for success on $U$, and $f_v=1-g_v$. Failure of $v$ is independent of $H_U$ by disjointness. Thus

```math
\Pr(H\cap G_v)\ge \Pr(H)- f_v\Pr(H_U)\ge g_v\Pr(H)-f_v\sum_{a\in V} f_a .
```

Use $f_a\le s_d2^{-b_a}$ by a union bound over nonzero missed linear forms. Each edge is charged at most once. For $d=1$, success is increasing in the independent binary values at all positions. Harris's inequality gives the claim with no error. For $d=0$ it is immediate. Starting from no pair gives (2) with the positive term removed.

Two estimates over the common rows will be useful. Write $d_0=\max(1,K-\mu)$. Then

```math
\mathbb E[\mathbf1_{\{d\ge2\}}s_d^2]\le 2S(S-1)2^{-2\mu},\qquad \Pr(d=d_0)s_{d_0}\ge S2^{-\mu}/4 . \qquad (3)
```

Indeed $s_d$ counts the nonzero forms missed by the common rows. Two different nonzero forms are independent on a uniform binary row. On $d\ge2$, $s_d^2\le2s_d(s_d-1)$. For the second estimate count each missed form and condition the common rows to lie in its hyperplane. Their rank in that hyperplane is maximal with probability at least $1/4$, yielding precisely $d=d_0$. This uses the uniform lower bound on rectangular full-rank probabilities over the binary field. The product of the first two square factors is $3/8$ and the product of the remaining factors is at least $1-\sum_{j\ge3}2^{-j}=3/4$. Rectangular matrices follow by taking a square submatrix of smaller side length.

## Retaining a positive term

For any edge with $t=t_{ij}$ and $b_i,b_j\ge d\ge1$, we claim that

```math
\mathrm{Cov}(\mathbf1_{G_i},\mathbf1_{G_j})\ge 2^{-9}2^{d+t-b_i-b_j}. \qquad (4)
```

Condition on their $t$ shared rows of rank $r$. The two success probabilities $s(b_v-t,d-r)$ for $v=i,j$ are increasing in $r$ and their completions are independent. In particular the covariance is nonnegative for all parameter choices. Put $a=\min(t,d)$, $c=\max(t,d)$. The rank is $a$ with probability at least $1/4$. It is $a-1$ with probability at least $2^{a-1-c}/4$ by exposing $a$ vectors of length $c$, requiring the first $a-1$ independent and the last in their span. The jump in success probability between these ranks equals

```math
s(b_v-t,d-a)\,2^{d-a-(b_v-t)}\ge 2^{c-b_v}/4
```

by the column product for $s$. The covariance is half the expected product of jumps between two independent rank samples. Retain just these two ranks in either order. This proves (4).

For a given pair use either of the following favorable events, both subsets of $A_{ij}$.

1. The intersection $I_{ij}\ge h$ and all but at most one $b_l$ are at least $h$.
2. The common count $\mu\ge h$ and some row seen by the pair reaches everyone except a single receiver $k$.

Denote their union within $A_{ij}$ by $B_{ij}$. In the first case require $d=d_0$. Every $b_l\ge d_0$, and the product of successes off the pair is at least $1/8$. Indeed the possible exceptional receiver succeeds with probability at least $1/4$, and the sum of failure bounds for the others is at most $L2^{K-h}\le1/2$. Apply (2), (3) and (4), using $2^{d_0}\ge s_{d_0}$. The retained term after averaging the common rank is at least

```math
2^{-14}S\,2^{I_{ij}}2^{-m_i-m_j}.
```

In the second case $d_0=1$. In dimension one share just the indicated row first, keeping the others private. Making any row shared can only help in dimension one, as is seen by fixing all the other bits. Require that the pair gets zero on all its other rows and that $k$ succeeds. The probability of these requirements is at least $2^{2-b_i-b_j}/2$. Given all other bits meeting the requirements, sharing this row changes simultaneous success from at most $1/4$ to $1/2$, since both receivers need it and it serves everyone except $k$. Apply (3) to obtain a retained term at least $S2^\mu 2^{-m_i-m_j}/8$.

For each pair use its retained term on $B_{ij}$, and zero otherwise. Average the $P$ resulting lower bounds, charging the error from (2) only once. Thus the difference $D$ at the fixed masks satisfies

```math
D\ge S\sum_{i\lt j}2^{-m_i-m_j} \left(\frac{2^{h-14}}{P}\mathbf1_{B_{ij}} - 2(S-1)\mathbf1_{A_{ij}}\right). \qquad (5)
```

The negative term uses (3) and $b_i+b_j+2\mu=m_i+m_j$. On discarded patterns both sides are zero.

## Averaging including rare patterns

Fix $i,j$ and weight masks by $2^{-m_i-m_j}$, normalizing to a probability measure $Q$. All receptions are still independent. The probabilities $q_v$ under this law equal $p_v/(2-p_v)$ on the pair and $p_v$ elsewhere. In particular $q_v\ge\delta/2$. We will show

```math
Q(B_{ij})\ge 2^{-10}L^{-2}Q(A_{ij}). \qquad (6)
```

In a block of at least $N/2$ rows any count $X$ of independent row events of probability at least $\delta^2/4$ has mean at least $4h$, so $Q(X\lt h)\le 2^h\mathbb E_Q 2^{-X}\le 2^h e^{-2h}\le e^{-h}$. By (1), up to $L+1$ such requirements together hold with probability at least $1/2$.

**Many rows outside the common set.** First suppose that for all but at most one receiver $v$, the probability of receiving a row outside the common set is at least $\delta^2/4$. Call any exception $w$. In the first $\lfloor N/2\rfloor$ positions require that the pair sees a noncommon row and, if there is an exception, that $w$ sees a noncommon row. These events have joint probability at least $Q(A_{ij})/8$. Indeed on $A_{ij}$ mark at most two witness positions and uniformly permute the rows. They land in this block with probability at least $1/8$ since $N\ge 8$. The permuted masks still have law $Q$.

Independently use the last block for at least $h$ pair receptions, at least $h$ noncommon receptions per nonexceptional receiver, and at least $h$ total receptions for $w$ if present. Their probability together is at least $1/2$ by the count bound. This realizes the first favorable event.

**Frequent common rows.** The remaining case has $\prod_v q_v\gt 1/4$. To see the dichotomy, if every $\prod_{u\ne v} q_u\le1/2$, each noncommon reception has probability at least $\delta/4$. If some product exceeds $1/2$ and $q_v\le1/2$ for that index, every other index has noncommon reception probability at least $\delta/4$. Otherwise the full product exceeds $1/4$.

Split off two blocks of $\lfloor N/4\rfloor$ rows each and reserve the rest. On $A_{ij}$ choose a witness row received by $i,j$ and missed by some $k$, then a second row received by $k$ and missed by some $l\ne k$. After a uniform random permutation these land respectively in the first and second blocks with probability at least $1/32$, since $N\ge 16$. By a union bound some fixed $`k\notin\{i,j\}`$ and $l\ne k$ satisfy

```math
Q(k\text{ misses a row in block one and }l\text{ misses one in block two})\ge Q(A_{ij})/(32L^2).
```

Select the first such miss in each block based only on that user's masks there. Require every other user to receive that row, at conditional cost a factor at least $1/4$ per block by independence. In the remaining block require $\mu\ge h$ there, with probability at least $1/2$ independently. This realizes the second favorable event since the two witness rows ensure $b_v\ge1$ for every user. This proves (6) even when partial sharing opportunities are very rare.

Return to the unweighted law. Applying (6) in (5) gives

```math
T-R\ \ge\ S\left(\frac{2^{h-24}}{PL^2}-2(S-1)\right)\sum_{i\lt j}\mathbb E\left[2^{-m_i-m_j}\mathbf1_{A_{ij}}\right].
```

The bracket is strictly positive by (1). If two different receivers can each miss a row, take one row missed only by the first, another missed only by the second and all others common. This gives positive probability to some $A_{ij}$ since $L\ge3$ and $N\gt K$. With at most one imperfect receiver the common rows decide joint success in both experiments. If $\delta=0$, both probabilities vanish regardless of the budget.

The [local calculations](tails.py) check the rank and covariance bounds and a finite pattern comparison. The block argument and the general estimate are analytic. A separate [leading term](asymptotic.md) for interior probabilities identifies the shared missed forms that determine the asymptotic gain.

## Verification boundary

[Tails.lean](Tails.lean) checks the one-receiver extension inequality and the tilted probability identities on rational inputs. [tails.py](tails.py) checks (3) up to dimension and common count twelve, (4) on 2366 parameter choices and (2) on 2174 families of distinct sets at $(N,d)=(3,1),(4,2)$. It checks the normalized tilt for two profiles. The analytic proof applies to real probabilities. Neither the concentration step nor the complete probability argument has been formalized.
