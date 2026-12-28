# Gate ledger for the alternating cover

Use the graph, functions and notation of [the application](cover.md). These are exact counts for specified unpruned layouts, with no claim of optimal **size**. Even padded comparisons and products with constant inputs are charged. The only available input polarities are the raw positive ports. The recurrence is the [Lift2 grouped rank construction](https://github.com/amcnamara/research-complexity/blob/0a2da9124592e0ddc1f568b36a2af4256162a328/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md#replace-a-negative-test-by-a-smaller-rank-problem). We specify the binary operations to compare the costs without implicit multiplicative constants.

## Local lists, ranks and signed consistency

Let group $i$ have $`s_i`$ vertices, $`t_i`$ internal edges and $`d_i`$ boundary incidences. Write $`e=D/2`$ for the number of crossing edges. The list cost $X$ enumerates each internal assignment by an AND of $`s_i`$ ports, then ORs the results for each boundary string. Let $`A_{ij}`$ count affinely independent subsets of size $j+1$ in the whole binary space of dimension $`d_i`$. The cost $Z$ on current lists includes the live test $N$, each unary dimension threshold $j$ by an OR of witness ANDs, and the table for summing the $D$ threshold bits. For each bit $x$ and each $`1\le t\le D`$ update threshold $t$ to its old value OR $x$ AND the previous threshold at $t-1$, with threshold zero always one. Start all positive thresholds at zero. Then

```math
\begin{aligned}
 X&=\sum_i 2^{d_i}(s_i2^{t_i}-1),\\[0pt]
 Z&=\sum_i 2^{d_i}-1+\sum_i\sum_{j=1}^{d_i}\big((j+1)A_{ij}-1\big)+2D^2 .
\end{aligned}
```

For every local affine hyperplane $L$ use the test $`q_{i,L}=[Z_i\not\subseteq L]`$. Nonempty lists have affine hull equal to the intersection of the hyperplanes with zero test. Indeed a point outside the hull is separated by a linear form vanishing on its direction space after translation. There are $h$ tests. They cost $Q$ gates to OR the points outside each hyperplane.

```math
 h=\sum_i 2(2^{d_i}-1),\qquad
 Q=\sum_{i:d_i\ge1} 2(2^{d_i}-1)(2^{d_i-1}-1).
```

Given both signs of the tests, insert the $h$ corresponding equations in the $e$ edge variables into an echelon basis, using a zero row when the test is one. Initial row bits use constants or the supplied literal wires. Maintain both polarities. Negation of a paired signal merely swaps wires. Each AND or OR takes two gates for the pair. XOR costs six by two products and one sum per polarity.

At pivot position $j$, with current row $x$ and stored row $y$ (zero if unused), compute $`p=x_j\land\neg y_j`$ and $`u=x_j\land y_j`$ using four gates in total. Store $x$ if $p$ and otherwise retain $y$ using six gates per coordinate for both signs. Simultaneously replace $x$ using the **old** $y$ by $`\neg p\land(x\oplus(u\land y))`$ in ten gates per coordinate. Thus insertion clears the pivot column and preserves the span of the rows processed, with a newly stored row removed from the current one. Traverse all $e$ pivots for each row, always including its right side in updates. AND the complemented residual right sides. Zero coefficients with a remaining one certify inconsistency, and otherwise triangular substitution solves the system. This costs

```math
 C=he\big(4+16(e+1)\big)+h-1 .
```

The actual binary circuit is monotone in the two independent sets of literal slots, even on inconsistent pairs. Only its value on exact pairs is used to justify the comparison below.

## One choice shared by all calls

Use $n$ leaves, a power of two. Pad the increasing list of starts on the right by $D+1$. The first start is zero. Each internal node compares the **original** score with the start of its right child. At depth $l$ form the OR of the $`2^l`$ active flags AND their respective comparisons. Invert that aggregate once and AND both polarities with each flag to obtain both child flags. The root flag is one. Exactly one flag remains true at each depth, selecting the last start at most the score. The final aggregate and its negative already give the parity of the zero-based leaf and its complement.

For $`k=\log_2 n`$ the per-depth binary charge is $`4\cdot2^l-1`$, plus one NOT. Hence the total is $`4(n-1)`$ gates, including $k$ NOTs. A threshold chosen by the final flags costs $`T(n)=2n-1`$ binary gates, one AND per leaf and one OR tree. Interpret thresholds outside the range by constants. There are no new comparisons of the original score under recursion.

Fix the selected start $a$. The monotone module of width $w$ on current lists has specification

```math
 G_w=N\land[r\ge a]\land\big([r\ge a+w]\lor F\big).
```

At width zero return the first two factors. At positive width use the signed computation above with true positive tests. For the negative slot of test $`q_{i,L}`$ substitute one shared return of width $w-1$ at the **same** selected start on lists with $`Z_i`$ intersected with $L$. This restriction only wires absent positions to zero. Each recursive call supplies its own $N,r$ and both guards as needed.

For a live word in range with $F=1$, each true negative literal leaves the lists unchanged and gets one by the shorter specification, including at the first rank above its window. For $F=0$, each false negative literal removes some point outside its hyperplane. This empties a list or strictly lowers its affine dimension. Falsity persists by monotonicity. The new score is then below the shorter upper endpoint or there is a dead list, so the substitute is zero. Comparison in the appropriate direction with the exact literal vector proves correctness by monotonicity of the signed circuit. The guards handle the other ranks and dead inputs.

With one fresh child per negative slot and free fan-out within a call, the costs are

```math
 R_0(n)=Z+T(n)+1,\qquad
 R_w(n)=Z+2T(n)+3+Q+C+hR_{w-1}(n)\quad(w\ge1).
```

The selector reads the root's $Z$ table once before its leaf flags are used. This is acyclic. Every further call uses those same flags at no extra selection depth. The list builder $X$ and selector gates are outside $`R_w`$.

## Slack at the original cap

Set $`n=2^k`$ for the $k$ of [the application](cover.md#two-outputs-and-their-joint-cost). For each separate circuit use $n$ leaves for the $m+1$ choices. Even starts are $`a_0,a_2,\ldots,a_{2m}`$. Odd starts are zero (dummy) then $`a_1,a_3,\ldots,a_{2m-1}`$. Each real leaf also stores the end $c$ of its block, the next **global** start or $D-1$. The dummy has $c=0$. Return

```math
 N\land\big(G_4\lor[r\ge c]\big).
```

On the chosen block this is $F$. On a skipped block, including the odd circuit's dummy span, this is $N$. On the last two possible ranks every live word passes. Choosing the end threshold takes $T(n)$ gates and finishing takes two. The binary count of **each** separate circuit is therefore

```math
 U_{\ast} = X+4(n-1)-k+R_4(n)+T(n)+2 .
```

For the general replay, only selector gates lie between NOTs. For $`k\ge2`$ exactly $`A=3n-k-7`$ binary gates of each circuit do. Count flags at depths one through $k-1$. All but the right flag at depth one have a NOT ancestor, giving $n-3$. The same count applies to ANDs of those flags with split comparisons. At depths one through $k-1$ every internal OR has a NOT ancestor since at most one term lacks one. These contribute $`\sum_{l=1}^{k-1}(2^l-1)=n-k-1`$. The root aggregate precedes the first NOT, and the final flags feed no NOT. Count even padded paths physically. Put $A=0$ when $k=1$.

For the direct joint layout select the true block once with $2n$ leaves. On all words $`G_4=F`$ by the width bound and the top two ranks. With the final split bit $z$ output $`N\land(G_4\lor z)`$ and $`N\land(G_4\lor\neg z)`$ using four gates. The complement was already paid for. Include the final AND even though the common value is available. The following slack is signed, before taking any asymptotic limit. Use $`E(k)`$ from [the exact-total implementation](merge.md).

| Layout including AND | NOTs | Gates left under the cap |
|---|---|---|
| Separate copies | $2k$ | $`P^8-[2(U_{\ast}+k)+1]`$ |
| General replay of those copies | $k+1$ | $`P^8-[2U_{\ast}+((k+1)(k+3)-1)A+E(k)+1]`$ |
| Shared rank computation | $k+1$ | $`P^8-[X+4(2n-1)+R_4(2n)+5]`$ |

Separate minus direct size is $`X+2R_4(n)-R_4(2n)+2T(n)-4\gt0`$. Indeed $`2R_0(n)-R_0(2n)=Z`$ and each positive-width difference equals $`Z+1+Q+C`$ plus $h$ times the previous difference. The generic replay increases the specified separate gate count but still fits. With bounded groups $`X,h,Q=O(P)`$, $`Z=O(P^2)`$, $`C=O(P^3)`$, $`n=O(P)`$ and $`R_w(n)=O_w(P^{w+2})`$. The replay adds only $`O(P\log^2 P)`$ gates here. All three slack expressions are eventually positive at the same fixed degree. Even the coarser historical sufficient test $`((k+2)^2+1)U_{\ast}+100(k+2)^3+1\le P^8`$ passes eventually. None of these comparisons assumes a unit leading constant in the size estimates.

## Allowing double rejections

For the [overlap test](cover.md#how-much-double-rejection-can-remove-a-not) write $s$ for the number of intervals **after** joining and $`n'=2^{\lceil\log_2 s\rceil}`$. Choose $w=8$ on the original partition or $w=4$ on its indicated refinement. Use the selector on these new intervals and the module of width $w$ once. For each of the two outputs store one release threshold per leaf.

* On a singleton block use zero for the unassigned output and $D+1$ for the assigned output.
* On a joined pair use the odd start for the even output and $D+1$ for the odd output.

Return $N$ AND the OR of $`G_w`$ and that selected threshold test on each side. Thus only the first half of a joined pair produces two zeros on live negatives. The exact price with AND is

```math
 X+4(n'-1)+R_w(n')+2T(n')+5.
```

The estimates are $`O(P^{10})`$ at width eight and $`O(P^6)`$ at width four, giving the stated literal caps eventually. There is no NOT after the selector. This changes the permitted pair of answers on live negatives while preserving the full separator.
