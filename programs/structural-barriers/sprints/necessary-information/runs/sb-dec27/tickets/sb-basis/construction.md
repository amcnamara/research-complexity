# Encode the second bits before choosing which first bits to read

[Lower bounds and model](converse.md) · [Prospective comparison](prediction.md)

With the notation of the converse, the normalized optima have limits for fixed $`0\lt\eta\le1/20`$. Let $`T^{\mathrm{fix}}_m`$ denote the minimum when the entire possibly randomized read schedule is set before the replies. Then

```math
\begin{aligned}
\lim_{n\to\infty}\frac{T_{2n}(\eta)}{2n}
  &=\frac{14}{9}\log_3(1/\eta)+O(1),\\[0pt]
\lim_{n\to\infty}\frac{T^{\mathrm{fix}}_{2n}(\eta)}{2n}
  &\sim \frac{\ln(1/\eta)}{\ln(2/\sqrt3)}
\end{aligned}
\qquad (\eta\downarrow0).
\qquad (11)
```

Here is a construction for the two upper bounds. On a pair where the reproduced $B$ differs from the true $B$, guessing either value of $A$ makes exactly one error. The observer can **create** such pairs through the first part of the report. It can then omit the corresponding first-bit measurements. The reader does not need to know which positions were omitted.

## Two lists within one cap

Use

```math
s=\lfloor 4n/9\rfloor,\quad g=n-s,\quad d_0=1/5-\eta/4,\quad r=\lfloor g d_0\rfloor .
```

The first public list consists of length $n$ words. Every binary word of this length has a list entry at **exactly** distance $s$. The second list also consists of length $n$ words. For **every** subset $G$ of size $g$ and every partial word on $G$, some second entry differs on at most $r$ of those positions. Use fixed tie rules. The respective binary index lengths can be bounded by

```math
q_B\le n(1-H_2(s/n))+O(\log n),\qquad
q_A\le g(1-H_2(r/g))+O(\log n).
\qquad (12)
```

For the first list, one uniform center hits a specified shell with probability $`\binom ns 2^{-n}`$. For the second it suffices even to hit the shell of radius $r$ on $G$, with probability $`\binom gr 2^{-g}`$. If the respective probability is $u$, take $`\lceil 3n/u\rceil`$ independent centers. Each specified pattern is missed with probability at most $`e^{-3n}`$, and each list has at most $`3^n`$ requirements. The union bound gives existence. The binomial mass at its mode with success parameter $`j/k`$ gives $`\binom kj\ge 2^{kH_2(j/k)}/(k+1)`$, proving (12) with all ceilings. Lists are fixed in advance and may be found by exhaustive search with free local computation.

The entropy identity

```math
H_2(4/9)+4/9+(5/9)H_2(1/5)=2H_2(1/3)
\qquad (13)
```

follows by describing two independent Bernoulli errors of parameter $`1/3`$. Record whether they differ. If different, the first is fair. If equal, the chance both are one is $`1/5`$. Consequently the sum in (12) with limiting fractions and $`d_0=1/5`$ would have leading term $`2nR`$. The derivative of binary entropy is at most three between $`1/5-\eta/4`$ and $`1/5`$. Rounding the fractions costs only a bounded number of bits for large $n$ because they stay away from zero and one. Thus

```math
q_A+q_B\le 2nR+(5n/9)(3\eta/4)+O(\log n)
\le \lfloor 2n(R+\eta)\rfloor
\qquad (14)
```

for all sufficiently large $n$ at the specified slack. Only the two fixed-width indices are sent. Pad with zeros if needed.

## Acquisition and reconstruction

First analyze a uniform physical word with uncapped measurement times. Each bit selected for measurement is read until the two vote counts differ by

```math
L=\left\lceil\log_3(32/\eta)\right\rceil .
```

Take the majority. For either true value, the error and expected duration are

```math
e=(1+3^L)^{-1}\le\eta/32,\qquad \mathbb E\tau=2L(1-2e)\lt 2L .
\qquad (15)
```

