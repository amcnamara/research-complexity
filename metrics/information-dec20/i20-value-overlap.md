# The overlap exponent with one feedback and one forward message

**VALUE · i20-value-overlap · 20 December 2026.** Seat 3, starting at `f83582319`. This strengthens the [vanishing-error feedback comparison](i20-value-feedback.md) at `5bc7d54cc` for finite side channels with linearly independent rows. It uses the [one-way overlap argument](i20-coins-strong-general.md) at `6fd1be078`. Both directional budgets survive constant worst-row overlap. Below the region we get the exact exponent.

## Experiment and result

Alice has an arbitrary word $`x^n`$. Bob gets $`Y^n`$ with independent laws $`A_{x_i}`$. Bob sends $b$ bits, then Alice sends $c$ bits. Bob makes one report $`Z^n`$ for all future questions. Private coins and an arbitrarily long uniform seed shared independently of the inputs and observations are free. Alphabets $`\mathcal X,\mathcal Y,\mathcal Z`$ are finite and nonempty, $A$ has linearly independent rows, and $B$ is any target table, including ones admitting free tailored event answers.

Let $`\beta_n(b,c)`$ be the supremum of worst-row overlap, one minus maximum TV to $`\bigotimes_i B_{x_i}`$ after averaging observations and randomness. No joint target with the actual observation is specified. All logarithms use base two.

For an input distribution $`\pi`$ optimize over arbitrary laws $q$ of $`X,Y,U,V,Z`$ with $`q_X=\pi`$. There are **no Markov constraints** on $q$. Put $`P(x,y)=\pi(x)A_x(y)`$ and $`P_*(x,z)=\pi(x)B_x(z)`$. Define

```math
\begin{aligned}
G(q)&=D(q_{XY}\Vert P)+I(X;U\mid Y)+I(Y;V\mid X,U)+I(X;Z\mid Y,U,V),\\[0pt]
d_1(q)&=I(Y;U)-I(X;U),\\[0pt]
d_2(q)&=I(X;V\mid U)-I(Y;V\mid U),\\[0pt]
e(q;r,s)&=\max\left\{D(q_{XZ}\Vert P_*),\ G(q)+[d_1(q)-r]_+ + [d_2(q)-s]_+\right\},\\[0pt]
E(r,s)&=\max_\pi\ \min_{q:q_X=\pi} e(q;r,s).
\end{aligned} \qquad (1)
```

Here $`[a]_+=\max(a,0)`$ and positive mass over zero costs infinity. With $`m=|\mathcal X||\mathcal Y||\mathcal Z|`$ it suffices to use $`|U|\le m+3`$ and $`|V|\le m+2`$. For all nonnegative integer bit lengths,

```math
-\log\beta_n(b,c)=n E(b/n,c/n)+O_{A,B}(\log(n+1)). \qquad (2)
```

Thus the normalized negative log overlap tends to $`E(r,s)`$ as rates tend to $`(r,s)`$. We will show that the two-message region with sublinear overhead is identical at fixed error strictly between zero and one and at vanishing error.

## Compact optimization

Write $`a=H(Y\mid U)-H(X\mid U)`$, $`h=H(X\mid U,V)-H(Y\mid U,V)`$, $`k=H(X\mid Y,U,V,Z)`$ and $`\ell=\mathbb E_q[-\log P(X,Y)]`$ on finite-cost laws. The chain rule gives

```math
G=\ell-H(Y)+a+h-k,\qquad d_1=H(Y)-H(X)-a,\qquad d_2=-a-h. \qquad (3)
```

For each $u$ keep the mixture over $v$ of the $`XYZ`$ probabilities and the two averaged contributions to $h,k$. In these $`m+2`$ coordinates eliminate any linear dependence by varying the mixture weights until one vanishes. Normalization is preserved by the probability coordinates. Relabel the surviving $v$ letters separately at each $u$. Then preserve the $`XYZ`$ law and the three average contributions to $`a,h,k`$ while eliminating $u$ values. This proves the simultaneous alphabet bounds.

