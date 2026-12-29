# Three independent endpoint names on the complete print

Use the [strong source and mutual-edge conventions](../../../../../../CONTROL.md). We want the *entire* answer vertex to depend only on its own word. This matters because a label question can inspect any helper coordinate. We also want all printed bits, including both lists of wire names, to have an explicit price.

## The print

Fix $`n\ge 5`$ and $`B=2^\ell\le n`$ with $`\ell\ge1`$. Use $`m=n+4+2B`$ coordinates and $`w=\lceil\log_2 m\rceil`$ bits per zero-based address. In order, print every successor record and then every predecessor record. A record has two ordered distinct addresses of width $w$ and four truth bits in lexicographic order. Pad a unary rule with an ignored fixed second address outside the possible first addresses. Pad a constant with two public addresses. This costs

```math
N=2m(2w+4)
```

physical bits, with fixed public lengths. The addresses and truth tables are input, without any further input-dependent advice or preprocessing. The parameter choices and the format may be known for free.

Reserve coordinates $`[B,2B)`$ and $`[2B,3B)`$ for lookup arrays $U,V$. The other positions in increasing order hold a data array $`D_0,\ldots,D_n`$ followed by three tag bits $a,b,c$. Thus the colour is $`D_0`$ at physical position zero. Write $`\pi(j)`$ for the parity of the $\ell$ low bits of $j$. Put $`T_j=\pi(j)`$ for $`0\le j\lt B`$. Each data position $i$ has three mutually independent address suffixes $`x_i,y_i,z_i\in[0,B)`$. The following rules define *every* output, including when the input registers are inconsistent.

```math
\begin{array}{c|c|c}
\text{output}& S & P \\[0pt]\hline
(a,b,c)&(\neg a,a,c)&(b,0,c)\\[0pt]
U_j&T_j\land\neg a\land\neg c&T_j\land b\land\neg c\\[0pt]
V_j&T_j\land\neg a\land c&T_j\land b\land c\\[0pt]
D_i&U_{x_i}\lor V_{z_i}&V_{y_i}
\end{array}
```

The $`T_j`$ are constants of the tables. Each entry uses at most two input coordinates. The data addresses in the print are $`B+x_i,2B+z_i`$ for $S$ and $`2B+y_i`$ for $P$. In the unary predecessor rows take the ignored address to be zero. All truth bits are fixed. Each of the $`3(n+1)\ell`$ variable bits occupies a separate printed position, even when two numerical addresses happen to coincide. The interval alignment makes each high prefix constant. There is no sorting by private digits. With a sorted format the unary rows can be swapped and their fixed truth tables transposed.

## Check all edges

Let $`X_i=\pi(x_i)`$, $`Y_i=\pi(y_i)`$ and $`Z_i=\pi(z_i)`$. Denote by $`A(X)`$ the vertex with tags $`(0,1,0)`$, data $X$ and both lookup arrays zero. Let $`B_1(Y)`$ have tags $`(0,0,1)`$ and $`C(Z)`$ have tags $`(0,1,1)`$, with their respective data and zero lookup arrays. Let $`H_c`$ have tags $`(1,0,c)`$, zero data and $T$ in $U$ for $c=0$ or in $V$ for $c=1$, with the other array zero. The only mutual edges are

```math
s\longrightarrow H_0\longrightarrow A(X),
\qquad B_1(Y)\longrightarrow H_1\longrightarrow C(Z).
```

Indeed any tail equals $`P(S(v))`$, which forces $b=0$ and leaves $a,c$ unchanged. If $a=0$ the head has $b=0$, with lookup arrays precisely those of $`H_c`$. Applying $P$ to that head forces zero arrays at the tail, with zero data for $c=0$ or $Y$ for $c=1$. Sending these tails forward gives the stated heads with zero data. If $a=1$ the head has $b=1$ and zero lookup arrays. The predecessor forces exactly $`H_c`$, whose successor is the indicated sink. These cases verify both directions and exclude every extra edge, even a loop. Direct substitution gives $`P(s)=s`$.

The first successor from zero is public and internal. The three answers are distinct even for identical data. Their first bits may vary independently. On the agreement slice fix $`X_0=Y_0=Z_0`$ to either colour. Even supplying this colour leaves three independent $n$-bit words. Full names, including direction and component tags, reveal no digit of another word. A general Boolean function of one name can in fact specify **three unrelated functions** on the three roles.

## Cost of a digit

An adaptive strategy may read any bit of either map at its printed position. It may also ask for one witnessed Boolean label, repeat a question or try a full vertex, as specified in [the tradeoff](tradeoff.md). For worst-case lower bounds a budget of $r$ printed reads can be simulated using at most

```math
p=\left\lfloor r/\ell\right\rfloor
```

queries of individual word digits, interleaved with the same labels and trials. Return all constants literally and cache every answer. Within a variable suffix return zero for the first $`\ell-1`$ *distinct* positions requested, in whatever order. At the last position obtain the digit and return the bit making that suffix have the required parity. This works also at $`\ell=1`$. On the fixed-colour slice the colour digit is already known. At any prefix, every unfinished suffix can still be completed to **either** parity. Thus any final choice of consistent words gives genuine fixed prints replaying the whole path, with all partial reads, labels, repeats and failures unchanged. The simulation uses a worst-case choice of print among those with the same three endpoints. For the converse, reading a specified digit always costs at most $\ell$ printed reads by XOR. Hence the conversion is exact at the level of worst-case budgets.

No charge disappears by reading $P$ first. Its varying addresses encode the third independent role on the disconnected path. Probing a whole pointer at unit price would change the conclusion. Here even evaluating $`S(H_0)`$ on its known argument requires accounting for the addresses. If a read is repeated it counts toward $r$ but cannot complete a second suffix. For a budget on distinct positions the same argument holds by caching. No claim requires input coordinates to have bounded use in the maps.

For asymptotics take $`\ell=\lfloor\log_2(n/\log_2 n)\rfloor`$ for sufficiently large $n$. Then $`m=n+o(n)`$, $`\ell\sim w\sim\log_2 n`$ and $`N\sim4n\log_2 n`$. Thus access to $`o(N)`$ arbitrary print positions costs the adversary only $`o(n)`$ digit restrictions. Reading all $n$ payload digits of one role costs $`n\ell`$ on the supplied-colour slice. The colour by itself has a shortcut here. With agreement and unknown colour its exact decision cost is just $\ell$ reads, since before completing any one of the three colour suffixes both common values are still possible.

The earlier [locality-one placement](https://github.com/amcnamara/research-complexity/blob/424c4b7d9ae7bacd2ad66410c5ddf25f6c81867b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-prefixes/observations.md#model-and-realization) put an answer at the first successor. The use of aligned parity lookups has a [single-path precedent](https://github.com/amcnamara/research-complexity/blob/ac81f0bd320c741d73f37078f42ad467de25d822/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-map-cost/projection.md#a-circuit-value-restriction-of-the-forced-bit-at-locality-two). Here the two orientations and disjoint address suffixes keep the three **full** endpoint names independent under the charged access.

## Finite checks

Run `python3 -B -Werror compact.py` here. [The check](compact.py) serializes the two maps and decodes them by position. At the small widths $n=0,1,2$ and $\ell=1$ where the layout still fits, it verifies all 559,104 pairs of a print and a possible tail. It checks all eight colour patterns. On three larger examples it flips every variable physical position in turn, checking 1,164 flips for the claimed single position change, role, digit and mutual edges. These tests supplement the edge and completion proofs.
