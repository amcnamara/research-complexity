# Linear TV budgets for recognizable contamination

RANK · `i20-rank-linear` · 20 December 2026 · start `83fcc7d27` · [independent nonnegative fits](i20-rank-lifts-nonnegative.md) · [projection disturbance](i20-synth-disturbance.md)

## Scope

This is a sufficient condition for linear propagation of aggregate full-cut TV errors. It allows arbitrary discrepancies on a common rare event, provided the event can be recognized separately at the different cuts by a comparison of two nonnegative scores of small nonnegative rank. Outside that event the errors need only have small summed square-root distance. Even the comparison scores may be arbitrarily small. The result does not prove that the hypotheses follow from TV errors alone.

Use a law $P$ on $N$ ordered finite alphabets. Transition rules may depend on position and horizon, with no output readback or external shared memory. Every persistent classical and quantum label counts in the dimension. The construction uses the tables offline. TV is half the absolute sum.

At each proper nonempty prefix cut $t$ suppose there is a probability table $F_t$ on all prefixes and suffixes of nonnegative rank at most $r$. Let $`\alpha_t=\mathrm{TV}(P,F_t)`$ and $`A=\sum_t\alpha_t`$. Write $B$ for a common bad set of full words, $`b=P(B)`$, and put

```math
H^2=\sum_t\sum_{w\notin B}\big(\sqrt{P(w)}-\sqrt{F_t(w)}\big)^2.
```

At cut $t$ let $U_t,V_t$ be nonnegative score tables whose nonnegative ranks sum to at most $s$. Fix a margin $`0\lt c\lt1/2`$. Except on a set of $F_t$-mass at most $`\delta_t`$, assume $`U_t+V_t\gt0`$ and

```math
\frac{U_t}{U_t+V_t}
\begin{cases}
\ge1/2+c &\text{outside }B,\\[0pt]
\le1/2-c &\text{on }B .
\end{cases}
```

The comparisons can be different at each cut. There is no requirement to transport a classifier state from one cut to the next.

For $`0\lt\varepsilon\lt1`$, if $c$ is fixed and $`r+s=O(\log(N/\varepsilon))`$, a sequential quantum generator of dimension polynomial in $`N/\varepsilon`$ attains

```math
\mathrm{TV}(P,Q)\le b+H+\sqrt{\sum_t\delta_t}+\varepsilon .
\qquad (1)
```

In particular, take $`b\le A`$, $`\sum_t\delta_t\le A^2`$ and require on the good set

```math
|P(w)-F_t(w)|\le A\big(P(w)+F_t(w)\big).
```

Then $`H^2\le 2A^2`$ by multiplying the last inequality by the absolute error and using $`(\sqrt P+\sqrt{F_t})^2\ge P+F_t`$, including zero pairs by continuity. Thus (1) gives TV at most $`4A+\varepsilon`$. This is one test for handling large relative errors on rare events without charging their square roots. The [three-row projection obstruction](i20-synth-disturbance.md) at `9969d7bf0` shows why one cannot simply bound the disturbance of a signed fitted projection by its rejection probability. The comparison here changes the proposed spaces themselves.

## Random clocks for normalized nonnegative scores

Here is the matrix estimate behind the test. Let $s$ nonnegative separated terms be $`x_i(u,v)=a_i(u)b_i(v)`$. At a given entry with positive sum form the probability vector proportional to these terms. Draw $k$ independent labels from it and apply an arbitrary function from their **count vector** to $[0,1]$. Let $M$ be the matrix of expected outputs, with zero at zero total. Then entrywise multiplication by $M$ on the Schatten 4 norm has operator norm at most

```math
C(s,k)= s\binom{k+s-1}{s-1}(2\sqrt2)^{s-1}
\qquad(k,s\ge1).
\qquad (2)
```

In particular this is $`2^{O(s+k)}`$. The argument uses only a finite number of labels, with continuous waiting times solely to represent an average of masks.

Use independent unit-rate exponential clocks with successive arrival sums $`S_{i,l}`$, starting at $`S_{i,0}=0`$. At entry $(u,v)$ divide the arrival times for clock $i$ by $x_i$, using no arrivals at zero rate. The first $k$ labels of the combined process have the desired law. Indeed the probability that $i$ rings first is the integral of $`x_i\exp(-t\sum_j x_j)`$ over positive times. After the first arrival, the memoryless property of the exponential waiting times restarts the same rule. This construction couples all matrix entries using the same waiting times, with ties almost surely absent since the table is finite.

Fix the waiting times. For a count vector $d$ summing to $k$ and last label $j$ with $`d_j\ge1`$, being in this case requires $`x_j\gt0`$ and, for every $`i\ne j`$,

```math
S_{i,d_i}
\le S_{j,d_j}\frac{x_i}{x_j}
\lt S_{i,d_i+1}.
\qquad (3)
```

These conditions are sufficient as well. Exactly $`d_i`$ arrivals of each other clock have occurred by the specified last arrival. When $`x_i=0`$, (3) forces $`d_i=0`$. Only the first $`k+1`$ waiting times per clock are needed.

