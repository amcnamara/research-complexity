# One observer with a block of samples needs linear reply capacity

**VALUE · j20-value-total · 20 December 2026 · starting `5deea4ead`.** Give each observer $n$ fresh words of $`dn`$ bits each. A linear number of outgoing bits per observer is necessary and sufficient with polynomially many observers. If each observer finishes in a single visit, the total reply budget has to be of order $`n^2\log n`$, even allowing unequal lengths. These are different lower bounds.

## Fixed task and costs

Use the hidden partition of [`1779787cb`](j20-value-hidden-count.md). There are $n$ unknown blocks of fixed size $`d\ge2`$, an arbitrary histogram of the number of all-one blocks, and uniform words conditional on this count. An independent known reading can be generated or ignored. The parameter is shared across all observations, which are otherwise independent. The referee must output a model of the word law within TV $`1/16`$ with probability at least $`3/4`$ for every parameter. An improper model with fresh sampling coins is allowed. Attaching the independent reading preserves joint TV.

The referee has public and private coins but no samples. Questions and speaker scheduling based on the transcript and independent coins are free. All replies including signaling by termination count in bits. In the interleaved model the referee can return to any observer holding its original observations. Each observer's cap is a hard maximum **over all visits together**. In the one-visit model all contacts with a given observer occur consecutively. The order of visits may still adapt. Work inside each observer and at the referee is unrestricted unless stated.

