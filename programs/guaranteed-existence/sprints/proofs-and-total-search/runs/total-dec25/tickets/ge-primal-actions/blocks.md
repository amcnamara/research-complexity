# The two actions have different degree profiles

Use the [pointwise model](single.md). Denote a degree cap by $D$, the common denominator of a rational proof by $L$, mass by $M$ and support by $J$. Count every fixed cell, including the violation itself. All constructions below have integer coefficients. The upper bounds use the within-row violation unless otherwise indicated.

**Candidate conclusions.** For $`n\lt m\le2n`$ the row action forces quadratic degree on every invariant integer list. The hole action admits degree exactly $`2n`$ with mass at most $`(3n+8)n!`$. Moreover, over $`2n\le D\le mn`$, the four separate optima under the hole action satisfy

```math
\log J_{\mathbb R},\quad \log J_{\mathbb Z},\quad
\log M_{\mathbb R},\quad \log M_{\mathbb Z}
\quad\text{each equal}\quad n\log(n^2/D)+O(n). \qquad (8)
```

Use natural logarithms. The support minima can even permit noninvariant weights on closed supports. The mass lower bound holds without symmetry. The error in (8) makes the mass estimate uninformative near quadratic degree. There the [unrestricted support bound](arbitrary.md) and [single-action upper](single.md) give exponential integer cost at unrestricted degree. Real mass can be polynomial there.

## Row symmetry forces many empty rows in one term

Take any prime power $`k=p^e`$ with $`m-n\le k\le m`$, $`e\ge1`$, $`p\nmid L`$. Make $k$ rows empty and put the other rows into distinct holes with one mark each. A cyclic permutation of the empty rows fixes the input. The active merged columns split into rotation orbits. After multiplying their coefficients by $L$, all nontrivial orbits contribute multiples of $p$ and the sum is $L$. Thus an active column must be fixed. The only active violations are empty rows, so this column specifies **all** $k$ empty rows. Consequently

```math
D\ge kn,\qquad J\ge\binom m k .
```

For the orbit count no other row can be specified empty on that input. This works even without functionality. For integers take the largest power of two at most $m$. It exceeds $`m/2`$, so the surplus fits. If $m$ is a prime power the entire board degree $`mn`$ is compulsory. The argument needs coefficient invariance after merging. Averaging real proofs under rows always preserves the degree and cannot increase mass.

## A separate degree price for closed support

Consider the [completion test](support.md) at the empty restriction. The witness contains an empty row and a matching on $n$ other rows and all $n$ holes, using fixed cells of either sign. Permute just these $n$ rows, or just these $n$ holes. If the multiplicities of their patterns are $`t_1,\ldots,t_s`$, each slice in class $j$ has at least $`t_j`$ fixed cells off the empty row. Indeed the matching selects different opposite positions on those slices, and the fixed patterns are identical within the class. Hence

```math
\sum_j t_j^2\le D-n,\qquad
\prod_j t_j!\le\prod_j t_j^{t_j}
\le\left(\frac{D-n}{n}\right)^n .
```

The last inequality is arithmetic-geometric mean on the $n$ slice sizes, with repetitions. The orbit of this single empty-row term forces

```math
J\ge\frac{n!}{\prod_j t_j!}\ge n!\left(\frac{n}{D-n}\right)^n . \qquad (9)
```

This holds under **either** closure, over arbitrary reals. Separately [the surplus degree argument, (1)–(2)](../ge-surplus-degree/width.md) at `630d0afc5f1a1e5fd9e7af1756c500c24d6f0719` gives the same lower bound for mass without any symmetry, and rules out $`D\lt2n`$. Both arguments apply if just the empty-row terms have that cap. Formula (9) at a fixed linear cap gives factorial support without an assumption on peak. The unrestricted support bound in [arbitrary.md](arbitrary.md) alone gives exponential order.

## Minimum degree with hole symmetry

Use the first $`n+1`$ named rows. A continuing term $P$ matches the preceding $`\ell`$ rows to $`\ell`$ distinct holes by fixing the respective marks. It imposes no other tests. Write $A$ for those used holes and $F$ for the $`f=n-\ell`$ free ones. On the next row $i$ use

```math
1=E(i,A\cup F)+\sum_{j\in F}x_{ij}
   -R(i,F)+E(i,F)H(i,A),
\qquad
R(i,F)=\sum_{j\in F}x_{ij}-1+E(i,F) . \qquad (10)
```

Here $E$ indicates all zeros in the rectangle, and $`H=1-E`$. Multiply (10) by $P$. Continue only on the individual free marks in the sum. The empty-row term is legal. Expand $R$ by the positive subsets of $F$ of size at least two, each with sign $`(-1)^{|S|}`$, using functionality. For the last summand decompose $`H(i,A)`$ by the first mark in the order of the **previous rows** matched to $A$. For each choice exclude the earlier holes of $A$ and require this mark. It collides with its matched predecessor. This order is carried along by any hole permutation. All terms fix at most $`\ell+n\le2n`$ cells and the procedure terminates when $F$ is empty.

There are $`n!/f!`$ prefixes with $f$ free holes. The unmerged unit cost is at most

```math
n!\sum_{f=0}^n\frac{1+(2^f-1-f)+(n-f)}{f!}
\le (e^2+en)n!\le(8+3n)n!.
```

