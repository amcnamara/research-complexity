# From binary questions to communication with an erasure sensor

**Follow-up assessment, 20 December 2026.** Hand derivations for discussion after the [closed finite sprint](decision-comparison/README.md). These extensions have no independent review or Lean verification. No claim of literature priority. No ticket, change in class obligations or restart of the sprint.

## What grows under repetition

Use the [exclusion example](decision-comparison/README.md#lower-bound-from-a-sensor-that-sometimes-says-nothing) with $k$ labels, $k=3$ or $4$. Write $`q=(k-2)/(k-1)`$ for the blank probability and $`a=(k-1)/k`$. In the product problem **each coordinate has its own state**. Take every word $`x\in[k]^n`$ as a possible state. Independently in each position, the observation reveals that letter or gives a blank. The target chooses a uniform different letter in each position, independently. Call a report valid when it differs everywhere from the state word.

Every binary question on the entire target word remains exactly simulable. For a payoff in the unit interval on the target alphabet, express it as a mixture of indicators by thresholding at a uniform random level. Fix the other coordinates, replace one target coordinate by a function of its sensor observation using that mixture, then repeat with the remaining coordinates. Each replacement preserves the expectation for every state word. This is a finite form of [Chen, v19, Proposition 6, Appendix F](https://arxiv.org/pdf/2502.06530v19#page=51) applied to coordinate experiments on the word state. Table I there supplies the example. A single latent state observed repeatedly would be a different experiment.

Let $`R`$ count blanks, so $`R\sim\mathrm{Binomial}(n,q)`$. Under a uniform state word, conditional on the observation with $r$ blanks, the missing letters are independent and uniform. Every randomized decoder has probability at most $`a^r`$ of being valid, even when it chooses its entire output jointly. This bounds the average success and hence the worst-state success. The target gives invalid words zero mass. Conversely, use the target rule on reveals and choose independent uniform letters on blanks. For each state and mask this is uniform on the valid set conditional on validity. Its overlap with the target is exactly the validity probability. Thus the **specific pair's optimal worst-state TV error** equals

```math
1-\mathbb E a^R=1-(1-q/k)^n=1-(5/6)^n.
```

The calculation uses the known example alone. The sprint's sharp upper bound tells us these one-coordinate examples are extremal. It does not prove that their powers are extremal.

With a uniform input the source carries $`(1-q)\log_2 k`$ bits per coordinate and the target carries $`\log_2(1/a)`$. These follow by subtracting conditional entropy from marginal entropy. At three labels the former is larger, despite the loss above.

## A general bound in the opposite direction

For arbitrary $K$ target reports, let $`D_K`$ use the original binary promise. For every sign vector $`e\in\{-1,1\}^K`$ take the binary rule for the positive coordinates, multiply by two and subtract one to obtain $`h_e(y)\in[-1,1]`$. Its mean in state $x$ is $`\sum_i e_i B(x,i)`$. Define $`w_i(y)=\mathbb E_e e_i h_e(y)`$ for uniform independent signs. Orthogonality gives $`\mathbb E_{y\mid x}w_i(y)=B(x,i)`$. Bessel's inequality for the coordinate signs gives $`\sum_i w_i(y)^2\le1`$. Hence the positive parts sum to at most $`\sqrt K`$. Divide them by $`\sqrt K`$ and complete the row arbitrarily to a probability vector. The induced distribution dominates $`B(x,\cdot)/\sqrt K`$ coordinatewise. Its overlap with the target is at least $`1/\sqrt K`$.

Append unused labels to the ternary product to get, for $`K\ge3`$,

```math
K^{-1/2}\le 1-D_K\le (5/6)^{\lfloor\log_3 K\rfloor}.
```

The general rule averages exponentially many signs and assumes the binary rules are available. No efficiency conclusion follows. The unresolved issue here is the decay rate of overlap. The powers on the right give exponent about 0.166 versus 0.5 on the left. Deciding whether products lose to a different family is more informative than computing the next small constant alone.

## One message to repair the product experiment

Alice knows the whole word $x$. Bob alone receives the erasure observation. Alice can send one of $M$ messages, with no knowledge of the mask. All coins are independent of the state and erasures. Measure worst-state TV after averaging the coins. Consider both the original report marginal and the stronger requirement to reproduce the joint law of **mask and report**, whose target uses the actual mask and an independent target report given $x$. For the latter the error is the average over masks of conditional TV, taken before maximizing over states. Neither criterion requires a good simulation for every fixed mask.

For either criterion let $S$ be one minus the optimal error with unrestricted shared randomness. Then

```math
\mathbb E\frac{Ma^R}{1+(M-1)a^R}\le S\le
\mathbb E\min(1,Ma^R).
```

For the converse, fix Bob's coins and the public coins, and condition on the observed letters and mask for a uniform input. Bob has at most $M$ possible report words. A union bound on validity gives the claim even if Alice randomizes.

For achievability share a stream of independent uniform candidate words, each with an independent uniform label in $`[M]`$. Alice sends the label of the first valid word. Bob takes the first word with that label consistent with the revealed exclusions. Fix the state and a mask with $r$ blanks. Full validity has probability $`p=a^n`$, while passing Bob's test has probability $`b=a^{n-r}`$. The winning label is independent of the words and earlier labels. Conditional on that label, Alice and Bob agree exactly when a valid word arrives before any earlier invalid word passing Bob's test with the winning label. The two event probabilities per trial are $p$ and $`(b-p)/M`$. Thus agreement has probability $`p/(p+(b-p)/M)`$. Alice's word has exactly the target law for every mask, so coupling gives the lower bound. Truncating the stream after $L$ trials costs at most $`(1-p)^L`$ more error. This proof prices communication, with no bound on local search or public randomness.

For $`M=\lceil 2^{nc}\rceil`$ the success tends to zero below $`c=q\log_2(1/a)`$ and to one above, by concentration of the binomial. More precisely put $`d=\log_2(1/a)`$. At $`\log_2 M=nqd+t d\sqrt{nq(1-q)}+o(\sqrt n)`$ both bounds tend to $`\Phi(t)`$, the standard normal distribution function. Outside a strip of width $`n^{1/4}`$ around $`R=(\log_2 M)/d`$ the two integrands approach the same step uniformly. The binomial central limit theorem makes the strip probability vanish.

[Li and Anantharam, v2, Theorem 3](https://arxiv.org/pdf/1812.03616v2#page=5) already give a closely related one-shot achievability argument for lossy coding with decoder side information. Take a uniform source word, the target word as the auxiliary, and the invalidity indicator as distortion at threshold zero. The information density difference is $`Rd`$ bits. Their displayed bound gives average success at least $`\mathbb E[Ma^R/(1+Ma^R)]`$. The direct calculation above treats worst-state simulation by coupling and counts earlier invalid candidates exactly. This is a specialization of known coding ideas.

## A private randomness comparison with a stronger test

For $k=3$ and **joint mask and report** error tending to zero, the infimum communication rate without shared randomness is $`q\log_2 3`$. The shared rate is $`q\log_2(3/2)`$. The difference is half a bit per coordinate.

For the private converse take the input $X$ uniform, the observation $Y$, the output $Z$ and message $J$. Conditional on $`(Y,J)`$, input and output are independent by the private-coin model. Under the ideal law,

```math
H(X,Z\mid Y)=n(q\log_2 3 + 1).
```

Joint simulation within vanishing error gives this entropy up to $`o(n)`$ because $Y$ is determined by the input and mask. Indeed couple the two triples so they disagree with probability $`\epsilon=o(1)`$ and condition on disagreement. The entropy difference is at most one bit plus $`\epsilon`$ times the log of the triple alphabet size, and the $Y$ marginal is fixed.

At every coordinate the conditional input and output distributions $u,v$ are independent given $`(Y,J)`$. The average of $`u\cdot v`$ is at most the block error. When the dot product is zero their supports are disjoint, so the product of support sizes is at most two and $`H(u)+H(v)\le1`$. By compactness, the maximum entropy sum with dot product at most $`\sqrt\epsilon`$ is at most $`1+o(1)`$. The remaining conditional cases have probability at most $`\sqrt\epsilon`$ and bounded entropy. Subadditivity now gives $`H(X,Z\mid Y,J)\le n+o(n)`$. The difference is at most $`H(J)\le\log_2 M`$, proving the converse.

For achievability fix a ternary linear map on the input with $`\lceil n(q+\eta)\rceil`$ rows for any small positive $`\eta`$. Alice sends its value. Bob subtracts the revealed contributions. For a uniformly random map and any fixed mask with at most $`n(q+\eta/2)`$ blanks, a union bound over nonzero missing-coordinate vectors bounds failure of injectivity on the missing columns by $`3^{-n\eta/2}`$. Larger masks are rare. Fix a map with at most the average failure probability over masks. This bound is uniform in the input because injectivity depends only on the mask. On recovery Bob privately samples the target. No shared coins are needed.

The broader context is [Graczyk, Lapidoth and Wigger, Conditional and Relevant Common Information](https://doi.org/10.1093/imaiai/iaab021). The proof above uses no coding theorem as a premise. Crucially, marginal accuracy alone does not justify the conditional entropy comparison. Can private coins exploit dependence between mask and report to lower the rate when **only the report** is scored? Check existing channel synthesis theorems for exactly this side information and error criterion before treating that question as open in the literature.
