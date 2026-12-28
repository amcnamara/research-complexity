# A loss even after summing every union

**Candidate theorem.** For every $d\ge7$ there is a feasible spanning prefix without coloops and a fixed frequency $W$ at the last row for which the sum of [the union contributions](family.md#contributions-and-realizability) over **all** unions is strictly negative. Consequently no exhaustive partition of those terms into families of nonnegative sum can work for all omission counts.

This includes the interpretation where only the exact three-coset families from [the parent](../sb-finite-counts/six.md) are grouped, leaving the other unions as singletons or combining them into a remainder. Those triples have zero contribution here. I also calculate a specific negative sum for the extension with more independent cosets.

## A single list of positions

Write $s=d-2\ge5$. In a binary label space with basis $x,z_1,\ldots,z_s$, take two positions of label $x$ and, for each $i$, three positions of each label $z_i,z_i+x$. Use the two copies of $x$ as $W$. There are $6s+2$ prefix rows and one final uniform row. Thus

```math
N=6s+3,\qquad K=5s+1,\qquad N-K=d .
```

For a concrete matrix $X$, take the first $x$ and the first $z_i$ in each class as pivot positions of the label matrix. Each nonpivot gives one column of $X$ with a one at that nonpivot and on the pivot positions expressing its label, zero elsewhere. These columns are independent by their nonpivot entries and span the kernel. Use the second $x$ first among the nonpivots, so the first column is supported exactly on $W$. The nonpivot rows are a row basis. No coordinate vector is in the image of $X$ since no label is zero. In particular no coloop is present. A minimum-count center can hear that row basis, and the prefix occurs with positive probability under the original uniform law. The two counts compared are $K$ and $K+1$.

## A named negative family

Take $e=z_1$. In row B of [the family formula](family.md#which-families-are-being-compared) fix two of the three positions labeled $e$ and one of the three labeled $e+x$. There are $q=s-1$ other independent cosets modulo $\langle x,e\rangle$. Use them all and sum over every choice of one or two positions per coset. At $d=q+3$ the cost per coset in (3) there is $2(5/6)+1/2=13/6$. Hence that particular family of $`21^{s-1}`$ unions gives

```math
36^{s-1}\left(8-\frac{13}{6}(s-1)\right)\lt0. \qquad (1)
```

At seven omissions this is $-1119744$ over 194481 distinct unions, on one fixed prefix with $N=33,K=26$. Summing over the various possible plane positions cannot remove the sign. For each of the $s$ possible planes there are 18 mixed triples as above and two pure triples of row A with contribution $`3\cdot36^{s-1}(2-(s-1)/2)`$ each. Choosing a different majority label within the plane preserves the two balanced colors outside it. A family with fewer cosets contributes zero by rank. Thus the combined sum over the named families is $`s(198-42s)36^{s-1}`$.

## Full cross difference by counting subsets

This calculation is independent of the family decomposition. Let $P_j$ count the $j$-subsets of prefix positions containing $W$ and having label nullity one. Write $I_j$ and $J_j$ for the numbers of prefix subsets of size $j$ and nullity zero and one respectively. Put

```math
Q_j=2I_{j-1}+2I_j+J_j .
```

This is twice the expected number of successful masks omitting $j$ positions, since only the last row remains random. For a fixed subset of nullity one the remaining rank test excludes a hyperplane. Its nonconstant character is the unique nonzero relation supported on that subset. Thus the normalized magnitude at our frequency is $P_j/Q_j$. Equivalently these definitions just sum $A_j/2$ and $B_j$ in [the two scaled tables](family.md#contributions-and-realizability). Distributing the products gives

```math
\sum_U G_d(U)=2(P_d Q_{d-1}-P_{d-1}Q_d). \qquad (2)
```

To contain $W$ with only one relation, take at most one position from each class modulo $x$. Thus $P_d=6^s$ and $`P_{d-1}=s6^{s-1}`$.

To compute $Q$, fix the set of $t$ represented nonzero classes modulo $x$. Their rank after quotienting is $t$. Before quotienting the rank increases by one exactly when a copy of $x$ is present or some represented class contains both colors. Normalize the counts for this fixed support by $6^t$, the number of ways to pick just one representative of each class.

| Size | Nullity zero | Nullity one |
|---|---|---|
| $t$ | $1$ | $0$ |
| $t+1$ | $2+3t/2$ | $t$ |
| $t+2$ | $0$ | $1+8t+(21/4)\binom t2$ |

For one extra position, either choose a copy of $x$ or double a class. Its nine mixed pairs and six same-color pairs contribute $9/6$ and $6/6$ respectively. For two extras, the condition for nullity one is that rank increased. There is one way to take both copies of $x$. One copy and a doubled class give $2\cdot15/6=5$ per class. A mixed triple gives $18/6=3$ per class. Two doubled classes with at least one mixed pair give $(15^2-6^2)/36=21/4$ per pair of classes. Higher sizes have nullity at least two.

Write $H(t)=5+11t+(21/4)\binom t2$. With $d=s+2$, the top count requires all classes. For the preceding count one class can be absent. The table gives

```math
Q_d=6^s H(s),\qquad Q_{d-1}=6^s(6+4s)+s6^{s-1} H(s-1).
```

Substituting in (2) and dividing by $2\cdot36^s$ yields

```math
6+4s-\frac{s}{6}\left(11+\frac{21}{4}(s-1)\right)
=-\frac23-\frac{(s-5)(21s+32)}{24}. \qquad (3)
```

The right side is strictly negative for $s\ge5$. At $s=5$ the four counts are

```math
(P_7,Q_7)=(7776,874800),\qquad
(P_6,Q_6)=(6480,723816).
```

The sum in (2) is $-80621568$. In particular the negative family is accompanied by a genuine failure of the normalized coefficient comparison on the same matrix. Even if a regrouping used all the remaining terms as compensation it could not make every family nonnegative. At $s=5$ the terms outside the named families contribute $20155392$.

## Direct rank replay

[prefix.cpp](prefix.cpp) uses the explicit prefix construction above with varying class populations. It enumerates omitted subsets, eliminating the **retained rows of the original prefix** to measure rank deficiency. It stops a branch at deficiency greater than one since there is only one fresh row. It calculates both products in (2) and separately forms the ordered pairs of subsets for one family, testing their union by position. It uses no sign formula, symmetry between cosets or grouping by pair difference.

| $N,K,d$ | Class sizes by color | Positive term for one family | Subtracted term | Family sum | Sum over all unions |
|---|---|---|---|---|---|
| $12,6,6$ | $(3,0)$ then three $(1,1)$ | 2112 | 2016 | 96 | 4992 |
| $14,7,7$ | $(3,0)$ then four $(1,1)$ | 12288 | 12288 | 0 | 14592 |
| $16,8,8$ | $(3,0)$ then five $(1,1)$ | 67584 | 69120 | $-1536$ | 32256 |
| $23,16,7$ | $(2,1)$ then three $(2,2)$ and one $(3,2)$ | 4732928 | 4741120 | $-8192$ | 2279424 |
| $19,10,9$ | $(4,0)$ then six $(1,1)$ | 356352 | 368640 | $-12288$ | $-49152$ |
| $23,16,7$ | five $(2,2)$ | 3145728 | 3145728 | 0 | 2097152 |
| $33,26,7$ | five $(3,3)$ | 60466176 | 61585920 | $-1119744$ | $-80621568$ |

All rows have the same distinguished pair of positions of label $x$ and the same choice rule. The first listed class supplies the three fixed plane positions, two of its first color and one of the second if available, otherwise three of the first. Integers fit the signed 64-bit accumulators. Each tested prefix has at most 32 rows, masks omit at most nine positions, and $P_j\le\binom{32}9$, $Q_j\le2\binom{33}9$. The same products bound the sums restricted to one family.

The table also shows why a negative family alone need not predict the sign after summing other unions. Neither calculation is a comparison of the two probabilities in the question.
