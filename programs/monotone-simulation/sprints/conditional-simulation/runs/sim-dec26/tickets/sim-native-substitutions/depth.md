# One weight for shallow preprocessing

Retain [the single-weight model](single.md), including $`a\le Cv`$ and $`f=\sqrt{\ln v/\ln\ln v}`$, but drop both zero-certificate hypotheses. Suppose the increasing output functions together admit a description with $S$ AND and OR gates of unbounded fan-in and depth at most $`\ell\ge1`$ over literals and constants. Allow sharing. This description is only a hypothesis for a **lower** bound, so it can even use both polarities while computing the required increasing functions. Put

```math
z=\left\lceil\log_2(2+S)+20\log_2 v\right\rceil .
```

The same worst-case lower bound $`V=\Omega(v f)`$ holds if

```math
(18z)^\ell=o(v/f). \qquad (15)
```

In particular this covers polynomial size and any fixed depth, and polynomial size up to depth $`(1-\varepsilon)\ln v/\ln\ln v`$ for fixed $`0\lt\varepsilon\lt1`$. Excluding $`V=O(v)`$ alone only needs $`(18z)^\ell=o(v)`$. For positive CNFs the stronger sufficient condition $`\ln(2+M)=o(v/f)`$ on the total clause count $M$ follows below.

## A smaller reservoir and a few untested words

Start with [the reservoir](single.md#leave-a-common-reservoir) of size $`P=\Theta(v^2)`$, the common set $X$ of free labels, and $`d=\lfloor\sqrt v\rfloor`$. Work in the same contradiction range. Use $`|J|\le\pi m^2`$, and set $`\theta=2^{-14}\rho^{r^2}\ge 2^{-14}d^{-1/4}`$ as in [the necessary condition (14)](single.md#what-an-unrestricted-one-weight-escape-would-need).

It suffices to fix some reservoir labels **in common**, half high and half low, leaving an even number $`P_*`$ of unset labels. Require that for all but a fraction strictly below $`\theta`$ of the words $T$, each low output has a zero certificate of size at most $z$ on these remaining labels with the other inputs fixed for $T$. The size requirement is

```math
P_*/z=\omega(v f). \qquad (16)
```

Indeed repeat [the count (11)](single.md#short-certificates-in-labels) and (13) for just these good words with $`P_*`$ in place of $P$. Its exponential saving dominates $`m+V`$ and $`s\ln(P_*+1)`$. Hence some common half-full remainder admits [the dispersed deletions](single.md#recover-the-same-lists-on-one-layer) for all good words. Here $`P_*/v\to\infty`$, so the conditional hit probability bound $`4Cv/P_*`$ and the union bound over $`2n`$ outputs still suffice with $`t=\Theta_C(\sqrt v)`$. For the subsequent repair the arity on $X$ together with the deleted labels still obeys the original bound $`a'+t`$, regardless of the simplified description. In particular, the certificates on the reservoir need not hold after changing a tested pair.

The top used for all lists is common. On discarded words take empty patterns. Then $`L\lt\theta |J|\le\theta\pi m^2`$, contradicting (6). For the weaker conclusion use $`P_*/z=\omega(v)`$ in place of (16).

## Simplifying all outputs for most words

Use [Håstad's switching lemma in Thapen's form](https://arxiv.org/pdf/2202.05651#page=2), version 1, Lemma 1. For a DNF of width at most $u$, independently leave each variable live with probability $`p\lt1/9`$ and set the others to fair random bits. Except with probability at most $`(9pu)^z`$, the result admits a decision tree of depth below $z$. Complementation gives the CNF case.

Fix one word $T$ when estimating failure. All inputs except the reservoir have already been fixed for this word. Process gates by distance from the inputs, defined as longest path length. At level one apply such a restriction with $`p=1/18`$. Each gate is a width-one DNF or CNF. At each subsequent level, restrict the surviving variables independently with $`p=1/(18z)`$. Given success so far, each input of a gate has a decision tree of depth at most $z$. This gives both a width-$z$ DNF and a width-$z$ CNF by listing paths to the corresponding leaves. An OR of the DNFs keeps that width, as does an AND of the CNFs. For each gate in its own round the conditional failure bound is $`2^{-z}`$. Later restrictions preserve every earlier success.

Use **one** sequence of random restrictions, independent of $T$. Its expected fraction of failed words is at most $`S2^{-z}\le v^{-20}`$ by summing first-failure probabilities. By Markov the probability of losing fraction at least $`\theta`$ is $`o(v^{-2})`$. We never demand simultaneous switching on exponentially many words.

The final live indicators are independent with probability $`\lambda=18^{-\ell}z^{1-\ell}`$, and frozen bits are conditionally independent and fair. With probability bounded below by a positive constant, $`P_*`$ is even and at least $`\lambda P/2`$. Its mean tends to infinity, its variance is at most the mean and its even probability is $`(1+(1-2\lambda)^P)/2`$. Conditional on such a count the frozen bits are balanced with probability at least $`1/(P+1)`$. Thus this balance and the required success fraction occur together. Also

```math
P_*/z\ge P/(2(18z)^\ell),
```

so (15) gives (16). A path to a low leaf certifies the output using at most $z$ queried labels. Keeping just the absent ones works by monotonicity, since setting all other labels high preserves the path. This proves the bound.

### Direct clause count

For positive CNFs take $P$ divisible by four. Uniformly choose $`P/4`$ reservoir labels to freeze high. Put

```math
z_0=\left\lceil\frac{\ln(2+M)+2\ln v}{\ln(4/3)}\right\rceil .
```

A clause on at least $`z_0`$ distinct reservoir labels avoids all these fixed ones with probability at most $`(3/4)^{z_0}`$, by sampling without replacement. Fix a choice hitting every such clause and freeze another $`P/4`$ labels low. This works for **all** $T$ since it used the original clauses before specializing the nonreservoir bits. A low output must have a false clause on fewer than $`z_0`$ remaining labels. Now $`P_*=P/2`$ and (16) holds with $`z_0`$ in place of $z$ if $`\ln(2+M)=o(v/f)`$. For the linear conclusion $`\ln(2+M)=o(v)`$ suffices.

### Description versus gate cost

These are structural conditions on the map alone. They do not charge the signed source as shallow. Nor do they establish the existence of a positive implementation of comparable size from a description with negated literals. For an actual positive description with fan-ins $`d_i`$ the binary gate cost is at most $`\sum_i\max(0,d_i-1)`$ by using trees. For the CNF case, use one OR tree per distinct clause and an AND tree per output. With duplicate occurrences removed the cost is at most $`nM+2nM`$ for $`2n`$ nonconstant outputs. Superpolynomial clause counts alone supply no polynomial guarantee.

The same simplifications apply to the [two-proxy test](single.md#two-distinct-proxies-on-one-layer) for $`V=O(v f)`$ under (15) or the corresponding clause bound. There is just one test word, so the good fraction condition forces success on it. The one-weight contradiction uses a single nonpivotal filler and needs no distributed forbidden support.
