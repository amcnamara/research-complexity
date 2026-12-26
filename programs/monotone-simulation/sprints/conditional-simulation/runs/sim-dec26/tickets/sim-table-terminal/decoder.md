# A positive count decoder for a weight interval

**Claim.** Let $`m\ge N^\beta`$ for a fixed $`\beta\gt0`$, $`m\le N`$, and $`g=\lceil\sqrt{\log_2 N}\rceil`$. There is one fixed family of $`O(m/\log m)`$ subsets of $m$ coordinates. Give each subset count by its unary thresholds. For **each** $`0\le a\le m`$ a polynomial-size positive circuit of these thresholds recovers **all** the original bits simultaneously whenever

```math
a\le |X|\le a+g .
\qquad (6)
```

All counts and all decoders together have polynomial size. No ordinary circuit hypothesis is needed. Each recovered bit is increasing on every rail input. Only its values in (6) are specified.

An injective measurement on a layer would allow arbitrary Boolean decoding there. The issue here is positive use throughout an interval. The construction uses ordinary reconstruction inside a neighborhood **only at its exact subtotal**. A separate test for each of $`g+1`$ disjoint neighborhoods pays for uncertainty about the subtotals by comparing a sum of unary scores.

## The exact reconstruction ingredient

This is the classical detecting matrix problem. We use the parity step of [Cantor and Mills, Section 4, Lemma 3](https://doi.org/10.4153/CJM-1966-007-2) with the negative block replaced by its binary complement and one extra measurement of a total. For a binary matrix $A$ with $r$ rows and $d$ columns, take the binary matrix

```math
\begin{pmatrix}
 A & A & I_r \\[0pt]
 A & J-A & 0 \\[0pt]
 0 & \mathbf 1^{\mathsf T} & 0
\end{pmatrix},
\qquad (7)
```

where $J$ is all ones. The input consists of $`x,y,z`$ of lengths $`d,d,r`$. Given the three output blocks $`u,v,c`$, the vector $`u+v-c\mathbf 1=2Ax+z`$ recovers $z$ by parity, then $Ax$ by division, then $`Ay=u-Ax-z`$. Recurse on both halves. Starting with the one-by-one identity, stage $h$ has

```math
r_h=2^{h+1}-1,\qquad d_h=1+h2^h.
```

For length $b$ take the first $`d_h\ge b`$ and pad with zeros. Then $`d_h=O(b)`$ and $`r_h=O(b/\log b)`$. The binary operations on these small integers have polynomial ordinary gate cost. For instance convert unary counts by exact-value flags, use ordinary binary adders on $`O(\log(b+2))`$ bits, and charge the two subcalls at each node. There are $`O(b)`$ nodes even if a fresh copy is used at each node. Values on inconsistent counts may be arbitrary. This step by itself makes no monotone inversion claim.

## Counts acquired once

Let $`s=\lfloor m^{1/4}\rfloor`$. Divide the coordinates into $`s^2`$ rows of length $`b=\lceil m/s^2\rceil`$, padded with fixed zeros. Index rows by the integer grid $`\{0,\dots,s-1\}^2`$.

1. In each row acquire its total, all measurements in (7) at the chosen stage, and all their complements **within that row**. A complement counts highs among the other positions, so requires only positive inputs.
2. For slopes $`j=0,\dots,g`$ use the lines $`y=jx+c`$ through the grid. For each nonempty line and each column acquire the sum of that column over the rows on the line.

A slope gives at most $`(j+1)s`$ intercepts. Hence the total number of counts is

```math
O\big(s^2 b/\log b + b s(g+1)^2\big)=O(m/\log m).
\qquad (8)
```

Indeed $`b=\Theta(\sqrt m)`$ and $`(g+1)^2=O_\beta(\log m)`$. The count family is independent of the start, outside input, matching values, terminal and negative mask.

## Only the correct subtotal has to be reliable

Fix one target bit in row $R$ and column $p$. For each $j$ let $`W_j`$ be all the rows on the slope-$j$ line through $R$ **except** $R$ itself. These row sets are disjoint since their lines meet only at $R$. Let $`n_j`$ be their respective actual weights and $z$ the weight of the remaining rows, including $R$. Thus $`z+\sum_j n_j=|X|`$. Unary thresholds of any such total are available by summing the appropriate row totals.

For each $j$ and **every** candidate subtotal $`0\le t\le b|W_j|`$ construct a positive test $`B_{j,t}`$. To simulate the ordinary decoder on a row of $`W_j`$, feed both signs of each unary threshold $`[|X\cap D|\ge h]`$ for a query $D$ in that row. The positive sign is already available. For the other sign use

```math
\left[\,|X\cap (W_j^*\setminus D)|+h\ \ge\ t+1\,\right],
\qquad (9)
```

where $`W_j^*`$ denotes all positions in the rows of $`W_j`$. Sum the within-row complement count and the other row totals. At $`t=n_j`$ these are exactly the required signs. Dualize the ordinary gates, using both AND and OR outputs under De Morgan and swapping wires for NOT. This yields in particular one claimed zero bit in column $p$ of each neighboring row. Each claim at $`t=n_j`$ is the correct indicator of absence. Wrong guesses may produce arbitrary claims.

Test whether the line's acquired column count **plus** the number of these claimed zeros is at least $`|W_j|+1`$. This defines $`B_{j,t}`$. At the exact subtotal every neighbor contributes exactly one in the sum. Thus

```math
B_{j,n_j}=X_{R,p}.
\qquad (10)
```

This also holds on a line with no neighbors.

## Charge the guesses without enumerating tuples

Give line $j$ one credit for each $`i=0,\ldots,b|W_j|`$ such that

```math
\bigvee_{t\ge i} \big([n_j\ge t]\wedge B_{j,t}\big)
\qquad (11)
```

holds, using only the candidate range above. Denote the number of credits by $`C_j`$. If the target is one, the guess $`n_j`$ grants all credits up to and including $`n_j`$, exactly $`n_j+1`$ credits. If it is zero the exact guess fails, so there are at most $`n_j`$ credits. Larger guesses cannot pass their guard. Output

```math
\left[\,z+\sum_{j=0}^{g} C_j\ \ge\ a+g+1\,\right].
\qquad (12)
```

For a present bit the left side of the comparison is $`|X|+g+1`$. For an absent bit it is at most $`|X|`$. This proves (6). [Score.lean](Score.lean) checks the parity arithmetic, threshold signs and this argument, with no condition on any inexact guess.

All unary counts and threshold sums can use the recurrence for having at least $i$ ones in a prefix, OR-ing the previous threshold with the conjunction of the new bit and the previous threshold for $`i-1`$. This costs $`O(l^2)`$ binary gates for all thresholds of $l$ inputs. Each candidate in (9)–(11) can afford separate copies. For a coarse bound, all lengths of sums are $`O(m)`$ including padding, there are at most $`O(m^2)`$ row-query threshold signs per candidate, and the ordinary row decoders with their duals together cost at most $`O(m^4)`$ there. Thus $`O(m^4)`$ gates per candidate suffice. Across $m$ targets, $`g+1`$ slopes and $`O(m)`$ subtotals, even $`O(m^7)`$ gates suffice for large $m$, including (8), the suffix ORs and final comparisons for all starts. No circuit searches for the tuple of correct subtotals.

[Finite tests](decoder.py) include an independent tiny implementation with row truth tables for the exact-subtotal tests, and separate checks of the efficient recurrence.

## Substitute without changing proof prices

Take any signed entry of size $S$ in [the matching problem](counts.md), with $m$ priced coordinates $E$. On the true outside rails obtain flags for each possible $`a=w-|Y\setminus E|`$ from the outside weight, at $`O(N^2)`$ gates including negations. Disable the answer for $`a\notin[0,m]`$. In that case no low input has this outside. For each matching positive bit select its recovered output by the corresponding guarded OR, and feed the resulting positive bits to the **same** entry. Feed the original negative rails unchanged. This is one charged circuit of size

```math
S+O(N^2+m^7).
\qquad (13)
```

For any genuine outside admitting a low word, the substituted bits equal the originals from weight $w$ through $q$. In particular **on every low true word and for every partial negative mask in the priced set** the entry value is unchanged. Thus (1) is preserved. Every genuine upper false word is rejected either by the disable guard or by the old entry. No rule for omitting negative leaves was introduced. Ordinary outside logic may use every outside bit. The only information entering from the priced positive bits is (8).

One may alternatively substitute at the whole matching once, using $m=M$, with the outside flag depending only on positions outside $F$. This preserves the same partial evaluations when different entries price different subsets of $F$. The new decoder uses no negative leaves in $F$ at all. The original **entry** may still need them.

Consequently, for a full matching priced in every entry, restricting the positive part to $`O(M/\log M)`$ count inputs with a polynomial positive decoder is equivalent in existence to unrestricted signed terminals at this gap. The order is necessary by (5) even for polynomially many explicit recipes. For one fixed outside realizing (3) there is an unconditional sharp control. Guard the outside by exact equality and compute (3) on the reconstructed positives with $a=r$. This wins every orientation with zero matching negatives. Even with extra unused matching highs, the positive witness still gives a clique, so upper soundness holds globally. This guard makes no completeness claim on other outside graphs.
