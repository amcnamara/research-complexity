# A common decoder menu for representation, simulation and memory

Coordinator proposal for the [transfer objective](../../PROGRAM.md#transfer-across-computational-models). Hand argument pending independent review. The [checked mass test](j20-check-clipped.md) allows unrestricted mixing weights for one target. Here the weights may vary with the input, a single menu must serve every input, and the input marginal is prescribed. No novelty claim.

## Three models and two error criteria

Fix a finite stochastic matrix $`P_x(y)`$ with nonempty input and output sets $X,Y$ and a nonempty compact family $C$ of allowed decoder laws on $Y$. Choose at most $k$ laws $`q_i`$ and, for each input $x$, probabilities $`p_i(x)`$. The simulated row is $`\sum_i p_i(x)q_i`$. This describes three tasks exactly.

1. Represent the matrix by a stochastic factorization of inner size $k$ with output rows in $C$. For all decoder laws this gives nonnegative rank at zero error, by normalizing nonzero right factors and absorbing their masses on the left.
2. Simulate a channel by one message with at most $k$ values, private coins, no shared seed or side information, and a decoder in $C$. Send the sampled index. In reverse, condition the decoder on the message. A fixed-length code costs $`\lceil\log_2 k\rceil`$ bits.
3. Generate a prefix $x$ with prescribed law $\pi$ and a suffix $y$ with at most $k$ possible classical states crossing their boundary. Computation within each side is free. The suffix uses only that state and fresh randomness, with law in $C$. Condition on the state or sample it from the prefix. The joint law has the prescribed first marginal and is a mixture of at most $k$ products. A product label can conversely be sampled from its posterior given the prefix.

For the third interpretation mean row TV under $\pi$ equals joint TV. Worst row TV requires a conditional guarantee for each possible prefix, including any null rows if requested. No conclusion here charges storage within either side. Separate economical cuts may use incompatible state updates.

Write $`O_k`$ for the best mean overlap under a given prior, or the best minimum row overlap, using the same convention on both sides below. Overlap is one minus total variation.

## A common fractional test

For $B\ge1$, use an arbitrary finite distribution on pairs $(q,w)$ with $q\in C$ and $`w\in[0,B]^X`$. Require $`\mathbb E w_x\le1`$ for each $x$. Define

```math
 r_x(y)=\mathbb E\min\{w_x q(y),BP_x(y)\},\qquad
 s_x=\sum_y\min\{P_x(y),r_x(y)\}.
```

Let $V(B)$ maximize mean or minimum $`s_x`$, respectively. The feasible vectors of expectations form a compact convex hull in finite dimension. The cap $B$ is the resource in this relaxation. Its definition places no bound on menu size.

**Comparison.** For $0\lt\eta\lt1$, write $`m=\lceil16B/\eta^2\rceil`$. Then

```math
 O_k\le V(k),\qquad V(B)-\eta\le O_{mL},
 \quad L=\begin{cases}
 1 & \text{mean},\\[0pt]
 \lceil\log_2(2|X|)\rceil & \text{minimum}.
 \end{cases}
```

From an actual menu choose a uniform index and put $`w_x=kp_i(x)`$. The clipped mean is $`\sum_i\min\{p_i(x)q_i(y),P_x(y)\}`$. Taking the outer minimum with $`P_x(y)`$ restores the original overlap at each point. This proves the first direction even with unequal probabilities for every input.

Conversely draw $m$ independent pairs from an optimizer. On row $x$ use the empirical weights $`w_x/m`$. If their sum $`S_x`$ exceeds one, divide by $`S_x`$. Otherwise put the unused mass on the first label. Let $`\hat r_x`$ be the mean clipped vector before normalization. The final row overlap falls below $`s_x`$ by at most

```math
 D_x=\|\hat r_x-r_x\|_1+(S_x-1)_+.
```

Indeed the original empirical mixture dominates the clipped vector. Normalization discards at most the stated excess mass. For each coordinate, the variance of its clipped mean is at most $`BP_x(y)r_x(y)/m`$. Since $`\sum_y r_x(y)\le1`$, Cauchy–Schwarz gives expected first term at most $`\sqrt{B/m}`$. The second term has the same bound by $`\mathbb E w_x^2\le B\mathbb E w_x\le B`$ and $`\mathbb E S_x\le1`$. Thus $`\mathbb E D_x\le\eta/2`$.

One draw of the menu suffices in expectation for mean loss. For minimum overlap draw $L$ independent menus. Each row fails to find a menu with $`D_x\le\eta`$ with probability at most $`2^{-L}`$ by Markov and independence. The union bound gives a successful collection. Use the combined menu, letting each row choose its own successful group. The group index is paid for in $mL$. This last selection uses the full input at encoding time.

Consequently for $`|X|\le2^{\mathrm{poly}(n)}`$, polynomially many labels with vanishing worst row TV are possible exactly when $`V(n^c)\to1`$ for some constant $c\gt0$. Take $\eta=1/n$ for sufficiency. This is an existence criterion. Optimizing the test, encoding the weights and locating a successful group may be expensive.

## What happens under composition

For channels $P:X\to Y$ and $R:Y\to Z$ with worst row errors $\epsilon,\delta$, serial sampling gives error at most $\epsilon+\delta$ by contraction of TV and the triangle inequality. With unrestricted decoding and private coins, a single message for the composite needs at most the **smaller** menu. Either simulate the second stage entirely at the receiver after sending the first index, or simulate the first stage locally at the sender before sending the second index. For a restricted final decoder family the second construction always retains the final menu. The first requires that each first-stage decoder pushed through the simulated second channel be allowed. For mean errors, charge the second error under the true intermediate marginal when using contraction in the order $\hat R\hat P,\hat R P,RP$.

**The fractional test itself composes.** For unrestricted decoders, at every fixed cap,

```math
 V_B(RP)\ge\max\{V_B(P),V_B(R)\}.
```

Here $RP$ means first $P$, then $R$. Use minimum overlap throughout, or use the original input prior for $P$ and $RP$ and its pushforward for $R$. Starting with a witness for $P$, replace each $q$ by $Rq$. The new clipped vector dominates the pushforward of the old one since the minimum of two sums dominates the sum of their pointwise minima. The outer overlap enjoys the same inequality. Starting with a witness for $R$, keep its decoder and replace $`w_y`$ by $`\sum_y P_x(y)w_y`$ for row $x$. This preserves the cap and expectation constraint. Applying the same inequality at both minima bounds the new score below by the average of the old row scores. In particular, if a channel $S$ recovers $P$ exactly from $RP$, so $SRP=P$, the first inequality is an equality between $`V_B(RP)`$ and $`V_B(P)`$ for every cap. For restricted decoders, check closure under the relevant postprocessing in each direction.

There is no converse from the output alone. On two $n$-bit registers take the first channel to retain the first register and zero the second, and the second channel to retain only the second register. Each needs $`2^n`$ exact messages on its full input domain. Their composition is constant. A converse needs hypotheses about information surviving on the reachable inputs.

## Information and learning controls

Use a uniform input on $`N=2^n`$ symbols. A permutation requires $N$ exact messages. For error $\epsilon$ in mean TV it still requires at least $(1-\epsilon)N$ because the sum of the correct probabilities is bounded by the sum of the masses of all decoder rows. At zero error the message identifies the input and reveals $n$ bits. Now reveal the permuted symbol with probability $t\gt0$ and otherwise send an erasure. The exact matrix has rank $N$ by its nonerasure columns. Yet sending the report directly reveals only $tn$ bits and data processing proves optimality. With $N+1$ possible reports the fixed-length cost is at most $n+1$ bits, and optimizing message count alone gives exactly $N$ labels by sending the input. These optima can use different protocols.

For learning, return to deterministic permutations and independent uniform training pairs. In the known family of translations by an unknown binary vector, one sample identifies the entire law. In the family of all permutations, take a uniformly random permutation. Given $d$ distinct observed inputs, each unseen input is uniform over the remaining $N-d$ outputs under the posterior. Any learned stochastic predictor has expected mean overlap at most $(d+1)/N$ when $d\lt N$. Thus constant expected accuracy uniformly over permutations requires order $N$ samples, even with unlimited computation. The individual channel costs above agree in both families. The uncertainty about which channel generated the data changes the learning cost.

The open transfer is to require a common update rule across many overlapping cuts, or the same precomputed message across many later requests. The successful group in the construction may depend on information unavailable at that earlier decision. Identify when it can be chosen consistently and charge the cost of finding it.
