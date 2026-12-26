# A long right-hand promise forces many actual negative leaves

**Conditional on sparse monotone matching hardness.** At each central start $w$ there is a law on low yes graphs, fixed before seeing the signed source. For every fixed polynomial size bound $`N^C`$, rejection on a sufficiently long logarithmic interval forces, on all but an inverse-polynomial fraction under this law, **every** accepting proof to request $`\Omega_C(N/\log N)`$ distinct negative positions. In particular this applies to genuine ordinary sources on the whole cube, *even when we count only at one dense weight*. A source with no accepting proof on a tested low yes fails completeness. No lower bound on ordinary size is inferred.

There is also a local version. For any fixed $M$-edge set $E$ with $`M\ge N^\alpha`$, $`\alpha\gt0`$ fixed, there is such a law forcing $`\Omega_C(M/\log N)`$ requests **inside** $E$. These claims count the union of leaves in one accepting proof. They allow arbitrary interactions and repeated reads. The law for one $E$ need not serve other choices. A [separate consequence](pools.md) permits many input-dependent exemptions in the same test.

## External input and hard distribution

Use the same external input as [LIMIT, equation (4)](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/caps.md#external-inputs). [Cslib Frontier, December 25, 2026, `degreeThree_lower_bound`](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L92-L107) gives a host at every sufficiently large side length $u$ with maximum degree three on which monotone circuits deciding bipartite perfect matching require exponential size. It is the nonuniform existence part of Theorem 1.1 of note 000153. The theorem uses the all-pairs subgraph promise. A circuit on the $`r\le3u`$ actual edges gives such a circuit by reading just those pairs. Use a fixed $`0\lt\lambda\lt1`$ such that the gate lower bound after this translation is $`2^{\lambda u}`$, reducing the exponent to absorb polynomial input and constant counts. In particular $`r\gt u`$ eventually, since a host with no matching has constant answer and with just $u$ edges has at most one matching.

Call a positive circuit safe if it rejects every matching no input. There is a nonempty set of perfect matchings with the following property under its uniform law $`\nu`$.

```math
\Pr_{X\sim\nu}[G(X)=1]\le 2^{-\lambda u/4}
\quad\text{for every safe positive }G\text{ of size at most }2^{\lambda u/2}.
\qquad (9)
```

Indeed start with all perfect matchings. If any such circuit covers more than the stated fraction of those remaining, remove the ones it covers. If they ran out, at most $`\lceil(r+1)2^{\lambda u/4}\rceil`$ circuits would suffice because the initial count is at most $`2^r`$ and the surviving fraction after $j$ steps is at most $`\exp(-j2^{-\lambda u/4})`$. Their OR would be safe and accept every matching, hence compute the entire increasing predicate, at size less than $`2^{\lambda u}`$ eventually. This proves (9). No efficient construction or uniform distribution on **all** perfect matchings is needed.

## Expose the positive locations only

Take $`a=u`$ and $`g=r-u`$. Use any fixed valid [template](placement.md) for this host with equally sized sets $`U_i`$ of $B$ positions, fixed weight $`w-u`$ and $w$ central. Take $`X\sim\nu`$ independently of uniform placements. Let $Y$ be the resulting weight-$w$ graph with the optional spares low. The data on $X$ give a $K$-clique. For a set of actual negative requests $T$ put

```math
A_X(T)=\sum_{i\notin X}|T\cap U_i|.
```

Choose $`0\lt\eta\lt1/2`$ with $`3H_2(\eta)\le\lambda/8`$, where $`H_2(p)=-p\log_2 p-(1-p)\log_2(1-p)`$. Suppose $H$ has size at most $`2^{\lambda u/4}`$ and rejects every no graph on weights $`w,\ldots,w+r-u`$ with genuine signs. Then

```math
\Pr\left[\exists\,T\subseteq\bar Y:
  H(Y,T)=1,\ A_X(T)\le\eta rB/2\right]\le 2^{1-\lambda u/4}. \qquad (10)
```

For each placement build a **single** circuit by OR-ing the copies of [the guarded rule (7)](eligible.md#the-count-after-masking) over every $`|J|\le\lfloor\eta r\rfloor`$. Every one is safe on the whole old cube because $`a+g=r`$. The size is at most

```math
(2^{\lambda u/4}+2r^2+1)\,2^{H_2(\eta)r}\le 2^{\lambda u/2}
```

eventually. The mask count follows by summing Bernoulli probabilities, since every listed set has probability at least $`2^{-H_2(\eta)r}`$ with inclusion parameter $`\eta`$. Apply (9) for **each fixed placement**.

On the other hand, condition on $X$ and the revealed positions of its ones. The event in (10) is determined. Choose one qualifying proof whenever it holds, without exposing any absent position. The expected number of conflicts is then at most $`\eta r/2`$ by (2). With conditional probability at least half the circuit has a successful paid mask. Averaging these two bounds proves (10). Even an ambiguous positive read of every edge outside $T$ does not cost another factor. All these reads see precisely $Y$ in the successful copy.

## Rejection at just one higher weight

If rejection is known only at $`w+r-u`$, take the [reserve rule](slots.md#one-wired-copy) with $`F\ge2r`$. Choose $`0\lt\theta\lt1/4`$ such that $`-3\log_2(1-2\theta)\le\lambda/16`$. The following survives.

```math
\Pr\left[\exists\,T\subseteq\bar Y:
  H(Y,T)=1,\ A_X(T)\le\eta rB/2,\ |T\cap P|\le\theta F\right]
  \le 2^{1-3\lambda u/16}. \qquad (11)
```

Use all the same masks for each fixed placement and reserve. The same size bound and (9) apply. For a chosen proof the independent reserve avoids $T$ with probability at least $`(1-2\theta)^r\ge2^{-\lambda u/16}`$, by exposing its $r$ members successively. Multiply this by the conditional probability of at least half for the masks. This proves (11). Rejection at a remote arbitrary weight is not assumed equivalent to rejection at this specific distance.

## Parameters and implications

Take $`u=\lceil c\log_2 N\rceil`$ with a fixed $`c\gt4(C+1)/\lambda`$. All capacities hold eventually. In (10) use (8) in the prescribed $E$. Then $`rB=\Omega(M/u)`$. In (11) use (3) on the full graph so $`rB=\Omega(N/u)`$ and $`F\ge N/64`$. The exceptional probabilities are inverse polynomial. The law may depend on the size bound, start, host and chosen set but is common to all tested circuits at that bound. Each probability is a guarantee against a circuit fixed before the draw. It is not an assertion that one graph defeats every circuit of that size. A paid list of signed sources may be OR-ed before the test, even when the source used for completeness varies by input.

Any interval of $`2u+1`$ weights starting at $w$ includes all required weights since $`r\le3u`$. This proves the opening claims. It also shows that a power saving in the proof length inside $E$ is impossible on bands of length $`\omega(\log N)`$ at a fixed polynomial price, or for any full source. For the lower and upper endpoint promises alone, (11) gives the same order for total request count at the specified gap.

The scale can be varied. With $`\log N\ll u\ll V`$, (3), (9) and (10) trade size $`2^{\lambda u/4}`$ against $`\Omega(N/u)`$ negative leaves and exceptional probability $`2^{-\Omega(u)}`$ at width $`2u+1`$. The proof is local in $w$. It does not rule out even the zero-request case on a slowly growing interval. Replacing the frozen answer by a whole-cube signed implementation would wrongly exclude that possibility.
