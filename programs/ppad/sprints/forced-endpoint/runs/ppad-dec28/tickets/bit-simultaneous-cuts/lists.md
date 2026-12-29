# Programming the first failed literal on the predecessor side

Use the exact [checked print](https://github.com/amcnamara/research-complexity/blob/377681ab4c4a913d2ba13162e5507f86a5ad8576/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-gate-count/review.md) for [forced endpoint colour](../../../../../../CONTROL.md). The two maps on $m$ bits occupy

```math
\ell=\lceil\log_2(m+1)\rceil,\qquad N=2m(6+2\ell)
```

bits in total. Each row has two arity bits, two ordered one-based names of $`\ell`$ bits and four truth entries, with zero padding. All binary names below can even be put in increasing order, with the table permuted accordingly. The colour is coordinate one. Require $`P(0)=P(S(0))=0\ne S(0)`$. An edge requires both proposals, $`S(v)=v'`$ and $`P(v')=v`$. All our control settings have a single source path and no other edges. In particular there is exactly one nonzero vertex with just one incident direction.

## Common data pins

Let $`r=\ell-2\lceil\log_2\ell\rceil`$, $`D=2^r`$. For sufficiently large $m$ reserve the first 80 coordinates and eleven aligned blocks numbered zero through ten, with block $j$ starting at $`(j+1)D`$ of size $D$. Indeed $`D\to\infty`$ and $`D\le 2m/\ell^2`$. The remaining coordinates are data rows. On each list take as variables the low $r$ bits of **both names** of each data row. Denote the two sets of variables by $x$ on the successor side and $y$ on the predecessor side. Each set has size

```math
n=2r(m-80-11D),\qquad 2n=N-O(m\log\ell)=N-o(N).
```

A setting fixes every other printed bit. All assignments to the same $`2n`$ pins are allowed in every setting. The [checked successor settings](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/sections.md) give projections, pair XORs and $`x_j\land(x_i\oplus x_l)`$ for any distinct $i,j$ and any $l$ outside both their rows. The enlarged constant reserve just removes data rows from those settings. Fix their low digits to zero in the old construction. These settings remain available unchanged on all retained rows.

On the predecessor side we add the following tests. For a list of at most five signed literals of $y$, return any prescribed bit according to the **first false literal**, with a separate prescribed bit for no failure. Locations may coincide in row or field and even repeat a variable. This does not program XOR across two predecessor rows. The [fixed successor obstruction](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/sections.md#selecting-a-predecessor-bit) is respected.

## Clock and colours

For $d$ tests use $`L=d+1\le 6`$ clock bits. Write primes for the head of an edge. Use [the common clock and subset controls](https://github.com/amcnamara/research-complexity/blob/20f92a45bda3a1d33e77c70d97682fd66a769936/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-message-cut/prints.md#model-and-shared-clock). The clock satisfies

```math
t'_1=1,\qquad t'_2=t_1,\qquad
t'_j=t_{j-1}\land t_{j-2}\quad(3\le j\le L),\qquad
t_j=t'_{j+1}\quad(1\le j\le L),
```

omitting unavailable outputs and using zero for an out-of-range input. Substitution forces $`t_L=0`$ and $`t_j=t_j\land t_{j-1}`$ for $`2\le j\lt L`$. Thus exactly the steps from $k$ initial ones to $`k+1`$ initial ones are possible, for $`0\le k\lt L`$.

Give one control to each subset $H$ of positive times through $L$, with value $`[k\in H]`$ at time $k$. Put the control for the prescribed one-coloured times at coordinate one, including time $L$ exactly for a one on no failure. At time $j$ from 1 through $d$ the prescribed colour is that for failure of test $j$.

For detail, the empty control is zero. For singleton $`\{i\}`$ the successor reads $`\neg t_1`$ if $`i=1`$, and $`t_{i-1}\land\neg t_i`$ otherwise. The predecessor reads $`t'_{i+1}\land\neg t'_{i+2}`$. For larger sets split off the least singleton and OR the two parts, shifting their indices down by one for the successor or up by one for the predecessor. Discard indices beyond $L$. Replace a singleton shifting down to zero by $`\neg t_1`$. Repeated or constant arguments can be simplified. Subset size decreases in these dependencies, so the controls are forced at both ends of any step. All predecessor proposals at zero on these coordinates are zero. The $`6+64`$ clock and control positions together with at most five guards below fit in the reserve.

## Data names, guards and all edges

Number the tests from one. Assign distinct interior blocks in field order to the at most five different predecessor fields used by the list. Each such name consists of its fixed high prefix and its own free low bits. For every other data field on either side take block zero in the first slot and block ten in the second. Unused blocks have both maps zero. All data rows on both lists use OR of their two named coordinates. In particular every data head bit is zero on a mutual edge.

For each position $w$ of an assigned block read its offset as the low word of the corresponding field. Among tests of that field let $j$ be the earliest one failing on this word. If none fails give both proposals at $w$ value zero. Otherwise set

```math
w'=t_j,\qquad w=t'_{j+2}.
```

These are fixed rules of the auxiliary rows, computed for **all** offsets before the free bits are chosen. On the candidate step $`k\to k+1`$, they give the threshold profile $`[k\ge j+1]`$ at vertex time $k$ and its shifted value at the head. The head entry read by the predecessor is therefore one just if a test of this field has failed among the first $k$ tests. OR across the two slots gives the same condition for their row. This handles even a row holding several selected digits.

For each tested data row with tail bit $b$ allocate one guard with equations $`g'=b\land\neg g`$ and $`g=g'`$. They have precisely the zero solution if $`b=0`$ and no solution otherwise. Every other unused position is zero. Thus a candidate edge exists just when the first $k$ literals pass. In that case **every** data and guard bit at both ends is zero. The block profiles and clock controls agree at successive times, and no other tail or head can meet the equations. At zero, all predecessor rows give zero directly. The first edge always exists from zero, with a nonzero head, hence the source conditions hold. A first failure at test $j$ leaves exactly the path ending at time $j$, and no failure leaves the path through time $L$. This proves the claimed answer, including the absence of extra components.

## Particular settings for the lower bound

Any nested list of ANDs and ORs of signed literals, associated to the right, with at most five leaves is available. An AND tests its left literal and terminates with zero on failure. An OR tests the negation of its left literal and terminates with one on failure. Finally test the last literal with failure zero and success one. In particular we can choose either sign on each indicated variable in

```math
b\land(l\lor a),\qquad
c\land(l\lor(b\land(k\lor a))),\qquad
c\land(l\lor(b\lor(k\land a))).
```

The extra variables $l,k$ allow a later first gate to be sensitive for every possible earlier data assignment. Only **after** using this guarantee do we fix those variables in the gate argument. [lists.py](lists.py) replays the printed settings on scaled layouts.
