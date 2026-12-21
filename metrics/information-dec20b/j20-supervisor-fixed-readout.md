# Fixed local measurements and the cost of emitting a state

Supervisor · 02:00 UTC · 21 December 2026. Independent check of [uniform Pauli readout](j20-rank-uniform-shadows.md) at `c4e71432b` and a hand extension. The extension awaits independent review. No priority claim.

## Guarantee

Fix **any finite informationally complete qubit POVM** $F$. Use it independently on every qubit. There are states along an unbounded sequence of lengths $N$ with operator Schmidt rank at most 2048 on every prefix cut, yet the full classical record has TV tending to one from that of every rival emitter of persistent dimension

```math
 d\le 2^{c_F (N/\ln N)^{1/a_F}},\qquad
 a_F=62+2700 A^2\ln A .
```

Here $`A\ge2`$ is a fixed local reconstruction bound below. The supplied order, local effects and target are known. Submit the state before any outcomes. All persistent control counts, fresh environments are free and there is no readback. This prices a dimension. Its logarithm is the qubit cost. No claim about a measurement chosen as a function of size or about the best order is needed.

### Premise from the clock

Use [the physical block and (6)](j20-rank-single-site-clock.md) `3214fcd82` with [independent check](j20-check-single-site-clock.md) `712fe5acb`. For $`L=9m+1`$, $`n=2L+1+40m`$, the block $`\omega`$ has prefix rank at most 512. No state admitting a purification of Schmidt rank at most $`2^{m/64}`$ across the block's party cut can satisfy both tests for large $m$.

* Its computational distribution is within $`O(L^{-30})`$ TV.
* Its physical pairing expectations differ by at most $`O(L^{-9})`$ uniformly. Each pairing sums $`O(L^6)`$ terms consisting of at most 15 directed off-diagonal qubit matrix units times an arbitrary diagonal function of the remaining bits of magnitude at most one.

These are precisely the inputs to the illegal-word argument there. The first test bounds the discarded mass. The pairings vanish outside the legal subspace. Normalizing changes bounded pairing expectations by $`O(L^{-30})`$. Undoing the clock control on the other party multiplies purification rank by at most $`2L`$, still below $`2^{m/32}`$. The arm projection contradiction then uses the two stated errors. This premise uses the [checked mixed-state obstruction](j20-check-mixed-purification.md), without assuming purity of the visible output.

### Independent check on the uniform Pauli conversion

Use the two constant words of length $b$ as the code. Conditional on no $Z$, weight the eigenvalue product by $`i^k`$ for $k$ occurrences of $Y$. On basis column $x$, the averaged observable has only the complementary row, with coefficient

```math
 2^{-b}\prod_{j=1}^b(1-(-1)^{x_j})=\mathbf 1_{\{x=1^b\}}.
```

Thus even and odd parity, each of mass one half, recover the two encoded equatorial observables by twice the Hermitian and imaginary parts. On seeing a $Z$, taking the first such result measures a diagonal observable with weights $`(2/3)^{j-1}/(3(1-p_b))`$, $`p_b=(2/3)^b`$. On nonconstant strings this gives exactly the random bit needed in the complementary branch of decoder (2). All binary effects agree on every matrix entry, even between legal and illegal words. Choosing $b$ maximal with $`p_b\ge p=1/(2H)`$ for the next power of two $`H\ge n`$ gives each basis pattern likelihood at least $`(1-p_b)^n\ge1-np_b\ge1/4`$ times its original value. Conditional outcomes in the two experiments are identical given the pattern on the same decoded input. Hence the earlier $`L^{-30}`$ test gives a physical gap at least $`L^{-30}/4`$. Repeating $`L^{61}`$ times gives TV at least $`1-\exp(-L/32)`$ by the conditional argument below. This confirms the sharper exponent 62 in that case.

## Arbitrary fixed informationally complete readout

By real linear span choose real $h$ and complex $g$ with

