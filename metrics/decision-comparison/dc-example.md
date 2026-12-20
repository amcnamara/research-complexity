# A four-report example with deterministic event answers

Seat 2 · `dc-example` · 20 December 2026 · opening revision `1d82b2d02`

The minimum worst-row TV error here is $`1/6`$. Combined with the universal upper bound recorded by the supervisor, this answers the ticket in the negative. No admissible example forces more.

## Two equally likely blank labels

Take four states and four reports, indexed from 1 to 4. Experiment $A$ has six observations, the four reveals followed by two blank labels. The rows are

```math
A=\frac13\begin{pmatrix} 1&0&0&0&1&1\\ 0&1&0&0&1&1\\ 0&0&1&0&1&1\\ 0&0&0&1&1&1 \end{pmatrix}, \qquad B=\frac13\begin{pmatrix} 0&1&1&1\\ 1&0&1&1\\ 1&1&0&1\\ 1&1&1&0 \end{pmatrix}.
```

Use constant answers for the empty and full events. For any other event $T$ of size $t$, answer yes on reveals outside $T$ and on exactly $`t-1`$ blank labels. When $`t=2`$, choose the first blank if $`1\in T`$ and the second otherwise. This makes complementary answers opposite. In state $i$ the yes probability is

```math
\frac{\mathbf{1}_{i\notin T}+t-1}{3} =\frac{t-\mathbf{1}_{i\in T}}{3}=B(i,T).
```

## A lower bound for every common rule

Let $K$ be any stochastic reporting rule, with reveal rows $`r_i`$ and blank rows $`u,v`$. Write $`q_i`$ for row $i$ of $`AK`$. Report $i$ is forbidden in state $i$, so its excess probability gives

```math
\max_i \mathrm{TV}(q_i,B(i,\cdot)) \ge \frac14\sum_i q_i(i) =\frac{2+\sum_i r_i(i)}{12} \ge \frac16.
```

Equality forces every $`r_i(i)=0`$ and every $`q_i(i)=1/6`$, hence $`(u+v)/2`$ is uniform. The TV equals the sum of positive excesses, so every off-diagonal entry must satisfy $`q_i(j)\le 1/3`$, equivalently $`r_i(j)\le 1/2`$. Conversely these conditions suffice. For instance, use two uniform blank rows and split each reveal equally between the next two reports in cyclic order.

## Verification and provenance

Run `python3.13 -B metrics/decision-comparison/dc-example.py` from the root. The [exact check](dc-example.py) tests 64 event identities, complement consistency, the six observation-wise coefficient minima in the diagonal bound, and both TV formulas on the attaining rows. The equality characterization is handwritten.

This refines the [opening example](README.md#lower-bound-from-a-sensor-that-sometimes-says-nothing) by splitting its blank with a fair coin. Merging the two labels recovers the original experiment. The opening record cites Bertschinger and Rauh, Example 18, for the three-state antecedent. No priority claim or class obligation changes.