For a fair bit every stopped path has posterior odds $`3^L`$ for the majority, and symmetry gives the same error and duration law for either truth. Each new block of $`2L`$ prospective reads forces termination if all are correct. This geometric bound gives finite second moment. Summing drift $`1/2`$ in the correct-minus-incorrect count up to stopping gives the mean duration from final displacement $`\pm L`$. See also [Gu and Xu, Lemma 13](https://arxiv.org/pdf/2302.12440v2#page=7).

1. Measure all $n$ second bits to obtain $`\widetilde B`$. Choose the first list entry $`\widehat B`$ at distance $s$ from it. Let $G$ be the $g$ positions where they agree.
2. Measure just the first bits indexed by $G$. Obtain $`\widetilde A_G`$ and choose a second list entry $`\widehat A`$ that fits it within $r$ errors there. The choice uses only $G$ and those estimates.
3. Send both indices. The reconstructed answers are $`\widehat A_i`$ and $`\widehat A_i\oplus\widehat B_i`$. The reader needs no mask of $G$ and receives no times, flags or intermediate estimates.

For each fixed word the second phase uses exactly $g$ measurements with fresh noise and the same duration law irrespective of the first phase. Thus the uncapped total is distributed as the sum of $`n+g`$ independent copies of $`\tau`$. Stop at the global limit $`2L(n+g)`$. If another read would be required, send a fixed legal pair of indices. From (15) and Chebyshev, for fixed $`\eta`$ and sufficiently large $n$ this happens with probability at most $`\eta/32`$, uniformly over the word. In particular the normalized **maximum** reads tend to at most $`(14/9)L`$.

## Pointwise error for both types

For the uncapped process on uniform input, each omitted first bit remains fair independently of the second bits and of all information used in choosing the entries. At each such position the expected error for **each** type is $`1/2`$. On $G$ the total errors for either type are at most $r$ plus the incorrect first measurements there plus the incorrect second measurements over **all** $n$ positions. The latter bound avoids conditioning a measurement on its selection as a match. The expected error for a uniform position of either specified type is at most

```math
\frac{s}{2n}+\frac{g}{n}d_0+2e
\le \frac13-\frac{5\eta}{36}+2e .
\qquad (16)
```

To handle every fixed word and question, use a public uniform permutation of pairs and a public uniform binary translation on all physical bits. Simulate queries on that transformed word by reading the corresponding original position and adding its mask bit to the reply modulo two. Run the above rules on the transformed replies alone. The reader inverts the permutation and adds back the first mask bit or the parity of the two mask bits according to the type. Conditional on any permutation, the translated input is uniform. Thus each fixed requested position becomes uniform independently of the transformed input, and its type is unchanged. This proves the pointwise result without interchanging the two question types.

If only finitely many fair coins are used, approximate the permutation law by a dyadic distribution within total variation $`\eta/32`$. Allowing also the abort probability in (16) gives error at most $`1/3-5\eta/36+4\eta/32\le1/3`$. The abort rule always uses the same fixed report lengths as ordinary completion.

## Fixed schedules and the limits

For a fixed schedule measure **both** bits everywhere, each with $`\lceil\ln(32/\eta)/\ln(2/\sqrt3)\rceil`$ reads and fair ties. The central-count comparison at the end of the [converse](converse.md#why-a-schedule-fixed-before-replies-pays-more) gives bit error at most $`\eta/64`$ by symmetry. Use the same lists, ignoring the first-bit observations off $G$. The bound (16) still holds and there is no abort. The lower bound (10) and its consequence now give the second line of (11).

Both optima are eventually finite for each fixed slack. Concatenation on disjoint pairs adds the maximum budgets, and the sum of the floors fits the joint floor. Fixed splits allow decoding any one question. For any feasible block of $a$ pairs, tile sufficiently long words leaving between $N$ and $`N+a-1`$ pairs for a last block, where every size at least $N$ is feasible. The last cost is bounded at fixed $a$ and slack. The limsup of the normalized optimum is at most its value on the chosen block. Taking the infimum over feasible block sizes proves existence of the limit in each case. There is no assertion of uniformity in jointly varying length and slack.
