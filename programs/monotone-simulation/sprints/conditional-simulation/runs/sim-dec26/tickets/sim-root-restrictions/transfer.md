# The graph root controls diverging savings

**Claim for the family obligation.** In the [fixed model and notation](restrictions.md), assume $`C(F_n)\le n^A`$ eventually. Call a saving *diverging* if one fixed polynomial bounds size at all sufficiently large lengths and the difference between $`\lceil\log n\rceil`$ and the NOT count tends to infinity. For native HALF-CLIQUE use $`N=\binom v2`$ and all sufficiently large $v$.

1. The two recursive inputs jointly admit a diverging saving, with a single polynomial charge. They also admit common monotone circuits on growing weight intervals.
2. **K3 admits a diverging saving if and only if native HALF-CLIQUE does.** The reverse transfer permits arbitrary exact native circuits, including ones that never use a weight partition.
3. Separately, a polynomial monotone circuit on one growing middle interval exists for K3 if and only if it exists for native HALF-CLIQUE. Indeed the [positive interval property](middle.md) for either fixed family implies the corresponding universal one, including ignored-coordinate extensions. We do not infer this interval property from a small ordinary source or from an arbitrary diverging saving.

These are implications. No diverging upper saving for the whole K3 or native graph has been established from ordinary size alone.

## Why both recursive inputs can use growing bands

Take $`D=\lfloor\log n/\log m\rfloor=\Theta(\log n/\log\log n)`$. It is the **local** width cost $`m^D\le n`$ that matters. For each occurrence of the seed and each start $`0\le s\le m`$ obtain a positive circuit correct on local weights in $`[s,s+D)`$ truncated to $`[0,m]`$. The directly restricted ordinary size $`n^A`$ already suffices. No polynomial bound in $m$ is needed at this step. The stronger local source will remove $A$ from the final gate count.

For clarity, [Kardeş, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) charges $`O(m^D(n^A+m^2))`$ gates here with an absolute implicit constant. To see the uniformity in $D$, clip the bit to zero below the interval and one above. For this clipped bit $G$ with last weight $e$, replace each negative literal in a De Morgan circuit by $`G|_{x_i=0}\lor[|x_{-i}|\ge e]`$. It lies between the two restrictions. On a true input the replacement dominates the literal, and on a false input it is bounded by the literal. This proves correctness by positivity in the literals. Each replacement is a threshold in the one-layer case, otherwise a clipped restriction one layer shorter. Each node uses a constant number of copies of the ordinary restricted DAG and threshold tables, computing both signs by dual gates and sharing replacements by variable. The recursion has at most $`1+m+\cdots+m^D\le2m^D`$ nodes including threshold leaves. This use of the lemma keeps the local length in the base of the power.

**Passing to a global interval.** Let $u$ count ones in one seed and $t$ count the rest in the chosen ambient coordinates. For a global interval $`[a,a+d)`$ with $`1\le d\le D`$ expose the following signal for that seed, writing $`E_s`$ for its local circuit.

```math
\bigvee_{s=0}^{m}\bigl([u\ge s]\land [t\ge a-s]\land E_s\bigr).
\qquad (1)
```

Thresholds at nonpositive indices are one. On the promised interval, $s=u$ is enabled. Every enabled $s$ has $`s\le u\lt s+d`$ by $`a\le s+t`$ and $`u+t\lt a+d`$. Thus all exposed signals agree even if each local circuit is arbitrary outside its interval. Feed all of them into the original positive trees. The argument works simultaneously for the two separate answers using **one** weight on $`X,Y`$, or with other coordinates, including ignored ones, in the complementary count. It also works for any single block in place of the seed if it has the corresponding local circuits. A separate circuit per single layer alone would not justify (1) for $`d\gt1`$.

**Total charges.** There are $`2b/m`$ seeds, hence $O(n)$ seed and start pairs. Their total cost is $`O(n^{A+2})`$ since $`m^2\le n`$ eventually. Positive prefix threshold tables for each block and its complement cost at most $`O(n^3)`$ together by the two-term counting recurrence. At most $n+1$ starts of a common global width use $O(n)$ more gates each for (1) and the trees. Sharing the tables and the local circuits gives one $`O(n^{A+2}+n^3)`$ bound even for this collection of outputs.

## One inversion budget for the full root

Suppose the native graph on $w$ vertices has an exact circuit of size $S$ with $q$ NOTs. Set $`R=2^q`$ and assume $R=O(n)$, automatic in the saving regime. Put $`K=\lceil 2b/D\rceil`$. Then K3 has an exact circuit with

```math
\text{NOT count}\ \le\ \lceil\log(R+K-1)\rceil,\qquad
\text{size}\ O\bigl(n^3+R(S+1)\bigr).
\qquad (2)
```

