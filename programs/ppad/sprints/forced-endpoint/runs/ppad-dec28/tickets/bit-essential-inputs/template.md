# One set of essential tables, many choices of names

Use the [mutual graph](../../../../../../CONTROL.md). At every old width $m$ below, all $2m$ truth tables are fixed before the target layout is chosen. Only old argument **names** will vary. Each old row has two distinct sorted binary names. Each argument is essential in the Boolean function of that row, meaning that changing it alone changes the output for some setting of its companion. A stronger test below moves an actual endpoint by changing one name digit, for either column in either map.

## Coordinates

Use zero-based indices and write

```math
 \ell=\lceil\log_2 m\rceil,\qquad k=\ell-\lceil(\log_2\ell)/4\rceil,\qquad
 s=2^k,\qquad a=\lfloor m/(2s)\rfloor-5,\qquad m_0=2as .
```

We take $m$ sufficiently large. Thus $`s=\Theta(m/\ell^{1/4})`$, $`a=\Theta(\ell^{1/4})`$, and $`10s\le m-m_0\lt12s`$. The first $`m_0`$ indices are two equal halves, each of $a$ aligned blocks of length $s$. Their first six indices are $`q,t,b,r,f,z`$, respectively. Here $q$ is colour, $t$ a tag, $b$ the path bit, $r$ a witness bit and $f$ a permission flag. Reserve the final two indices of the entire word for $`\hat t,z'`$ in that order.

