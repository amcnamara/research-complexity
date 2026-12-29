# A single list for truth conditions with unrestricted names

Use [the print domain and row price](blocks.md). Fix $`0\lt\epsilon\lt1`$. Let $E$ be any set of bad promised dimension-$`m`$ prints with

```math
|E|/B_m\le 2^{-\gamma m-m^\epsilon}.
```

Write $`E_X=\{R\in\mathcal D_k:X\otimes R\in E\}`$ for the fibre at a particular promised core $X$. The slice $`\mathcal D_k`$ consists of valid loop backgrounds with ternary rows and three designated successor functions zero. On this slice all $`D=7(2k-3)`$ remaining noninitial truth entries are available for tests in their **printed order**. Write $`z(R)`$ for this vector. No names are fixed in defining the slice.

## Structural hypothesis

Fix a positive integer $w$ independent of length and an integer upper bound $`1\le M\le m^a`$ for a fixed nonnegative integer $a$. The following is required at each core in the transfer.

1. There are at most $M$ sets $`T_i\subseteq\mathbb F_2^D`$. Each is the intersection of any number of conditions. A condition is any Boolean predicate of at most $w$ affine linear forms over the binary field. It may inspect arbitrarily many truth slots through those forms.
2. For each $`R\in E_X`$ there are an index $i$ and at most $s$ complete background row records of $R$ such that $`z(R)\in T_i`$, and **every** $`R'\in\mathcal D_k`$ matching these records with $`z(R')\in T_i`$ belongs to $`E_X`$.

The sets may vary with the entire core. The records can vary even within the same set. The second condition is an implication **into** the errors. Mere coverage by large sets would be vacuous. The proof only needs the certificates at bad members of the printed family, although they must force errors throughout the indicated part of the larger slice. Global errors outside these fibres can be arbitrary.

A sufficient representation is a union of $M$ such truth conditions $`T_i`$, each optionally conjoined with a disjunction of tests inspecting at most $s$ records apiece. The numbers of terms, row counts and parity inputs per predicate are syntactically checkable. This does not assume a way to extract a representation from a general computation.

* With $s=0,w=1$, any union of at most $M$ affine subspaces qualifies. In particular a term may prescribe truth values on any number of rows, including every row, **with all names unrestricted**. There is no minimum number of rows or independent equations.
* With $s=0,w=7$, each term can allow any subset of whole truth tables separately in each row. The initial bit is already zero. Terms may also use tests joining rows.
* With $`T_1`$ the whole truth space one recovers ordinary small positive certificates. If a membership condition on the full print also refers to core slots, substitute the actual core before testing this hypothesis.

## Quantitative statement

Put $`1\le n\le m/2`$, $`k=m-n`$ and $`0\le s\le k/10`$. For sufficiently large $m$ assume

```math
H_m(n,s)\le m^\epsilon-C_{a,w}\log_2 m, \qquad (1)
```

where $`C_{a,w}`$ is a sufficiently large constant. The [completion bound](blocks.md) makes this effective with any fixed fractional slack in the leading price $`(6n+3s)\log_2 m`$. For example $`n=s=\lfloor m^\epsilon/(12\log_2 m)\rfloor`$ works. Set

```math
\begin{aligned}
h&=\lceil\log_2(8M)\rceil,\\[0pt]
L&=h\quad (w=1),\qquad L=2^w h\quad (w\ge2),\\[0pt]
t&=\lceil\log_2(8MDw^L)\rceil,\qquad q=2^t,\qquad J=q^2.
\end{aligned}
```

**Conclusion.** The same deterministic list of $J$ distinct printed backgrounds works for every such fibre, with at most $J/4$ bad products per core. The list depends only on $`m,n,M,w`$. No representation, label or randomness is supplied. The set of good indices may depend on the core.

## Generating distinct products

Use a binary basis of the field of size $q$. Enumerate all $`(x,y)\in\mathbb F_q^2`$. In the $D$ available slots place

```math
z_j=\langle \mathrm{bin}(x^j),\mathrm{bin}(y)\rangle\bmod 2,\qquad 0\le j\lt D ,
\qquad x^0=1 .
```

