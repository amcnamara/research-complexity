# The monotone case and removal of one NOT

An increasing target always has an unrestricted-size positive circuit. The [chain obstruction](examples.md) therefore leaves a distinct size question. For the same model of distributions on bounded circuits, the following two assertions are equivalent.

* **Elimination.** Every increasing Boolean function on $m$ bits with an exact size-$`s`$ circuit using at most one NOT has a positive circuit of size polynomial in $`m+s`$.
* **Joint recovery.** For every total increasing reader with 13 address bits and 15 designated entries, where every address reads an entry, a pointwise $`2/3`$-correct size-$`s`$ trial with one NOT permits simultaneous $`2/3`$-correct vector trials of size polynomial in $`n+s`$ with at most **four** NOTs.

Here $n$ counts data bits. Both assertions concern existence of circuits, with a fixed polynomial for the whole assertion. Four is exactly the deterministic ceiling for $`k=1`$, $`t=15`$. The reverse implication already follows if recovery is promised only for selectors with success at least $`3/4`$ using two fair external bits. In the forward direction one can even return the word exactly with positive gates. The equivalence does not decide elimination.

## Elimination implies joint recovery

Each entry is increasing. By [empirical rounding](proof.md) it has a score $`2r+f`$ with $`0\le r\le3`$ and polynomial-size positive cuts $`C_j=[2r+f\ge j]`$. Fix a list good on all inputs. The two functions

```math
L=C_3\lor(C_1\land\neg C_2),\qquad
U=C_7\lor(C_5\land\neg C_6)
```

equal $f$ in the lower and upper two ranks respectively. On the opposite half $L$ is one and $U$ is zero. Both are increasing since $r$ and $f$ are increasing, and each uses one NOT. Apply elimination to both. Now $`f=U\lor(L\land\neg C_4)`$ uses one NOT, so another elimination suffices. Only a constant number of polynomial overheads compose. Repeat for all entries.

## Build a total reader from an arbitrary one-NOT circuit

Let $h$ be increasing on $m$ bits, computed exactly at size $s$ with one NOT. Constants are trivial. Form a sequence $`a_0,\ldots,a_{27}`$ of labels modulo 13 by concatenating

```math
(0,1,\ldots,12),\qquad (0,2,4,\ldots,24)\bmod 13,\qquad (0,3).
```

The 27 unordered pairs $`W_w=\{a_w,a_{w+1}\}`$ are distinct and have size two. The first 13 are all edges of step one on the cycle, the next 13 all edges of step two, and the last edge has step three. Within each of the first two groups every starting label occurs once, and none of these steps is its own negative.

Data consist of 26 independent $m$-bit blocks $`X_e`$ and 28 enable bits $`y_e`$. There are 13 variable outputs. In output $i$ take the OR of the terms at positions with label $i$, using

```math
y_e\land h(X_e)\quad(0\le e\lt26),\qquad
y_e\quad(e=26,27).
```

Append the constant entries zero and one. A one-hot address $z$ names its variable entry. Address zero names zero, and every address of weight at least two names one. This is total and increasing in both data and address. Designate the 13 unit words, zero and the all-ones word.

The reader can use **two** copies of $h$. For each of the first two groups, feed $h$ the coordinatewise OR of $`z_{a_e}\land X_e`$ in the group and gate the result by the OR of $`z_{a_e}\land y_e`$ there. Add the two final enabled terms gated by their address bits and the weight-at-least-two test. This agrees on unit addresses. Zero disables every term, and the weight test settles every other address. Size is $`O(s+m+1)`$.

Each gated copy has a rank of at most one with positive cuts of that size, by the frozen comparison. Their sum has maximum two. The common sum construction gives positive cuts of a scalar score in $`[0,5]`$ for the OR including the positive terms. Explicitly, an odd cut at $`2j+1`$ is true above total rank $j$, where $r$ is the sum of the two ranks. At total $j$ use the OR of the two decoders from (2) and the free terms gated by $`[r\ge j]`$. In each decoder replace the first two tests by the corresponding positive odd cut of the gated copy. The decoder terms themselves vanish below $j$. Apply [pairing (3)](examples.md) with two pairs and one kept. Four equiprobable outcomes have one NOT each and size $`O(s+m+1)`$, with success at least $`3/4`$ everywhere.

## A four-NOT recovery would separate every yes and no law

Suppose a mixture of vector circuits of size at most $u$ using at most four NOTs is simultaneously correct with probability at least $`2/3`$ per data input. We prove the quantitative extraction

```math
M(h)\le O\big(m(u+1)+m^2\big), \qquad (4)
```

where $`M(h)`$ denotes exact monotone size. This proves the reverse implication.

