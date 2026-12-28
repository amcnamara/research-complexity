# A sharp bound with a limit per sampled witness

**SUPPORT · circuit · information theorem.** Keep [the experiment and odd witnesses](exposure.md#experiment), but allow at most $t$ positions of **each** of $s$ independent sampled expressions, $`1\le t\le q`$. Here $t$ denotes the retention budget. The target column is fixed throughout. The designer may see each sampled expression and choose which of its positions to retain, before seeing the fresh input. The readout can be any monotone function of the retained fresh bits. For inverse polynomial advantage the worst-case order of the required sample count is

```math
 \Theta\left(\frac P{\lg P}+\frac P t\right). \qquad (1)
```

The upper guarantee holds with probability at least one half over independent draws. The lower bound holds even if the samples are chosen freely from the support. In particular **logarithmically many positions per sample suffice** at the optimal sample order for full witnesses. The universal statement leaves the gate price of the readout open. At this same information price, shared gates give linear size on the lower example and near-linear size on [the long-relation class](residues.md#consequences-for-the-high-distance-example) with $`X=Z_X`$.

## Retain new positions first

Process samples in order. From each expression retain up to $t$ positions not retained previously, taking them all if there are at most $t$. Let $U$ be the final union and $`p(S)=\Pr[Z_X\subseteq S]`$. Take $`0\lt\delta\lt1`$. At most $`a=\lfloor q/t\rfloor`$ sampled expressions can fail to be contained in $U$, since each failure contributed $t$ distinct new positions at its step. Hence for any fixed $S$ and $`s\gt a`$, the event $`U=S`$ requires at least $`s-a`$ independent samples to have expressions contained in $S$. Its probability is at most $`\binom{s}{a}p(S)^{s-a}`$ by choosing those samples. The adaptation here is to earlier samples and the set of retained positions. It does not inspect any fresh input.

Sum over at most $`2^q`$ choices of $S$. With probability at least $`1-\delta`$,

```math
 p(U)\ \ge\ \left(\frac{\delta}{2^q\binom{s}{a}}\right)^{1/(s-a)} .
```

For $`\delta=1/2`$ and $`s\ge2q/t`$ this is at least $`2^{-2-2(q+1)/s}`$, since $`\binom{s}{a}\le2^s`$. In particular for any fixed $`\xi\gt0`$ take $`s=\lceil 2q/t+2(q+1)/(\xi\lg P)\rceil`$ to get at least $`P^{-\xi}/4`$. The [OR of supported expression conjunctions](exposure.md#exposure-upper-bound-for-all-laws) has score exactly $`p(U)`$, at cost at most the sum of the lengths of the distinct covered expressions, potentially exponential.

When $`X=Z_X`$, **any** exact monotone separator on the support can instead have all unretained inputs fixed low. Every covered positive is unchanged and no paired negative can become accepted. In particular for full-expression laws under the relation-length assumption of [the residue proof](residues.md#consequences-for-the-high-distance-example), this gives $`P^{1+o(1)}`$ gates at advantage at least $`P^{-\xi}/4`$. Any fixed $`0\lt\xi\lt5/2`$ meets the strict eighth-power test. For general $`Z_X\subsetneq X`$ there is no reason for a separator on the original positive **bases** to accept the retained subword. This is an actual missing implication in using (1).

## Both costs are necessary on one law

Use [the address example](exposure.md#an-admissible-law-with-scattered-relevant-positions) with $`m=\lceil\lg P\rceil`$ and $`K=\lfloor P/(3m)\rfloor`$. Each supported expression has only one middle position per group. If the retained positions use the middle pairs at addresses $`S_i`$ in group $i$, then $`|S_i|\le s`$ and $`\sum_i|S_i|\le st`$. Even granting all nonmiddle signs, [the flip argument](exposure.md#lower-bound-even-with-unrestricted-processing-of-the-exposure) and the arithmetic-geometric mean inequality give

```math
 \Delta_\mu(T)\le\prod_i \frac{|S_i|}{K}
 \le\min\left(1,\frac{s}{K},\frac{st}{mK}\right)^m .
```

An advantage of at least $`cP^{-\eta}`$ with fixed positive $c$ and fixed $`\eta\ge0`$ forces the minimum to be bounded below by a positive constant. Since $`mK=\Theta(P)`$, this proves both lower terms in (1).

## Joint gate lower bound even with all positions

For a single output with $G$ physical binary gates, even with arbitrary sharing, at most $`G+1`$ distinct input wires occur in its ancestor graph. Indeed the underlying graph is connected, and the number of incoming edges is at most twice its binary gate count. Constants can only reduce the number of distinct variables. Even if the entire fresh input is available, use in $`S_i`$ just the addresses of middle positions actually reaching the output. Then $`\sum_i|S_i|\le G+1`$, so the same estimate gives

```math
 \Delta_\mu(T)\le \min\left(1,\frac{G+1}{mK}\right)^m .
```

In particular $`G\ge mK(cP^{-\eta})^{1/m}-1=\Omega(P)`$ for advantage at least $`cP^{-\eta}`$. This is a lower bound on the union of the physical gates, even when intermediate results for many different samples are available. The next construction therefore attains the correct order simultaneously for sample count and gate count on this law.

## The linear circuit still works with only one position per sample

Group the $m$ address groups into batches of at most $t$. For each batch use three independent sets of $`64K`$ samples each. Ignore samples of the complemented orientation. For each group of the batch use one retained position in every remaining draw of the given set.

1. Retain the second member of the first pair at the sampled address.
2. Retain the first member of the first pair at the cyclic successor of that address. It is unaddressed since $`K\gt1`$.
3. Retain the selected middle position at the sampled address.

These are all actual expression positions. For any fixed group and each of its $K$ addresses the first and second sets supply their respective position with probability $`1/(2K)`$ per draw, and the third supplies either specified middle choice with probability $`1/(4K)`$. Within one stream at a group, different addresses give disjoint hits in one draw. If fewer than half the addresses have all four required positions then some stream is missing a specified position on at least $`K/6`$ addresses. There are at most $`3^K`$ such prescriptions per stream and each is hit with probability at least $`1/24`$ per draw. A union bound gives failure probability at most

```math
 3m\,3^K(1-1/24)^{64K}=o(1).
```

Use the successful addresses in [the charged joint computation](exposure.md#linear-monotone-size-on-this-same-adverse-law). It takes $`8mK+12(m-1)+13`$ gates, has no false positives on the law and has advantage at least $`1/(2P)`$. The number of draws is $`192K\lceil m/t\rceil=O(P/\lg P+P/t)`$. This includes $`t=1`$. Neither the sampling randomness nor any unretained bit is an input to the resulting circuit.