Take a common compact domain of conditional laws given $x$, supported where both $`A_x(y),B_x(z)`$ are positive. Such rows exist and even null inputs can use them. The divergences in (1) are conditional cross entropies against the fixed tables minus conditional entropies. Thus the objective is continuous even at boundary priors. Uniformly in the rates, perturbing $q$ by TV $`t\le1/2`$ within these supports changes the objective by $`O_{A,B}(t\log(2/t))`$ using bounded cross entropy coefficients and the finite entropy continuity estimate from coupling and recording a mismatch bit. A rate change costs at most the sum of absolute changes. In particular a maximizing prior can be rounded to denominator $n$ at loss $`O_{A,B}(\log(n+1)/n)`$, comparing the minima with the same conditional laws in either direction. At any input type of denominator $n$, one can likewise round a minimizing law to a joint type, preserving the input counts and all structural zeros. Round down the counts in each input row and distribute the remaining units among positive fractional parts.

## Converse with a single change of law

Take any input type $`\pi`$ of denominator $n$ and use the independent prior $`\pi^{\otimes n}`$ in an arbitrary protocol. All coins can be included in a finite seed $C$ since even continuous randomization induces a distribution over finitely many deterministic strategy pairs. Write $T$ for feedback, $`J=(C,T)`$ and $M$ for the forward message. The full law $`P_0`$ factors as

```math
P^{\otimes n}\ P_C\ P_{T\mid C,Y^n}\ P_{M\mid X^n,J}\ P_{Z^n\mid Y^n,J,M}.
```

Take the entrywise minimum of its input-report marginal and $`P_*^{\otimes n}`$ restricted to inputs of type $`\pi`$. Lift this common mass using the actual conditional law of all other records and normalize to $Q$. Its original mass $`\alpha`$ is at least the protocol's worst overlap times $`(n+1)^{-|\mathcal X|}`$ by the multinomial type bound. Zero overlap needs no proof. Set $`L=-\log\alpha`$. Domination gives

```math
D(Q\Vert P_0)\le L,\qquad D(Q_{X^n Z^n}\Vert P_*^{\otimes n})\le L. \qquad (4)
```

Under $Q$ take an independent uniform coordinate $i$ and use the law $q$ of

```math
(X,Y,Z)=(X_i,Y_i,Z_i),\qquad U=(i,J,X_{\lt i},Y_{\gt i}),\qquad V=M.
```

The type restriction gives $`q_X=\pi`$ exactly. Entropy subadditivity and concavity give $`nD(q_{XZ}\Vert P_*)\le L`$ from the second bound in (4). In the remaining block entropies use $Q$.

**Dependence costs.** The first bound in (4) and the divergence chain rule give

```math
\begin{aligned}
L\ge {}& D(Q_{X^nY^n}\Vert P^{\otimes n})+I(X^n;J\mid Y^n)+I(Y^n;C)\\[0pt]
&+I(Y^n;M\mid X^n,J)+I(X^n;Z^n\mid Y^n,J,M).
\end{aligned} \qquad (5)
```

Indeed, the conditional seed divergence against its independent law pays $`I(X^n,Y^n;C)`$. Split off $`I(Y^n;C)`$ and combine the remainder with the feedback dependence term. Each subsequent conditional divergence pays at least the dependence on variables missing from that original kernel.

Except for $`I(Y^n;C)`$, the right side expands to

```math
\begin{aligned}
&n\ell-H(Y^n)+H(Y^n\mid J)-H(X^n\mid J)\\[0pt]
&\quad+H(X^n\mid J,M)-H(Y^n\mid J,M)-H(X^n\mid Y^n,J,M,Z^n).
\end{aligned} \qquad (6)
```

Replace the observations by the corresponding inputs in coordinate order in the conditional entropy given $J$. Each change is the difference of letter entropies given $`J,X_{\lt i},Y_{\gt i}`$. Thus the first block difference in (6) is $`na`$. With $`(J,M)`$ and opposite sign, the second is $`nh`$. The final conditional entropy is at most $`nk`$ by expanding in input order and dropping $`Y_{\lt i},Z_{-i}`$ from each term's conditioning. Set $`\delta_Y=nH(Y)-H(Y^n)\ge0`$ and define $`\delta_X`$ analogously. Hence

```math
L\ge nG(q)+\delta_Y+I(Y^n;C). \qquad (7)
```

**Directional budgets.** By (3) the same differences give

```math
\begin{aligned}
n d_1 &= I(Y^n;J)-I(X^n;J)+\delta_Y-\delta_X\le b+I(Y^n;C)+\delta_Y,\\[0pt]
n d_2 &= I(X^n;M\mid J)-I(Y^n;M\mid J)\le c.
\end{aligned} \qquad (8)
```

