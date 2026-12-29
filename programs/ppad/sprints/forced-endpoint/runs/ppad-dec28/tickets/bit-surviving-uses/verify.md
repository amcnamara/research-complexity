# Finding the first bad step by sampling equations

Use the [candidate sequence and its two observation costs](routing.md). For each of the $2m$ rows give it the earliest time $`d\le t\lt T`$ at which its respective equation

```math
w_{t+1}(i)=S_i(w_t),\qquad w_t(i)=P_i(w_{t+1})
```

fails, using $T$ if there is no failure. This is a definition, with no assumption that we know the times. All candidates lie in the restricted face. The minimum $z$ of these times satisfies

```math
L-d\le z\le L\lt T,\qquad w_z=v_z.
```

Indeed the guaranteed agreement interval gives the lower bound. Before the first failure every step is a genuine edge. Induction from $`w_d=v_d`$ makes this the actual path, which cannot extend past $L$.

## Reducing to a few earlier failures

For one given row, its time is available for $`O(D\ell)`$ probes by reading at most two names and obtaining the candidate trajectories at those inputs and its output position. Compute this time for every exceptional row and the outside constant rows. Outside constants have known candidate values at every time and cost nothing. There are at most $6a$ exceptional rows. Only regular unary equations are left.

Sample each regular equation independently with probability $`1/B^4`$, using $`4\log_2 B`$ random bits per equation. This randomness is independent of the previous construction. Stop with arbitrary output if there are more than $`256m/B^4`$ sampled equations. By Markov this has probability at most $1/128$. Learn all the sampled times. Let $b_0$ be the least known time, using $T$ if all times are still unknown or equal to $T$.

Condition on any fixed candidate sequence before sampling. Order the regular equations by failure time, breaking ties by index and map. If there are at least $`8B^4`$ regular equations with failure time **strictly less** than $`b_0`$, the first $`8B^4`$ in this fixed order were all missed. This has probability at most

```math
(1-B^{-4})^{8B^4}\le e^{-8}.
```

We use the unconditional probability for the sampling step, without conditioning on passing the sample-size check. The order and the times do not have to be known to draw the sample.

## Locating the first failure among those remaining

For each of eight independent trials choose a uniformly random subset $I$ of $`[d,b_0)`$ using one fresh fair bit per time. Read the two vectors of candidate parities at $I$ and $`I+1`$ by the simultaneous service above. For each regular equation, compare its two sides summed modulo two over these times. A copied argument needs one membership test on the appropriate parity vector. A complement adds the parity of $`|I|`$. Both maps are checked in their correct directions. All equations in a trial share the same time subset.

Retain the union of all detected rows. There are no false detections, since summing true equations preserves equality. If $`z\lt b_0`$, fix one row with time $z$. Its discrepancy vector on this interval is nonzero, so the parity detects it with probability $1/2$ by toggling inclusion of time $z$. Its chance of escaping every trial is $`2^{-8}`$. No independence of different rows is used.

If more than $`8B^4`$ rows are detected, stop with arbitrary output. Otherwise learn the exact time at each detected row by the individual service. Taking the minimum of those times together with $`b_0`$ now gives $z$ except on the bounded failure events. The strict comparison avoids charging a large tie at $`b_0`$.

Read $`w_z`$ using a singleton time mask. Follow the actual proposals from it with at most $d+1$ direct edge tests. The sink is within $d$ further steps on success, so this identifies the full unique answer, including its first bit. If the computed time is $T$ or the step cap expires without a sink, return arbitrarily.

## Cost and errors on a fixed input

Sum the worst-case caps in the [face argument](face.md), [walk construction](routing.md) and this verification. The number of probes is at most a constant times

```math
\begin{aligned}
&m(J+B)+m(D^2+B^3(1+\log_2 B))\\[0pt]
&\quad +m\ell\log_2 B/B
 +D\ell(m/J+m/B^4+B^4).
\end{aligned}
```

The last term includes exact trajectory reads for exceptional, sampled and detected equations. With $`D=B^2`$, $`B^2=\Theta(\log_2\ell)`$ and $`J=\Theta(\sqrt{\ell})`$, the entire sum is $`O(m\ell\log_2 B/B)`$. Every read of the instance used to design later tests is included. Literal fresh coin use is $`O(m\ell)`$ bits, including the preliminary selector trials, the two position samples, the labels and the time subsets. As in the query model, sampling random bits is free. There is also a version with much less randomness below.

At each fixed promised input the total failure probability is at most

```math
3/128 + o(1) + e^{-8} + 2^{-8}\lt 1/3
```

for large widths. The three Markov terms of size $1/128$ cover separation, sampled positions and sampled equations. The smaller term covers the exceptional walk count. The other two cover the number of earlier failures and missing an earliest discrepancy. Conditioning on the already defined sequence and later on the row sample is legitimate because the tests at each of those stages use fresh randomness. No lower bound on the number of violating equations is needed.

## One short seed

For sufficiently large $m$ the last error bound is less than $1/16$. Take $R$ independent full tapes in advance, with $R$ the smallest power of two above $`4N`$, where $`N=2m(6+2\ell)`$ is the printed size. For each fixed input the probability that at least one third of these tapes fail is at most $`2^R(1/16)^{R/3}=2^{-R/3}`$ by a union over subsets. There are at most $`2^N`$ inputs. Thus a **single public list** works at success $2/3$ for every promised description. The list uses $`O(Nm\ell)`$ bits, can be fixed by exhaustive search with free computation, and requires only $`\log_2 R=O(\log m)`$ fair bits on each execution. It involves no information about the particular hidden names. Charging these runtime bits in addition still gives the submaximal order. Charging for reading every entry of a public list would change the model.

A deterministic ceiling at all widths follows by observing both maps on a fixed list realizing every pattern on every at most four coordinates. A random list of length $`O(\ell)`$ has this property with positive probability by a union bound over $`O(m^4)`$ patterns, each missed with probability at most $`(15/16)^q`$ in $q$ trials. Any two distinct binary local functions differ on such a pattern. Once all functions are identified the endpoint is determined, for total depth $`O(m\ell)`$. Use this ceiling for the finitely many smaller widths.
