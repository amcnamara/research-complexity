# Conditional means along a fixed number of resampling steps

**Auxiliary result for the chain obligation.** For a finite law of $X,Y$ let $f(X)$ take values in a real finite-dimensional Hilbert space with norm at most one. Interpret every norm of a random vector with subscript two as including the input law. The bounds here are uniform in the dimension and the alphabets.

A deterministic transcript $C$ augments the two variables to $`U=(X,C)`$, $`V=(Y,C)`$. We allow messages in either direction **to construct the transcript**. In the chain only a bounded tree of such messages will be tabulated in the first forward message. A second, much larger refinement is used for analysis alone.

For a given transcript let $`F_0=f(X)`$, and define $`F_{j+1}`$ by averaging $`F_j`$ conditional on the opposite side. Thus $`F_{2k}=T^k f`$ where $`P`$ takes conditional expectation given $V$ on functions of $U$ and $`T=P^*P`$. Every vector here has norm at most one. Fix a positive integer $K$.

## Uniform bound on the number of changes

Consider any sequence of increasingly informative transcripts. Primes indicate one move, possibly appending many messages. Let $`H_{j+1}`$ be the conditional expectation of the **old** $`F_j`$ given the **new** opposite side. Write

```math
a_j=\|H_{j+1}-F_{j+1}\|_2^2,\qquad
b_j=\|F'_j-F_j\|_2.
```

Orthogonal projection, contraction and the triangle inequality give

```math
\begin{aligned}
a_j&=\|H_{j+1}\|_2^2-\|F_{j+1}\|_2^2
\le\|F'_{j+1}\|_2^2-\|F_{j+1}\|_2^2+2b_j,\\[0pt]
b_{j+1}&\le\sqrt{a_j}+b_j.
\end{aligned}
\qquad (1)
```

Indeed $`\|H_{j+1}-F'_{j+1}\|_2\le b_j`$. The old opposite information is contained in the new, including when the added messages depend on both inputs.

Average over any $m$ successive moves. The squared norms telescope, so $`\bar a_j\le1/m+2\bar b_j`$ and $`\bar b_{j+1}\le\sqrt{\bar a_j}+\bar b_j`$. Starting at $`b_0=0`$, both averages tend to zero for each fixed $j$ as $m$ grows, uniformly over sequences. In particular, for any $`\gamma\gt0`$ some move among a bounded number has

```math
\sum_{j=0}^{2K-1} a_j+\sum_{j=1}^{2K} b_j^2\le\gamma,
\qquad (2)
```

using $`b_j^2\le2b_j`$. The bound on the number depends only on $`K,\gamma`$.

## Refining until scalar projections concentrate

For each $`0\le j\lt2K`$ consider

```math
c_j=\mathbb E\left[\sup_{\|e\|\le1}
 \mathbb E\left[\langle F_j-F_{j+1},e\rangle^2
 \mid\text{opposite side}\right]\right].
```

The supremum is pointwise in the conditioning value. For any $`0\lt\delta\lt1`$ we can make **every** $`c_j\le\delta`$ by appending a number of bits bounded only in terms of $`K,\delta`$.

To see this, if $`c_j\gt\delta`$, let the opposite side select a maximizing unit vector $e$ for each of its values, handling the zero space trivially. With $`O(1/\delta)`$ bits from the side holding $`F_j`$, one can estimate $`\langle F_j,e\rangle`$ at the opposite side with mean squared error at most $`\delta/2`$. Append a coordinate to $`F_j`$ to complete it to a unit vector, and zero to $e$. For each independent rotationally uniform hyperplane through the origin send the side of the completed vector. The signs disagree with probability equal to the angle divided by $`\pi`$, by uniform direction in the plane spanned by the vectors, with parallel and antiparallel cases immediate. The cosine of $`\pi`$ times the empirical disagreement rate has mean squared error at most $`\pi^2/(4l)`$ for $l$ samples by the variance of a Bernoulli average. Fix a deterministic choice of hyperplanes by averaging over inputs. All these finite sign tables can be included in public descriptions.

The new conditional mean minimizes squared prediction error, including in the chosen scalar direction since the opposite side retains $e$. The reduction in that directional squared error is at least $`\delta/2`$. By the projection identity this is bounded by $a_j$. Repeat while needed. The bound (2) with $`\gamma=\delta/4`$ precludes an arbitrarily long sequence of such moves. The argument allows different directions of communication on different moves. Each move has fixed direction and length for the whole input law.

## The resampled endpoint

Suppose all $`c_j\le\delta`$. Given $U$ run the alternating conditional draws for $2k$ steps to an endpoint $`U_k`$ with law $`T^k(U,\cdot)`$. Define

```math
v_k(U)=\sup_{\|e\|\le1}
\mathbb E\left[\langle f(U_k)-T^kf(U),e\rangle^2\mid U\right],
```

where $f$ uses just the original supplier component. Then

```math
\mathbb E\sum_{k=1}^K v_k(U)\le K(K+1)\delta.
\qquad (3)
```

Indeed, writing $`W_r`$ for the state after $r$ half steps, the conditional forecast of the endpoint given the path so far is $`F_{2k-r}(W_r)`$. Fix the start and a direction at that start. Scalar martingale differences are orthogonal under this conditional law. Bound each conditional squared difference by the supremum defining the corresponding $c_j$ at its preceding state. The resulting sum of conditional expectations is independent of the chosen direction, so bounds the supremum at the start. Averaging the start gives at most $`2k\delta`$ since each successive state has the corresponding original marginal. Sum over $k$. No cover over all directions or questions is required.

## Choosing the error after the transcript size is known

Start with an empty transcript. At a current transcript $C$ let $R$ count bits sent from observer to supplier. Append a designated forward block of length $`O(\log(n+1))`$ with an absolute constant, possibly chosen using the current law. Then refine as above to precision $`\delta(R)\gt0`$, allowed to be arbitrarily small for each finite $R$. Call the whole extension one move. If (2) fails, make the extended transcript current and try again. Stop on (2), retaining **the transcript before this move** as the coarse transcript. Call the endpoint of the move the fine transcript.

For fixed $`K,\gamma`$ and the function $`\delta(\cdot)`$, the coarse reverse count is bounded by a constant and the coarse forward cost by a constant times $`\log(n+1)`$. Indeed the number of moves is uniformly bounded by (2). At each move, given a bound on the current reverse count, take the worst refinement bound over the finitely many possible counts. This gives a finite recursive bound independent of $n$. The designated block uses only the forward direction. The fine transcript has (3), while (2) compares both sets of forecasts on the original input law.

In addition, if $P_B$ is the first conditional expectation after just the designated block on the last move, then $`\|P_B f-Pf\|_2^2\le a_0\le\gamma`$ by nested information. Thus one can use that block to test first-step reversals for the coarse transcript. For a projected score with direction of norm at most two, a difference of $`10^{-3}`$ between coarse and fine vectors costs at most $`2\cdot10^{-3}`$, simultaneously for every question. This last fact will let a low number of exceptional positions pass from the fine law to the coarse law.

**Status.** Hand argument. In particular the projection, martingale and adaptive choice of precision require independent review.