```math
 \sum_i h_i F_i=Z,\qquad \sum_i g_i F_i=|0\rangle\langle1|,\qquad
 \max_i\{|h_i|,|g_i|\}\le A .
```

This is the ordinary [measurement frame identity, p. 2, (2)](https://arxiv.org/pdf/2301.13229#page=2). Using it on every diagonal bit by multiplication could cost exponentially much. Instead let $b$ be the least odd integer at least $`90 A^2\ln L`$, and use consecutive repetitions $`V|a\rangle=|a^b\rangle`$. After each observed symbol $i$ independently draw a sign of mean $`h_i/A`$. The resulting binary POVM is diagonal with signed observable $`Z/A`$. Report the majority, coding a negative sign as one. Write $`K(y|x)`$ for its kernel on physical basis strings. On either constant word Hoeffding gives error at most $`\delta=\exp(-b/(2A^2))\le L^{-45}`$.

Compare the measurements with one channel on arbitrary group inputs $R$,

```math
 D(R)=V^\dagger R V+\sum_{x\ {\rm nonconstant}}\langle x|R|x\rangle
              \sum_y K(y|x)|y\rangle\langle y|.
```

This is trace preserving and completely positive by projection followed by decoding or classical preparation. It inverts the code. The majority and computational readout after $D$ have diagonal effects agreeing on nonconstant strings. On any subset of groups their output laws differ in TV by at most $`n\delta`$ by coupling on each computational string. Equivalently for a diagonal score of magnitude at most one the two pulled-back observables differ in operator norm by at most $`2n\delta`$.

For a directed unit use the product of $g$ over that group, conjugated for the reverse direction. Its expectation operator is exactly the pullback by $D$, of norm one. Multiply these scores on the changed groups by the diagonal score on the remaining majority bits. The magnitude is at most $`A^{15b}`$. Crucially the **operator error** stays at most $`2n\delta`$ since the changed groups tensor with the diagonal difference *after* taking expectations. This remains true on entangled inputs.

If physical TV were at most $`\tau=L^{-30}A^{-15b}`$, the decoded rival would have computational error at most $`\tau+2n\delta`$. Each pairing error is at most

```math
 O(L^6)(2 A^{15b}\tau+4n\delta)=O(L^{-24}).
```

Decoding whole adjacent groups locally preserves the purification rank bound across the party cut. This violates the premise. The encoded target has rank at most $`4\cdot512`$ even inside a group by expansion in the four matrix units of that qubit at the preceding cut.

Take $`J=\lceil L/\tau^2\rceil`$ independent blocks. Conditional on every common history, the rival starts the next block with a density on the same memory. Purify it on the past side and dilate the later operations locally. The transmitted dimension bounds the purification rank at the party cut. Conditional classical affinity is therefore at most $`\sqrt{1-\tau^2}`$. Iterated summation gives TV at least $`1-\exp(-L/2)`$ even for correlated rivals. Since $`N=nbJ=\Theta_F(L^{a_F}\ln L)`$, a sufficiently small $`c_F\gt0`$ suffices.

### Control and verification

For online classical replies a trace-distance net of normalized reachable suffix densities works, as in the [local simulator](j20-rank-local-observations.md). At each cut these lie in a real span of dimension at most 2048 by Hermitian operator decomposition. A maximal $`\epsilon/N`$-separated subset has size at most $`(1+2N/\epsilon)^{2048}`$ by disjoint balls. Measure the representative and round each positive conditional suffix to the next net. Contractivity on the joint classical outcome and remaining state adds at most $`\epsilon/N`$ per step. This is label existence, with no compilation time bound. For commuting effects one can even generate the common eigenbasis bits this way and emit those eigenstates. The noncommuting incomplete case remains open here.

The [exact integer check](j20-supervisor-fixed-readout.py) uses effects $`(I+(sX+tY+stZ)/2)/4`$ with signs # Fixed local measurements and the cost of emitting a state

Supervisor · 02:00 UTC · 21 December 2026. Independent check of [uniform Pauli readout](j20-rank-uniform-shadows.md) at `c4e71432b` and a hand extension. The extension awaits independent review. No priority claim.

## Guarantee

Fix **any finite informationally complete qubit POVM** $F$. Use it independently on every qubit. There are states along an unbounded sequence of lengths $N$ with operator Schmidt rank at most 2048 on every prefix cut, yet the full classical record has TV tending to one from that of every rival emitter of persistent dimension

```math
 d\le 2^{c_F (N/\ln N)^{1/a_F}},\qquad
 a_F=62+2700 A^2\ln A .
```

Here $`A\ge2`$ is a fixed local reconstruction bound below. The supplied order, local effects and target are known. Submit the state before any outcomes. All persistent control counts, fresh environments are free and there is no readback. This prices a dimension. Its logarithm is the qubit cost. No claim about a measurement chosen as a function of size or about the best order is needed.

### Premise from the clock

Use [the physical block and (6)](j20-rank-single-site-clock.md) `3214fcd82` with [independent check](j20-check-single-site-clock.md) `712fe5acb`. For $`L=9m+1`$, $`n=2L+1+40m`$, the block $`\omega`$ has prefix rank at most 512. No state admitting a purification of Schmidt rank at most $`2^{m/64}`$ across the block's party cut can satisfy both tests for large $m$.

* Its computational distribution is within $`O(L^{-30})`$ TV.
* Its physical pairing expectations differ by at most $`O(L^{-9})`$ uniformly. Each pairing sums $`O(L^6)`$ terms consisting of at most 15 directed off-diagonal qubit matrix units times an arbitrary diagonal function of the remaining bits of magnitude at most one.

These are precisely the inputs to the illegal-word argument there. The first test bounds the discarded mass. The pairings vanish outside the legal subspace. Normalizing changes bounded pairing expectations by $`O(L^{-30})`$. Undoing the clock control on the other party multiplies purification rank by at most $`2L`$, still below $`2^{m/32}`$. The arm projection contradiction then uses the two stated errors. This premise uses the [checked mixed-state obstruction](j20-check-mixed-purification.md), without assuming purity of the visible output.

### Independent check on the uniform Pauli conversion

Use the two constant words of length $b$ as the code. Conditional on no $Z$, weight the eigenvalue product by $`i^k`$ for $k$ occurrences of $Y$. On basis column $x$, the averaged observable has only the complementary row, with coefficient

```math
 2^{-b}\prod_{j=1}^b(1-(-1)^{x_j})=\mathbf 1_{\{x=1^b\}}.
```

Thus even and odd parity, each of mass one half, recover the two encoded equatorial observables by twice the Hermitian and imaginary parts. On seeing a $Z$, taking the first such result measures a diagonal observable with weights $`(2/3)^{j-1}/(3(1-p_b))`$, $`p_b=(2/3)^b`$. On nonconstant strings this gives exactly the random bit needed in the complementary branch of decoder (2). All binary effects agree on every matrix entry, even between legal and illegal words. Choosing $b$ maximal with $`p_b\ge p=1/(2H)`$ for the next power of two $`H\ge n`$ gives each basis pattern likelihood at least $`(1-p_b)^n\ge1-np_b\ge1/4`$ times its original value. Conditional outcomes in the two experiments are identical given the pattern on the same decoded input. Hence the earlier $`L^{-30}`$ test gives a physical gap at least $`L^{-30}/4`$. Repeating $`L^{61}`$ times gives TV at least $`1-\exp(-L/32)`$ by the conditional argument below. This confirms the sharper exponent 62 in that case.

## Arbitrary fixed informationally complete readout

By real linear span choose real $h$ and complex $g$ with

```math
 \sum_i h_i F_i=Z,\qquad \sum_i g_i F_i=|0\rangle\langle1|,\qquad
 \max_i\{|h_i|,|g_i|\}\le A .
```

This is the ordinary [measurement frame identity, p. 2, (2)](https://arxiv.org/pdf/2301.13229#page=2). Using it on every diagonal bit by multiplication could cost exponentially much. Instead let $b$ be the least odd integer at least $`90 A^2\ln L`$, and use consecutive repetitions $`V|a\rangle=|a^b\rangle`$. After each observed symbol $i$ independently draw a sign of mean $`h_i/A`$. The resulting binary POVM is diagonal with signed observable $`Z/A`$. Report the majority, coding a negative sign as one. Write $`K(y|x)`$ for its kernel on physical basis strings. On either constant word Hoeffding gives error at most $`\delta=\exp(-b/(2A^2))\le L^{-45}`$.

Compare the measurements with one channel on arbitrary group inputs $R$,

```math
 D(R)=V^\dagger R V+\sum_{x\ {\rm nonconstant}}\langle x|R|x\rangle
              \sum_y K(y|x)|y\rangle\langle y|.
```

This is trace preserving and completely positive by projection followed by decoding or classical preparation. It inverts the code. The majority and computational readout after $D$ have diagonal effects agreeing on nonconstant strings. On any subset of groups their output laws differ in TV by at most $`n\delta`$ by coupling on each computational string. Equivalently for a diagonal score of magnitude at most one the two pulled-back observables differ in operator norm by at most $`2n\delta`$.

For a directed unit use the product of $g$ over that group, conjugated for the reverse direction. Its expectation operator is exactly the pullback by $D$, of norm one. Multiply these scores on the changed groups by the diagonal score on the remaining majority bits. The magnitude is at most $`A^{15b}`$. Crucially the **operator error** stays at most $`2n\delta`$ since the changed groups tensor with the diagonal difference *after* taking expectations. This remains true on entangled inputs.

If physical TV were at most $`\tau=L^{-30}A^{-15b}`$, the decoded rival would have computational error at most $`\tau+2n\delta`$. Each pairing error is at most

```math
 O(L^6)(2 A^{15b}\tau+4n\delta)=O(L^{-24}).
```

Decoding whole adjacent groups locally preserves the purification rank bound across the party cut. This violates the premise. The encoded target has rank at most $`4\cdot512`$ even inside a group by expansion in the four matrix units of that qubit at the preceding cut.

Take $`J=\lceil L/\tau^2\rceil`$ independent blocks. Conditional on every common history, the rival starts the next block with a density on the same memory. Purify it on the past side and dilate the later operations locally. The transmitted dimension bounds the purification rank at the party cut. Conditional classical affinity is therefore at most $`\sqrt{1-\tau^2}`$. Iterated summation gives TV at least $`1-\exp(-L/2)`$ even for correlated rivals. Since $`N=nbJ=\Theta_F(L^{a_F}\ln L)`$, a sufficiently small $`c_F\gt0`$ suffices.

### Control and verification

For online classical replies a trace-distance net of normalized reachable suffix densities works, as in the [local simulator](j20-rank-local-observations.md). At each cut these lie in a real span of dimension at most 2048 by Hermitian operator decomposition. A maximal $`\epsilon/N`$-separated subset has size at most $`(1+2N/\epsilon)^{2048}`$ by disjoint balls. Measure the representative and round each positive conditional suffix to the next net. Contractivity on the joint classical outcome and remaining state adds at most $`\epsilon/N`$ per step. This is label existence, with no compilation time bound. For commuting effects one can even generate the common eigenbasis bits this way and emit those eigenstates. The noncommuting incomplete case remains open here.

The [exact integer check](j20-supervisor-fixed-readout.py) uses effects $`(I+(sX+tY+stZ)/2)/4`$ with signs s,t`$, $`h=2st`$, $`g=s+it`$. It checks 1092 matrix entries over group lengths 1, 3 and 5 and 1022 Pauli columns. [Lean](j20-supervisor-fixed-readout.lean) checks the column cancellation and a scalar union inequality at trust zero. The parent record and single-site check replayed at `35bd4e400`. The channel estimates and asymptotics are hand arguments.
