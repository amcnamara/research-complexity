# Selecting any subset of a path by literal addresses

Consider a full ordered description $D$ of $L$ bits. Put $`B=2^L`$, and identify an $L$-bit string with an integer in $[0,B)$. For fixed $`K\ge 2`$ prescribe any Boolean tables $`H_s`$ on $L$ bits for $`1\le s\lt K`$. With the [mutuality convention](../../../../../../CONTROL.md) at `0f325eaa7ad7e8675514cfd78627ced9a66aa3bd`, the following device has exactly the edges

```math
   w_0\to w_1,\qquad
   w_s\to w_{s+1}\quad(1\le s\lt K,\ H_s(D)=0).                    \qquad (1)
```

The words $`w_0,\ldots,w_K`$ are fixed at this length, distinct and independent of $D$, with $`w_0=0`$. All other words are isolated. There are no unspecified components. Either the forward list $F$ or the backward list $G$ can be fixed in advance as the small list. Only two of its genuine reads per transition are needed for selecting the edges. Both lists have the same number of output coordinates, including the many constant rows.

A bit of the new print is a constant or one signed literal of $D$. The tables $`H_s`$ determine **constants** in this length-dependent projection. No row of the print is set to the computed value $`H_s(D)`$. We explicitly charge the full exponential storage.

## A clock with enough copies

Take $`R\ge6`$. Clock coordinates $`p_{i,r}`$ have $`1\le i\le K`$ and $`0\le r\lt R`$. For a mutual pair $`x\to y`$ write $`x_{i,r},y_{i,r}`$ for their values. In a word at time $t$, all copies in layer $i$ should equal $`[t\ge i]`$. Use the following rows.

* Set forward layer one to ones and backward layer $K$ to zeros.
* For $`1\le i\lt K`$, set $`F_{i+1,r}(x)=x_{i,r}`$, except that for $`i\ge2`$ use $`F_{i+1,0}(x)=x_{i,0}\land x_{i-1,0}`$.
* Set $`G_{i,r}(y)=y_{i+1,(r+1)\bmod R}`$ for $`1\le i\lt K`$.

On any mutual pair $`x_{i,r}=y_{i+1,(r+1)\bmod R}\le x_{i,(r+1)\bmod R}`$. Going around the cycle forces equality at every copy, including the exceptional row. Hence layer $i$ of $x$ is constant and agrees with layer $i+1$ of $y$. The exceptional AND requires a one in layer $i$ of $x$ to have a preceding one. The boundary rows now force $x$ to have exactly $t$ initial layers of ones and $y$ exactly $t+1$, for some $`0\le t\lt K`$. Conversely each such step satisfies the clock equations. In particular there is no independent copy of the path for inconsistent clock registers.

Introduce one marker $`e_i`$ per positive time $`1\le i\le K`$. In the following rows the virtual layer zero is one and layers above $K$ are zero. Substitute these constants directly and omit the corresponding argument slots.

```math
        F_{e_i}(x)=x_{i-1,2}\land\neg x_{i,3},\qquad
        G_{e_i}(y)=y_{i+1,4}\land\neg y_{i+2,5}.
```

On step $t$ the head marker is $[t+1=i]$ and the tail marker is $[t=i]$. The marker values in adjacent pairs coincide at their common word, and all backward markers vanish on zero.

## Removing a complete edge

Fix the large list for the entire projection. For each $s$ use two disjoint blocks $`U_s,V_s`$ of $B$ coordinates, and a separate latch bit $`z_s`$. The coordinate $`U_s[0]`$ **is** the clock marker $`e_s`$ if $F$ is large, or $`e_{s+1}`$ if $G$ is large. Place that marker here, with exactly the marker rows above. The other $`U_s`$ positions have constant zero rows in both maps. Markers assigned to distinct blocks are distinct.

Write $A$ for the large map, $C$ for the small one. On an edge write $a,b$ for the input and output of $A$, respectively. Thus $(a,b)=(x,y)$ when $A=F$ and $(a,b)=(y,x)$ when $A=G$. Use

