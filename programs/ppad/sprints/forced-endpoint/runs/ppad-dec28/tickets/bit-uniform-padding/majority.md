# A common printed list with a clean majority for each core

Use the [product, error budget and row price](width.md) at locality three. Assume $`0\le s\le k/5`$ and $`H_m(n,s)\le m^\epsilon-C\log m`$, with $C$ as in that result. For example take $`n=s=\lfloor m^\epsilon/(12\log m)\rfloor`$ for large $m$. A bound on all positive certificates already gives a single clean product. Here we allow additional errors which can single out individual members.

## A representation that can be checked term by term

Fix integers $`M\ge0`$ polynomially bounded in $m$ and $`1\le\ell\le m`$. Use $`J=4M\ell+1`$. Take the first prime $q$ above $2k$ and put $D$ equal to the least **positive** integer with $`q^D\ge J`$. Assume the following holds separately for **each** smaller promised core $X$.

* Any bad background in $`E_X`$ has a positive certificate on at most $s$ output rows, **or** it belongs to the union of at most $M$ exceptional sets for this $X$.
* Each exceptional set is contained in a product of row restrictions. On at least $`h=\max(1,2\ell(D-1))`$ distinct output rows, at most $`\ell`$ complete printed records are allowed **per row**. The rows and allowed sets can be different in each product and chosen after seeing the list. One need only bound how many of the allowed records on each selected row are arity-three zero tables with distinct ordered names. All other conditions can be arbitrary.

This includes a disjunction of arbitrarily many terms inspecting at most $s$ rows plus $M$ longer terms, each longer term explicitly including the required membership tests. The first kind forces a positive certificate by freezing the inspected rows. One checks the width, counts, distinct indices and palette sizes directly in that format. More generally these are assumptions on sets. The printer needs no access to the sets, the certificates, or a procedure to identify the errors.

**Claim.** There is a single deterministic list of $J$ distinct valid backgrounds, computable from $`m,n,M,\ell`$, such that for every promised $X$ at most $`2M\ell`$ of its products are bad. In particular,

```math
\forall X\qquad \#\{j:X\otimes L_j\notin E\}\ \ge\ 2M\ell+1\gt J/2 .
```

For exact restrictions with $`\ell=1`$ one can instead take $`J=2M+1`$, recompute $D$, and require only $D$ distinct restricted rows per exceptional set. At most $M$ products are bad.

## Construction and count

Bertrand's postulate gives $`2k\lt q\lt4k`$. For large $k$ inject residues into ordered triples of distinct background names by using their zero-based lexicographic ranks. This is possible since $`(k)_3\ge4k`$ for $`k\ge4`$. Enumerate the first $J$ coefficient vectors in base $q$, low digit first, padded to $D$ digits. Regard each as a polynomial of degree below $D$ over the prime field. Evaluate it at $`0,\ldots,2k-1`$ in row order, all successor rows followed by all predecessor rows. In each row print the indicated triple with all eight truth entries zero. Every background lies in $`\mathcal L_k`$ and the product preserves the whole promise. The list is fixed before any core or bad set is given.

