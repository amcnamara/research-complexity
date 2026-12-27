# A large minimal rejecting support in a small address block

Use the [reverse polarity](result.md). Write $`Y_n`$ for the accepted tables of $n$-variable Boolean functions of size at most $`s=n^2`$. Count each binary AND, binary OR, unary NOT and constant gate, with free fan-out. The count below even allows free constants in its upper estimate on $`|Y_n|`$. All upper constructions pay for constants. All logarithms are binary.

For large $n$ there is a set of addresses $H$ such that
```math
 |H|=\Theta(n^2\log n),\qquad
 \mathbf{1}_H\notin Y_n,\qquad
 \mathbf{1}_Z\in Y_n\quad\text{for every } Z\subsetneq H.
```
Thus OR of $`\Theta(n^2\log n)`$ independent bits is a projection of the **exact** slice by constants and complemented bits. This order is optimal for such a projection. Each essential bit must occur, hence the projected tables are distinct, and $`2^h-1\le |Y_n|`$ for an OR with $h$ inputs.

## Counting and the choice of block

Put $`\ell=\log_2 n`$. By the [earlier reachable-gate count](https://github.com/amcnamara/research-complexity/blob/6834c6d366f40fe5f3cc71faa2977f30c83aca84/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-fiber/rows.md#a-hard-table-with-a-controlled-number-of-rows),
```math
\log_2|Y_n|\ \le\ 1+5s+(s+1)\lceil\log_2(s+n+2)\rceil
   =(2+o(1))s\ell .
```
Indeed, discard unused gates and traverse backwards from the output, numbering on first visit. For $`j\ge1`$ gates, at most $2j$ predecessor slots, marked by one bit each, include $`j-1`$ new visits. At most $`j+1`$ slots need an index of an input, constant or already numbered gate. Three bits per gate suffice for type. One root bit covers a direct output as well. Arity determines the end of the description, which may be padded.

Take $`P=2^r`$ the least power of two at least $`4s\ell`$. For large $n$ we have $`r\lt n`$. Use the address block $B$ with the first $`n-r`$ bits zero, and insist on zeros outside $B$. There are $`2^P`$ possible tables here, so at least one is rejected.

A block matters. Without any support restriction the minimum rejecting weight is only $`\Theta(n\log n)`$. The [earlier zero-table comparison](https://github.com/amcnamara/research-complexity/blob/8d2c5199d2bb239e643176c0c4353a743c1bcb76/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local-length/encoding.md#why-choosing-the-accepted-table-matters) pays $`O(n^2/\log n)`$ gates for all minterms on chunks of $`\lfloor\log n\rfloor`$ variables, then $`O(n/\log n)`$ gates per support point. This gives the lower estimate on rejecting weight. Conversely at weight $`v=\lceil 4n\ell\rceil`$, the logarithm of the number of choices is at least $`v(n-\log_2 v)`$, exceeding the description bound. Grouping with just that many flags would give a depth estimate of order $`m\sqrt{w/\log w}`$ at $`n=w`$. That estimate does not imply sublinear depth.

## A paid radius inside the block

We give direct constants for sparse synthesis using the idea behind [Lupanov's estimate, as stated by Golovnev et al., Theorem 2.2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol132-icalp2019/LIPIcs.ICALP.2019.66/LIPIcs.ICALP.2019.66.pdf#page=5). This proof also treats arbitrarily small weights.

Every subset of $B$ of weight $`z\le s\ell/1024`$ is accepted for all sufficiently large $n$. Split the $r$ free bits into a row and column address, with $`A=2^{\lfloor\ell\rfloor}`$ rows and $`C=P/A=O(n\ell)`$ columns. Compute the row and column minterms by sharing prefixes, using $`O(A+C+r)`$ gates including negations. Checking the fixed prefix of the block costs $`O(n)`$ gates including NOTs.

Partition the columns into intervals of length at most $`u=\lceil64\ell\rceil`$, with only the last possibly shorter. In each interval precompute the OR of the column minterms for every nonempty subset of size at most $`q=\lfloor u/4096\rfloor`$. For large $n$, $`q\ge \ell/128`$. The number of patterns per interval including the empty set is at most
```math
\sum_{j=0}^q\binom uj
 \ \le\ (eu/q)^q\ \le\ 2^{u/128}=O(\sqrt n).
```
The first estimate follows by weighting the binomial expansion by powers of $`q/u`$. For the second, $`x\log_2(e/x)`$ increases up to $`x=1`$, and its value at $`1/4096`$ is below $`1/128`$. Even separate ORs of cost at most $u$ for every pattern use only $`O(n^{3/2}\ell)=o(s)`$ gates over all intervals.

Within a row, split its ones in each interval into batches of at most $q$. For an interval with $a$ ones this takes at most $`1+a/q`$ patterns. OR the corresponding precomputed wires in each row, AND with the row minterm and OR the results, then gate by the fixed prefix. The total number of pattern occurrences is at most
```math
A\lceil C/u\rceil+z/q
 \ \le\ P/u+A+z/q\ \le\ s/8+A+s/8 .
```
These occurrences pay for the row ORs. The final combinations cost $`O(A+n)`$ more. Empty rows may use a shared zero. Thus the entire witness costs at most $`s/4+o(s)\le s`$.

Now choose a rejected support $`H\subseteq B`$ of smallest cardinality **within this block**. It has size greater than $`s\ell/1024`$ and less than $`8s\ell`$. Every proper subset is accepted by the choice of $H$, even far above the guaranteed radius. Acceptance of general tables need not be monotone under deletion. [Support.lean](Support.lean) checks the minimality and simultaneous deletion steps given the counting and synthesis premises.

## Applying the projection

First use an arbitrary decoder. Partition the $m$ slots as evenly as possible into $g$ groups. Use one bit for a collision inside each group and one bit for a common label across each unordered pair of different groups. All $`h=\binom{g+1}{2}`$ flags vanish exactly on $D$. Each reads at most $`2b\lceil m/g\rceil`$ fixed individual input bits, which are allowed parities.

When $`\lfloor m/g\rfloor\ge g+1`$, every pattern of flags occurs. Assign one fresh label per selected cross pair, occupying one slot in each incident group. Use two further slots with a fresh label per selected internal flag. At most $`g-1+2`$ slots per group are needed. Complete with globally fresh labels, possible since the alphabet has $`m^2`$ elements. Therefore the collision image has precisely $`2^h-1`$ elements. With a free decoder one may simply return OR of the flags.

For the threshold use $`n=w+o(w)`$ and pick
```math
g=\left\lfloor n\sqrt{\log_2 n}/32\right\rfloor .
```
For large $w$, all group capacity conditions hold and $`h\le g^2\le s\ell/1024\lt |H|`$. Inject the flags into $H$. Start with $`\mathbf{1}_H`$ and delete the assigned one for every raised flag. All other positions are constants, so the full $`2^n`$-bit output is specified. Distinct inputs leave the rejected table intact. **Any nonempty combination** of raised flags gives one proper subset of $H$ and therefore one accepted table. No combination of independently chosen small circuits is needed. The number of collision images remains $`2^h-1`$.

Each varying coordinate is the complement of one flag. Its tree needs at most
```math
2b\lceil m/g\rceil=O\left(m/\sqrt{\log_2 w}\right)=o(m)
```
queries. The block, $H$ and placement are fixed nonuniformly for each size. No procedure for finding hard tables is asserted. The cost of evaluating all flags with binary gates is [accounted for separately](gates.md).