```math
\begin{aligned}
 A_{V_s[j]}(a)&=H_s(j)\land a_{U_s[j\mathbin{\oplus}D]} &
 C_{V_s[j]}(b)&=0                            &&(0\le j\lt B),\\[0pt]
 A_{z_s}(a)&=a_{z_s} &
 C_{z_s}(b)&=b_{V_s[D]}\land\neg b_{z_s}.
\end{aligned}                                                       \qquad (2)
```

The first row is unary with entries zero and $`H_s(j)`$, even when both are zero. Each name has a fixed aligned high prefix. The low bits of $`j\mathbin{\oplus}D`$ are copies or complements of individual old print bits. Those of $D$ are direct copies. All other names and all truth and arity positions are constant. The latch and bank locations can be ordered with the latch below the bank, so their argument order does not change.

On any mutual pair every outside offset of $`U_s`$ is zero on both sides. The sole possible nonzero output of the large bank is at offset $D$, since $`j\mathbin{\oplus}D=0`$ exactly at $j=D$. There it is $`H_s(D)[t=s]`$ in **either** orientation. The latch equations give

```math
        b_{z_s}=a_{z_s},\qquad
        a_{z_s}=\big(H_s(D)[t=s]\big)\land\neg b_{z_s}.
```

A one in the test has no solution. With a zero there is exactly one extension, with both latch bits zero and **all** scratch entries zero in both words. There is no alternative state carrying discarded bank data. This excludes spurious edges even for words chosen with arbitrary nonzero padding, latch or address data. It also proves sufficiency by assigning zero throughout those positions on each permitted step.

Use $`w_t`$ for the word of clock and marker values at time $t$, with all other positions zero. Further label rows may be appended if they force exactly their prescribed values at both ends of each candidate pair, vanish at time zero, and have backward rows zero on zero. The equations above prove (1) on the full cube. At $x=0$ the forward rows give $`w_1`$, including when the forward bank is large because every tail marker is zero. The backward rows send zero to zero in both variants, and $`G(w_1)=0`$ by the first edge. The source is valid even when the first edge is the only retained one.

## Charge before any additional label rows

Clock reads total $(K-1)R+K-2$ forward and $(K-1)R$ backward. Each clock coordinate is named by at most one ordinary forward copy and one backward copy. The additional AND use is at copy zero. Markers cost $2K-1$ forward and $2K-3$ backward, using at most one further slot at each of copies 2, 3, 4 and 5. Copy 1 is still available for one further use per layer. These charges include the reverse checks.

Each test adds $B+1$ genuine reads in the large map and two in the small map. Every $`U_s`$ address is used once on **each print** because XOR by a fixed word is a permutation. The active marker has no other consumer in the device. One $`V_s`$ location is read once, and the latch is read twice jointly. Thus every coordinate is named at most three times jointly. Each old print bit occurs $(K-1)B$ times in the large list and $K-1$ times in the small list, all as name bits. Repeated or ignored real arguments count. We use true null or omitted positions for absent arguments.

Use a multiple $P$ of $B$ large enough to place all nonbank coordinates with one spare position, followed by $2(K-1)$ aligned blocks with codes starting at $P$. With the least such positive multiple, width is $M=P+2(K-1)B=O(KR+KB)$ before extra label rows. Use fixed zero padding, including any position left over when real names start at one. The construction works with zero-based aligned names and a separate null as well. Fix all namespace choices by length. With $`\ell=\lceil\log_2(M+1)\rceil`$, the two reserved lists use $`4M\ell+12M`$ bits plus framing. Explicitly printing the many zero rows is part of this cost.

## Verification

[Clock.lean](Clock.lean) checks the reciprocal copy cycle in both directions, prefix time and marker arithmetic. [Bank.lean](Bank.lean) proves uniqueness of the possible nonzero address and the exact latch extension for arbitrary tables. Natural-number XOR is used on the low bits, which stay within the block. Allocation, total charges, and assembly into one graph are hand arguments.
