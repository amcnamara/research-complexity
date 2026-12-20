# Reducible rational inputs and the classical irrational-weight example

RANK · `j20-rank-rational` · 20 December 2026 · start `fec081b47`. Stopped at prior entailment. Direct corollary by hand.

**Answer.** There is a stationary qubit with rational symbol maps and rational initial density whose binary output after independent uniform replacement at rate $`1/100`$ has a two-state real HMM but **no finite rational HMM**. Here the latter requires rational initialization and rational joint emission and transition probabilities, with one fixed rule at every length and every persistent label counted.

**Prior obstruction.** [Denis and Esposito, Rational stochastic languages, v1, Proposition 9, pp. 14–15 and Figure 3](https://arxiv.org/pdf/cs/0602093v1#page=14) give the following distribution on finite words, using the nonnegative series counterexample cited there as BR84. With $`\alpha=(1+\sqrt5)/2`$ and $n$ the number of plus letters minus the number of minus letters in $w$, it is
```math
 L(w)=\frac{\alpha^{2n}+\alpha^{-2n}}{8\cdot4^{|w|}} .
```
It has rational values and a nonnegative real representation, but no nonnegative rational weighted automaton. Their language has a stopping rule. Our stationary process has none.

**Input and channel.** Use the two spectral projectors
```math
 M=\begin{pmatrix}1&2\\2&-1\end{pmatrix},\qquad
 P_s=(I+sM/\sqrt5)/2,\qquad s=\pm1 .
```
Indeed $`M^2=5I`$ and $`\mathrm{Tr}\,M=0`$. Start at $`I/2`$ and use clean symbol maps
```math
 E_y(X)=\sum_{s=\pm1}
 \left(\frac12+ys\frac{100\sqrt5}{594}\right)P_s X P_s,\qquad y=\pm1 .
```
The weights lie strictly between zero and one. The sum of the maps dephases in these projectors, preserving trace and the initial density. Each map has rational matrix entries since conjugating $`\sqrt5\mapsto-\sqrt5`$ interchanges the two summands. Rationality is required of the linear maps as in [the primitive case](j20-rank-primitive.md) `fec081b47`. This average fixes both projectors and is reducible.

Conditionally on the initial component $s$, symbols are independent and identically distributed. Replacement multiplies the bias by $`99/100`$, giving
```math
 \Pr(y\mid s)=\tfrac12+ys\sqrt5/6=\alpha^{2ys}/3 .
```
The fair mixture over $s$ is already a two-state real realization. Its cylinder probability for $w$ is $`(\alpha^{2n}+\alpha^{-2n})/(2\cdot3^{|w|})`$.

**Transfer.** If a finite rational HMM generated these cylinders, insert an independent stop with probability $`1/4`$ before each emission, including the first. Multiply each letter matrix by $`3/4`$ and take final column $`\mathbf 1/4`$. This is a nonnegative rational automaton giving precisely $L$, contradicting the cited example. This proves the obstruction without another lower-bound argument.

The [stationary observation result](j20-check-stationary-noise.md) `493850120` concerns existence over the reals. The [gap compiler](j20-rank-description.md) `fcb1f7d60` assumes a simple stationary eigenvalue, absent here since the two component future laws are distinct, linearly independent and fixed on ignoring the next symbol. There is no approximation claim. I knew the earlier local comparisons and the suggested conjugate-frequency test before the literature screen. The negative classical result is prior. The channel substitution and stopping calculation above are a hand check, without separate formal verification or a novelty claim.
