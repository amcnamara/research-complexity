# Where the literal-bit certificate must read

**LAYOUT · candidate · [reuse](../../../../../../OBLIGATIONS.md).** Consider the [partial saturation source](https://github.com/amcnamara/research-complexity/blob/3a465941ceae359d9e18d9cb619b6531e172d964/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-flip/pins.md) and its [projected marker comparison](https://github.com/amcnamara/research-complexity/blob/3a465941ceae359d9e18d9cb619b6531e172d964/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-flip/marker.md). The sample has a useful repetition property. A large union of a bounded number of address intervals must contain probes for almost every seed coordinate. This also gives a separate necessary condition for generating the schedule before seeing any values.

## Exact experiment

As in the [sprint](../../../../SPRINT.md), use binary AND, OR and unary NOT, free inputs, fan-out and output choice. Free constants can be propagated away for nonconstant outputs, and a constant output costs at most one even when charged. Take fixed rational $`0\lt\mu\lt1/8`$ and large $n$. Logs are binary. Set

```math
N=2^n,\quad S=\lfloor 2^{\mu n}\rfloor,\quad L=\lfloor\log S\rfloor,\quad Z=SL,\quad\space
q=2^{\lfloor(\log(Z/16))/2\rfloor},\quad B=q^2,\quad M=N/16.
```

The input address is $`(e,r_1,r_2,D,w,x)`$, with $`\log q`$ low bits in $x$. The designated interval of length $M$ has leading bits $1000$. For each remaining address let $`\pi(w,x)=(x,P_w(x))`$ be the source field index. The target there is $`U_{\pi(w,x)}`$ for $B$ independent fair bits $U$. The common sample $F$ of at most $`16384Z`$ addresses has this implication on the reduced arity omitting $D$. For every seed and every circuit of cost at most $S$, agreement with the target on $F$ forces fewer than $`M/512`$ errors in the designated region. The source enlarges this set by representatives and a final pair and includes all four auxiliary settings. Together with the second set at $e=0$ these form the reduced domain $J$.

Use the actual fixed first minimum extension $`G_U`$ of the saturated labels on $J$. Its full repetition ignoring $D$ is YES. Changing only the very last bit gives the specified NO. Both words agree with the target at **all designated sample positions**, and can disagree elsewhere in that interval. The fixed set $C$ used for the negative certificate is $J$ at $D=0$ and the final position. The seed, walk and extension choices are the ones in the cited source. No new sample or easier completion is substituted here.

## Distribution of the designated sample

Let $R$ be a union of $u$ disjoint intervals inside the designated region with $`|R|\ge M/4`$. For fixed $u$, uniformly over all their endpoints,

```math
|\pi(F\cap R)|\gt 63 B/64. \qquad (1)
```

First consider a full aligned block obtained by varying the **last full group** of $w$, the subsequent partial group if present, and $x$. It has length $`b\le q^3`$. The chosen full group enters the polynomial with a coefficient multiplier $`x^j`$ for a fixed nonnegative exponent $j$. For $`x\ne0`$ this permutes the field as that group varies. Thus every index with nonzero first coordinate occurs exactly $`b/B`$ times, even if the constant group occurs earlier and is fixed. The same count works for either padding convention of the partial group. Drop the exceptional $q$ indices with $x=0$.

Let $H$ be the set of seed indices missing from $`\pi(F\cap R)`$. If $`|H|\ge B/64`$, discarding at most two incomplete blocks per interval leaves at least

```math
(|R|-2ub)(1/64-1/q)\gt M/512
```

positions in $R$ mapped to $H$. Here $`q^3=o(M)`$. On the zero seed a circuit outputting the indicator of $`R\cap\pi^{-1}(H)`$ agrees with every sample bit. It uses $O(un)$ gates for the intervals, $`O_\mu(n^2)`$ for the field computation and at most $`B/L+o(S)`$ by the [source packed lookup](https://github.com/amcnamara/research-complexity/blob/3a465941ceae359d9e18d9cb619b6531e172d964/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-flip/pins.md#the-protected-data) for the mask of $H$. This fits since $`B\le Z/16`$. The number of errors contradicts the sample guarantee, proving (1). The same proof works whenever $`un=o(S)`$ and $`ub=o(M)`$.

In particular any two such disjoint regions project onto a common set of more than $`31B/32`$ seed coordinates. The estimate holds simultaneously, so the regions may be chosen from the machine history. One representative per coordinate without the sample guarantee would not suffice.

## Obtaining positions from length alone

On the zero seed, $F$ must hit the ones of **every** circuit of cost at most $S$ on the $`n-4`$ low address bits that is one on at least a $`1/512`$ fraction. Such a circuit may simply ignore the other variables. Here is a concrete consequence without assuming a membership oracle for MCSP.

Suppose a fixed deterministic algorithm on $n$ lists a superset of the designated $F$ of size at most $`cZ`$ in time polynomial in $N$, with fixed integer $`c\ge1`$. This includes extracting just the designated part of the true schedule with $`c=16386`$. It suffices also to generate an aligned marked tape whose marks there can be enumerated at that cost. For **every sufficiently large** $d$ one can then generate in polynomial time in $`T=2^d`$ a truth table of length $T$ requiring more than $S$ gates, where

```math
S\ge (2^{-\mu}/(2c)-o(1))\,T/d .
```

Choose the largest $n$ with $`2cZ\le T`$. Then $`T\lt (2c\,2^\mu+o(1))Z`$, $`d=L+O(\log L)`$, $`d\le n-4`$ and $`N=T^{O_\mu(1)}`$. The parameters are computable by integer comparisons for rational $\mu$. List the positions and output the indicator of the **complement** of their projection onto the last $d$ bits. At least half its bits are one. An index circuit of cost at most $S$ for that output would itself be a dense circuit missed by $F$. This reasoning only uses the schedule. Even a circuit marking the full addresses in a sparse superset cannot have a complement of cost at most $S$ on the low address bits.

This gives a necessary construction consequence. It gives no unconditional generation-time lower bound. The specified enumeration of the first successful sample has no moderate price proved here. A machine that never produces the positions from length alone need not give this construction.

## Placement and transport controls

Use the [fixed blank-start model](../../../../SPRINT.md). At the penultimate advance the next symbol has not been inspected. There is no length, advice, signal or reset. A literal copy costs at most $N$ work moves through that cut. A fixed packing factor $a$ chosen for the desired cap stores a constant number of bits per cell with pending bits in control, as in the [marker copier](https://github.com/amcnamara/research-complexity/blob/3a465941ceae359d9e18d9cb619b6531e172d964/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-flip/marker.md#an-exact-control-with-a-projected-yes-test). In particular a power of two $a$ with $`1/a\le A`$ fits any fixed cap $`AN`$. The following costs include the final advance and all marker work. The machine can count the length and recover parameters in $`O(N(n+1))`$ time with a sliding counter. It retains the input for exact fallback.

* With a supplied aligned mark track for $C$, gathering the answers in address order after the copy costs $O(NZ)$ steps. Carry a delimited buffer along the copy and append at marks. A shift by one costs a sweep of the current buffer of at most $`|C|=O(Z)`$ bits, on a separate track. This **comparison** gives placement for free and leaves the evaluation of the collected bits unpaid.
* With a sorted list of addresses at the origin, moving the list literally takes $O(NnZ)$ steps. If instead the list can be regenerated locally from $n$ in $G$ steps on the same one-head model, split the sorted list by rank into at most $n$ consecutive batches of $`O(Z/n+1)`$ addresses. Regenerate at each stop, keep just the next batch and counters, and traverse the raw copy forward. Across all batches carry $O(Z)$ bits per cell including the answer buffer. Mark the stop, leave the buffer in place while using fresh scratch tracks and restore the head there. Each invocation can clear its scratch by marking the extreme positions and sweeping the region visited. Thus $`O(NZ+nG)`$ steps suffice, including locating the probes. The copies, parameters and scratch remain on one tape. This is conditional on the stated generator and its output convention.
* Once the answers are collected, a direct evaluation of the [projected test](https://github.com/amcnamara/research-complexity/blob/3a465941ceae359d9e18d9cb619b6531e172d964/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-flip/marker.md#an-exact-control-with-a-projected-yes-test) can use the address list and the full circuit catalogue. On a failed exclusion perform the full exact decision. The enumeration is exponential in this accounting. Neither transport estimate includes an efficient partial-cost test.

For comparison, in the [aligned probe control](https://github.com/amcnamara/research-complexity/blob/a3f0edf59374a125c8f654af8747d2e5e53de6b2/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-scale/diagonal.md#copy-first), an anchor and dyadically placed blocks identify the required translations on an exact field projection. Their starting distances sum to less than $N$, so transporting blocks of size $`O(S)`$ costs $`O(NS)=o(NZ)`$. Here even one complete seed has $`B=\Theta(Z)`$ bits. Agreement on those particular aligned blocks is not a premise for the actual extension. The required repetitions in (1) come from the sample guarantee and persist well away from any single anchor.

[geometry.py](geometry.py) checks 98 full field blocks with different partial widths, 181,377 interval and mask choices with endpoint losses, and 18 size margins. These are finite arithmetic checks. The sample implication, circuit estimates, reductions and one-head cost bounds are hand arguments.