This improves the $`O(n^2 n!)`$ endpoint in the [grouped-hole proof](../ge-surplus-degree/groups.md) at `862fa2450a5757a409f13fe3e07500c0e1ce6c72`. Charging only free-hole excess matters for symmetry. Charging first hits in a globally fixed hole order could break it.

## All intermediate caps by grouping the rows

Let $`1\le b\le n`$. Partition the first $n$ named rows into $`g=\lceil n/b\rceil`$ ordered blocks, all of size $b$ except possibly the last, and append one singleton block. The cost will be at most $`g^n 2^{O(n)}`$ with degree at most $`2bn`$. The [earlier grouped proof](../ge-surplus-degree/groups.md) uses named groups of holes. Here the groups of rows are fixed, and every hole is interchangeable.

For a block $A$ of size $r$ and a set $S$ of holes write $`Y(A,S)=\prod_{j\in S}H(A,j)`$. At this block branch on

```math
1=\sum_{|T|=r}Y(A,T)
 +\sum_{S\subseteq[n]}
     \left(1-\binom{|S|}r\right)
     E(A,[n]\setminus S)\,Y(A,S) . \qquad (11)
```

Indeed the first sum counts the $r$-subsets of the hit holes, and in the second sum only their exact full set survives the tests. The correction vanishes at $`|S|=r`$.

* For $`|S|\lt r`$ insert the full hole-symmetric identity from [single.md](single.md) on $`A\times S`$. The guard extends every local empty row to a global empty row. Retain and expand all factors of $`Y(A,S)`$. This also works at zero holes.
* For $`|S|\gt r`$, on the **transpose** use the row-symmetric collision expansion (1) of the same note. Its product of row hits is exactly $`Y(A,S)`$. Its collisions are within-row violations back in the original board. The action on these transposed rows is exactly the required symmetry on $S$.

Both are terminal corrections. Their combined mass per prefix before multiplying out the prefix is $`2^{O(n)}`$. This includes the sum over $S$, all hits and the magnitude of the integer factor in (11).

Continue on a term of the first sum when $T$ is disjoint from the sets previously chosen. Prefixes are products of the $Y$ factors on these successive disjoint hole sets. If $T$ overlaps earlier choices, take the first earlier block $B$ it meets, and let $W$ be the whole nonempty intersection with that block's chosen holes. Use [the mixed-hole construction (3)](single.md) on the factors $`Y(A,W)Y(B,W)`$ to produce collision terms. Expand the remaining hits directly. This is terminal and uses no choice among holes of $W$. The final singleton cannot continue because the first $n$ rows then already use all holes. Every operation commutes with hole permutations.

Before a correction, the prefix fixes at most $`bn`$ cells after expansion since at most $n$ different holes have been chosen, each tested in at most $b$ rows. The correction uses at most $`rn\le bn`$ further cells. On an overlap branch all factors including the mixed expansion lie in the rectangles of at most $`n+1`$ chosen hole occurrences, each of height at most $b$. Thus $`2bn`$ is a valid cap.

At any depth every continuing prefix extends to a partition of the holes among the first $g$ blocks with their prescribed sizes. Distinct prefixes at that depth have disjoint extensions. This gives at most $`g^n`$ prefixes there. At a prefix, at most $`2^n`$ choices of $T$, the mixed expansion, each prefix expansion and all corrections cost in total $`2^{O(n)}`$. This proves the price including all unit copies. Merging cannot increase it, so an individual coefficient takes $`O(n\log(n+1))`$ bits. Expansion with dense masks and sorting takes $`g^n 2^{O(n)}`$ bit operations. No auxiliary variables are used.

For (8) take $`b=\lfloor D/(2n)\rfloor`$, which lies between one and $n$ since $`D\le mn\le2n^2`$. Then $`b\ge D/(4n)`$ and $`g\le 8n^2/D`$. Use (9), its mass counterpart and $`n!\ge(n/e)^n`$ for the other direction. The leading estimate is informative when $`D=o(n^2)`$. The column completion lower bound and the constructions address different coefficient domains, so no conversion preserving a given support is asserted.

## Checks

[Prefix.lean](Prefix.lean) checks the scalar and prefix identities of (10), the ordered hit recursion and the exact-set count in (11). The orbit arguments, legality, symmetry and total price remain hand proofs.

[endpoint.py](endpoint.py) and [blocks.py](blocks.py) use expansions into the multilinear basis on the full $`(n+1)\times n`$ board for $`n\le4`$, and check all adjacent hole swaps, both signs and every source. Extra rows are ignored. The endpoint also checks costs and swaps at five and six holes and the cost formula through 100 holes. At four holes (10) has 300 terms of unit magnitude. The block procedure gives the following counts after merging at four holes. Its one-row version pays for the full excess correction in (11).

| Block size | Degree | Support | Mass | Peak |
|---|---|---|---|---|
| 1 | 8 | 4,444 | 12,502 | 72 |
| 2 | 12 | 2,420 | 8,413 | 42 |
| 3 | 14 | 1,410 | 2,982 | 29 |
| 4 | 20 | 2,277 | 3,059 | 31 |

The inequality for the factorial product in (9) was checked on all 28,628 integer partitions of positive sizes through 30.
