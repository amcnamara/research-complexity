# A binary path with delayed copies

Use the [program conventions](../../../../../../CONTROL.md) at `0f325eaa7ad7e8675514cfd78627ced9a66aa3bd`. The colour is the first bit. An answer is a vertex other than zero with exactly one of the two mutuality equalities. A deterministic probe reads one specified bit of one map at any supplied vertex. No probe reads syntax. The tree knows the family, length and physical layout. It has free computation, no private preprocessing of the input, no coins and zero error on the promise.

The construction below realizes a hidden chain with two-input maps. Its only varying functions are **zero or XOR of two inputs**. Even a probe with inconsistent helpers can only test one pair. The cost is a constraint on the two time indices, which changes the adaptive lower-bound proof.

## Parameters and names

For $n\ge4$ choose distinct indices $`p_1,a_1,\ldots,p_s,a_s`$ in $`[n]=\{1,\ldots,n\}`$. The $`p_j`$ are active, the $`a_j`$ permanently inactive spares. Put $`p_0=0`$, $`u_0=2`$. Choose time labels satisfying

```math
1\le d_j\le u_{j-1}\lt u_j\le n+2 .
```

Allow the empty chain. Write $F(u)=2u+2$, $T=2n+10$, $L=T+2n+2$. There are $L$ clock bits $`c_1,\ldots,c_L`$. Each of the $n$ data rows has six bits $`X_i,Z_i,Y_i,H_i^0,H_i^2,H_i^4`$, and each of $n$ parity rows has three bits $`R_i,W_i,B_i`$. Thus $m=L+9n=13n+12$. Put $`R_n`$ first, then use the displayed order of blocks, row indices and names, omitting that bit when encountered. The seed uses aliases $`X_0=c_6`$ and $`Z_0=c_8`$. Use constants $`R_0=W_0=0`$, $`c_0=1`$ and $`c_j=0`$ past $L$.

