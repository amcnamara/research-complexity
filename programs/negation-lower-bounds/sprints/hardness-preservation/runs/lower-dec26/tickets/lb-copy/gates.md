# Recovering the intact seed from many comparisons

## Statement

Use [Beimel and Nir's multislices](https://eccc.weizmann.ac.il/report/2026/213/). A gate of width at most $d$ is zero below some input weight $a$ and one above weight $`a+d`$. In between it can be any increasing bit consistent with those rules. Width measures the span of the interval, so a single layer has width zero. Input weight counts **positions**, even when several read the same wire. There is no limit on finite fan-in or on description size. Each such gate counts once. Binary AND and OR, wires, and thresholds fit at width zero. Circuits may share gates and have arbitrary depth, with free constants and wires.

**Claim.** For the actual $m$-input Harnik–Raz seed in [K3](copies.md#cost-on-the-actual-seed) there are constants $`\delta,\gamma\gt0`$ such that for all sufficiently large parameters the following circuits require at least $`2^{\gamma\sqrt m/\log m}`$ gates to compute it.

1. All gates have width at most $`\delta\sqrt m`$. In particular, a gate may read arbitrary outputs of earlier such gates.
2. Gates of width at most $`\delta m`$ are also allowed when their inputs are projections of the original $m$ bits, with constants and repetitions. An arbitrary increasing bit of at most $`\delta m`$ original variables may itself serve as one such gate.

Both types may be used together. Different gates may use different functions, arities, projections and intervals. In the second sentence of item 2, take the interval covering all weights on its chosen variables. This is a lower bound in an enlarged **positive** basis. It is useful here because it rules out a proposed way of extracting a monotone circuit. It gives no increase of the lower budget on K3 itself.

## Why this tests overlap

As in [the single-comparison test](copies.md#a-wider-test-than-constant-transcripts), take the increasing rank

```math
R(x)=\left\lfloor |x|/(d+1)\right\rfloor,\qquad d=\lfloor n/2^q\rfloor .
```

For any increasing output $F$ on $n$ bits, every odd comparison of $`2R+F`$ is an increasing gate of width at most $d$. Every even one is an ordinary threshold. Give the extraction all these comparisons as gates at unit cost. Permit arbitrary positive circuitry between them, including using the answer of an earlier comparison as a later input. At each length the proof may choose the entire DAG **after seeing the rank**. The resulting DAG must compute the same seed on the entire cube. A switch at evaluation time must be implemented in the stated basis.

Here $`m=\Theta((\log n)^2(\log\log n)^3)`$, so $`\sqrt m/\log m=\omega(\log n)`$. Thus whenever $`q\ge\log n-\log\log n-C`$ for fixed $C$, even a polynomial number of these gates cannot recover the seed. In fact such recovery requires

```math
q\le\log(n/\sqrt m)+O(1)
=\log n-\log\log n-\tfrac32\log\log\log n+O(1).
```

When every comparison reads only a projection of raw seed bits, with a positive binary decoder, item 2 instead requires $`q\le\log(n/m)+O(1)=j+O(1)`$. In this model, moving all the extraction work to the decoder cannot give a divergent additive improvement. In either model, recovering an intact recursive child in place of the seed encounters the same test by composing with the diagonal. This argument uses only a possible transcript and the required function values. It does not give a polynomial K3 circuit completing the adverse transcript. A proof using the *simultaneous small implementations* of all comparisons could exclude this rank.

## Approximation rule

Use the [parameters and sampling estimates](sampling.md) with the same $`Y,N,w,B,L,H,p,D,\tau`$. At each gate apply its true operation to the shortened labels of its inputs, obtaining an increasing bit $g$ on the original $m$ coordinates. Close and shorten $g$ to the label $`a_g`$ as in [the construction](sampling.md#closing-and-shortening-a-label). Its local false positive probability on $N$ is at most $`2^{-60B}`$. We prove

```math
\Pr[g(Y)=1,\ a_g(Y)=0]\le2^{-w/4}
\qquad (8)
```

for every gate of width $`d\le B/32`$. Suppose otherwise. Condition on the displayed failure and use the single core $S$ and law $`\mu`$ in [(6)–(7)](sampling.md#conditioning-on-missed-positives). Thus $`g(Y)=1`$ throughout this law and the closed label is zero at $S$. In particular

```math
\Pr[g(N\cup S)=0]\gt 2^{-64B}.
\qquad (9)
```

Let $`I(X)`$ consist of the input positions whose labels are zero at $S$ and one at $`X\supseteq S`$. Subtract the number of positions already one at $S$ from the gate's lower threshold, and replace a negative result by zero to obtain $t$. All positive samples in $`\mu`$ have $`|I(Y)|\ge t`$. On a rejection at $`N\cup S`$ we have $`|I(N\cup S)|\le t+d`$. Each position occurs in $`I(Y)`$ with probability at most $`1/(256H)`$ by (7).

For each fixed subset $J$ of these positions with $`|J|\le B`$,

```math
\Pr_\mu[I(Y)\subseteq J]\le1/16 .
\qquad (10)
```

Indeed, (7) bounds the expected sum of shortest extension sizes over $J$ by $`B/(256H)`$. With probability at least $`1-1/128`$ their union has size at most $L$ by Markov's inequality. On containment, adding the union to $S$ keeps every active gate input high, so $g$ accepts there. A fraction $`1/32`$ of such small witnesses contradicts [the first consequence of conditioning](sampling.md#conditioning-on-missed-positives). This proves (10).

## Sampling input positions

Choose a random subset $J$ independently of $N$ and write $`V(J)=\Pr_\mu[I(Y)\cap J=\varnothing]`$. Call it good when $`V(J)\le3/4`$. For every fixed good choice,

```math
\Pr_N[I(N\cup S)\cap J=\varnothing]\le2^{-128B}.
\qquad (11)
```

On at least a quarter of positive draws, choose one hit and a witnessing extension for that label of size at most $w$. Conditional on the hit, the extension law satisfies (5) by (6), and $`w\le L`$. A product hit therefore forces at least one of those very labels to be one. The choice of a witness can vary with the draw.

We next show that, for every fixed set $A$ of size at most $`t+d`$, the probability of a good $J$ missing $A$ is at least $`2^{-B}`$ for all sufficiently large $m$. Only the sampling of $J$ is random in this assertion.

**When $`t\le B/32`$.** Include each position independently with probability $`1/2`$. Draw $B$ independent samples from $`\mu`$ and write $`U_i`$ for the union of their first $i$ active sets. Then $`\mathbb E_J V(J)^B=\mathbb E 2^{-|U_B|}`$. While $`|U_i|\lt B`$, (10) gives conditional expected next value at most $`17/32`$ times the present value. Otherwise the final value is at most $`2^{-B}`$. Applying the first estimate to paths still below $B$ and adding the second contribution gives

```math
\Pr_J[V(J)\gt3/4]\le
(4/3)^B\big((17/32)^B+2^{-B}\big)
\le 2(17/24)^B .
```

The chance of missing $A$ is at least $`2^{-B/16}`$. Subtracting the bad probability proves the assertion.

**When $`t\gt B/32`$.** Retain any $t$ positions of $`I(Y)`$ for each $Y$, giving a set $`T(Y)`$. Omit positions independently from $J$ with probability $`2^{-1/t}`$. Write $`V'`$ for the miss probability using $T$ in place of $I$, so $`V'\ge V`$ and $`\mathbb E_J V'=1/2`$. For independent draws $`Y,Y'`$ the intersection size $`u=|T(Y)\cap T(Y')|`$ has expectation at most $`t/(256H)`$ by summing squared inclusion probabilities. Thus

```math
\mathbb E_J (V')^2
=\tfrac14\mathbb E\,2^{u/t}
\le\tfrac14(1+1/(256H)),
```

using the chord on $`[0,1]`$. Chebyshev bounds the bad probability by $`1/(64H)`$. Missing $A$ has probability at least $`1/4`$ since $`t+d\le2t`$. Again the assertion follows. Both calculations sample occurrences separately even for identical wires.

Now take $`A=I(N\cup S)`$ on rejection. By (9) the joint probability of rejection and a good miss exceeds $`2^{-65B}`$. But first fixing a good $J$ and using (11) bounds it by $`2^{-128B}`$. This contradiction proves (8). No independence of the incoming labels was assumed.

## Larger intervals on direct projections

Fix a sufficiently small constant $`\beta\gt0`$ with $`\beta k\le L/4`$ eventually. For gates on projections, let $b$ count distinct raw variables actually supplied.

* If $`b\le\beta m`$, take their position set $U$ in the original cube. The probability that $`|Y\cap U|\gt L`$ is at most $`\binom{b}{w}\tau^w/\binom{L}{w}\le(b\tau/L)^w\le4^{-w}`$, by counting $w$-subsets. On all other acceptances $`Y\cap U`$ itself is a witness of size at most $L$. For (8) we need this fact **after** conditioning. Directly under $`\mu`$, $`|(Y\setminus S)\cap U|\gt L`$ has probability at most $`(2b\tau/L)^w`$ by (6), so the first consequence of conditioning again proves (8).
* Otherwise $`b\gt\beta m`$. Allow width $`d\le p\beta m/4`$. Set aside one occurrence of each distinct raw variable. Replace the gate with the threshold at its lower endpoint **minus** $k$ on the remaining positions, including constants. This is a single width-zero gate. An acceptance on $Y$ still passes because the set-aside contribution was at most $k$. On $N$, that contribution exceeds $`k+d`$ except with probability $`\exp(-\Omega(m))`$ by the binomial lower tail, since $`k+d\le pb/2`$ eventually. On that event a pass implies original acceptance. This only uses independence of the distinct coordinates set aside. Other occurrences can be identical.

These replacements apply gate by gate, including in the presence of other uses of the same raw inputs. Choose $`\delta`$ small enough for both stated bounds.

## Final separation

For each draw, if no local false negative occurs then the output label on $Y$ dominates the exact circuit there, by induction using monotonicity. On $N$ the reverse holds absent a local false positive. Include the replacement errors above and sum once per gate. For size at most $`2^{w/8}`$ both error sums are $`o(1)`$. An exact implementation would thus have output label accepting $Y$ with probability $`1-o(1)`$ and $N$ with probability $`o(1)`$. If its label accepts the empty input it accepts every $N$. Otherwise (7) at the empty base, using the unconditioned spread of $Y$, bounds its acceptance on $Y$ by $`1/(256H)`$. This proves the claim.

The same uniform bound on the difference in acceptance probabilities, $`1/(256H)+o(1)`$ per deterministic draw, also excludes a mixture with per-draw caps and pointwise success at least $`2/3`$. Only the exact case is needed for the benchmark.
