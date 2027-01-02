# A tradeoff between the products used at two neighboring inputs

**REFLECT · [slack](../../../../../../OBLIGATIONS.md) · candidate.** Consider any nonnegative factorization of either the [packed excess](packed.md) or the sprint's shifted squared distances on the **original** PARABOLA strings. For almost every matched pair below, the combined number of products used at its row and its column is linear in the bit length or larger, even with unlimited total width. If one side uses only $q$ products per input with $q$ sublinear, the other side needs $`q\,2^{\Omega(l/q)}`$ active products for almost every partner. At polynomial width the active functions must also span $`\Omega(l/\log l)`$ extra dimensions beyond even an exponentially large univariate polynomial space. These are restrictions on the nonnegative resource left in [(8)](packed.md), with matching orders on this subtable.

## Pairs and scope

Take $`l=m`$ for the packed observation or $`l=N`$ for the physical fold. In both orders write $`R=2^l`$. Normalize the fold locations by translating and dividing by two to use integer positions from zero to $`R-1`$. The matrix becomes

```math
 (z-t)^2-\epsilon,\qquad 0\le\epsilon\le1 .
```

Divide the packed excess by $C$ or the physical shifted distance by four, so $`\epsilon=1/C`$ or one fourth of the original shift. This interval includes every admissible shift and the unshifted control, by the [two-neighbor examples](packed.md#nonnegative-width-even-at-arbitrarily-small-shifts). The same examples give a list of $`M\ge 2^{l-o(l)}`$ distinct required positions $`z_i`$ with forbidden positions $`t_i=z_i+1`$. Keep one specified name for each if necessary. In particular $`z_i\lt t_i\lt z_{i+1}`$ in increasing order. We only need the rectangle on these rows and columns. There is no relation required between the products at different scales or between the two orders.

For a factorization of any width $u$ write $`A_i`$ for the number of left coefficients positive at $`z_i`$, and $`B_i`$ for the number of right coefficients positive at $`t_i`$. This counts products used on a row or a column, even when their value is zero at the matched pair. Put $`K=\min(a,b)`$ and $`s=3+\lfloor\sqrt{KR}\rfloor`$. For nonnegative integer bounds,

```math
 \#\{i:A_i\le a,\ B_i\le b\}\ \le\ s\binom{a+b}a.                 \qquad (12)
```

**One count can be replaced by dimension.** In place of $`B_i`$ one may count the dimension of the span of the active left functions on the chosen rows, where active means positive right coefficient at $`t_i`$. Indeed, for each column independently, eliminate linear dependencies while keeping all weights nonnegative, by moving along a dependence until a positive coefficient vanishes. This only deletes from the active set. All left coefficients and hence the other count can be kept. Equivalently one can reverse the roles and relax $`A_i`$. We do not claim both replacements at once.

## One threshold per factor

Normalize each nonzero left function to maximum one on the rows in use, dropping zero functions. Each right coefficient is at most $`R^2`$ by entrywise domination. Take just the left indices with coefficient above $`1/R`$ at $`z_i`$ and the right indices with coefficient above $R$ at $`t_i`$. The two sets for $i$ are disjoint since the matched entry is at most one.

Greedily thin the selected rows in increasing order, keeping a row and dropping the subsequent positions at distance below $s$ from it. At most $s$ selected integers are spent per kept row. For two kept indices $`i,j`$ both crossed entries are greater than $`KR`$, since $`(s-1)^2-1\gt KR`$. Each has at most $K$ contributing terms. At least one product is greater than $R$, forcing both thresholds simultaneously. The left set at $i$ meets the right set at $j$ and conversely.

Apply the [Bollobás set-pairs inequality, lemma on p. 448](https://web.vu.lt/mif/s.jukna/EC_Book_2nd/Bollobas.pdf#page=2). In a uniform permutation the event placing a given left set wholly before its own right set has probability at least $`1/\binom{a+b}a`$. Two such events are incompatible by the two crossed intersections. This proves (12), including the case of one kept pair. Compare the [crown graph bound of Pinto, Lemma 8](https://arxiv.org/pdf/1307.6363#page=11). Here the matrix may be strictly positive. The rescaling, spacing and thresholds produce the missing diagonal.

Taking $`a+b\le (1/2-\gamma)l`$ for fixed $`\gamma\gt0`$ and summing over the splits gives at most $`2^{(1-\gamma)l+O(\log l)}`$ exceptional pairs. If $`B_i\le q=o(l)`$, $`q\ge1`$, take $`a=\lfloor q2^{l/(4q)}\rfloor`$. Then $`\binom{a+q}q\le(\mathrm e(1+a/q))^q\le 2^{l/4+o(l)}`$. Apart from at most $`2^{3l/4+o(l)}`$ pairs, $`A_i`$ must exceed $a$ whenever the stated bound on $`B_i`$ holds. Both conclusions apply with the two roles exchanged.

## Even after removing polynomials of exponential degree

Take $`2\le h\lt M`$ and let $`q_i`$ be the dimension of the active left functions modulo **all univariate polynomials of degree at most** $h$ in the integer position on the chosen rows. Then

```math
 \#\{i:q_i\le q\}\ \le\ h\sum_{j=1}^{\min(q+1,u)}\binom uj .       \qquad (13)
```

A column is a nonzero nonnegative combination that equals a quadratic on these rows, whose continuation to $`t_i`$ is $`-\epsilon`$. Continuation within the indicated polynomial space is unique since $`h\lt M`$. Remove identically zero factors. Project the active functions to the quotient. The positive coefficient vector lies in the nonnegative kernel of the resulting list. Decompose it into minimal positive relations. Indeed if a smaller such support exists, subtract the largest possible multiple of its relation, then recurse on the smaller supports. A minimal relation is unique up to scale by the same elimination, and its support has size at most $`q_i+1`$. This is the [support argument](active.md#a-certificate-with-one-test-per-support) applied directly to the integer positions.

At least one resulting polynomial reads at most zero at $`t_i`$, including when $`\epsilon=0`$. It is nonnegative at $`z_i`$ and nonzero as a polynomial because it is a positive combination of nonzero nonnegative functions. Therefore it has a root in $`[z_i,t_i]`$. These intervals are disjoint. A single support determines its polynomial up to scale, so covers at most $h$ indices. This proves (13). Reversing roles uses the same disjoint intervals, starting from the other endpoints.

For any fixed $`\alpha\lt1`$ with $`\alpha\gt0`$, one can take $`h=\lfloor2^{\alpha l}\rfloor`$. At width $`u\le l^c`$ for fixed $c$ the right side is exponentially smaller than $M$ for $q$ a sufficiently small positive constant times $`l/\log l`$. The degree here is in the scalar location. This does not remove all low-degree functions of the **bits** as in the different test in [active.md](active.md).

## A sharp control at the same positive shifts

On the **entire matched rectangle**, at every permitted shift, there is an exact factorization with at most $q$ active right coefficients per column and width $`q\,2^{O(l/q)}`$ for $`1\le q\le l`$. There is a separate version with left and right exchanged. Both counts can be made $`O(l)`$ simultaneously. The first bound gives polynomial width and $`O(l/\log l)`$ active functions on one side by taking $q$ of order $`l/\log l`$. Thus the orders in (12) and (13) are attained here.

Use the original fold bits or the complemented Gray bits of the packed observation as appropriate. With $`p_i(x)=2^{l-i}+f_{i+1}(x)`$, the normalized squared difference before the shift is

```math
 \sum_{i:x_i\ne y_i} p_i(x)p_i(y)
```

on these fold bits. Every radius is at least one. In the original order all chosen rows end in $`00`$ and all chosen columns end in $`01`$ or $`10`$. In packed **binary** order the final edge has value zero on these rows and one on the chosen columns, so the final two binary digits are $`00`$ and $`01`$. The last complemented Gray bits necessarily disagree. Thus on all pairs in either rectangle the last two fold bits pay at least one. This uses a property of the whole Cartesian product of the chosen lists.

Divide the positions into $`v=\lceil q/2\rceil`$ consecutive blocks of sizes differing by at most one, putting a block of size at least two last. Charge the entire $`\epsilon`$ to the last block. All block contributions are nonnegative. Given the column word inside a block, the block sum is affine in the single column tail location just beyond the block. This follows by iterating the fold recurrence with the block digits fixed. Take the two extreme possible tail values. For each column word occurring in this block, store the two resulting nonnegative row functions and interpolate them with nonnegative weights on columns with that word. The final block needs just one endpoint since the tail is zero. No arm of the interpolation needs validity on an input outside the promise. The radii are positive for all suffixes and only the last block bears the shift.

The cost is at most $`(2v-1)2^{\lceil l/v\rceil}`$ products with at most $`2v-1\le q`$ active in a column. Transpose to control rows instead. To control both simultaneously take one product per direction per digit except that the last two form a single block tabulated by its column word. This uses at most $`2l`$ products, since the final block has at most four words. All added endpoints, weights and radii admit polynomial bit work per term in $l$ and the length of a supplied rational shift. One can include all possible block words on nonfinal blocks. On the final block use just the suffix patterns with guaranteed disagreement against the indicated row types. Hence there is no hidden search for a minimum shift or a list of legal columns.

At **zero** shift the interpolation works on the whole grid without any suffix condition. For the original positive-shift question the specified suffix test fails. For example, two names can agree on both last bits and differ at a single other bit producing a forbidden decoding from zero. On such a pair subtracting the shift in that final block makes its contribution negative. The local construction does not supply a full-grid upper bound, and the active lower bounds permit polynomially many active functions.

## Checks and comparisons

[Loads.lean](Loads.lean) checks disjointness, the large-cross implication for an arbitrary finite sum, and affine interpolation. All three declarations report only `propext`, `Classical.choice` and `Quot.sound` at trust zero on Lean 4.19.0. [loads.py](loads.py) checks 54 tables with both orders, three block sizes and shifts $`0,2^{-127},1`$. The 93,312 entries and 1,356 spaced crosses are tested with exact arithmetic, including the set-pair sum and endpoint signs. The tests use the full indicated suffix patterns as a control. The program-specific number of such matched names, root count, thinning, and asymptotic bounds are hand proofs. No independent verdict.

The [offline graph snapshots](active.md) and semantic index were queried for local covers, set pairs and sparse factorization. The latter flagged a stale historical shard. The identifier `10.1007/BF01904851` was unresolved locally. For `1307.6363` and `10.37236/3595` the citation searches returned the same small list and no indexed references. The two linked primary statements concern set pairs and local covers. The threshold extraction, polynomial quotient bound and positive-shift control here are deductions on the registered data. Priority remains open.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect
python3 -B "$d/loads.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Loads.lean")
```
