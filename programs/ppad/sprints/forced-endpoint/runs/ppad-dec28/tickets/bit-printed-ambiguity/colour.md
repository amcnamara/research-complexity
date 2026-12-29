# Charging the common colour on the same three independent roles

The [compact example](compact.md) makes a name expensive but leaves a cheap common colour. Here is a separate two-input family. The [two call lower bounds](tradeoff.md) still hold on either colour slice, and deciding which slice one has by print reads alone now costs a linear fraction of the entire description. Three *different* words of equal parity are allowed, as are repeated words. Their full vertices are always distinct. All eight colour patterns occur before imposing agreement.

## Layout

Take $`n=2^h`$, $`h\ge1`$, $`D=h+3`$ and $`B=2^\ell\le n`$, $`\ell\ge1`$. Use the same binary format as [before](compact.md#the-print). Use the following registers.

* A colour bit at position zero, a channel bit $c$ and two clocks $`X_1,\ldots,X_D`$ and $`Y_1,\ldots,Y_D`$.
* Three arrays $U,V,W$ of length $B$ at zero-based addresses $`[B,2B),[2B,3B),[3B,4B)`$. The parity table $`T_j`$ is public and equals the parity of the $\ell$ low bits of $j$.
* For each sign $+$ and $-$, all levels **except the root** of a binary XOR tree. Level $j$ has $`n/2^j`$ bits $`F^\pm_{j,i}`$, indexed from zero, for $`0\le j\lt h`$. Level zero consists of the raw data. The two roots share the first physical bit.

Use spare positions in increasing order for the channel, clocks and trees in that order, positive before negative and then by level and index. Each tree contributes $`2n-2`$ bits. Thus

```math
m=4n+3B+2D-2,\qquad w=\lceil\log_2 m\rceil,\qquad N=2m(2w+4).
```

As before take three lists of $n$ address suffixes $`x_i,y_i,z_i\in[0,B)`$. Each of their $`3n\ell`$ bits occupies a separate position. The three words $`u,v,w'`$ have digits $`T_{x_i},T_{y_i},T_{z_i}`$ respectively. They may vary independently. All other print positions are public constants.

## Complete map rules

Copy $c$ in both maps. In this table use $`X_{D+1}=Y_{D+1}=0`$ as constants.

```math
\begin{array}{c|c|c}
\text{output}& S&P\\[0pt]\hline
X_i&\neg Y_1\ (i=1),\quad X_{i-1}\ (i\gt1)&X_i\land X_{i+1}\\[0pt]
Y_i&Y_i\land Y_{i+1}&c\land\neg X_1\ (i=1),\quad Y_{i-1}\ (i\gt1)\\[0pt]
U_j&T_j\land X_1\land\neg c&T_j\land X_3\land\neg c\\[0pt]
V_j&T_j\land X_1\land c&T_j\land X_3\land c\\[0pt]
W_j&T_j\land Y_3&T_j\land Y_1
\end{array}
```

For level zero define $`G^+_{0,i}=U_{x_i}\lor V_{z_i}`$ and $`G^-_{0,i}=W_{y_i}`$. For $`1\le j\le h`$, let $`G^\pm_{j,i}`$ be the XOR of level $`j-1`$ entries $2i$ and $2i+1$ of that sign. With $`a=j+3`$, the remaining rules are

```math
\begin{array}{c|c|c}
\text{output}& S&P\\[0pt]\hline
F^+_{j,i}&G^+_{j,i}&X_{a+1}\land F^+_{j,i}\\[0pt]
F^-_{j,i}&Y_{a+1}\land F^-_{j,i}&G^-_{j,i}\\[0pt]
\text{colour}&G^+_{h,0}&G^-_{h,0}
\end{array}
```

Only the first two rows use $`j\lt h`$. Every output uses at most two coordinates, including those of the reverse map. The two gate inputs at level zero of the positive tree are in distinct aligned blocks. The single varying negative input uses a fixed ignored second address zero. Thus no hidden choice affects table bits, ordering, padding or a high address bit. This layout can be generated from the length parameters with counters of $`O(\log m)`$ bits and $`O(N)`$ output bits. No gate must compute a hidden word to place an address. All occurrences of lookup parity in the print are truth bits for public indices.

## Exact mutual graph

Use signed time $t$ with $`X_i=[t\ge i]`$ and $`Y_i=[t\le-i]`$. At channel zero take times $`0,\ldots,D`$. At channel one take $`-D,\ldots,D`$. The intended vertices have the following other coordinates.

* At $`t\ge2`$ put $T$ in $U$ for channel zero or $V$ for channel one. At $`t\le-2`$ put $T$ in $W$. All other arrays are zero.
* Level $j$ of the positive tree is present at $`t\ge j+3`$, evaluated on $u$ for channel zero or $w'$ for channel one. Level $j$ of the negative tree is present at $`t\le-(j+3)`$, evaluated on $v$. Absent bits are zero.
* Only at $`t=D`$ or $`t=-D`$ put the corresponding root in the colour bit. Otherwise put zero.

The only edges are unit increases of time at fixed channel in the indicated ranges. To check exhaustiveness, let $`l\to r`$ be any mutual pair. At $r$ the positive clock is a prefix of ones because for $`i\gt1`$ its bit at position $i$ equals the AND of that bit with its preceding bit, by $`S(P(r))=r`$. Likewise $`P(S(l))=l`$ forces the negative clock at $l$ to be a prefix. The first positive bit of $r$ is the complement of the first negative bit of $l$. Thus exactly one prefix is nonempty.

If the positive prefix has length $j$, the reverse clock rules force length $`j-1`$ at $l$, and both negative clocks are zero. If the negative prefix has length $j$, we must have $c=1$ by the rule for $`P_{Y_1}`$. The forward clock rules force negative length $`j-1`$ at $r$, and both positive clocks are zero. This proves the times for every possible pair, ruling out even malformed clocks.

The array rules force the indicated values at both ends using the times alone. On a positive edge, induct up the positive tree. At level $j$ the head calculation has its inputs present exactly from head time $`a=j+3`$, with absent inputs zero before then. The reverse mask copies that level to the tail exactly from head time $`a+1`$. The negative tree vanishes, since all its masks and lookup inputs vanish. On a negative edge the same induction goes from head to tail using $P$ to calculate and $S$ to mask, and the positive tree vanishes. The final XOR in the active direction is present only at the outermost vertex and the opposite XOR is zero. These implications force **both** vertices on every mutual edge. Conversely substitution gives both required proposals along every listed edge.

Channel zero at time zero is the all-zero source and $P$ fixes it. Its first successor is a fixed internal vertex at time one. The two paths have lengths $D$ and $2D$. The answers are the positive end in channel zero, the negative end in channel one and the positive end in channel one, in that order. In particular each full endpoint contains its own raw word, public registers and functions of that word only. This remains true for the source on the detached component and for a label inspecting any computed XOR or clock. No helper encodes both a private word and data of another role.

## Consequences for names and colour

On the fixed-colour slice $b$, each role ranges independently over all $n$-bit words of parity $b$. The single parity equation leaves $`n-1`$ degrees of freedom. Any consistent $a$ digit observations leave at least $`2^{n-1-a}`$ words per role, since they add at most $a$ independent equalities. The [digit simulation](compact.md#cost-of-a-digit) is valid verbatim. In particular a proper subset of the bits in any address can still be completed to either prescribed parity. A digit forced by other known digits therefore remains feasible on every unfinished address.

Hence use $`d=n-1-\lfloor\log_2 L\rfloor`$ in [both lower bounds](tradeoff.md) when $`L\lt2^{n-1}`$. Direct recovery with $`\ell d`$ reads and $L$ ideal tests is sharp on the fixed-colour slice. Read $d$ distinct digits of one word, and enumerate its parity-consistent completions. If the common colour is unknown, the same lower bounds hold by restriction. Reading one extra digit suffices for the direct list even without any promise. Without agreement each role has dimension $n$.

For **ordinary colour** on the union of the two agreeing slices, assume no label calls or ideal endpoint tests. The exact deterministic read cost is $`n\ell`$ on every input in this family, in the sense that each correct tree must pay at least that much on each one and a fixed list attains it. Until some role has all its suffix bits read, one can flip an unread bit in **each** role. This preserves agreement, reverses the common colour and keeps every observation fixed. Reading a single entire role and taking the parity of all its variable bits attains the bound. One witnessed call for the first bit, if granted, would of course suffice. If ideal tests are granted instead, the exact cost for deciding the colour with no label calls and $`1\le L\lt 2^{n-1}`$ tests is $`\ell d`$. With fewer reads both colours can avoid all $L$ attempted names by the fiber count, on an all-negative path answering read bits zero. With $`\ell d`$ reads, test every parity-zero completion in one role. A hit means zero and universal failure means one.

With $`B=2^{\lfloor\log_2(n/\log_2 n)\rfloor}`$ for large $n$, $`m\sim4n`$ and $`N\sim16n\log_2 n`$. The ordinary colour cost is $`(1/16+o(1))N`$. The same image admits a circuit of $`n\ell-1`$ binary XOR gates at depth $`\lceil\log_2(n\ell)\rceil`$, with one predetermined input position per suffix bit of a role. The layout takes $`O(n\ell\log N)`$ bits for a straightforward indexed gate list. In the other direction identify the three suffix lists position by position. On this diagonal subfamily every separator for the original promise computes the parity of $`n\ell`$ independent bits, each copied three times in the print. Every bit must reach the output. With fan-in at most two this needs at least $`n\ell-1`$ gates by connectedness of the output cone and depth at least $`\lceil\log_2(n\ell)\rceil`$. Identifying or reusing input wires and choosing the mixed completion freely leave this argument intact. This is a linear lower bound, with no claim of improved gate constants over existing work or of a time separation.

For comparison, [the previous parity restriction](https://github.com/amcnamara/research-complexity/blob/ac81f0bd320c741d73f37078f42ad467de25d822/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-map-cost/projection.md#a-circuit-value-restriction-of-the-forced-bit-at-locality-two) already gives linear read cost on a single path. A component test there sets an extra answer from a computed bit. Here all three endpoint colours can be difficult to inspect simultaneously. No copy of the common answer is placed in any print record, and even the three *full* names separate into independent roles conditional on the fixed colour.