**Upper bound.** Use $`O_d(n\log n)`$ observers and forward just their first word, $`dn`$ bits apiece. The [minimum-distance fit of `1779787cb`](j20-value-hidden-count.md#upper-bound-by-ordering-count-densities) gives the required reusable model with $`\exp(O_d(n\log n))`$ bit work at the referee. The representation costs $`O_d(n\log n)`$ bits, supports expected polynomial bit sampling and preserves TV on all adaptive readings of a single sampled word. The observer can ignore its other $`n-1`$ observations. Thus the comparison with forwarding all $`dn^2`$ bits of a local data set has an elementary affirmative answer.

**Predictions.** Before testing, the [Gram bound of `1779787cb`](j20-value-hidden-count.md#a-different-obstruction-for-bounded-expectations) and [reference transcript of `bc8b8da00`](j20-value-signals.md#lower-bounds-and-transfer-to-communicating-observers) suggested a linear per-observer threshold despite arbitrary revisits. The one-visit total bound uses the known streaming obstruction with a local buffer. The separate question about total bits with revisits was checkpointed after these arguments. This record isolates the two established guarantees.

## From weighted second moments to interactive transcripts

Here is a finite transfer useful even with uneven answer probabilities. Let $`P_i`$ be the local experiment given hidden parameter $i$, drawn once from prior $`\pi`$, and $Q$ a reference with full support. Put

```math
u_i=P_i/Q-1,\qquad
G_{ij}=\mathbb E_Q u_i u_j,\qquad
\lambda=\max_i\sum_j\pi_j |G_{ij}|. \qquad (1)
```

This quantity is invariant under relabeling of the experiment and the parameter with its prior. For $h$ independent records at the same parameter the single-record Gram entry $g$ becomes $`(1+g)^h-1`$. Compare [Feldman and Ghazi v1, Lemma 3.13](https://arxiv.org/pdf/1703.00066v1#page=14) on average correlation and [`05708516a` (1)](j20-value-batches.md#a-transfer-for-partially-retained-likelihoods). We keep the second moment and the probability of each leaf.

For every real test $f$,

```math
\mathbb E_{i\sim\pi}(P_i f-Q f)^2
\le\lambda\,\mathrm{Var}_Q f. \qquad (2)
```

Indeed write $`a_i=P_i f-Q f`$, $`v=\sum_i\pi_i a_i u_i`$. Symmetry and $`2a_i a_jG_{ij}\le(a_i^2+a_j^2)|G_{ij}|`$ give $`\|v\|_2^2\le\lambda\sum_i\pi_i a_i^2`$. Pair $v$ with $`f-Q f`$ and apply Cauchy–Schwarz. Equation (2) also passes through local stochastic postprocessing by conditional expectation.

Now use $s$ independent observers conditional on $i$. Write $T$ for the transcript including the independent tapes. Fix these tapes, freeze all inputs except that of observer $l$ at reference draws, and let $`q_{l,a}`$ denote reference probabilities of the resulting leaves $a$ as that observer's input varies. For the interleaved model,

```math
\begin{aligned}
\mathbb E_i\mathrm{TV}\big(\mathcal L_{P_i^{\otimes s}}(T),\mathcal L_{Q^{\otimes s}}(T)\big)
&\le \tfrac12\sqrt{\lambda}
\sum_{l=1}^s\mathbb E_{\rm ref}\sum_a \sqrt{q_{l,a}(1-q_{l,a})}\\[0pt]
&\le \tfrac12\sqrt{\lambda}\sum_{l=1}^s 2^{b_l/2} . \qquad (3)
\end{aligned}
```

Here $`b_l`$ caps observer $l$. To prove this, every fixed transcript leaf is a rectangle $`\prod_l E_l`$. Its deficit relative to reference, divided by its reference probability, is bounded by

```math
\left(1-\prod_l P_i(E_l)/Q(E_l)\right)_+
\le\sum_l(1-P_i(E_l)/Q(E_l))_+ .
```

Only positive-reference leaves matter. Average over reference inputs and for each summand freeze the other observers as above. Summing over the remaining leaves gives exactly half the sum of absolute deviations of leaf probabilities, because the resulting leaf events partition the remaining input space. They are fixed independently of $i$. Apply (2) to each indicator and take square roots. Only observer $l$ can branch in this restricted tree, so it has at most $`2^{b_l}`$ leaves. Cauchy–Schwarz gives the second inequality. This replaces a direct union charge of $`2^{b_l}`$ by its square root at the cost of using (1). The bound concerns the full interactive transcript, including interleaved visits. Compare [Steinhardt, Valiant and Wager, COLT 2016, Theorem 2](https://proceedings.mlr.press/v49/steinhardt16.pdf#page=6) for the statistical query comparison at logarithmic communication.

## Applying the bound

Take the uniform prior on the $`J=2^{\Theta_d(n\log n)}`$ separated hidden permutations in [`1779787cb` (2)–(4)](j20-value-hidden-count.md#a-hidden-family-with-exact-low-order-agreement). One word has density $`1+\alpha v_i`$ under uniform words, where $`\alpha=1/2`$, $`|v_i|\le2`$, $`\mathbb E v_i=0`$ and $`|\mathbb E v_i v_j|\le2^{-\Omega_d(n)}`$ for distinct assignments. Pairwise TV exceeds $`1/8`$. Thus for one local data set of $n$ words the diagonal entries in (1) are at most $`2^n`$, and off-diagonal magnitudes are bounded by

```math
\exp(n\alpha^2\,2^{-\Omega_d(n)})-1=2^{-\Omega_d(n)} .
```

Consequently $`\lambda\le2^n/J+2^{-\Omega_d(n)}\le2^{-c_d n}`$ for some constant $`c_d\gt0`$. A fixed output under the reference succeeds on at most one parameter. For maximum reply cap $b$, average success under the true experiment is at most

```math
J^{-1}+\tfrac12 s\,2^{(b-c_d n)/2} .
```

In particular $`b\ge c_d n-2\log_2 s-O(1)`$ is necessary. This gives $`\Theta_d(n)`$ with polynomially many observers, allowing arbitrarily many turns. Even expending substantial local memory to process all $n$ words cannot change that order.

The hard cap matters. With many more observers one may publicly select a random subset to forward first words. Their common **expected** individual traffic can be arbitrarily smaller by increasing the pool size polynomially. This does not affect the largest possible individual reply or the total traffic of this method.

## Total for one visit per observer

Suppose the worst-case total reply budget is $B$. Simulate the protocol on a stream, reading $n$ consecutive words for the next newly chosen observer. Adaptive order preserves this experiment since unvisited groups are independent with the same conditional law. Store the transcript and a buffer for one entire group. With fixed tapes the receiver's and current speaker's next actions are determined by those data, even with adaptive questions during the visit. The transcript can be replayed without storing previous groups. Random tapes can be fixed by averaging under the hard prior. With polynomially many groups the memory at word boundaries is at most

```math
B+dn^2+O(\log(B+2)+\log n)
```

bits. Allow arbitrary work within a transition as in the [streaming bound of `1779787cb`](j20-value-hidden-count.md#why-a-short-streaming-representation-of-the-training-data-fails), using [Garg, Raz and Tal v1, Definition 2.1 and Theorem 1](https://arxiv.org/pdf/1708.02639v1#page=8). The number of streamed words is polynomial and success on the separated family identifies the hidden assignment. Required memory is $`\Omega_d(n^2\log n)`$. This forces the matching order for $B$.

This simulation by itself does not cover arbitrary returns to old observers. With outstanding observers whose data may still be requested, keeping all their buffers could dominate the bound. Also a single large term in (3) can render that bound vacuous even at modest total communication.

## Checks

[Python](j20-value-total.py) checks 128 exact Gram test inequalities and 128 interleaved rectangle comparisons. [Lean](j20-value-total.lean) verifies the signed quadratic bound, Cauchy cancellation and leaf weight estimate with trust zero and only `propext`, `Classical.choice` and `Quot.sound`. The transfer, group simulation and use of earlier hand proofs are not fully formalized. Priority and independent review remain open.
