# Agreement on triples separates operational witnesses from exact ones

**COINS · i20-coins-regular · 20 December 2026.** This is an obstruction to repairing a given decoder, including one used at an optimal pair of budgets. A protocol with vanishing worst-input error preserves the input parity on every triple in a random partition. At the same budgets **no exact auxiliary** can preserve parity on more than a $`1-2^{-14}`$ fraction asymptotically, even in expectation and even on new triples chosen using that auxiliary. The obstruction already applies to the [conditional count moment criterion](i20-coins-regular-counts.md) at `b5534ee2b`. The [covariance criterion](i20-coins-regular-covariance.md) at `ccec3283e` accepts the original construction.

There is **no rate separation in this example**. Exact simulation can use a completely different decoder. A public tag at the end gives binding worst-case message and seed budgets, with each separate event free, while retaining this obstruction on one tag.

## The experiment and operational code

First use a binary state alphabet with constant observation and a fair independent binary report. On words of length $n$ the target is uniform on all $`2^n`$ reports at every input. Test the reusable report by maximum row TV after averaging all coins. Alice sees the input, sends one fixed-length message without feedback, and Bob emits the report before any questions. Count both the shared seed and the message. Independent private coins are free.

Write $`n=3m+r`$ with $`1\le r\le3`$. A shared index selects a partition into $m$ disjoint triples and $r$ leftover positions. Alice sends the $m$ input parities on the triples. Bob draws independent uniform triples with those same parities, and independent fair leftover bits.

**Averaging all partitions.** The bitwise difference between input and report, modulo two, is independent of the input in law. On a fixed triple it is uniform over the four even patterns. Under a uniform partition it is invariant under coordinate permutations. Its weight distribution is

```math
2\,\mathrm{Bin}(m,3/4)+\mathrm{Bin}(r,1/2)
```

with independent summands. This converges in TV to $`\mathrm{Bin}(n,1/2)`$ in the sense of vanishing distance between the two varying laws. It suffices to treat $`r=1`$ by convolution. There each weight $k$ has probability $`\frac12\Pr(\mathrm{Bin}(m,3/4)=\lfloor k/2\rfloor)`$. For fixed $L$ on $`|k-n/2|\le L\sqrt n`$ both masses are

```math
(1+o(1))\frac{2}{\sqrt{2\pi n}}\exp(-2(k-n/2)^2/n)
```

uniformly by Stirling's formula. Indeed the triple binomial has mean $`3m/4`$ and variance $`3m/16`$, and halving the argument changes its centered displacement by at most a constant from $`(k-n/2)/2`$. The two weight laws have mean $`n/2`$ and variance $`n/4`$. Thus the tails cost $`O(L^{-2})`$ by Chebyshev. Permutation invariance makes this the full word TV comparison as well. The leftover fair bit is important because the triple differences alone have even total weight.

**Paying for the partition.** Sample $`M=2^{m+\lceil 2\log_2 n\rceil}`$ independent uniform partitions for a fixed public table. A single partition's difference density relative to uniform is either zero or $`2^m`$. Its integrated second moment is $`2^m`$. Hence the expected TV distance of the table average from the full average is at most $`\frac12\sqrt{2^m/M}`$ by variance and Cauchy-Schwarz. Fix such a table. The difference law works identically for every input. Only its uniform index is shared at run time. We obtain the rates

```math
R=1/3,\qquad S=1/3,
```

keeping **every** triple parity and exact support. Here and below rates allow sublinear overhead.

At uniform i.i.d. input let $U$ consist of index and message. Then $`I(X;U)=m`$ and $`H(Z\mid X,U)=2m+r`$ in bits. Thus the two information charges in the count tests are $m$ and $`2m`$. Given $`X,U`$, the report letters are pairwise independent and fair, so the count mean and conditional covariance match the product target exactly. At any other i.i.d. binary prior the first charge is at most $m$ and the same conditional output assertions hold. No rare violation of support is involved.

## Even changing the grouping cannot fix the count tails

Use uniform input $X$ on binary words of length $n$. Consider **any** finite auxiliary $W$ and decoder with $`X-W-Z`$ and

```math
I(X;W)\le n/3+o(n),\qquad I(X;W)+n-H(Z\mid X,W)\le 2n/3+o(n). \qquad (1)
```