For the explicit description use the [same fixed format as the communication comparison](../bit-private-wiring/wiring.md#convention-and-plan) at `2ae9842a531e56af553fc5d07ea7a5e00553e07f`. At public length $m$ use two arity bits, two one-based indices of $`\ell=\lceil\log_2(m+1)\rceil`$ bits and four truth bits for every output in both maps. Use increasing essential names, lexicographic tables, zero fill and charge all $`N=2m(6+2\ell)`$ bits. A self-delimiting size header adds $`O(\log m)`$ bits.

## The maps on arbitrary vertices

Every right side reads only the **given** vertex. Subscripts on the left denote output coordinates. Use juxtaposition for AND. The [binary clock](../bit-private-wiring/wiring.md#forcing-the-clock-and-the-named-controls) uses $`S_{c_1}=1`$ and

```math
S_{c_i}=c_{i-1}c_{i-2}\quad (2\le i\le L),\qquad
P_{c_i}=c_{i+1}\quad (1\le i\le L).
```

In an active row $`i=p_j`$, abbreviate $`p=p_{j-1}`$, $`a=a_j`$, $`D=F(d_j)`$ and $`U=F(u_j)`$. For $`h\in\{0,2,4\}`$ set

```math
\begin{aligned}
 S_{Y_i}&=X_p\oplus X_a, &P_{Y_i}&=Z_p\oplus Z_a,\\[0pt]
 S_{H_i^h}&=c_{D-2+h}\oplus c_{U-2+h},&
 P_{H_i^h}&=c_{D+h}\oplus c_{U+h}.
\end{aligned}
```

For inactive rows set all eight outputs just displayed to zero. In **every** row, including inactive rows, use

```math
\begin{aligned}
 S_{X_i}&=Y_i\neg H_i^0,& P_{X_i}&=X_i\neg H_i^2,\\[0pt]
 S_{Z_i}&=Y_i\neg H_i^2,& P_{Z_i}&=Z_i\neg H_i^4 .
\end{aligned}
```

Finally put $`V_i=T+2i`$ and set

```math
\begin{aligned}
 S_{B_i}&=X_i\oplus R_{i-1},& P_{B_i}&=Z_i\oplus W_{i-1},\\[0pt]
 S_{R_i}&=B_i c_{V_i-1},& P_{R_i}&=R_i c_{V_i+1},\\[0pt]
 S_{W_i}&=B_i c_{V_i+1},& P_{W_i}&=W_i c_{V_i+3}.
\end{aligned}
```

The last predecessor threshold beyond $L$ gives a constant zero. These are truth tables on at most two inputs, including every helper output. There is no composition within one evaluation.

## Every edge

Define $`v(t)`$ for $0\le t\le L$ as follows. Its clock is the prefix of $t$ ones. Inactive data rows vanish. In an active row write $`A=F(u_{j-1})`$, so $`D\le A`$ and $`A+2\le U`$. Its values are

```math
\begin{aligned}
 X_i(t)&=[t\ge U],& Z_i(t)&=[t\ge U+2],\\[0pt]
 Y_i(t)&=[t\ge A+1],&
 H_i^h(t)&=[D-1+h\le t\lt U-1+h].
\end{aligned}
```

Let $`q_i`$ be the parity of the active rows among $1,\ldots,i$. Set

```math
R_i(t)=q_i[t\ge V_i],\qquad W_i(t)=q_i[t\ge V_i+2],\qquad
B_i(t)=X_i(t-1)\oplus R_{i-1}(t-1),
```

with negative times read as zero. In particular $`v(0)=0^m`$.

Consider an arbitrary mutual edge with tail $v$ and head $w$. We show its only possibilities are $`v(t)\to v(t+1)`$ for $t\lt L$, and all these occur.

1. **Clock.** Substituting the successor into the predecessor forces the final tail clock bit to vanish and each earlier one to imply its left neighbour. The resulting prefix has length $t\lt L$ and advances by one, with the inverse shift as required. Both clocks are now fixed.
2. **Controls and inactive rows.** In both proposals the shifted XORs force exactly the intervals displayed above at their destination times. This works even at the boundaries since $D\ge4$ and $U+4\le T$. Inactive rows have zero $Y$ and controls on both sides. Their successor therefore writes zero $X,Z$ and their predecessor forces zero at the tail too.
3. **Active rows.** Induct in chain order, starting with the two seed aliases. Earlier data and the spare are fixed at both ends. Thus the successor forces $`Y_i(t+1)=[t\ge A]`$, and the predecessor forces $`Y_i(t)=[t+1\ge A+2]`$. The two gates on this tail value write $`[t\ge U-1]`$ and $`[t\ge U+1]`$ at the head. Indeed each forbidden interval starts no later than $A+1$, when the tail value first becomes one. Each backward gate removes the first one only, since $`D+1\le U`$ and $`D+3\le U+2`$. This fixes the tail $X,Z$ as claimed. The two-step delayed copy makes the reverse $Y$ equation read the parent and spare again, with no child pointer.
4. **Parity.** Induct in index order. The forward XOR fixes $`B_i(t+1)`$, and the reverse XOR fixes $`B_i(t)`$ since both its inputs are delayed by two steps. By $t=V_i-1$ the value $`B_i(t)`$ is $`q_i`$ forever. Indeed $`t-1\ge V_i-2`$, all data are stable and the preceding parity is available. Thus the forward thresholds write precisely $`R_i(t+1),W_i(t+1)`$. The backward thresholds remove the first possible one of each. This includes $`V_n+2=L`$.

All equations have been used in both directions. There are no other components with edges. The predecessor of zero is zero directly, and its successor has a nonzero clock and points back. Only $`v(L)`$ qualifies, with first bit $`s\bmod 2`$.

## Single-coordinate access and a fixed-list bound

Give a stronger test one row $i$ and two arbitrary Boolean masks $f,g$ on indices (including the seed) and time labels, respectively. An inactive row returns two zeros. For $`i=p_j`$ return

```math
\bigl(f(p_{j-1})\oplus f(a_j),\ g(d_j)\oplus g(u_j)\bigr).
```

A $Y$ probe uses $f$ equal to the supplied $X$ or $Z$ data with the corresponding seed. A control probe uses $g$ equal to the supplied clock along the specified shift of $F$. Every other bit is a known function of the probe itself. This simulation costs at most one test per bit, pointwise on all vertices. One test even gives both answers with independent masks. On an inactive row the recorded data masks give each position a binary column, and the recorded time masks give each label a binary column. Appending a row preserves all earlier replies if the two data columns coincide and the two time columns coincide in that row. Only its own records change.

A list fixed before any reply needs at least $`n\lceil\log_2(n-1)\rceil`$ tests. Otherwise some row $i$ has fewer than $`\lceil\log_2(n-1)\rceil`$. Among the other $n-1$ data positions there are two with matching columns, say $p,a$. Among $`3,\ldots,n+2`$ choose two matching time labels $d\lt u$. First activate $p$ at label $d$ with auxiliary label one and a spare outside $`\{i,p,a\}`$. Compare stopping with appending $i$ using $a,d,u$. This obeys the new constraint with equality $`d=u_1`$. The replies coincide while the endpoint colour changes. This choice of the first row after seeing the whole list cannot justify an adaptive lower bound.

## Controls

Simply replacing an active three-input successor $`(x\oplus a)c`$ by a helper for $`x\oplus a`$ and an output reading that helper and $c$, while keeping the inactive output constant zero, exposes activity in one probe. Set every helper and clock bit to one. The active output is one and the inactive output is zero regardless of any intended helper value. Even if both rows use a helper, exposing a varying threshold name separately changes the observations. Above, the only changing outputs are the four XOR positions on each side. In particular the all-ones probe of any such output returns zero in both cases.

[check.py](check.py) encodes the tables, decodes them, checks each composed clock equation on its entire support and checks that both ends of every remaining coordinate are determined in a dependency order from the two clocks. It verifies the prescribed words in both directions, the source, final colour and that appending a row changes only its indicated XOR records. It covers all 1,153 chains at $n=4$ and all 9,801 at $n=5$, including the empty chains, for 32,284 and 313,632 path edges respectively. The counts use factorization by the local equations. They do not enumerate every vertex of the 64-bit and 77-bit cubes.