Here the eventual hypothesis matters for the displayed **size**. By the [local seed restriction](restrictions.md#a-separate-restriction-for-every-small-tree), $`C(h_m)=O_A(m^{3A})\le n`$ eventually. In the preceding total charge we can therefore replace the direct seed bound $`n^A`$ by $n$, yielding $`O(n^3)`$. This needs ordinary sources at lengths $`O(m^3)`$ with the seed parameters held fixed in the **graph restriction**. If only the one ordinary source at the current length $n$ is supplied, add $`O(n^{A+2})`$ to (2). The NOT count stays the same.

Use $K$ consecutive intervals of $D$ **positive** weights of $`X,Y`$, shortening the last one. The zero-based index $r$ of this interval has positive threshold tests. Assign weight zero to index zero. The first interval circuit from (1) has zero output at zero since $a=1$ disables every term and the outer trees preserve zero. Denote the two answers at proposed index $i$ by $`P_i,Q_i`$. On $r=i$ these are exact.

Use the transcript argument of [Fathi v1, Lemma 7 and Proposition 11](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8). Take $h$ to be the integer encoded by the inputs to the graph circuit's NOT gates in topological order, earliest bit most significant. For each $`0\le j'\lt R`$ freeze those gates to the complemented bits of $`j'`$. The resulting positive graph answer $`G_{j'}`$ is correct at $`h=j'`$. For a positive test of $`h\ge j'`$, start with one and visit the frozen gate inputs backwards. OR the input into the accumulator for a zero comparison bit and AND it for a one. The earliest disagreement sees the true gate input and decides the comparison. All earlier equalities pass that decision through. The proof also works for an unattained comparison string. Freezing and the sweep cost $O(S+1)$ per string.

For $`0\le l\le K+R-2`$ use all pairs with $`i+j'=l`$, $`0\le i\lt K`$ and $`0\le j'\lt R`$. Compute

```math
W_{i,j'}=[r\ge i]\land[h\ge j'],\qquad
A_l=\bigvee_{i+j'=l}
\bigl(W_{i,j'}\land \mathrm{Maj}_3(P_i,Q_i,G_{j'})\bigr).
\qquad (3)
```

The OR of just the guards is $`[r+h\ge l]`$. At $`r+h=l`$, precisely the true pair survives. Hence $`A_l`$ is correct there. All guards and answer circuits together cost $O(KR)$ gates beyond their previously charged inputs. This counts every pair, while the number of levels is only $`K+R-1`$.

Bisect these levels in a complete balanced tree padded on the right to the next power of two. Begin with the root flag one. At each depth OR the active flags ANDed with the corresponding midpoint threshold tests. One NOT supplies the opposite bit. AND each parent flag with these two bits to obtain its child flags. Inductively exactly the true subinterval is active. Out-of-range thresholds are constant zero. At the leaves OR the answers masked by their flags. This costs $O(K+R)$ gates and one NOT per depth, proving (2), including the one-level case. With only the weight rank, the same decoder returns both tree bits for $`\lceil\log K\rceil`$ shared NOTs.

**Quantifiers.** A native diverging saving with size $`S\le Q^B`$ means $`R=o(Q)`$. Since $`Q\sim n/16`$, $`K=O(n\log\log n/\log n)=o(n)`$ and $`w\to\infty`$, (2) gives a diverging saving with one degree, for example $`1+\max(3,B+1)`$ eventually. Conversely restrict at $`n=8v^2`$ as in the [length calculation](restrictions.md). The NOT count cannot increase, and $`\log n-\log N=O(1)`$ for every large $v$. The same proofs work for savings diverging along a subsequence, taking $`n=8v^2`$ from good native lengths and taking $`v=w(n)`$ from good K3 lengths. That weaker premise yields only subsequence coverage.

Thus a conditional assertion for **every fixed source degree** transfers both ways. For K3 to native, the ordinary hypothesis supplies the native source by restriction. To apply a hypothetical K3 theorem starting only with a native ordinary source, first use the seed restrictions and positive assembly in [the local proof](restrictions.md) to supply one K3 source degree. In detail, if $`C(H_v)\le N^a`$ eventually, then each seed costs $`O_a(m^{3a})`$. Assembling the two trees costs $`O_a((b/m)(m^{3a}+1))`$. With the original graph input this gives $`C(F_n)\le Q^a+n^{1+o(1)}`$. Thus a native assumption at exponent $a$ permits a K3 theorem requiring the eventual literal cap $`n^{a+1}`$, or even $`n^a`$ if $`a\gt1`$ since $`Q\le n/16`$. In the other direction, a native theorem requiring a literal unit leading constant can use degree $A+1$ after restricting $`F_{8v^2}`$.

A growing saving still has to be proved in one of the two models. Even with a cheap graph, the tree term in (2) alone costs $`\log n-\log\log n+\log\log\log n+O(1)`$ in this construction. This does not reach the comparison budget $j$.
