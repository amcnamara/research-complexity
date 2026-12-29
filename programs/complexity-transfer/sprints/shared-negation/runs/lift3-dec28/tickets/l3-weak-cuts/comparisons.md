# Predictable records together with exact comparisons

The [parallel GUARD candidate](../l3-weak-guards/result.md) through `f66132a6eb37430e34608bad61d558f500c8b1bb` uses a different parity installation and a sweep on a second part of the input. It bounds the number of queries, allowing arbitrary real comparisons via a [median simulation](../l3-weak-guards/cuts.md#comparison-calculation) at `f98282f0ead0081fb585f01a3ab58eac1ac340f5`. Here we combine that simulation with [receiver-specific predictions](margin.md). The result charges **both** kinds of communication in one bound, with no limit on the number of predictable bits. We give the consequence for our laws first and a separate conditional consequence on the parallel law.

## Two kinds of messages

Use independently placed tests as before. In each allow a deterministic finite communication protocol on the two sides of its cut, with public sequencing determined by that protocol's previous exchanges. Sources can send ordinary bits. Additionally allow public answers to exact comparisons of arbitrary real scores, one computed on each side from the local input and history. Before conditioning, no exposure or partner's private score is supplied. Free replies must satisfy the earlier omission requirements. Record all signaling, including any private choices of what to send or request that must be communicated. Each test's final answer may be local. This is an analytic simulation of its actual behavior, errors included. Physical implementations still count every gate.

Let $Q$ be the total number of comparisons on the input. Exclude their answers from the ordinary incoming records, with $S,I,I_0$ defined for just those records as in [the tail theorem](margin.md#what-is-measured). We permit a long or variable ordinary record, even one with large range and low entropy. Write $b$ for the guaranteed number of common products off exceptions, either $\beta P$ or the [balance-dependent bound](balance.md). For some fixed $\kappa\gt0$ and $\theta\ge 2^{-\kappa b}$ with $\theta\lt1$, the bound becomes

```math
 u-\frac{v}{1-\theta}
 \le e_0+2^{-\Omega(b)}+\mu(E,\ S+40Q\gt b/2).                    \qquad (5)
```

One can use any fixed fraction less than one in place of $1/2$ by changing $\kappa$ and the error exponent. In particular for $b=\Omega(P)$ a sublinear sum of the conditional information and mean comparison count on positive hits forces exponentially small relative payoff. With unconditional means the upper bound at $\theta=1/2$ is $O((I_0+\mathbb E_\mu Q)/P)+2^{-\Omega(P)}$.

### Proof of (5)

Work inside one good exposure with the fair product measure before the sign conditioning. Analyze each protocol separately. Ordinary histories restrict the remaining two strings to a rectangle. At a comparison, use a median of the current left score under the uniform measure on the remaining left strings. Have both sides reveal their ternary relation to it. The answer is determined unless both scores lie strictly below or both strictly above. In these cases repeat inside the corresponding rectangle. The chance of retry conditional on the history is at most half, by the median on the left and independence of the two strings. Every retry strictly reduces the left set. All intermediate restrictions are rectangles. Only the analysis uses the median and the refined transcript.

For one protocol write $R_i$ for the number of trials including retries and $Q_i$ for the number of comparisons. For fixed $q$, the probability of more than $4q+j$ trials with $Q_i=q$ is at most $2^q(3/4)^{4q+j}$. Count a completion at each dummy trial after termination. Ordinary exchanges between trials preserve the conditional success bound. Exponentiating minus the number of completions to base two thus loses a factor at most $3/4$ in conditional expectation per trial. Sum over $q\ge0$ to obtain $3(3/4)^j$ as an upper bound. For the two tests combined, outside mass $6(3/4)^j$ the number $R$ of trials is at most $4Q+2j$. Passing to the positive measure costs at most a factor two, using the exposure weights of the tail proof.

Refine the joint ordinary record by the two trial transcripts. Each transcript is prefix coded at $5R_i+1$ bits using a continuation bit and four bits for the two ternary replies per trial. Both receivers of that protocol include the transcript in their prediction, multiplying their old probabilities by two to the negative code length. This is normalized even if the same code is offered at every ordinary record. A side with its own raw data, incoming ordinary record and transcript can reconstruct its outgoing messages. The transcript itself gives the comparison answers from the ternary relations, including the retry boundaries. The numerical medians do not need to be reconstructed. For the rectangle property, identical refined histories specify the same medians in the fixed exposure. Thus crosses still have the identical history and local answers.

Apply the [weighted rectangle estimate](margin.md#proof) to the refined records. Their total length is $S+10R+4$, hence at most $S+40Q+20j+4$ outside the trial exception. Use $j=\lfloor b/160\rfloor$ and the earlier threshold $3b/4$. At $S+40Q\le b/2$ this suffices for large $b$, with error at most $(4/\theta)2^{-b/8}$ plus the trial and exposure errors. This proves (5), for example with $\kappa=1/32$. For a higher fixed fraction increase the threshold and reduce $j/b,\kappa$ accordingly. The two protocols may reverse sides independently. There is no implication that charging just the entropy of arbitrary comparison **answers** suffices.

## Transfer to a law with an unrestricted bound

This paragraph uses the [GUARD common-product exposure](../l3-weak-guards/cuts.md#one-layout-law-against-two-physical-partitions) and [sweep](../l3-weak-guards/law.md#the-sweep) as candidate inputs. It is a deduction conditional on those statements. No independent review is claimed. In that experiment use its specified $4/9$ balance, original filters, and equal mixture of two negative laws. Let $u$ be the positive hit probability and $v_s,v_p$ the hit probabilities on the sweep and parity negatives. For fixed degree $a\ge8$ the sweep gives

```math
 u-v_s\le \sigma,\quad \sigma=1/h+P^{-2}=O_a(\ell/P).
```

In the parity comparison alone the two sign densities relative to unconditioned words are both two on the respective signs, by an extra fair offset. The good exposure has $b=\Omega(P)$ split products. Thus (5) applies with $v_p$ in place of $v$, including the analytic conditioning on unmarked inputs since those are fixed on the exposed square. Taking $\theta=2^{-b/32}$ and Markov on positive hits gives

```math
 u-v_p\le r u+e,\qquad
 r=\frac{2(I+40\,\mathbb E_\mu[Q\mid E])}{b},
 \qquad e=2^{-\Omega(P)}.
```

At zero hit mass the conclusion below holds trivially. Since the relative score is $u-v_p-v_s$, subtract $v_s\ge0$ and also $v_s\ge u-\sigma$. For $0\le r\le1$ this gives

```math
      u-v_p-v_s\le e+r\sigma .                                      \qquad (6)
```

Indeed the minimum of $ru$ and $\sigma-(1-r)u$ is at most $r\sigma$ on either side of $u=\sigma$. For larger $r$ the unrestricted bound $\sigma$ suffices. This also holds with the costs averaged in proportion to positive hits over a mixture of tests, by averaging the two input inequalities first.

For this **other** pair of laws the uncontrolled score is already $O_a(\ell/P)$. On-hit ordinary information plus expected comparisons $o(P/\sqrt\ell)$ force $o(\sqrt\ell/P)$ by (6), and $O(P/\ell)$ give $O(1/P)$. The unconditional version of (5) also gives $O(1/P)$ at bounded unconditional cost. The stronger exponential conclusion from sublinear on-hit means for the original laws relies on the full relative factor two against parity. In the mixed law half the penalty pays for the sweep. Keeping these quantifiers separate prevents attributing both unrestricted and conditional bounds to a distribution for which one was never proved.
