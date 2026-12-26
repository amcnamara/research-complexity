# Disjoint weight intervals selected with constant probability

Keep the [direct experiment](compression.md). We show how one hidden draw can choose among $`\Theta(R)`$ disjoint intervals of $`\Theta(N/R)`$ consecutive weights inside $`I`$, with probability bounded below by a positive constant of choosing the right interval at **each** weight in their union. Call such intervals phases. The draw programs a circuit before the word. The choice of phase is then a function of the transcript on the word. Only the weight is disclosed in the population test.

## Frozen guards

Use the [bucket and fresh tests](../sim-limit-crossover/clips.md#a-single-construction-on-both-sides-of-the-crossover) at `cfe522e7296fa4286cb5f4fd6b0f24b4654a279d`. Set $`a=\lfloor\log_2\ell\rfloor`$, $`K=2^a`$, $`u=q-a`$. Thus $`K=\Theta(\ell)`$, $`u=\Theta(\ell)`$ and $`K\sqrt u=\Theta(R)`$.

One family has indices $`1\le j\le K-1`$. Use independent slots, each sampling a uniform input position with replacement and an independent uniform integer from $`1`$ through $`2K`$. Use the same choices across indices. At index $`j`$ take one for integers up to $`K-j`$, the sampled bit up through $`2K-j`$, and zero thereafter. Test $`A_j`$ is an OR of $`2^K`$ ANDs of $`K`$ slots. These tests are decreasing in $`j`$ in every draw. For each fixed word of density $`x=w/N`$,

```math
p_j(x)=\Pr(A_j=1)=1-\left(1-2^{-K}(1+x-j/K)^K\right)^{2^K}. \qquad (5)
```

Recover $`T`$, the number true in the first family, by $`a`$ NOTs as in [binary search (17)](../sim-limit-adaptive/depth.md#one-ordered-family-in-a-single-draw) at `dc9018452b80c90e65647525126fa18dd97fe2f2`. Explicitly, when the previous $`i`$ NOT **inputs** have binary value $`z`$, the previous NOT **outputs** represent $`P-z`$ for $`P=2^i-1`$. With $`d=2^{a-i-1}`$ the next input is

```math
\bigvee_{t=0}^{P}\big([P-z\ge P-t]\land A_{(2t+1)d}\big).
```

Freezing any prefix leaves $`A_{(2z+1)d}`$ by nesting. This splits $`[2zd,2(z+1)d)`$ at the midpoint to get the next bit. Then use $`u`$ fresh independent families, each querying $`A_{\min(T+1,K-1)}`$ with one NOT. Use the same OR rule with $`P=K-1`$, $`z=T`$ and candidate indices $`\min(t+1,K-1)`$. Any frozen prefix leaves the corresponding single fresh test regardless of earlier fresh outcomes.

All comparisons on complemented bits are positive, using thresholds with polynomially bounded repeated wires. The $`q`$ NOTs are the entire charge. Both sides of every NOT are available to select any final branch by a positive formula on the transcript. There are $`2^q\le N`$ transcripts. The families cost $`O((1+u)K^2 2^K)`$ binary gates before comparisons. Even copying a depth-two description of size $`O(K2^K)`$ for each prefix including unreachable ones costs polynomial size because $`2^K\le N`$. Polynomial-size positive branch answers with one degree keep worst-case size polynomial.

## Addresses

Use indices with $`2/5\le j/K\le3/5`$ and densities with $`|K(x-j/K)|\le1/5`$. These intervals are disjoint. Write $`v=K(x-j/K)`$. On $`-1/5\le v\le6/5`$, the function in (5) converges uniformly to $`1-\exp(-\exp v)`$ as $`K`$ grows. Its derivative in $`v`$ is

```math
(1+v/K)^{K-1}\big(1-2^{-K}(1+v/K)^K\big)^{2^K-1},
```

uniformly bounded above and away from zero on this range. In particular the interval $`[-1/5,1/5]`$ covers the fixed probability range $`[0.58,0.68]`$ eventually. For the chosen densities, $`p_{j-1}(x)-p_j(x)=\Omega(1)`$ by the unit translation in $`v`$. This is the probability of $`T=j-1`$ by nesting. Conditional on that bucket and the fixed word, the count $`M`$ of true fresh tests is binomial with parameters $`u,p_j(x)`$.

Let $`A=\lceil\sqrt u\rceil`$. Pack $`\lfloor u/(40A)\rfloor`$ adjacent half-open windows $`[c,c+4A/u)`$ in $`[0.58,0.68]`$, starting at $`0.58`$. Associate one phase to each bucket and window, reserving weights whose probabilities lie in $`[c+A/u,c+3A/u]`$. At each such weight,

```math
\Pr\left(T=j-1,\quad M/u\in[c,c+4A/u)\right)
\ge (p_{j-1}(x)-p_j(x))\left(1-\frac{u}{4A^2}\right)\ge c_0\gt0 . \qquad (6)
```

This follows from Chebyshev with strict deviation less than $`A`$ in the count. Select the phase exactly on the displayed event. All other transcripts may use a common constant. These are finite comparisons precomputed for transcript branches.

The inverse images of the reserved intervals in density have lengths $`\Theta(1/(K\sqrt u))`$ by the derivative bounds. Rounding to weights and trimming to a common integer length $`B_0=\Theta(N/R)`$ therefore leaves $`2s=\Theta(R)`$ phases after dropping at most one for parity. They cover a positive fraction of $`I`$. Further trimming each to at least half length is harmless.

## Comparing two populations

Every phase continuation will be positive, zero below its own interval and one above. At a fixed weight the distribution of **all** selected addresses is the same on every word by the slot sampling. The randomness for the continuation is independent of that selection. Wrong selections are constant on this weight and therefore cancel in the difference. The same holds for any default output. In the ideal core experiment let $`\rho_w`$ denote the probability of the active phase. Throughout that phase, the signed difference of the population means is exactly $`\rho_w`$ times the signed difference in its continuation. We will only use $`c_0\le\rho_w\le1`$. Corrections for imperfect core recognition can be paid in the original means without conditioning this calculation on successful decoding.

For a main continuation assume positive circuits for ambient HC at every start on bands of $`D`$ weights with one polynomial bound, $`1\le D\le\ell^{O(1)}`$. Also suppose a positive predicate $`T_{\rm any}`$ recognizes a set of marked no graphs on the ideal core. Its value on yes graphs is arbitrary. At a phase of length $`B_0`$ split its weights into $`M_0=\lceil B_0/D\rceil`$ successive bands, shortening the last if necessary. Select one uniformly in advance. On its weights output the OR of the supplied HC answer and $`T_{\rm any}`$. Use an enclosing band for a shorter one. Mask by a positive lower threshold, then OR a positive cutoff above the selected band. This gives the required behavior outside the phase as well.

Given any yes population and a no population with mass $`z`$ on marked graphs, on every active weight the difference from this continuation conditional on its address is

```math
(1-z)/M_0,\qquad M_0^{-1}=\Theta(DR/N). \qquad (7)
```

Exactly one band contains the weight. All other band choices agree on both labels. This uses the forcing idea of [the earlier main branch (14)](../sim-limit-support/margin.md#the-common-main-branch) at `5c4f99a677945eb69f7b8e32e519309ab6a47043`. Here a uniform band suffices because the comparison needs the gain only on the reserved weights.

[Phases.lean](Phases.lean) checks the count window implication, cancellation of off-phase terms, the single covering band sum, pairing for unequal address probabilities and a small probability adjustment used below in the marker construction. [phases.py](phases.py) tests 43,434 frozen choices, 21,600 clipped responses and 33,579 paired mixtures with exact arithmetic. It also probes 2,807 bucket parameters and 17 fine windows with floating-point probability calculations, using a limiting evaluation for subnormal slot probabilities. The guard construction, asymptotic estimates and probability proofs remain hand arguments.