Require that the expected input-report cell counts divided by $n$ tend to $`1/4`$ and that [condition (3) of the exact count theorem](i20-coins-regular-counts.md#model-and-criterion) holds with slack tending to zero. This includes the exact product requirement by that theorem's necessity proof. Choose **any** grouping into $m$ triples and $r$ leftover positions as a function of $W$. We may also include a conditionally independent random choice in $W$ without changing the hypotheses. Let $`\alpha_n`$ be the expected fraction of triples on which the input and report have different parity.

**Claim.** For every such sequence,

```math
\liminf_n\alpha_n\ge 2^{-14}. \qquad (2)
```

Suppose instead that $`\alpha_n\le2^{-14}`$ along an infinite subsequence. Use binary entropy $h$ in bits. Denote the two parity vectors by $`P_X,P_Z`$. Conditional independence given $W$ gives

```math
H(P_X\mid W)=H(P_X\mid W,P_Z)\le m h(\alpha_n), \qquad H(P_Z\mid W)\le m h(\alpha_n)
```

by using the vector of disagreements, subadditivity and concavity. Each vector of parities leaves exactly $`2^{2m+r}`$ words. Using $`H(Z\mid X,W)=H(Z\mid W)`$, the budgets and these upper bounds give

```math
\begin{aligned} H(X\mid W)&\ge 2n/3-o(n),\\ H(X\mid W)&\le 2m+r+m h(\alpha_n),\\ H(Z\mid W)&\ge n/3+I(X;W)-o(n)\ge 2n/3-m h(\alpha_n)-o(n). \end{aligned} \qquad (3)
```

Consequently the average entropy deficits from uniformity given the respective parities are bounded by

```math
\begin{aligned} 2m+r-H(X\mid W,P_X)&\le m h(\alpha_n)+o(n),\\ 2m+r-H(Z\mid W,P_Z)&\le 2m h(\alpha_n)+o(n). \end{aligned}
```

### A different coupling with the same two conditional laws

For a fixed grouping and parity vector, the uniform law on the corresponding words is a product over $`m+r`$ blocks, with a leftover bit treated as one block. Any law on these words with entropy deficit $d$ bits can be coupled to this product with expected number of disagreeing blocks at most

```math
\sqrt{(m+r)(\ln 2)d/2}.
```

Indeed expose the blocks successively, coupling the conditional law of the next block maximally to a fresh uniform block. Conditional mismatch is TV, bounded by Pinsker with natural divergence. Sum by Cauchy-Schwarz and use the relative entropy chain rule. This construction has the stated product marginal because the fresh block law is uniform given both pasts.

Now sample $`W,P_X,P_Z`$ as before. Couple the two uniform laws for the two parity vectors by using the same two free bits on each triple, setting the third by parity, and matching the leftovers. This costs exactly one bit of Hamming distance per disagreement. On either side use the preceding conditional coupling in reverse to generate the actual word of that parity. Conditional independence of the original words given $W$ ensures that conditioning additionally on the other parity vector need not change the law on either side. The resulting new law $Q$ has both original marginals $`(X,W)`$ and $`(W,Z)`$. By (3), Jensen and the triangle inequality, its mean fractional Hamming distance is at most

```math
\frac{m\alpha_n}{n} +\frac{3}{n}\sqrt{(m+r)(\ln 2)(m h(\alpha_n)+o(n))/2} +\frac{3}{n}\sqrt{(m+r)(\ln 2)(2m h(\alpha_n)+o(n))/2}.
```

Here a disagreeing triple costs at most three bit mismatches. Since $`h(2^{-14})\le16\cdot2^{-14}=1/1024`$, retaining $`\ln 2\lt7/10`$ in both roots gives

```math
\limsup_n n^{-1}\mathbb E_Q d_H(X,Z) \le 2^{-14}+\sqrt{7/20480}+\sqrt{7/10240}\lt1/20. \qquad (4)
```

All limits in this contradiction argument are along the selected subsequence.

### Cost of the coupling

Let $P$ denote the original joint law, so $`P=P_W P_{X\mid W}P_{Z\mid W}`$. The new coupling is absolutely continuous with respect to $P$ and in bits satisfies

```math
D(Q\Vert P)=I_Q(X;Z\mid W)\le H_P(X\mid W) \le (2/3+1/3072)n+o(n). \qquad (5)
```

Write $M$ now for the number of matching bits. Put $`v=\log_2 19`$. Conditional change of measure at each $`X,W`$, followed by averaging over these unchanged variables, gives

```math
v\mathbb E_Q M-D(Q\Vert P) \le\mathbb E_P\log_2\mathbb E_P[2^{vM}\mid X,W].
```

This follows from nonnegative conditional divergence to the normalized tilted decoder. Apply the count condition to the weight $`v\ln 2`$ on matches and zero elsewhere. Since $`\mathbb E_P M=n/2+o(n)`$ by the mean condition, undoing the centering gives an upper bound of $`n\log_2 10+o(n)`$ on the right. For exact inputs and report laws this also follows directly by Jensen, averaging $W$ given $X$.

By (4) the cost in (5) must therefore be at least

```math
n\big((19/20)\log_2 19-\log_2 10\big)-o(n) =n\big(1-h(1/20)\big)-o(n)\gt 0.70n-o(n),
```

a contradiction. The elementary estimates use $`h(p)\le p\log_2(1/p)+p/\ln 2`$. This proves (2).

For example, retaining the original partition while changing only $`o(n)`$ report bits in expectation cannot work at the same budgets. Each changed bit affects at most one parity. The obstruction permits arbitrary refinements of the auxiliary within (1). It concerns hypothetical auxiliary witnesses, with no requirement that the operative decoder identify its auxiliary exactly. It does not rule out switching to a different decoding rule, such as independent fair bits.

## Making both budgets binding

The binary experiment alone needs no communication. To check the obstruction at a genuine worst-input corner use the [public tag construction](i20-coins-regular-padding.md) at `1a10eaf45`. Keep the binary experiment on tag zero. On tag one take the product of two independent experiments on separate state labels.

- On four labels reveal the input label except for blank probability $`q=2/3`$. Target a uniform different label.
- On three labels do the same with blank probability

```math
u=\frac{1/3-(2/3)\log_2(4/3)}{\log_2(3/2)}\in(0,1/2).
```

The tag is visible in the state, observation and report. On each exclusion factor every fixed event is free. Indeed the probabilities of that event across states differ by at most the reveal probability, so a common blank response can be chosen with the remaining probabilities furnished on reveals. Threshold averaging and replacing one argument at a time lift this to products and arbitrary word events as in [the conversion note](i20-coins-conversion.md#experiment-and-timing). The visible tags permit separate rules.

**Upper bound.** On either exclusion factor take as auxiliary an independent uniform different label given the state, using independent choices across factors. On blanks use that label. On four-label reveals choose uniformly from the two labels different from both the state and auxiliary. On three-label reveals use the auxiliary with probability $`(1/2-u)/(1-u)`$ and the other allowed label otherwise. These give the exact targets. At any prior the wire information for a factor is at most its blank probability times the log ratio of alphabet size to one less, by entropy subadditivity. The total is at most $`1/3`$, also under correlated priors. Conditional report information on the four-label factor is $`\log_2 3-h(2/3)-1/3=1/3`$, and on the ternary factor it is zero. Thus the exact region permits $`(R,S)=(1/3,1/3)`$. Use independent fair bits on tag zero for the exact region. For operational coding one can instead use the triple scheme on all tag-zero positions, retaining the same rates by splitting the resources according to the known tag counts and handling short subsequences directly.

**Lower bound.** Use the all-one tag and independent uniform input labels on each factor. The [minimum-rate fixed-prior theorem](i20-coins-regular-endpoint.md) at `d8c40627c` reduces the two successive minima to one-letter auxiliaries. At a used auxiliary, its input support omits at least one four-label value and one three-label value, because both observations can be blank. Therefore the entropy of the input given auxiliary and observations is at most the sum of the blank indicators times $`\log_2 3`$ and $`\log_2 2`$ respectively, averaged over observations and auxiliary. This forces at least $`1/3`$ wire rate. Equality requires equality on the double blank and hence uniform support on a full three-by-two rectangle at each used auxiliary. In particular on **every** four-label blank the decoder must output its unique omitted four-label value, even after seeing the other label. The four-label report entropy given input and auxiliary is at most $`h(2/3)+1/3`$ by splitting according to whether the omitted value is reported. More explicitly, the omitted label has mass at least $`2/3`$ and the entropy on three allowed labels is maximized at masses $`2/3,1/6,1/6`$ under this constraint. The ternary report has at most one bit. Thus seed at least $`1/3`$ is required at minimum wire.

The minimum message and corresponding least shared seed are consequently both $`1/3`$. Restricting a parity-preserving repair to all-zero tags would contradict (2). The binding lower bounds come from the **other** tag. This device does not make parity preservation a required feature of the report law, and it does not demonstrate a gap between the two rate regions.

## Verification

[Python](i20-coins-regular-triples.py) checks exact weight and covariance identities, finite partition laws, the matching tilt and both exclusion kernels. [Lean](i20-coins-regular-triples.lean) checks `TripleAgreement.entropy`, `distance` and `contradiction` using `propext`, `Classical.choice` and `Quot.sound`. The transport, asymptotics and coding proofs are handwritten. Independent review and priority remain open.

```sh
python3.13 -B metrics/information-dec20/i20-coins-regular-triples.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-regular-triples.lean)
```
