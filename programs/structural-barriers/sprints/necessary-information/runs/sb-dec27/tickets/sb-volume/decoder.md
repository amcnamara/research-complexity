# A common binary decoder at the maximum side size

**Candidate for the decoder obligation.** This concerns the geometry of the sides on a single axis. Any selection of products made from them can use the same decoder. Finding enough products at the supplier budget is a separate requirement. The proof refines the [simultaneous shifts](../sb-array/local.md#simultaneous-shifts) argument for isolated binary sides. It estimates the probability of simultaneous full rank directly.

## The fixed-pattern product inequality fails

There is a tempting shortcut via [Tsimbalo, Tassi and Piechocki, *Reliability of Multicast under Random Linear Network Coding*, v3, pp. 4–5, (13)–(15)](https://arxiv.org/pdf/1709.05477v3#page=4). For the **fixed reception pattern** in (13), Lemma 3.1 gives the product of individual full-rank probabilities as a lower bound. Lemma 3.2 first conditions on the rank of the rows shared by everyone. Both lower bounds can exceed the true probability.

Take four independent uniform rows in $\mathbb F_2^2$. Index six receivers by the six unordered pairs. Each receiver gets the two rows in its pair. In the paper's notation $N=4$, $K=2$, $q=2$, $L=6$, $m_j=2$ and $\mu=0$. For each of the four triples of receivers incident with one row, the corresponding count in $\theta$ is one. Other counts are zero. The pattern has positive probability with independent erasures of probabilities strictly between zero and one. Each matrix is invertible with probability $3/8$. All six being invertible would require four distinct nonzero vectors in a plane with only three. The left side of (14) is zero. Both proposed bounds give $(3/8)^6=729/262144$.

The step to watch is the [conditional use of pairwise correlation in Appendix A, (45) and its iteration](https://arxiv.org/pdf/1709.05477v3#page=11). After conditioning on the first four pairs in lexicographic order, each remaining pair succeeds with probability $1/2$ and the two cannot both succeed. In contrast, the unconditioned two-receiver calculation can condition on all shared rows. For two square restrictions the private completions are independent given those rows, and their success probabilities each vanish on dependence of the shared rows and are constant otherwise.

The obstruction also works at every width $w\ge2$ by adjoining $w-2$ independent uniform shared transmissions to the four independent private-pattern transmissions, all now of length $w$. On full rank of the shared part, pass to the binary quotient plane. Otherwise even a single receiver fails. This is a counterexample for the conditional fixed pattern only. It gives no verdict on an erasure-averaged inequality. The underlying four-column obstruction is classical in binary arrays. The use here concerns what that obstruction rules out for random matrices.

## Bounds for a specified list of sides

Take $b\ge1$ sides $E_i$ of size $w\ge1$ from a finite set of columns. For $I\subseteq[b]$ write $U_I=\bigcup_{i\in I}E_i$. Let $P$ be the probability that independent uniform binary columns of height $w$ restrict to a basis on **every** side. Define $p_j=\prod_{s=1}^j(1-2^{-s})$ with $p_0=1$. Then

```math
\left|P-p_w^b\right|\le 2(1-2^{-w})\sum_{\substack{I\subseteq[b]\\[0pt]|I|\ge2}}2^{w-|U_I|} . \qquad (1)
```

For a lower bound only, it suffices to charge odd subfamilies.

```math
P\ge p_w^b-\sum_{\substack{I\subseteq[b]\\[0pt]|I|\ge3,\ |I|\ \mathrm{odd}}}2^{|I|-b+w-|U_I|} . \qquad (2)
```

### Expose one row

With $s$ rows still to come, let $H$ be the event that the exposed $w-s$ rows are linearly independent on every side. For a prefix satisfying $H$, let $W_i$ be the space of vectors supported on $E_i$ and orthogonal to the prefix. It has dimension $s$. The next uniform row $y$ succeeds at $i$ exactly when its functional on $W_i$ is nonzero. The indicator is

```math
1-2^{-s}\sum_{v\in W_i}(-1)^{y\cdot v}.
```

Indeed, a nonzero functional takes either value equally often. Multiply and average over $y$. A term survives just when its chosen vectors sum to zero. Choosing zeros everywhere contributes $B_s=(1-2^{-s})^b$. Every other surviving tuple, called a relation, selects nonzero $v_i\in W_i$ on a set $I$ of size $r\ge2$ and contributes

```math
(-2^{-s})^r(1-2^{-s})^{b-r}.
```

Call a relation minimal if no proper nonempty subtuple sums to zero. Assign each relation weight $2^{-sr}$, and write $C$ for the weight of all relations and $Z$ for the weight of the minimal ones. Each relation splits into a minimal one and a disjoint relation or the empty tuple. Weights multiply. Counting even incompatible pairs on the right gives $C\le Z(1+C)$. Hence the conditional success probability differs from $B_s$ by at most $\min(1,C)\le2Z$. For $Z\lt1/2$ use $C\le Z/(1-Z)$ and otherwise use one.

For the one-sided version, normalize the weights to $(2^s-1)^{-r}$. The probability now equals $B_s(1+C_+-C_-)$ with the two sums over nonempty even and odd relations. Every odd relation decomposes into minimal relations, at least one of them odd. Remove one such odd relation. Its remainder is even or empty, so with $Z_-$ the normalized weight of odd minimal relations,

```math
C_-\le Z_-(1+C_+),\qquad B_s(1+C_+-C_-)\ge B_s(1-Z_-).
```

Use nonnegativity of the probability if $Z_-\ge1$.

### Average over the prefix

Every minimal relation has rank $r-1$, since over the binary field any dependence is a zero sum on a subset. Before imposing any prefix constraints, the number of tuples supported on the indicated sides and summing to zero is $`2^{rw-|U_I|}`$, allowing also nonminimal tuples and zeros. Indeed the sum map onto the coordinates of the union is surjective. Each **minimal** tuple is killed by the uniform prefix with probability $2^{-(w-s)(r-1)}$. Dropping the additional event $H$ gives an upper bound. Thus the contribution from $I$ to $\mathbb E[\mathbf1_H Z]$ is at most

```math
2^{-sr}2^{rw-|U_I|}2^{-(w-s)(r-1)}=2^{-s+w-|U_I|}.
```

The next prefix success probability therefore differs from $B_s\Pr[H]$ by at most twice the sum of these quantities. Telescope from $s=w$ down to one. Each error is multiplied by the subsequent baseline product $p_{s-1}^b\le1$. Summing the geometric series gives (1).

For the lower bound the contribution of $I$ to $\mathbb E[\mathbf1_H B_s Z_-]$ has the same estimate times $(1-2^{-s})^{b-r}$ for odd $r$, and zero otherwise. After telescoping, the coefficient of $`2^{w-|U_I|}`$ is at most

```math
\sum_{s=1}^w p_{s-1}^b 2^{-s}(1-2^{-s})^{b-r}\le 2^{r-b-1}+2^{-b-1}\le 2^{r-b}.
```

Use the first term separately, then $p_{s-1}\le1/2$. This proves (2).

## When the width itself pays for the reader

For sides of size at most $w$, pad each to size $w$ with its own new symbols. Remove duplicates before padding. If every distinct pair satisfies

```math
w-|E_i\cap E_j|\ge 3b+2, \qquad (3)
```

the union of any two padded sides has size at least $w+3b+2$. In (1) the error is less than $2^{1+b-(3b+2)}$, while $p_w^b\ge 4^{-b}$ by bounding the product from $s=2$ below by one minus the sum of the deficits. Hence a common matrix exists. Discard the extra columns. Given a selected side and table, the observer chooses a $w$-bit row vector whose inner products with the side columns are the required table entries. The reader takes just the inner product at its own index. The same report numbers can use separate matrices per axis.

In particular if $Q\gt K$, **every** optimal width cover must have some axis on which the odd sum in (2) for the padded sides is at least $p_K^b$. In particular that axis violates (3). This necessary test can be weak for large $b$. Failure of the test for existence of a linear matrix gives no impossibility result for nonlinear arrays.

For the [signed construction](counts.md), each group before rounding has size $c'q_j$. Every $q_j\ge a$, since the successive gaps $z_i-\sum_{j\gt i}z_j$ are at least $z_m=a+1$ by doubling and the top sign correction costs at most one. Thus every rounded group has size at least $a c'-1$, growing faster than $4N=O(\ln k/\ln\ln k)$ for $c\ge\ln k$. Distinct sides differ on a whole group, so (3) holds for all sufficiently large $k$. Use $w$ equal to the actual largest side in the selected cover. This removes **all** extra decoder bits from that construction. Arranging the side sizes at constant slack needs a separate argument.

## Verification scope

[probability.py](probability.py) checks all 256 four-row assignments, two pair controls, three small width-three families and the exact conditional character expansions on their successful prefixes. It also compares the estimates with exact probabilities when four sides share one column and have disjoint private tails at widths 14, 24 and 64. [Relations.lean](Relations.lean) verifies the two scalar implications for the conditional errors and one telescoping step. The vector count, Fourier expansion, combinatorial decompositions and construction are hand proofs.
