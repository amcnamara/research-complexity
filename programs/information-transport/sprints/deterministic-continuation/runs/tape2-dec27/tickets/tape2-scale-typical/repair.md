# A converse within a constant of the repair cost

Keep [the same experiment, cuts and gate basis](signals.md#fixed-experiment). Let $`V_0`$ count the different **wrong** strings $`v\ne u`$ accepted at the first cut with the final block identically zero. Let $`V_+`$ count them for the fixed block

```math
w_+(X,D_1,D_2,r_1,r_2,p)=X_A\land\bar u(p).
```

The latter is nonzero off the exception below. The **same** wrong strings work with both blocks. This uses positive signatures of a circuit on the copy with $`r_1=r_2=1`$.

## Price on the original row

Recall $`\Delta=c-C(G_0)`$ and $`t=2k+2`$. An accepted wrong string with **any** last block requires $`\Delta\ge t`$ by [repair](https://github.com/amcnamara/research-complexity/blob/d9da0748e11e16d43837d7498a55df5aa197a0a1/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-scale-residual/payload.md#restricting-a-single-arbitrary-completion). Except for a fraction $`2^{-m/4+o(S)}`$ of the uniform strings, simultaneously for every seed, choice, public bit, saturation order and power of two $`1\le j\le L`$, we have

```math
\begin{aligned}
B&=\lfloor \sqrt S/L\rfloor,\qquad h=\log_2 j,\qquad H_j=3(j-1)+h,\\[0pt]
\Delta&\ge t+10+H_j
\quad\Longrightarrow\quad
\min(V_0,V_+)\ \ge\ (B+1)^{\lceil j/2\rceil}-1 . \qquad (3)
\end{aligned}
```

Thus a gap of $`t+10`$ suffices for a wrong string, within ten gates of the necessary lower bound, with both endings at once. If $`\Delta-t\to\infty`$, the number of wrong strings beats every fixed power of $S$. For $`\Delta-t=\Omega(L)`$ its log is $`\Omega(L^2)`$. The probability statement holds on any event of joint mass $`2^{-o(SL)}`$ after relative loss $o(1)$. The bound does not assert that such a gap occurs. The [matched selector](signals.md#a-selector-on-unused-inputs) already rules out a polynomial list at much smaller savings.

## Many independent choices from one trace

Divide the high half of the $a$-bit addresses ($`p_1=1`$) into $j$ equal blocks by the next $h$ bits. This half lies inside $u$ since $`m\gt2^{a-1}`$. In a minimum circuit for $`G_0`$, set $Z$ final and $`r_1=r_2=1`$. Call a block bad for the trace if at most $B$ wire signatures occur on its positive addresses, counting primary inputs and constants.

For any one bad block, hardwire the block coordinates and use the [dictionary and separating sample](signals.md#distinct-wire-values-on-positive-addresses) on the remaining bits. Store the unordered key set as a bit vector of length $`3B^2`$. This recovers the whole block at price $`O(BL+B^2)`$ bits. There is no need for the same representative labels on different blocks. If at least half are bad, record $j$, their positions, those descriptions, and the untouched bits of $u$ literally. The saving in literal positions is at least $`2^{a-2}\ge m/4`$. The total overhead is

```math
O\big(L+L(BL+B^2)\big)=O(\sqrt S L+S/L)=o(S).
```

Even allowing different circuits on different bad blocks, the encoding recovers $u$. Counting proves the claimed exception simultaneously in $j$ and in the choice of circuit. In particular on the good event more than half the blocks have at least $`B+1`$ distinct signatures. The all-zero string has been excluded.

For each good block take one signal from $`B+1`$ distinct signatures and on other blocks take constant zero. Multiplex the $j$ **original** wires by the $h$ block bits. A complete binary tree uses $`j-1`$ two-way multiplexers, each costing two ANDs and one OR, and $h$ shared NOTs. For $j=1$ it is just the wire. Write $M$ for the result. It may be arbitrary on the low half. On the high half it reads the right wire on each block, so $`M`$ on positives distinguishes the tuples.

## Two fixed endings

Write $`z=Z_1\land Z_2\land Z_3`$ and $`E=\bigwedge_{i=1}^t E_i`$. To delete positives use

```math
\begin{aligned}
D&=M\land r_1\land r_2\land E\land z\land\neg y,\\[0pt]
F_+&=G_0\land X_A\land(\neg y\lor z)\land\neg D,\\[0pt]
F_0&=G_0\land X_A\land\neg y\land\neg D .
\end{aligned}
```

At $y=0$ a deletion requires all $X,D_1,D_2,r_1,r_2$ high and the first three bits of $Z$ high. There $`G_0`$ is already zero except at final $Z$ with a positive payload entry. Thus the new values affect only the unobserved $m$ bits. On those positive entries the new string reads $`\neg M`$. Different tuples give different strings. At most one tuple can give the original $u$. At $y=1$ there is no deletion. The guard in $`F_+`$ leaves exactly $`w_+`$ in the final block and zero in all earlier ones. The other guard blanks the whole slice.

Charge $`H_j`$ for the multiplexer, two gates for $z$, one for $`\neg y`$ and $`t+4`$ attachments to $M$ for $D$. Apart from the $2k$ selected attachments, finish with an OR, an AND, a NOT and an AND for $`F_+`$. The blank version omits the OR. The larger total is

```math
C(G_0)+2k+H_j+2+1+(t+4)+4
=C(G_0)+2k+H_j+t+11\le S .
```

This proves (3) by the single circuit for $`G_0`$ on the actual predecessor. No gate or order from the rare cylinder example is needed. The additional conclusion concerns the number of different first strings, which does not follow from a large set of matched terminal blocks.

[Finite replay](repair.py) checks 2,122 charged multiplexer evaluations, 262,144 assignments with the address bits packed into bytes, 28 wrong strings shared between the two endings across four small payloads and 51 integer margins. Run `python3 -B "$q/repair.py"` with the [verification path](verify.md). The price and probability proof above is by hand.
