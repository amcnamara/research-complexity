# Rereading the address buys larger digits

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate construction · Exact deterministic upper bound

Let $`n\ge2`$, $`D=n^2`$ and $`h=2^n`$. Read individual wires of arbitrary $n$-bit strings $`x,i`$ (most significant bit first) and a table $`V_0,\ldots,V_{h-1}`$. Return $`[x=i]V_i`$ exactly. Each layer reads one wire. Every path reads both strings in full, uses exactly $D$ address reads counting repetitions, and reads every table wire exactly once in increasing order. The layer and the description of its gates are free. All retained state and control count.

## Bound and layout

For $`n\ge3`$ define

```math
b=\lfloor\log_2(n-1)\rfloor,\quad
g=\max\left\{0,\left\lfloor\frac{n-2(b+1)}b\right\rfloor\right\},\quad
m=n-gb.
```

Use $g$ leading digits of $b$ bits each and $m$ trailing single bits. Write $`s=g+m`$ for the number of levels. There is a deterministic program of width

```math
W\le g+m+9=(1+o(1))\frac{n}{\log_2 n}.
\qquad (1)
```

Indeed $`m\lt 3b+2`$, and $`b/\log_2 n\to1`$. The final bits cost only $`O(\log n)`$ states. For $`n=2`$ first read and store the four address wires. Before the table scan encode the requested index when equal or a failure symbol. Upon reading the requested bit keep the answer. The index, failure and two answer labels together fit within width eight, as do all prefixes of at most three address reads. The fourth transition computes the index or failure directly. This uses exactly four address reads.

For each level $`0\le l\lt s`$, use the following public parameters, calculated from the level and input length.

| Symbol | Meaning |
|---|---|
| $a$ | Number of address positions in preceding digits |
| $c$ | Number of bits of this digit, either $b$ or one |
| $`R=2^c`$ | Number of possible digits |
| $`B=2^{n-a-c}`$ | Number of table cells in each child block |
| $`P=c(R-1)`$ | Fixed address reads at this level |

The plan spends $P$ probes by comparing with every possible digit except the last, using filler reads for any comparisons saved by early success. For a single bit $`P=1\le B`$. For a grouped digit, $B$ is a multiple of $`L=2^m`$. When $`g\gt0`$, $`m\ge 2(b+1)`$ and $`n\le 2^{b+1}`$, so $`L\ge D`$.

Let $`C_s=D`$ and recursively set $`C_l=C_{l+1}-P_l`$, using subscripts for the local parameters when needed. There is enough time before level zero for a full equality check, since

```math
\sum_{l=0}^{s-1}P_l=gb(2^b-1)+m
\le n(2^b-1)\le n(n-2).
\qquad (2)
```

In particular $`C_0\ge 2n`$, and $`P\le B`$ holds for grouped digits too.

## Entry and exit of one level

Count layers by completed reads. At entry to level $l$, let $p$ be the start of the block selected by the preceding digits. It is a multiple of $`RB`$. The program has consumed the first $p$ table cells and $`C_l`$ address reads. Thus it enters at $`t=C_l+p`$. For digit value $`j\in\{0,\ldots,R-1\}`$ the desired exit is

```math
t'=C_l+p+jB+P=C_{l+1}+(p+jB).
\qquad (3)
```

Try candidates $`k=0,\ldots,R-2`$ in that order. Compare each candidate with the digit of $i$ by reading **all** $c$ bits. On a mismatch read and discard exactly the next $B$ table cells. On a match do no further skips at this level. Fill any unused comparisons by rereading the first bit of $i$, ignoring the replies. If all comparisons fail, select the last child by default. There are exactly $j$ failed comparisons and therefore $`jB`$ table reads. Even with mutually inconsistent replies to repeated reads this schedule chooses some child and spends precisely $P$ address reads.

The elapsed time on entry to each gate within the level is strictly less than

```math
(R-1)B+P=(R-1)(B+c)\le RB.
```