The two extra terms in (7) pay the positive feedback excess in (1). The forward excess is zero for this witness. This retains both budgets even when conditioning makes the seed informative. Thus $`n e(q;b/n,c/n)\le L`$. Compress the auxiliaries and maximize over input types. Rounding the prior and charging the polynomial type restriction loss gives the lower bound on negative log overlap in (2).

## Construction with matching cost

For every input type $`\pi`$ fix a rounded minimizer $q$ for rates $`b/n,c/n`$. Alice knows the type but Bob speaks first. Use the shared seed to guess a type uniformly from all input types. The probability of a correct guess is at least $`(n+1)^{-|\mathcal X|}`$ on every word. We count only this contribution. Independently permute the coordinates uniformly with shared randomness before the following operations and undo that permutation on output.

**Agreement given a winner.** For distributions $D,E$ on the same finite set, share independent mean-one exponential clocks for every letter and each of $N$ labels. The sender minimizes clock divided by $D$ and sends the winning label. The receiver minimizes clock divided by $E$ within that label. Ignore zero divisors. The winning letter has law $D$. Given its identity $w$ and label, the minimum ratio is exponential of rate $N$. Given also this ratio $t$, every competing clock has an independent exponential residual after its lower bound from the first race. For $`E(w)\gt0`$ agreement thus has probability at least $`\exp(-t D(w)/E(w))`$ since the additional thresholds are at most $`tD(w)E(w')/E(w)`$ for competing letters $`w'`$. Integrating over $t$ gives the lower bound

```math
\frac{N}{N+D(w)/E(w)}\ \ge\ \frac12\,2^{-[\log(D(w)/E(w))-\log N]_+}. \qquad (9)
```

This retains rare agreements outside the usual high-probability regime.

**Realizing a joint type.** All kernels below are applied independently at each coordinate, completing null conditionals arbitrarily. Each probability estimate can lose a factor $`(n+1)^{-O_{A,B}(1)}`$. Given a fixed conditioning word, the probability of a prescribed conditional type under a product kernel is at least such a factor times two to the negative block conditional divergence. Indeed apply the multinomial bound separately at each conditioning letter. At its own empirical law the specified count vector is a mode, with probability at least the reciprocal number of count vectors. Changing to the desired kernel multiplies every probability within the type by the same likelihood ratio.

1. Bob gets the specified $`XY`$ type at cost $`D(q_{XY}\Vert P)`$ bits per letter in the probability bound.
2. Bob uses (9) on words with $`D=q_{U\mid Y}^{\otimes n}`$, Alice's proposal $`E=q_{U\mid X}^{\otimes n}`$ and $`N=2^b`$. The winning word has the specified $`XYU`$ type at additional cost $`I(X;U\mid Y)`$. On each such word the log likelihood ratio equals $`n d_1`$. Thus agreement adds at most $`[d_1-b/n]_+`$ per letter and a factor of two in total.
3. Use fresh clocks for Alice's $`D=q_{V\mid XU}^{\otimes n}`$, Bob's $`E=q_{V\mid YU}^{\otimes n}`$ and $`N=2^c`$. On prior agreement both use the same $U$ word. The desired $`XYUV`$ type costs $`I(Y;V\mid X,U)`$. Its log ratio is $`n d_2`$, giving the second positive part and a second factor of two.
4. Bob draws from $`q_{Z\mid YUV}^{\otimes n}`$. Completing the joint type costs $`I(X;Z\mid Y,U,V)`$.

These events are for analysis only. The parties need no agreement or type tests. All ratios on counted paths have positive denominators. Fresh clocks make the bound for the second race valid for every preceding word in the required type.

Thus for each input the actual law puts at least inverse-polynomial times $`2^{-n(G+[d_1-b/n]_++[d_2-c/n]_+)}`$ on the specified conditional report type. The target puts at least inverse-polynomial times $`2^{-nD(q_{XZ}\Vert P_*)}`$ there. The shared permutation makes the actual law invariant under every coordinate permutation fixing the input. Hence both laws are uniform within the conditional type and their overlap there is the smaller mass. This yields precisely the maximum in (1). The ideal shared randomness induces a mixture of finitely many deterministic strategy pairs at each length. Approximate its weights with a sufficiently long uniform seed to lose arbitrarily little even relative to the positive bound. Maximizing cost over possible input types and using the joint rounding bound proves the other direction of (2).