For polynomial $M$ the degree bound $D$ is constant in the asymptotic sense, since $`q\gt2k\ge m`$. Different polynomials agree on at most $`d=D-1`$ rows, by the root bound applied to their nonzero difference. The full list is distinct for $`2k\ge D`$. By the [completion argument](width.md#applying-the-bounds) no list member can have a bad product with a small certificate.

For one exceptional set retain any $h$ rows meeting the stated condition. Consider the $t$ list members hit there. In each row partition the $t$ indices by their record, with at most $`\ell`$ classes. If the sizes are $`a_i`$, this gives $`\sum_i a_i^2\ge t^2/\ell`$ ordered agreements including equal pairs. Over the $h$ rows the diagonal contributes exactly $ht$ and each distinct ordered pair contributes at most $d$. In particular,

```math
h t^2\le \ell\big(ht+d\,t(t-1)\big)\le \ell t(h+dt).
```

Since $`h\ge2\ell d`$ and $h$ is positive, $`t\le2\ell`$. [Palette.lean](Palette.lean) checks the row inequality and this conclusion from the pairwise agreement hypothesis. In the exact case two hits would agree on $D$ positions, which is impossible. Sum over the at most $M$ sets at the **same** core. This argument is an application of the [Johnson bound for list recovery, Theorem 5](https://drops.dagstuhl.de/storage/00lipics/lipics-vol176-approx-random2020/LIPIcs.APPROX-RANDOM.2020.30/LIPIcs.APPROX-RANDOM.2020.30.pdf#page=3) with zero tolerated discrepancies on the retained positions. Only the elementary agreement count is needed.

If the same collection of at most $M$ restrictions covers exceptional errors for **all** cores, the count gives a majority of backgrounds clean simultaneously. The per-core hypothesis alone gives no such conclusion.

## Uniform resources

Use the [fixed-width encoding](../bit-dense-control/density.md#measure) at `c0a9c8eb85f81d324927fd94c2f9cb32b14ff05e`. The width $`w=\lceil\log_2(m+1)\rceil`$ and length $`N_m=m+1+2m(10+3w)`$ charge the unary header, two arity bits, three names and eight table bits per row. For each mask output the larger header. Each core row copies its arity and truth slots and inserts leading zeros into each name field. Use the background names shifted by $n$, including the immaterial ones. Thus the embedding uses just constants and successive raw core bits after skipping its header. On each list member the printed length is $`N_m`$.

The printer uses no advice or randomness. Trial division for $q$ costs $`O(m^{3/2})`$ divisions on $`O(\log m)`$ bits. Unrank a triple by dividing first by $`(k-1)(k-2)`$ and then by $k-2$, skipping earlier names. Horner evaluation takes $O(D)$ arithmetic operations per row. For polynomial $M$ a bound in bit operations with ordinary arithmetic is

```math
O\big((m^{3/2}+JmD)\log^2 m+J N_m\big).
```

A streaming description uses $`O(D\log m)`$ work bits with the length parameters and sequential mask output. Storing the whole list takes $`O(J N_m)`$ bits. [lists.py](lists.py) is a finite test implementation that materializes lists for comparisons. The degree is chosen from the integer budget and the dimension. No computation of the real $`\epsilon`$ or of a best background is necessary. For a single schedule from smaller lengths choose any fixed integer $`r\gt1/\epsilon`$, put $`m=n^r`$ and $s=n$, and take explicit polynomial parameter bounds satisfying the row conditions. Then $`H_m(n,s)=O(n\log n)=o(m^\epsilon)`$, and description and time are polynomial also in smaller print length. All claims are for sufficiently large lengths.

## Stress tests and quantifiers

* **Targeting members.** At a single core put one error on each of up to $M$ specified words. Each singleton fixes every row, so fits the exact variant. For any list of length at most $2M$ this can remove at least half, with duplicates only helping the adversary. Thus $`2M+1`$ is necessary in general. For palettes of size $`\ell`$, group up to $`M\ell`$ targets into $M$ groups. Take the selected errors themselves, each group covered by the rowwise sets of its members on all $2k$ positions. This defeats lists of length at most $`2M\ell`$ when $`h\le2k`$. Even taking whole such products on the background domain gives at most $`M\ell^{2k}`$ errors, inside the given budget by the [promised count](mass.md). This bounds the loss of the general list length to a factor two.
* **No shared clean member.** With $`M\ge1`$ assign one distinct listed word to each of $J$ distinct promised cores, one error each. These cores exist, for example at the growing dimension $`n=\lfloor m^\epsilon/(12\log m)\rfloor`$ by varying dummy triples in constant maps having a nonzero first step. Every listed background is bad somewhere. The required majority for each core remains.
* **Dropping the palette bound.** One term can test that all tables are zero but allow arbitrary names. This catches the whole list. Even at one core it includes at most $`Z_k^{2k}`$ prints where $`Z_k=\sum_{j=0}^3(k)_j`$ and $`Z_k/F_k\to1/128`$. This fits the budget since $`k\ge m/2`$ and $`m^\epsilon=o(m)`$. Merely testing many rows imposes no useful dispersal across printed names.
* **Dropping the term bound.** Without any structural restriction, one selected product per member hits an entire predetermined list, even when almost every background works by [unrestricted counting](width.md#bounds). The distinct tests above separate this obstruction from the cost of a bounded set of positive certificates.

All adverse sets concern printed products. No implication forces errors of an arbitrary efficient computation to admit either representation.
