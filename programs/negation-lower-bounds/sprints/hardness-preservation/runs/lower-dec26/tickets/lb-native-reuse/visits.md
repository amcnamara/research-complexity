# How many visits can the same set of data positions support?

Two consequences of [the pool test](pool.md) and [the entropy bound](entropy.md) cover repeated uses even when each occurrence may be followed by another on the entire same set. They allow arbitrary sharing and redesign of the tested circuits. Throughout use $`R=\log_2 N`$, $`K=\lfloor N/R\rfloor`$ and $`\epsilon\le1/N`$. All constants below are fixed before choosing a sufficiently high polynomial test degree. The two consequences impose different hypotheses.

## Near repetitions on sets of all sizes

Group any chosen stages into disjoint lists of visits, with an arbitrary physical set $U$ assigned to each list. Different sets may overlap and their visits may interleave. For a visit $i$, let $`\mu_i(U)=\mathbb E_{P_i}|x_U|`$ be the actual mean on that set. Assume at each visit a fraction at least $`\rho\gt0`$ of the forward components have $`\beta\le CR`$ outside $U$ in the notation of the pool test. For example all but $`CR`$ distinct flags may be present inside $U$, using arbitrary wiring. Use
```math
h(U)=\log_2(2+|U|/R).
```
For any fixed $`B\ge1`$, at some fixed polynomial price every list of $k$ visits with first and last indices $f,l$ satisfies
```math
(k-1)\frac{\rho BR}{2h(U)}
\le \mu_l(U)-\mu_f(U)+2(l-f)|U|\epsilon+(k-1)e_U\epsilon,\qquad
e_U=\lceil BR/h(U)\rceil . \qquad (21)
```

Take $`t=\lceil 2(C+1)R\rceil`$ and $`d=e_U-1`$ in (10). This costs one polynomial uniformly in $U$. Indeed with $`r\le |U|`$ scored flags, if $`d\ge r`$ the mask count is at most $`2^d`$. For $`1\le d\lt r`$ its binary log is at most $`d\log_2(\mathrm e r/d)`$, by weighting the binomial sum by $`(d/r)^j`$ and bounding $`(1+d/r)^r`$. With $`x=|U|/R`$ and $`y=BR/h(U)`$, we have $`y/2\le d\le y`$ whenever $`d\ge1`$. Hence the log is bounded by
```math
\frac{BR}{h(U)}\log_2(2+2\mathrm e\,x h(U)/B)=O_B(R).
```
There is just one mask at $`d=0`$. The ordinary matching bound and (10) give the claimed price.

Each of the first $`k-1`$ visits contributes at least $`\rho e_U/2-(|U|+e_U)\epsilon`$ on $U$ by (11), using the wire bound on unqualified components. Even between visits the intervening laws are the same, and **every** other link loses at most $`|U|\epsilon`$. Sum from $`P_f`$ through $`P_l`$ to get (21).

Suppose the mean range in each list is at most $`C'R`$. Since $`2K\epsilon\le 2/R`$, the number of visits satisfies, eventually,
```math
k\le 1+\frac{4h(U)}{\rho B}\left(C'+\frac{2|U|}{R^2}\right). \qquad (22)
```
For $`\epsilon\le N^{-2}`$ the proof replaces the numerator $`2|U|/R^2`$ inside the parentheses by $`2|U|/(NR^2)`$. An $m$-position panel then supplies only $`O(\log(2+m/R))`$ visits. At $`\epsilon=1/N`$ the error in (22) matters for large sets.

Here is an aggregate statement including small sets and the actual errors. If $`\sum_U |U|\le bN`$, counting a set separately for each list, then at a sufficiently high fixed price these lists cannot cover a fraction $`\sigma\gt0`$ of the $K$ stages. The sets need not partition the input.

* For any fixed $M$ there can be **no** visit with $`|U|\le MR`$ after increasing the price degree. On a qualifying component the sum in (7) optimized over all flags is at most $`(M+C)R`$. Use $`t=\lceil 2(M+C+1)R\rceil`$ there. This contradicts (7).
* For larger sets, $`h(U)\le2R`$ eventually. Dividing (22) by $`|U|/R=x`$ gives an upper bound
```math
\frac1x+\frac{4C'}{\rho B}\frac{\log_2(2+x)}x+\frac{16}{\rho B}.
```
First choose $B$ sufficiently large, then $M$ sufficiently large, making this less than $`\sigma/(2(b+1))`$ throughout. Summation gives fewer than $`\sigma K`$ visits for large $N$.

This includes a proposed reuse of **one isolated pair** on many panels, even with a different permutation of the flags on every visit. For example, start with a fixed law of mean $a$ on $m$ yes flags. Let the current panel have $m$ positions and allow up to $`CR`$ positions to be replaced by arbitrary other bits, sending those displaced flags elsewhere. Its mean stays within $`CR`$ of $a$. Its exterior cost is at most $`CR`$. This includes controls inside or outside the panel in addition to all $N$ edge positions charged by the tests. Multiple panels may carry different laws. No conditional independence of a slot from the pins is needed.

## A bound from recurrent probabilities on individual wires

For a physical position $u$ take the sequence $`p_{iu}`$ of its actual yes probabilities at stages with $`z_{iu}\gt0`$ as in (14). Suppose these numbers for each position lie in at most $b$ intervals of widths summing to at most $`C/R`$. Centers may depend on the physical position. Then at a sufficiently high fixed polynomial price there is no list. In particular a fixed finite menu of means at each position is impossible, even with **arbitrary** overlap and with no bound on mean active weight.

Indeed assign each use to one covering interval. Omit the last use in each interval. Before that last use $l$, summing from the first assigned use $f$ gives
```math
\sum_{i=f}^{l-1}z_{iu}\le p_{lu}-p_{fu}+2(l-f)\epsilon
```
by the wire inequalities. The omitted last uses have mass at most two in total by (15). The rest have mass at most $`C/R+2bK\epsilon\le (C+2b)/R`$, even when the intervals in time overlap. For any collection of at most $n$ nonnegative entries of total mass $s$, its contribution to the middle sum of (14) is at most $`2s+s\log_2(n/s)`$, by concavity. The at most $b$ last entries therefore cost $`O_b(1)`$. The other entries have $`n\le K`$ and cost $`O_{b,C}(1)`$ as well. Summing over physical positions contradicts (14) with $B$ large.

The same conclusion holds if the interval condition fails at $`O(K)`$ arbitrary physical positions, by (15) and the bound $`H_u\le\log_2 K`$ there. Thus this test allows an additional freely varying set as large as the number of slots. It includes deterministic placements of arbitrary different hosts with only a fixed number of possible active yes biases, and an arbitrary number of high and low pins. For randomized placements the restriction concerns the **mixed** probabilities. A small set of conditional probabilities does not imply it.

## Scope

These obstructions use the simultaneous four and longer laws of [the designated criterion](https://github.com/amcnamara/research-complexity/blob/2122ce227e275ee5dab013b1817a2fdf25ddee52/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-middle/gain.md). Fresh control edges are allowed on every visit. A new interpretation of most of a large set, moving the initial means over a wide range, may avoid both bounds. The tests do not rule out a construction in which a large pool is used in successively different proportions and the active index law drifts with them.
