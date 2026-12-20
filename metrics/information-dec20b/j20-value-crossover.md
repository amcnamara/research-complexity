# Communication stays at forwarding cost up to the local sample scale

**VALUE · j20-value-crossover · 20 December 2026 · starting `484e34770`.** In the separated count family of [`1779787cb` (2)–(4)](j20-value-hidden-count.md#a-hidden-family-with-exact-low-order-agreement), put $`H=\ln J=\Theta_d(n\log n)`$ for $J$ possible parameters. Each observer receives $h$ independent words. For shrinking $`\alpha\ge n^{-O(1)}`$, the optimal total number of reply bits for identification with worst-parameter error at most $`1/4`$ satisfies

```math
\begin{aligned}
1\le h\le cH/\alpha^2 &\quad\Longrightarrow\quad \Theta_d(nH/\alpha^2),\\[0pt]
h\ge CH/\alpha^2 &\quad\Longrightarrow\quad \Theta_d(H).
\end{aligned}\qquad (1)
```

Here $c$ is a sufficiently small positive constant and $C$ a sufficiently large one. A polynomial observer pool of sufficient size is available. The same bounds hold for fitting within TV $`\alpha/8`$ at that confidence. Thus no intermediate communication order occurs when the group size is asymptotically smaller than the unrestricted sample order. The constant-factor transition interval remains open.

## Scope and prediction

Each word has $`dn`$ bits, $`d\ge2`$ fixed. The prefixes of length $`d-1`$ are known. Parameter $i$ assigns last bits to prefixes by a permutation from the separated collection. The density relative to uniform $U$ is $`1+\alpha v_i`$, where $`v_i`$ is the parity sign of the number of all-one blocks minus the exact low-order correction of `1779787cb`. The count histogram is common and may be known. There is no extra count output per sample. Distinct laws have TV greater than $`\alpha/4`$, so the two tasks convert by unique decoding and by reporting the indexed law.

All words at all observers are independent given $i$. The referee has independent coins and the transcript, and selects questions and speakers for free. Independent randomness, including public coins, is free. Any revisit and any use of the entire local batch are allowed. All signaling, including termination choices, costs reply bits. The main price is a worst-case total cap. Truncation also gives the lower orders for expectation under the uniform prior.

[`03654920b`](j20-value-total-interleaved.md) charged the first exceptional edge at its parent. [`59a1cd4cd`](j20-value-weak.md) used three biases and a curvature estimate at $`h=n`$. The initial ticket checkpoint predicted the full first line of (1) by modifying the bias interpolation before composing it on the transcript. A possible failure was concentration on parameters revealed by rare local tests. Indeed the earlier estimate [`59a1cd4cd` (3)](j20-value-weak.md#conditioning-without-losing-many-coordinates) loses a factor exponential in $`h\alpha`$ and unions over $`2^h`$ flag patterns. Both can exceed $J$ here. [Dagan and Shamir, COLT 2018, Theorem 4](https://proceedings.mlr.press/v75/dagan18a/dagan18a.pdf#page=7) has a subset condition already obstructed by pair terms as in [the earlier rank check](j20-value-weak.md#why-a-small-relative-bias-premise-alone-does-not-suffice). Increasing the group size polynomially leaves that obstruction exponential.

## Local comparison with a typical submeasure

Take any centered functions $`u_i`$ on a finite reference space $U$ with

```math
|u_i|\le1,\qquad |\mathbb E_U u_i u_j|\le 2^{-an}\quad(i\ne j)
```

for a fixed $`a\gt0`$. These bounds on the one-word scores and their inner products are unchanged by relabeling the observations. Assume $`H=\Theta(n\log n)`$, $h$ polynomially bounded, $`0\lt z\le1/8`$ and $`hz^2\le10^{-8}H`$. For $`0\le s\le2z`$ put

```math
\begin{aligned}
Q&=U^{\otimes h},\qquad R_{i,s}=((1+s u_i)U)^{\otimes h},\\[0pt]
S&=\sum_{j=1}^h u_i(X_j),\qquad L=\sqrt{hH},\\[0pt]
\widetilde R_{i,z}(E)&=R_{i,z}(E\cap\{|S|\le2L\}).
\end{aligned}
```

The mass removed is at most $`e^{-H}`$ for large $n$ by Hoeffding, since $`|\mathbb E_{R_{i,z}}S|\le hz\le10^{-4}L`$. Choose

```math
b=\min(a/16,1/16),\quad T=2^{bn},\quad \delta=T^{-1/4},\qquad
M_i=\frac{R_{i,2z}+\delta Q}{1+\delta}.
```

For every local event $E$ with $`q=Q(E)\gt0`$, outside at most $`J^{1/3}`$ indices, we will prove

```math
\widetilde R_{i,z}(E)^2
\le (1+\delta)^2\exp(C_0 z^2 2^{-c_0 n})\,
q^{1-C_0 z^2/n}\, M_i(E). \qquad (2)
```

Constants $`C_0,c_0\gt0`$ depend only on $a$, for sufficiently large $n$. The exception set depends on the event. The typical restriction and the normalized comparison law are fixed across all events for that observer. Base-null events have zero mass throughout.

### Fair flags and a constant reference mass

Fix $i,E$ and put $`Z(s)=R_{i,s}(E)`$, $`G(s)=Z(s)+\delta q`$, $`g=\ln G`$. Generate independent fair flags and let $F$ be the set of active positions. Active words have density $`1+2s u_i`$ relative to $U$, the others have law $U$. Marginally the words have law $`R_{i,s}`$. Restrict this joint mass to $E$, add an atom of mass $`\delta q`$ and divide by $`G(s)`$. In this probability space put

```math
W=\sum_{j\notin F} u_i(X_j),\qquad V=\sum_{j\notin F} u_i(X_j)^2
```

with both zero on the added atom. Then for $`m=\mathbb E W`$,

```math
g'=2m,\qquad g''=4\mathbb E[(W-m)^2-V]. \qquad (3)
```

Differentiating the word product once replaces one factor by its score. Forcing that position inactive and multiplying by its score gives half the same term. The second derivative uses ordered distinct positions, each with factor one quarter. The constant added mass has both derivatives zero.

We only need a lower bound on $`g''`$ when $`|g'|\le9L`$. The integrand in (3) is already nonnegative when $`|W-m|\ge\sqrt h`$. This is important on pieces where the conditional distribution might give away the parameter.

### Partition under the reference law

For every flag pattern and every value of the active words, take the fiber of $E$ on the remaining positions. Use the density-restoring partition of [Göös, Pitassi and Watson, FOCS 2017, Lemma 5](https://ieee-focs.org/FOCS-2017-Papers/3464a132.pdf#page=4), in the product-reference form of `59a1cd4cd`. Use a new absolute stopping threshold. Discard the residual set if its remaining base probability is below $`q\delta^2`$. Otherwise, for current residual set $D$ of probability $w$, choose a maximal nonempty set $I$ admitting a pattern $y$ with

```math
\Pr_Q(X_I=y\mid D)\gt T^{|I|} U^{\otimes I}(y).
```

Split off that pattern within $D$ and repeat on its complement. If no such pattern exists, take all of $D$ with $`I=\varnothing`$. All choices are independent of $i$. For nonempty $I$, $`wT^{|I|}\le1`$ gives $`|I|\le\log_T(1/q)+1/2`$. Thus always $`|I|\le2\log_T(1/q)`$. On the piece every free subset of size $k$ has conditional density at most $`T^k`$ relative to its base product, by maximality. Under the actual flags the discarded mass before normalization is at most $`q\delta^2`$, since the remaining positions still have the base product before imposing the event. Dividing by $`G\ge\delta q`$ costs at most $`\delta`$ in probability.

Call a retained piece bad for $i$ if some free singleton has absolute score mean above $`1/T`$ or some distinct free pair has absolute product mean above $`1/T`$. For each test the piece's marginal density has second norm at most $T$. The tested functions have second norms at most one and distinct-index absolute inner products at most $`2^{-an}`$, by the base product. If $r$ indices violate a test, sign their functions by their correlations with that density and add. Cauchy–Schwarz gives

```math
r^2/T^2\le T^2(r+r^2 2^{-an}),\qquad r\le 2T^4.
```

Average over the **joint** law of fair flags and independent base words conditional on $E$. The sum over $i$ of bad-piece probabilities is at most $`2h^2T^4`$. Therefore outside $`2h^2T^4 e^{H/4}\le J^{1/3}`$ indices this base conditional probability is at most $`e^{-H/4}`$. No union over flag patterns is required.

### Changing measure only where the variance can be lost

Fix a nonexceptional $i$ and $s$ with $`|g'(s)|\le9L`$. In the actual law off the extra atom, conditional on all words, the inactive indicators are independent with probabilities $`1/[2(1+s u_i(X_j))]`$. This holds even after imposing $E$. Write $A$ for the conditional mean of $W$ given the words there. Then

```math
|2A-S|\le hs/(1-s)\le L,\qquad
\Pr(|W-A|\gt L\mid X)\le 2e^{-2H}.
```

The probability estimate follows from Hoeffding with sum of squared ranges at most $h$. When $`|W-m|\le\sqrt h`$ and $`|W-A|\le L`$, we have $`|W|\le 5.5 L`$ and hence $`|S-W|\le10L`$. On this region the joint likelihood relative to fair flags and base words satisfies

```math
\prod_{j\in F}(1+2s u_i(X_j))
\le \exp(2s(S-W))\le \exp(40zL)\le e^{0.004 H}.
```

Thus in (3) the negative contribution inside the expectation from bad retained pieces is bounded in magnitude by

```math
h\left(2e^{-2H}+\delta^{-1} e^{0.004H-H/4}\right). \qquad (4)
```

Indeed the unconditional base mass of bad pieces in $E$ is at most $`q e^{-H/4}`$ and $`G\ge\delta q`$. Outside the near-mean region the integrand is nonnegative, even at arbitrarily large likelihood. Discards cost at most $`h\delta`$ more. This argument never truncates the distribution within a good piece.

Given the flags, active words and a good piece, the conditional law on that piece is exactly its restricted base law. The fixed scores contribute constants to $W$. Its conditional variance bounds the conditional mean of $`(W-m)^2`$ from below. Expanding the free sum, the squared terms recover the free part of $V$, the cross terms cost at most $`h^2/T`$, and the squared free mean at most $`h^2/T^2`$. Each fixed square costs at most one. The added atom contributes a nonnegative term. Combining these bounds with (3)–(4) gives, with slack in the constants,

```math
|g'(s)|\le9L\quad\Longrightarrow\quad
g''(s)\gt-D,\qquad D=C_0\left(\frac{\ln(1/q)}{n}+2^{-c_0n}\right). \qquad (5)
```

Here the polynomial factors in $h$ are absorbed by the exponential terms for large $n$.

### A chord comparison without controlling large slopes

Suppose $`\widetilde R_{i,z}(E)\gt0`$ and set $`t=\ln\widetilde R_{i,z}(E)`$. Apply the same fixed restriction $`|S|\le2L`$ at every tilt $s$. Its log event mass has derivative bounded in absolute value by $`2L+hs/(1-s)\le3L`$, by taking the conditional mean of the log density derivative. The restricted masses are at most $G$. In particular

```math
t\le g(0)+3Lz,\qquad t\le g(2z)+3Lz .
```

If $`2t\gt g(0)+g(2z)+Dz^2`$, these two inequalities imply $`Dz\lt6L`$ and the endpoint chord slope $`r=(g(2z)-g(0))/(2z)`$ satisfies $`|r|\lt3L`$. The function

```math
g(s)-g(0)-rs-Ds(2z-s)/2
```

is zero at both endpoints and positive at $z$. At its interior maximum $`g'=r+D(z-s)`$ has magnitude at most $`9L`$, yet $`g''\le-D`$, contradicting (5). Therefore $`2t\le g(0)+g(2z)+Dz^2`$. Using $`G(0)=(1+\delta)q`$ and $`G(2z)=(1+\delta) M_i(E)`$ proves (2), including the trivial case of zero restricted mass.

## Interleaving and both ends of the sample scale

Fix all random tapes and pad to a reply tree of depth $B$. For any prefix $v$, its event is a rectangle on the observer batches, with one local event for each speaker so far. Let $`q_v`$ and $`m_{i,v}`$ be prefix probabilities with independent batches under $Q$ and $`M_i`$ respectively. In the true experiment let $`p^*_{i,v}`$ denote the mass reaching $v$ with **all speakers so far** typical. A first visit is selected independently of that new batch conditional on $i$ and the previous transcript. Thus the chance that any first visit is atypical is at most $`Be^{-H}`$, regardless of the pool size.

A prefix is regular for $i$ if no local event along its path has made $i$ exceptional in (2). On a regular prefix multiply (2) once per speaker, using the final local event at the prefix even when the speaker is revisited. This yields

```math
(p^*_{i,v})^2\le K q_v^{1-\lambda} m_{i,v},\qquad
\lambda=C_0 z^2/n,\quad
K=(1+\delta)^{2B}\exp(C_0 B z^2 2^{-c_0 n}).
```

At a fixed depth assign at most $N$ regular indices to each prefix. Under the uniform prior their total typical mass is at most $`\sqrt{K(N/J)2^{B\lambda}}`$, by Cauchy–Schwarz as in [`59a1cd4cd` (5)](j20-value-weak.md#composition-along-an-interleaved-transcript). Indeed the $`m_{i,v}`$ sum to one over that depth for each $i$ and $`\sum_v q_v^{1-\lambda}\le 2^{B\lambda}`$. For a possible first exception on the next edge assign the affected indices to the regular parent. Only one speaker changes its event, so $`N=2J^{1/3}`$ suffices for both children together. At a regular leaf at most one index succeeds. Summing over depths and averaging over tapes gives

```math
\Pr(\text{success})\le Be^{-H}+(B+1)\sqrt{2K J^{-2/3} 2^{B\lambda}}. \qquad (6)
```

Use $`u_i=v_i/2`$, $`z=2\alpha`$. The one-word assumptions follow from `1779787cb` (2)–(3). For $`h\le10^{-8}H/(4\alpha^2)`$ and $`B\le nH/(16 C_0\alpha^2)`$, we have $`B\lambda\le H/4`$, $`K=1+o(1)`$ and (6) vanishes. For every $h$, counting leaves bounds success by $`2^B/J`$. Both lower orders extend to expectation by truncation at four times expected cost with success loss at most one quarter.

For the upper bounds, $`m_0=\lceil C H/\alpha^2\rceil`$ independent words suffice for error at most $`J^{-2}`$ with a sufficiently large absolute $C$. For each pair of laws compare frequencies on the event where one mass function exceeds the other. All empirical errors are below $`\alpha/9`$ with this confidence by Hoeffding and a union bound. The true parameter is then the unique candidate within that tolerance on every event. This can also be implemented by choosing the candidate winning every pairwise comparison on its own separating events, with arbitrary fallback on failure.

1. For small groups forward $`m_0`$ words at $`dn`$ bits each. Consecutive words can be taken from the same observer up to capacity.
2. For $`h\ge m_0`$ one observer can send its estimate. Even if restricted to one bit per observer, use $`\lceil\log_2 J\rceil`$ observers, each sending its assigned bit of its own estimate. By the union bound the full index is correct with probability at least $`1-\lceil\log_2 J\rceil J^{-2}`$. This latter construction uses more words in aggregate.

The unrestricted sample order also follows from per-word divergence to $U$ at most $`4\alpha^2`$ and Fano's inequality, as in `1779787cb`. The same finite learning task therefore compares centralized samples, distributed replies and one-bit replies with sufficiently large local batches. Across the regimes a known candidate can be represented by its index in $`\Theta(H)`$ bits with the family and bias given. Separation requires this many bits for a worst-case fitted description. A permutation and a rational count histogram to TV $`O(\alpha)`$ also take $`O_d(n\log n+n\log(1/\alpha))`$ bits and admit uniform filling on count levels in expected polynomial bit work. The enumerative learner can use exponential work. No time lower bound, extra measurement oracle, or threshold for arbitrary observation families is claimed.

## Checks and reopening

[Python](j20-value-crossover.py) checks 2,298 exact event identities with the added mass, 31,578 active fibers, 29,578 slope comparisons and 56 prefix cases including revisits. The parent `j20-value-weak.py` replay also passes. [Lean](j20-value-crossover.lean) verifies the mixture algebra, tail payment, active-sum bound and slope window at trust zero with standard axioms. The probability estimates, partition, calculus and tree argument are hand proofs. Independent review and priority remain open. To locate a sharper transition one would need control of likelihood concentration as local batches approach the identification constant, or a protocol using partial local estimates in that interval.