## Constant overlap and the tagged threshold

The exponent is zero exactly when for every prior there exists a law with

```math
q_{XYUVZ}=P\,q_{U\mid Y}\,q_{V\mid XU}\,q_{Z\mid YUV},\qquad q_{XZ}=P_*,\qquad I(Y;U\mid X)\le r,\quad I(X;V\mid Y,U)\le s.
```

Zero cost forces the factorization by the three conditional information terms and the two marginal equalities by divergence. The differences in (1) then reduce to the directional informations. Conversely these conditions yield zero in (1). A stochastic final rule can be implemented by sampling a random response map given $`U,V`$ with the prescribed law at each potential observation. Keeping just that map as forward auxiliary cannot increase forward information. Null-prior inputs can use random constant maps with their target laws. This recovers [the feedback condition](i20-value-feedback.md#single-letter-bounds). With independent rows its earlier sufficiency proof gives vanishing error at those rates with sublinear overhead. Thus the polynomial losses in (2) are never used to infer constant success from a zero exponent.

For the [tagged control](i20-value-feedback.md#exact-feedback-threshold-in-the-tagged-family) the input is ternary, the target uniform on the other letters, and the observation a reveal with probability $`1/2`$, a blank with probability $p$, or a tagged uniform other otherwise. The rows are linearly independent by the reveals. At forward rate $`p\log(3/2)`$ the least feedback rate for **any fixed error strictly between zero and one** is $`h_2(2p)/2`$. The earlier argument forces separation of blanks and tags in every zero-cost law for the uniform prior at this forward rate, when both branches occur. Below threshold the overlap vanishes exponentially. The earlier binary feedback construction reaches the threshold with vanishing error, allowing sublinear overhead.

## Stress tests and provenance

The cost $`I(Y^n;C)`$ in (7) can be essential. With one input state take independent fair observation bits, an independent uniform $n$-bit seed and no messages. Output all zeros if the seed equals the observation word and all ones otherwise. Against the all-zero target the lift conditions on equality. Under the new law $`d_1=1`$, $`G=0`$ and $`\delta_Y=0`$. The entire apparent feedback comes from $`I(Y^n;C)=n`$, exactly the negative log overlap. Discarding this cost and imposing the original first rate constraint directly on the lifted auxiliary would fail.

The [Python checks](i20-value-overlap.py) use the exact prime-log arithmetic of [the earlier checks](i20-value-feedback.py). They replay (6)–(8) for this seed example through length six and on 48 atoms of a three-letter tilted protocol with both messages. The latter has conditional-type overlap $`233/384`$ before charging the probability of the type. All three conditional information terms of $G$ are strictly positive. The check compares exact exponential residual probabilities to (9) on 3,969 cases. The [Lean checks](i20-value-overlap.lean) verify the combination of the two excesses given (7)–(8) and the cleared inequalities behind the two cases in (9). Both print only `propext`, `Classical.choice` and `Quot.sound`. The entropy, type, compression and coding arguments are handwritten. No independent verification claimed.

Use Lean 4.19.0 and a built `MATH_PROJECT` with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` as a Lake package.

```sh
python3.13 -B metrics/information-dec20/i20-value-overlap.py
file="$PWD/metrics/information-dec20/i20-value-overlap.lean"
(cd "$MATH_PROJECT" && LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" lean --trust=0 -DwarningAsError=true "$file")
```

[Tyagi and Watanabe, v2, Theorems 4 and 6](https://arxiv.org/pdf/1805.04625v2#page=13) use mixed histories for Wyner–Ziv coding and interactive function computation. Their interactive result has a sum-rate objective and a deterministic function. [Watanabe, v1, equation (5) and Theorem 1](https://arxiv.org/pdf/2504.16380v1#page=5) gives a tight one-way excess-distortion exponent with a penalized dependence and an information difference. Here two directional differences, the tilted seed charge and a separate target type cost enter the worst-input report overlap. We do not claim literature priority. Reopen the scope if the number of messages, the seed constraint or the scoring rule changes. This proof uses the established independent-row coding direction for the zero-exponent boundary and makes no claim about a common feedback kernel for indistinguishable priors.
