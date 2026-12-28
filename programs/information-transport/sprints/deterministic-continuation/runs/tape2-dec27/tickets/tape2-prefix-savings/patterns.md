# Sharpness for the repair test with two hidden cores

The following pair passes the distance, data and hiding parts of (1) in [the savings test](savings.md), simultaneously on all columns with just two core choices. It illustrates the remaining gap in **gate minima**. No upper bound of $c-t$ on either core is asserted.

Take any integer $`1\le h\le 2t+1`$. Each modified core has one clean scratch setting at each altered live address. For both,
```math
 a_H=h-1,\qquad p_H\le h+4 .
 \qquad (5)
```
Thus when $h+4\lt t$ both savings are impossible. At $h=2t+1$ on the typical seeds in [the one-copy theorem](rigidity.md), neither core admits a repair at cost below $2t$. The two error supports are separated by a single address bit, so the joint circuit test (4) still applies.

## Positions, columns and values

Use [the nested tests](../tape2-prefix-donors/levels.md#nested-tests) at `c81485025e7d302848af8f2509e1f9b1c797097d`. Divide the ordered column indices into the first and second halves $C_1,C_2$, each of size $r=K/2$. Their points $`\alpha_i`$ lie in the binary extension field of degree $`\ell=2^{\lceil\log_2\log_2 K\rceil}`$. For core $j$ use
```math
 P_j(X)=\prod_{i\in C_j}(X-\alpha_i).
```

In the first half of the original input, the dyadic interval $`[N/8,N/4)`$ has trial dimension $n-2$. It is all field. Use only $y=0$ rows here. For $C_1$ choose a block of $Z$ values **in the second half** of this interval, for $C_2$ one **in the first half**. Stay in the middle of the respective halves, inside a single [initial indexed range](../tape2-prefix-rectangle/screen.md#balancing-the-ranges) assigned to the opposite class, well away from its overlap row. This separates the supports by the next varying high bit of $Z$.

Keep clear of raw reserves, first rows, probe and header-comparison neighborhoods. The [prediction tests](../tape2-prefix-donors/packets.md#read-recover-the-parameters-and-keep-one-small-array) use a bounded number of field-size candidates. Their early probes and the distinguishing patches on the original data can be avoided. The latter use $`O(nWB)`$ rows per candidate pair with $`W=R2^a/2`$. We keep their inputs unchanged, so the choices do not change. Each chosen range has order $`2^d/K`$ rows, much larger than these exclusions and $`2^{2t+1}`$. There is an aligned block with $h$ free low $Z$ bits, including an interior buffer. Use its all-low center and its $h$ neighbors obtained by raising one of those bits. Fix the other high bits throughout this block.

In each chosen row take the first batch and first aligned second-coordinate block of the chosen predictor size $Q$, at low argument $x=0$ in that predictor. The XOR offset is zero there, even if $Q$ is an equivalent choice different from the original $q$. Change the first $r+1$ coefficients of this unit by XOR with the coefficients of $P_j$, in increasing degree order. Leave the remaining $r-1$ coefficients unchanged. Make this change at **three** scratch settings, leaving just $00$ clean at the center and just $01$ clean at the neighbors. Do nothing elsewhere. This specifies each whole core function on $Z,y,r_1,r_2,p$.

The leading coefficient is one. Its fixed one bit marks the **same** low address for every changed row of the core. At that address any scratch choice must have its second bit zero at the center and one at each neighbor. Thus its second output depends on all $h$ of those row bits. A binary fan-in circuit cone with $h$ essential inputs needs at least $h-1$ gates by connectivity, including with sharing and unary gates. Conversely take first output zero and second the OR of those $h$ bits. This realizes $a_H=h-1$. To recover $G$, query the first scratch at $`Z_1\land r_1`$ and the second at the multiplexer forwarding $r_2$ for $Z_1=1$ and the OR for $Z_1=0$. The cost beyond the OR is one AND and four multiplexer gates. No inactive edits need clearing. This proves (5). Even a reduction from either core to the other by one call at cost below $2t$ fails at $h=2t+1$. The target is correct at the source's changed rows, so fixing the external scratch forces the very same dependencies by rigidity.

Each core changes at most $`3(h+1)(r+1)\ell`$ letters. The combined distance is $`O(KL^2)=o(B)`$, hence below $16bB$ for **every** fixed $b\gt0$ eventually. Both functions differ from $G$ and from each other. They preserve all nonfield and literal data.

## Checking the actual exposure separately

Repeat each modified first-half core at all $X,D_1,D_2$ settings. The same two functions are seen at every common unmasked setting. This costs $`(R/8)o(B)=o(RB)`$ full-prefix changes. Use the original suffix of the column. Every modified unit has zero error evaluation on the assigned class, and the other interval is unchanged.

The earlier trial check also requires the structure of a repeated word. At $j'=n-2$ the nominal piece length is $`t_{j'}=16\,\mathrm{pow}_2(\lfloor B_{j'}/2\rfloor)`$ with upward rounding. It is a multiple of $`4\cdot 2^a`$ for large $n$. Indeed $`B_{n-2}/B`$ has lower limit at least $`2^{-2\mu}`$, hence $`t_{j'}\gt2\cdot 2^a`$, and these are powers of two. The changed row repeats the very same four-scratch word for each duplication and mask setting. Each piece therefore contains the same pattern, with no second dictionary entry necessary. The original row is nonzero unless the seed is zero, because every full batch reads the entire original seed. The changed row still contains an intact scratch copy. Thus the nominal strips and codes keep their lengths, the period check succeeds and every representative evaluation on the assigned indices is correct. The original and changed field frames are clear. The [initial comparison](../tape2-prefix-rectangle/screen.md#common-checks-and-a-common-field-rule) for those indices omits the changed ranges. No assertion is needed about equality of other work states.

For a concrete common negative, start with the prescribed prefix and flip one bit in an interior second-half marker row far from all field rows and mask probes. Use all selected bits high, $D_1=0$, other spares high and fixed scratch and low address. Use this same nonfield change for both comparison words. The spare-isolated flip makes every spare essential, by comparison to its single-bit neighbors. The common prefix keeps its first half intact, so [the slice bound (17)](../tape2-prefix-intact/slices.md#price-on-every-slice-of-a-supplier) makes it NO on every matching suffix. All nonfield observations, including any local failure and its neighborhood, are identical. In fact the comparison words with the two hidden cores are **also NO**. Each retains the live second-half slice with all item and corner bits high, which still gives $G$. The same slice bound rules out a circuit of size at most $S$. This last check prices a whole word. It proves nothing either way about whether the modified first-half functions alone can save $t$ gates.