Set aside a fixed sparse set of additional helpers in the first $`m_0`$ indices, avoiding the first six. The helper labels are chosen before the layout, as specified in [the placement argument of the previous ticket](../bit-live-digits/selection.md#1-choice-order-and-helpers) with [both square patterns](../bit-live-digits/blue.md#local-equations), at `5b7a7298b5c918b3cc38992efcabe36fd978db87`. One may use $`\lceil\log_2m\rceil`$ instead of the new name width as the parameter for sampling. We detail the choice in the width proof. Let $U$ be all remaining indices below $`m_0`$. Then $`|U|=m-O(m/\ell^{1/4})`$ for the choices below.

Outside those halves use the following consecutive aligned blocks of length $s$, starting at $`m_0`$.

| Blocks | Role |
|---|---|
| $`0,1`$ | Two ranges of names for the old successor |
| $`2,3`$ | Two ranges for the old predecessor |
| $4$ | Comparison values |
| $5$ | Auxiliary witnesses |
| $6$ | Relays |
| $7$ | Binary tree for a larger comparison |
| Remaining indices | High copies $`\hat t,z'`$ and spare rows |

The auxiliary blocks for witnesses and the tree can stay at zero throughout the sparse tests. Each bit in $U$ has successor table NOR and predecessor table AND. The same holds for the relays. Both tables are symmetric. Their names can be changed freely without changing either table.

## Realising constants on mutual pairs

In both maps give **both** $`z,z'`$ the XOR of $`z,z'`$. On a mutual edge $`X\to Y`$ those two coordinates of $Y$ are equal, so the corresponding coordinates of $X$ are zero, which forces them zero in $Y$ too. This argument starts from arbitrary proposed words. Denote the expression $`z\oplus z'`$ by $Z$, and use $`C(v)=v\oplus z`$ for $v$ distinct from $z$. These are binary essential tables even though $Z$ vanishes and $`C(v)`$ copies $v$ on mutual pairs.

The special rows are as follows. The order of the inputs to each nonsymmetric table is fixed once and sorted together with its truth vector.

```math
\begin{aligned}
 S_q&=t\land\neg q,  &P_q&=t\land b,\\[0pt]
 S_t&=C(t),          &P_t&=t\land f,\\[0pt]
 S_b&=\neg t\lor q,  &P_b&=Z,\\[0pt]
 S_r&=t\land u,      &P_r&=C(r),\\[0pt]
 S_f&=v\oplus w,     &P_f&=C(f),\\[0pt]
 S_{\hat t}&=C(t),   &P_{\hat t}&=C(t).
\end{aligned}
```

In the sparse tests $u$ is $z$ or $r$. The default for $`(v,w)`$ is $`(t,z)`$, and other settings use two distinct indices. Tag, witness, flag and high tag copy agree at both ends. At tag zero $`r=0`$. At tag one the predecessor demands $`f=1`$. The only possible changes of $`(q,b)`$ are

```math
                00\to01\quad(t=0),\qquad
                00\to10,\quad10\to01\quad(t=1).
```

Give each sparse helper one of $`Z,C(t),C(r),t\oplus r`$ in both maps. The default ordinary or relay record uses $`\mathrm{NOR}(t,\hat t)`$ and $`z\land z'`$. Block five at index $j$ uses $`t\land z`$ and $`C(j)`$. In block seven, put $`s/2`$ XOR gates then $`s/2-1`$ OR gates in the successor, with default names $`z,z'`$ and predecessor $`C(j)`$. All unallocated rows use $Z$ in both maps. No nominal padding argument occurs.

## Four independently addressed blocks

Write $`\pi`$ for parity of the $k$ low index bits. In each of the first five blocks give the indicated rule to **both** maps.

| Block | $`\pi=0`$ | $`\pi=1`$ |
|---|---|---|
| $`0,1`$ | $`t\land q`$ | $`C(t)`$ |
| $`2,3`$ | $Z$ | $`t\land\neg q`$ |
| $4$ | $Z$ | $`C(t)`$ |

At tag zero all these coordinates are zero. At tag one the input colour to each such rule is that of the **opposite** end of the edge. The blocks therefore have the following values on the word itself.

| Word | Blocks $`0,1`$ | Blocks $`2,3`$ | Block $4$ |
|---|---|---|---|
| Blue | $1$ | $0$ | $`\pi`$ |
| Red | $`\pi`$ | $`\pi`$ | $`\pi`$ |

In the independent test set $`u=z`$ and use the default flag. In every $`S_i`$ for $`i\in U`$, choose a name in block zero and a name in block one. Independently give $`P_i`$ a name in block two and a name in block three. All $`4|U|k`$ low digits can be chosen independently with fixed high bits.

For **every** such description the complete old graph is as follows.

1. The tag-zero edge goes from the zero word to the word with ones precisely on $b$, $U$ and the relays. This is because every ordinary or relay NOR sees two zeros on departure, every corresponding AND sees two zeros on arrival, and all other bits have the forced values above. Also $`P(0)=0`$.
2. At tag one, $`r=0`$ and $`f=1`$. The red word has all $U$ bits zero. On the first edge the blue departure makes every successor NOR zero, and on the second edge the blue arrival makes every predecessor AND zero. These are the two descriptions of the **same** red word. The blue start of this path has data on $U$ given by the AND of the two predecessor parities in each row. Its blue end has data given by NOR of the two successor parities. The other bits have already been fixed by the displayed rules, including the different path bits at the blue ends.

All equations hold on the three listed pairs and force their values on any mutual pair. Every other word is isolated. In particular the fixed red word is the common input for observing all of the variable rows at once.

Set all successor low addresses to zero and all predecessor low addresses to one (the integer $1$). Flipping **any one** low digit changes the corresponding parity. The other argument at red is respectively zero or one, so that this move changes exactly one output coordinate of the corresponding map there. It moves just one blue endpoint by one bit. The companion need not remain at its sensitive value under arbitrary simultaneous changes. The entire cube still has the same graph shape and unrestricted independent choices of the low digits. For a subcube with sensitivity everywhere one may hold either column of each row at the indicated value.

## Two chosen digits, any two rows

Take any two different indices $`i,j`$ of $U$. At each choose either map, either column and any digit below $k$. Set $`u=z`$ and $`S_f=X_i\oplus X_j`$, written as an expression on a departure $X$. Use default settings for unselected rows except the specified relays. For each chosen digit let $d$ be its position and $e$ its value. Use a pair in block four differing only at $d$. The base has digit zero and either parity can be chosen since $`k\ge2`$. Use a fixed companion below or above the block to put the varying name in the requested column. The choices for the two indices are independent and may read the same pair.

- For a successor choice at $i$, use an odd base and a zero companion ($z$ or $`z'`$). The selected input is $`t\land\neg e`$ on a mutual pair. Set $`P_i=t\land i`$, using $i$ to denote its own input bit.
- For a predecessor choice, use an even base and a tag companion ($t$ or $`\hat t`$). Set $`S_i=\mathrm{NOR}(l,z)`$ with a dedicated relay $l$. Give that relay $`S_l=\mathrm{NOR}(i,z)`$ and $`P_l=t\land l`$. The selected predecessor input has value $`t\land e`$.

In either case $`X_i=t\land e`$ and $`Y_i=\neg t\lor e`$. A used relay has $`X_l=t\land\neg e`$ and $`Y_l=\neg t\lor\neg e`$. The second negation makes the two data values agree at tag one even for a predecessor choice. A direct NOR of the chosen return bit and zero would instead reverse it, losing that agreement.

It follows that the tag-zero edge is unchanged, including the returns. At tag one the two selected bits must differ for the flag to pass. If they differ, the forced data agree at the two incidences of the red word. The two edges give precisely one blue–red–blue path, with no additional possibilities. If they agree, only the tag-zero edge exists. In these four descriptions only the two selected old name digits change. All tables, including the flag and relay tables, remain the same as on the entire independent test.

## Checks

[Template.lean](Template.lean) checks essentiality for the whole menu, its preservation under sorting, the two anchors, the path equations, both observation rules and both selected-row identities. All eight results report no axioms. The allocation and the combination over the graph are by hand.

[template.py](template.py) checks full sorted prints with $72$ coordinates, two low digits and the same truth vectors across the tests. It checks every argument's essentiality and all three source conditions. It enumerates the four potentially free path and witness bits on departure, infers a bit only from already determined arguments after imposing the proved anchor values, then checks **every** mutuality equation. The predicted whole edge list is constructed separately. There are $177$ independent-test prints including all $80$ single-digit changes from one print, and $256$ comparison prints covering the two directions, columns, digit levels and settings at two different rows. Exactly $128$ comparisons have one edge and $128$ have three.