All three successor anchor tables and all initial entries are zero. Every row uses a permutation of the three anchors as its ordered names. Use the $2k$ base-six digits of the seed index from $0$ through $J-1$, least significant first with leading zeros, to select these permutations in lexicographic order. Since $`J\le6^{2k}`$ eventually, all prints are distinct even if the truth vectors repeat. Every such choice has $`P(S(v))=0`$ identically, so the products preserve every label. The seed digits in the names are charged as ordinary records. Their purpose is to distinguish prints. They are never used as truth slots.

This is [Alon, Goldreich, Håstad and Peralta, Section 5, Construction 3 and Proposition 3](https://johanhastad.se/almostindep.pdf#page=10) applied to the truth entries. Here is the elementary bound used below. Every nonempty parity selects a nonzero polynomial $`\sum_{j\in I}x^j`$ of degree at most $D-1$. For a nonroot the parity sign sums to zero over $y$ by flipping a bit paired to a one. There are at most $D-1$ roots. Hence the absolute average sign, even with a constant bit added, is at most

```math
\beta=(D-1)/q \le 1/(8Mw^L).
```

For any affine subspace $F$ of codimension $r$ the fraction of seeds in it is at most $`2^{-r}+\beta`$. Indeed average the signs of all combinations of $r$ independent defining equations after subtracting their right sides. At a failed point, flipping the coefficient of a violated equation cancels the sum. On $F$ all signs are one. The empty combination contributes $`2^{-r}`$ to the overall average, and every nonempty combination has nonzero linear part. [Characters.lean](Characters.lean) checks the two cancellations and count from the root and flipping hypotheses.

## Excluding certificates of low codimension

Fix a core and a set $`T_i`$. Call a sample targeted here if it is bad with a certificate using this $`T_i`$. There is no need to know which certificates exist. If its truth vector lies in **any** affine subspace of codimension at most $wL$ contained in $`T_i`$, the same records and the equations of that subspace force badness. The completion count gives a global error fraction at least

```math
2^{-\gamma m-H_m(n,s)-O(wL+\log m)}.
```

Since $`wL=O_{a,w}(\log m)`$, (1) contradicts the budget on taking a sufficiently large constant. Hence no targeted sample lies in any such subspace. In particular an affine term of small rank cannot target a sample. This uses the whole promised-print measure even if the core itself is extremely rare.

## Decomposing overlapping predicates

Start at the whole binary space and continue for $L$ steps. A live node is an affine subspace $F$. Discard it if disjoint from $`T_i`$. Also discard it if contained in $`T_i`$, since by step $j$ its codimension is at most $wj$, so the preceding argument applies. For every other node proceed as follows.

1. Choose a point of $F$ failing one of the predicates and a predicate it fails. Fix the values at that point of the at most $w$ forms of this predicate. The resulting affine part of $F$ is forbidden. It has relative codimension $`d\le w`$ and occupies at least $`2^{-w}`$ of $F$. The mixed case forces $`d\ge1`$.
2. On $F$ use $d$ independent equations for that part. Keep one child for each possible first equation on which a point disagrees, imposing agreement on earlier equations and the opposite value on this one. These disjoint affine children cover the complement in $F$. There are at most $w$ children and their total mass is at most $`(1-2^{-w})`$ times that of $F$.

After $L$ steps all targeted hits still lie in the remaining at most $`w^L`$ subspaces, whose **uniform binary** mass totals at most $`(1-2^{-w})^L\le 1/(8M)`$. For $w=1$ use $`2^{-h}`$, and otherwise $`(1-2^{-w})^{2^w}\le e^{-1}\lt1/2`$. No independence of the predicates is used. This partition is only for counting. It never has to be found by the printer.

Summing the affine estimate over these children shows that at most $`1/(8M)+w^L\beta\le1/(4M)`$ of the list can be targeted by this term. Summing over the $M$ possible terms gives the conclusion. [Cover.lean](Cover.lean) checks the mass recurrence and final bound, with the partition hypotheses supplied. The argument uses a union bound on **targeted** errors and makes no general approximation claim for the probability of a union of overlapping sets.

For example the three predicates $`z_0\lor z_i`$ for $`1\le i\le3`$ have joint uniform probability $9/16$, exceeding $`(3/4)^3`$. The common accepting half with $`z_0=1`$ is ruled out for targeted samples by the small-certificate count. [splits.py](splits.py) checks this case and the partition on finite intersections. [sampling.py](sampling.py) checks a complete field sample and distinct encodings at selected indices.