Consequently the free layer gives elapsed time as $`e=(t-C_l)\bmod(RB)`$ without storing $p$. Equality of the longest duration with $`RB`$ is safe. The last gate has already switched levels before the residue can wrap.

## Gates and shared control

Use one normal label for each level. Two additional labels, **mismatch** and **fill**, serve all levels together. Their owner is recovered below. Advancing a level always means entering the next normal label, or the select label if this was the final level.

* **Normal or mismatch.** Divide $e$ by $`B+c`$ to get quotient $k$ and remainder $u$. At $`u\lt c`$ read bit $`a+u`$ of $i$ using zero-based indexing. Compare with bit $u$ of the $c$-bit representation of $k$, including leading zeros. Mark failure if the incoming label was mismatch or this bit differs. Before the last bit of the trial use mismatch on failure and normal otherwise. On the last bit use normal on failure, beginning the skip. On success advance if $`k=R-2`$ and otherwise enter fill.
* **Normal during a skip.** At $`c\le u\lt B+c`$ read and discard the table cell

```math
V_{t-C_l-(k+1)c}=V_{p+kB+u-c}.
\qquad (4)
```

At the last skip step, if $`k=R-2`$, advance. Otherwise retain normal. At the end of any earlier skip the next gate automatically starts the next trial.

* **Fill.** Suppose the trial for $j$ matched. At every filler read $`e=jB+v`$ with $`(j+1)c\le v\lt P\le B`$. Read the first bit of $i$ and advance if $`e\bmod B=P-1`$. Otherwise retain fill.

The temporary labels never arise for a binary level. It has one one-bit trial and needs no filler. During a grouped comparison or filler read the time satisfies $`t=C_l+p+kB+v`$ for some $`0\le v\lt P`$. During the comparison $`v=kc+u`$, and during filler $`k=j`$. Both $p$ and $B$ are multiples of $L$. Thus

```math
C_l\le t\bmod L\lt C_{l+1}\le D\le L.
\qquad (5)
```

These half-open windows are disjoint over the grouped levels. Whenever a temporary label is used, the layer therefore identifies its unique level. Long skips may overlap many windows. Each skip uses its own level's normal label throughout. No register holds a candidate, comparison cursor, parent block, digit value or stack.

## Start, failure and final scan

1. At layers $`0,\ldots,2n-1`$ read the pairs $`x_r,i_r`$ in order. Use one ready label and two labels for the pending bit of $x$. At the first mismatch enter a dedicated failure label. On agreement throughout, use ready to fill the remaining $`C_0-2n`$ positions before level zero by reading the first bit of $i$. If the filler length is zero, the last comparison transitions directly to level zero.
2. The failure label finishes the same paired order to layer $`2n`$, fills with first-bit reads up to layer $D$, then reads $`V_{t-D}`$ for the remaining layers and returns zero. This label never needs a table offset left by a digit.
3. On agreement, start level zero at $`C_0`$ with $`p=0`$. Equation (3) proves the entry invariant for every following level, since $`p+jB`$ is a multiple of the next parent size $B$. At the end of all digits $`p=i`$ as an integer. The select label at layer $`D+i`$ reads $`V_{t-D}`$ and enters one of two answer labels. Both read every remaining table cell in order at $`t-D`$ and retain the answer. The last layer count is $`D+h`$, including when the requested cell is the last one.

There are $s$ normal labels, two temporary labels, three for the initial comparisons and padding, one for failure, one for selection and two for the answer. This proves (1). All gate choices on reachable states depend only on the layer and state. Unreachable gates may be filled with arbitrary transitions.

This construction uses the digit comparison test in the assignment and the layer timing of the [earlier binary scan](https://github.com/amcnamara/research-complexity/blob/efed0836d760da8d2e23002878329ee6597da2ae/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-adaptive/adaptive.md). Reserving low bits makes two kinds of timing information available together. Reduction modulo the parent size recovers elapsed time at a given level. Reduction modulo the common low block size identifies the level for both shared labels.
