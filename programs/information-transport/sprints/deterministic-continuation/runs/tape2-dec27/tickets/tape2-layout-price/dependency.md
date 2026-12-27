# What a fast construction would have to supply

**LAYOUT · candidate · [reuse](../../../../../../OBLIGATIONS.md).** Use the [actual graph and parameters](gates.md). Generating the parent used for isolation would solve a hard-table **construction** problem. Fast exact decisions on a large square give a **recognition** consequence without requiring that parent. Both deductions use only inputs with zero body. They impose no restriction on the work tape geometry.

## A necessary price for explicit isolation

Write $`s(y)`$ for the minimum number of gates needed to index a bit string $y$ on $`\lceil\log |y|\rceil`$ input bits. Values outside the range are free. Consider any set $C$ of at least two tags with an isolated vertex in its induced graph. Every tag $`a\in C`$ satisfies

```math
s(a)\ge S-m/L-O(SJ/L)=(1/4-o(1))S. \qquad (1)
```

Indeed with fewer gates one can route a circuit for $a$ and a [packed bank](gates.md) for an arbitrary second tag $b$ on the zero body. This joins $a$ to **every** distinct tag. A universal vertex inside $C$ is incompatible with even one isolated vertex there, including the case where the universal vertex itself was meant to be isolated. This argument also works if the parent guarantees only the zero-body exclusions.

In the systematic case $`C=\{x\,c(x)\}`$ take $`z=c(0^p)`$, the translation in the affine test. For **every** contiguous part $y$ of length $B$ of $z$, with $`B=\Theta(U)`$, the same argument banks the other $`r-B`$ bits and the entire second tag. The first message is constant. Thus

```math
s(y)\ge S-(m+r-B)/L-O(SJ/L)= B/L-O(S/\sqrt L+SJ/L). \qquad (2)
```

Here $`m+r=U+S\lceil\sqrt L\rceil+O(w+1)`$. Packed lookup for $y$ itself gives the matching upper bound to first order. In particular indexing $z$ costs at least $`(1/4-o(1))S`$ gates. A format with $R$ literal data bits in constantly many packed banks and $g$ other gates to answer a single index query must satisfy $`R/L+g\ge(1/4-o(1))S`$ for $`R=O(U)`$. When $`g=o(S)`$ this needs $`R\ge r-o(U)`$. This counts a specific means of decoding the preparation. An unbounded program can use a short description and regenerate everything.

## From a length-only generator to an output at each arity

Suppose a fixed deterministic procedure on the length parameter supplies such a systematic parent and allows extraction of its check string at zero, jointly in $`NS^{O(1)}`$ time for every sufficiently large $n$. This includes a blank-start algorithm which materializes the affine seed on the zero body before either tag in that time, provided its format permits the extraction. A procedure requiring hidden length advice does not meet the premise.

Given $`1^B`$ where $`B=2^d`$, choose the least $n$ with $`U\ge(21/5)B`$. Successive values of $U$ have ratio $`2^\mu+o(1)`$. Hence eventually

```math
(21/5)B\le U\lt 5B,\qquad B\le r,\qquad d=L+O(\log L),\qquad N=B^{O_\mu(1)}.
```

Use integer comparisons for the rational exponent as in the [parameter computation](../tape2-layout/tags.md). Generate $z$ and output its first $B$ bits. By (2) this deterministic construction takes polynomial time in the output length and gives for **every sufficiently large** $d$ a truth table with

```math
s(y)\ge (1-o(1))\,2^d/d .
```

The deficit here is $`O(1/\sqrt d+\log d/d)`$ in relative terms. This approaches the leading constant of packed lookup. The conclusion also applies to a longer computation bounded by any polynomial in $N$. It is a necessary consequence, with no claim that such a generator exists or is impossible. It uses the isolation against **all** of $C$. A test demanding exclusions only within a hidden subset may have no accessible offset.

## What survives for an arbitrary fast machine

Suppose one fixed deterministic exact machine from blank takes at most $`NS^{O(1)}`$ steps through halt on all unequal pairs of some square at each sufficiently large length, with $`\log K\ge (1/2-o(1))U`$ for its size $K$. Only that bound on the zero body is needed. There is no assumption that one can locate any member of the square. Fix any rational $`1\lt\lambda\lt (3/2)2^{-\mu}`$. There is a polynomial-time predicate on truth tables of length $`B=2^d`$ with the following simultaneous guarantees at all sufficiently large arities.

* It accepts at least $`2^{(1-1/(2\lambda)-o(1))B}`$ different tables.
* Every accepted table has circuit size at least $`(2^{-\mu}/\lambda-o(1))B/d`$.

Choose the **largest** $n$ with $`\lambda U\le B`$. Thus $`\lambda U\le B\lt(\lambda 2^\mu+o(1))U\lt 2m`$, so $`t=2m-B`$ is positive and $`t\le(1/2-\epsilon)U`$ for a fixed $`\epsilon\gt0`$. Parse the table as $`PXY`$ with $`|P|=t`$ and $`|X|=|Y|=m-t`$. Feed the machine

```math
0^{N-2m}(PX)(PY).
```

Accept just when $`X\ne Y`$ and it returns NO by a fixed clock $`NS^c`$ dominating the assumed time for large lengths. The clock permits arbitrary fallback on other inputs. Generating the word and simulating the clock takes polynomial time in $B$. Invalid small lengths can return false.

If the given table had a circuit using at most $`S-O(n)`$ gates with sufficient constant reserve, the displayed word would be YES. Route its addresses to zero or to one call to that circuit with a translated address. Only comparisons, subtraction and selection on a constant number of intervals are needed. Exactness even off the square therefore gives $`s(PXY)\gt S-O(n)`$ upon acceptance, yielding the stated bound since $`d=L+O(\log L)`$.

Conversely $`K\ge 2^{t+1}`$ eventually. The [ordered collision bound](Pairs.lean) gives at least $`K^2/2^{t+1}`$ unequal pairs sharing $P$. Every one is accepted, and its two tags can be recovered from the compressed table, preserving multiplicity one. The log count is at least

```math
2\log K-t-1\ge B-U/2-o(U)\ge (1-1/(2\lambda)-o(1))B .
```

The known lower estimate for the fraction accepted is exponentially small. The predicate uses neither a precomputed list of good tags nor a mechanism for finding an accepted table. This is why the preceding generation consequence requires an additional hypothesis.

[extract.py](extract.py) checks both arity changes by integer roots for 12 parameter choices and the injection and counts for 104,208 small family and prefix choices. The asymptotics and simulations are hand deductions. The [hard-table search formulation in Korten](https://ieee-focs.org/FOCS-2021-Papers/pdfs/FOCS2021-5stbVHiOp5jRHWlSl41FkR/205500a443/205500a443.pdf#page=5) and [Williams on constructivity and largeness](https://people.csail.mit.edu/rrw/natural-journal.pdf#page=2) are comparisons for the two conclusions. No equivalence or class consequence is used.