The support of $`x_j\gt0`$ is rectangular, so restricting both sides to it is contractive. Each ratio $`x_i/x_j`$ there is again a nonnegative row factor times a nonnegative column factor. Each one-sided threshold on it is a mask with nested column supports after sorting the column factors. Such a mask costs at most $`\sqrt2`$ on Schatten 4 by [the elementary triangular estimate](i20-rank-lifts-nonnegative.md#triangular-masks). The interval is the difference of two such masks. Products of the $s-1$ interval masks act by composition of entrywise multipliers. This gives $`(2\sqrt2)^{s-1}`$ per case. Summing over count vectors and possible last labels, then averaging the waiting times, proves (2). In particular there is no dependence on the dynamic range of the factors.

## From comparisons to physical instruments

Split the $s$ terms between the decompositions of $U_t$ and $V_t$, padding by zeros as necessary. Output one if more than half of $k$ draws select the first group and zero otherwise. Denote its expectation by $M_t$. Hoeffding's inequality gives pointwise error at most $`\exp(-2kc^2)`$ from the good-set indicator wherever the margin holds. Therefore the amplitude

```math
Z_t=M_t\circ\sqrt{F_t}
```

has Euclidean distance from $`1_{B^c}\sqrt{F_t}`$ at most $`\exp(-2kc^2)+\sqrt{\delta_t}`$. Here the square root and product are entrywise.

By (2) and duality, $`\|Z_t\|_{4/3}\le C(s,k)\|\sqrt{F_t}\|_{4/3}`$ for Schatten norms. In detail entrywise multiplication is self-adjoint under the matrix entry pairing. Apply (2) to a dual test matrix, then take the supremum over Schatten 4 unit tests. By [the nonnegative root bound](i20-rank-lifts-nonnegative.md#a-probability-table), $`\|\sqrt{F_t}\|_{4/3}\le K_r=2\sqrt r\,2^{r/2}`$. Its use here bounds the Euclidean norm of the singular tail of $Z_t$ after rank $D$ by $`C(s,k)K_r D^{-1/4}`$.

Take the leading prefix spaces of $Z_t$ of dimension at most $D$. For the common subnormalized amplitude $`\psi=1_{B^c}\sqrt P`$, the square root of the sum of squared residuals in these spaces is bounded by

```math
H+\sqrt{\sum_t\delta_t}+\sqrt N\left(e^{-2kc^2}+C(s,k)K_r D^{-1/4}\right).
```

This follows from the triangle inequality first on words and then on cuts. Use $`k=\lceil\log(4\sqrt N/\varepsilon)/(2c^2)\rceil`$ and $`D=\lceil(4\sqrt N C(s,k)K_r/\varepsilon)^4\rceil`$. Write $`L=H+\sqrt{\sum_t\delta_t}+\varepsilon/2`$ for the resulting upper bound. If $`b+L\ge1`$, a deterministic generator suffices. Otherwise apply [nested projection](i20-synth-realization.md#rounding-unrelated-spaces) without normalizing $\psi$ in advance. Its orthogonal projection onto the final nested space has squared norm $`1-b-\ell`$ with $`\ell\le L^2\lt1-b`$. The normalized projection has TV at most $`\sqrt{\ell/(1-b)}`$ from the conditional good law after measurement, by its overlap with $`\psi/\sqrt{1-b}`$. The right Schmidt supports give local isometries of dimension at most $D$ with no postselection or saved clock data.

Mix the resulting law with mass $b$ on a fixed word. The contribution to TV from the bad part is at most $b$ and the good part costs at most $`\sqrt{(1-b)\ell}\le L`$. The mixing label costs one extra dimension by direct sum with a scalar memory. This proves (1).

## A high-rank event with inexpensive scores

Let the word encode integers $x,y$ in $`\{0,\ldots,M-1\}`$ using two consecutive binary strings of length $l$ with $`M=2^l`$. For an integer $`1\le h\le M`$, take $`B=\{x-y\ge M-h\}`$. This is a lower triangle on the last $h$ rows and first $h$ columns, with ones on the diagonal of that submatrix. Hence the ordinary rank of its indicator at the central cut is $h$, while its uniform probability is $`h(h+1)/(2M^2)`$. One can take $`h=\lfloor M/l^2\rfloor`$ to obtain an event of vanishing probability with exponential rank in word length.

At every cut take $`V=1`$ and $`U=3^{2(M-h-x+y)-1}`$. Both are positive products of individual digit factors with constants. Their comparison has margin $`1/4`$ even at adjacent integer values. A common positive scaling is immaterial. This example checks recognition of the event alone. The score magnitudes can require many bits, consistent with the offline model. No claim is made that all rare sets admit such tests.

## Verification status

The proof is handwritten. [Lean](i20-rank-linear-masks.lean) checks `RankMasks.race` for the interval conversion at a fixed last clock and `good` for the relative error estimate. Both report `propext`, `Classical.choice` and `Quot.sound`. [Python](i20-rank-linear-masks.py) compares 840 rational clock cases with the direct arrival order, including zero rates. A shared 24,000-trial exponential sample on three rate lists had maximum majority discrepancy under 0.0035 from the binomial probabilities. A 512 by 512 example has 528 bad cells and rank 32. The multiplier bound and the sequential realization have not been formally verified.

```sh
python3.13 -B metrics/information-dec20/i20-rank-linear-masks.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-linear-masks.lean)
```