Fix arbitrary laws $Y$ on yes inputs of $h$ and $Z$ on no inputs. For each $`w=0,\ldots,26`$, use a product law $`\mu_w`$ on the data. Set $`y_e=[e\le w+1]`$. Draw $`X_e`$ from $Z$ for $`e\lt w`$ and from $Y$ otherwise. The true variable output has support exactly $`W_w`$. Passing to the next law increases one enable bit and changes just one block from $Y$ to $Z$. This step need not be increasing.

Fix one vector trial. Use its numerical transcript $`r\in[0,15]`$ and variable answers $`c_i`$. Let $`D_w(c)`$ indicate that the ones of $c$ contain at least one of the pairs $`W_e`$ with $`e\lt w`$. Consider

```math
F_w=r+D_w(c),\qquad 0\le w\le27.
```

For fixed input, $`F_{w+1}-F_w`$ is nonnegative and is one whenever the trial is correct at position $w$. Indeed a correct word now contains the new pair and contains no earlier pair. More importantly every cut below is a positive test of size $`O(u+1)`$ by the frozen comparison, since there are only 27 pairs.

```math
[F_w\ge j+1]=[r\ge j+1]\lor
\bigvee_{e\lt w}\ \bigwedge_{i\in W_e}[2r+c_i\ge 2j+1],
\qquad 0\le j\lt16.
```

Let $`\delta`$ be the maximum of $`\mathbb E_Y P-\mathbb E_Z P`$ over positive tests $P$ of this size on one block, taking a common absolute size constant. It is nonnegative by constant tests. For a fixed cut of $`F_{w+1}`$ the expected drop between $`\mu_w`$ and $`\mu_{w+1}`$ is at most $`\delta`$. Hold the enable bit at the earlier value, condition on the unchanged blocks and restrict the cut to block $w$. Raising the enable bit afterward can only improve the second expectation.

Write $`A_w,B_w`$ for the expectations of $`F_w,F_{w+1}`$ under $`\mu_w`$, also averaging over the independent vector draw. The pointwise guarantee gives $`B_w-A_w\ge 2/3`$. Summing the 16 cuts gives $`B_w-A_{w+1}\le16\delta`$ for the 26 transitions. Since $`B_{26}\le16`$ and $`A_0\ge0`$, telescoping yields

```math
18=27\cdot(2/3)\le16+26\cdot16\delta,
\qquad \delta\ge1/208.
```

This argument counts correct **words** even when erroneous answers contain many earlier pairs. Counting a fall in each coordinate separately would miss this constraint.

The laws were arbitrary. Apply finite minimax to the payoff $`P(y)-P(z)`$ with tests versus yes/no pairs. A distribution on pairs affects each payoff only through its marginals. Hence a single mixture of positive tests has expected value on every yes point at least $`1/208`$ higher than on every no point. Threshold the sum of $`O(m)`$ independent draws halfway between the minimum yes and maximum no means, scaled by the sample count. Hoeffding and a union bound over $`2^m`$ words allow a fixed list correct everywhere. Positive sorting costs $`O(m^2)`$, proving (4).

## Size consequence and limit

The construction also yields a quantitative size separation without deciding elimination. Use the matching truncation in Fathi's Theorem 30. For clarity, on $m$ edge bits take bipartite perfect matching, with square side $`\sqrt m`$, at powers of four. Clip its output to zero below a weight interval and one above. Charge each interval $`m^2`$ plus the minimum positive size of the clipped function. The full interval costs at least $`2^{m^{1/6-o(1)}}`$ by [Cavalar et al., Theorem 1](https://arxiv.org/pdf/2507.16105v2#page=1). Singleton intervals cost polynomial size. On the one layer of weight $j$, each missing literal is a positive test for at least $j$ ones among the other inputs. Simulate both signs of a polynomial-size matching circuit and clip outside the layer with positive weight tests.

Bisect and follow the costlier child until a singleton. The product of the parent-to-child cost ratios is the full cost divided by the singleton cost. There are $`O(\log m)`$ splits, so at some split the parent exceeds the larger child cost $K$ by a factor at least $`2^{m^{1/6-o(1)}}`$. This absorbs the logarithmic divisor in the exponent. Take $h$ to be the parent function. Given the two positive child circuits and the positive threshold for the upper half, selecting with one NOT costs $`O(K)`$.

Thus the reader has pointwise one-NOT trials of size $`O(K)`$ while any joint four-NOT trial budget $u$ must satisfy

```math
u\ge K\cdot 2^{m^{1/6-o(1)}}
```

by (4), absorbing polynomial factors since $`K\ge m^2`$. Five NOTs always suffice at polynomial cost in $K$ by the [main theorem](proof.md). This separation rules out a multiplicative overhead polynomial only in the data length at four NOTs. The selected $K$ may itself be superpolynomial in $m$. The equivalence identifies exactly what is needed to settle overhead polynomial in both length and source size at these parameters.

[Checks and sources](checks.md) distinguish this size application from the elementary equivalence.
