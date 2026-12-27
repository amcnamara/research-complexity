# Spending one factor of two on the whole word

**MINIMALITY · [decoder](../../../../../../OBLIGATIONS.md) · candidate.** In the unrestricted binary problem, for positive integers $t,h$ and nonnegative integers $p$,

```math
0\le Q-K\le 16+\frac Kt+\frac{32K^3}{h^2}. \qquad (1)
```

In particular $t\ge K$, $h\ge K^{3/2}$ give an absolute constant, even for arbitrary remainders. The rounding term of the simple block comparison can grow like $\sqrt K$ at that alphabet scale. The construction also gives a more precise test using an integer count of symbols.

Use the [parent model](../sb-array/square.md#costs-and-the-box-formulation) at revision `d90cc64144c4ea9a51d0bd438ac9a0e28eda116b` with one bit per entry. The supplier sees a word of length $t$ over $h$ symbols and chooses one of $M=2^p$ labels before learning the requested axis. The observer gets the label, axis and arbitrary binary table of length $h$. The reader has only the report, axis and actual symbol on it. All maps are public, deterministic and exact, with free local work and fixed binary lengths.

A supplier cell lies in the product of its projections. Conversely choose the first box containing a word. Thus $K$ is the minimum maximum side size of a cover by at most $M$ boxes. For each axis, every report gives one binary row of possible reader answers. On every side the rows must realize all patterns. This suffices by sending the number of a matching row. The least common report length $Q$ optimizes the cover independently. In particular $Q\ge K$ and $M K^t\ge h^t$.

## A family of ternary components

Write $a_j=(3/2)^j$. A component of depth $j$ has symbols carrying tags $`x\in\{0,1,2\}^j`$, with copies treated as distinct indices. For a center $y$ of the same length take the side of all symbols differing from it in every place. Depth zero has one side containing the entire component.

Use the following external ingredient. In $D$ ternary places there is a set of at most $2(3/2)^D$ centers such that every ternary word differs in every place from some center. This follows from [Barnes and Jaffe, *Cubes in the Torus*, v1, Lemma 4.3 with Lemmas 4.1 and 4.2](https://arxiv.org/pdf/2608.16883v1#page=3) for positive even $D$. For odd $D$ fix a symbol in one extra place occurring least often in the sides of an even-dimensional cover. At most two thirds of the centers survive, and deleting that place gives the claimed bound. Depth zero needs only one center. This uses the upper bound alone, including small dimensions.

Split the symbol alphabet into disjoint components, possibly with repeated depths. Write $R$ for the sum of $a_j$ over the components. For each ordered choice of one component in each of the $t$ axes concatenate the tags into a word of length $D$, the sum of the chosen depths. Apply the external ingredient **once**. Split each center back up and take the product of the corresponding sides. This covers the whole chosen product of components, including all copies of any tag. Summing over the choices costs at most

```math
2\sum_{(j_1,\ldots,j_t)} a_{j_1}\cdots a_{j_t}=2R^t
```

labels, where the sum counts component choices with multiplicity. Each reader index already determines its component. A common $W$-bit row number can select a different answer word in each component, using only its publicly specified array. Every side in a single axis lies in one component, so the observer needs to match only that component.

## Fitting integers and one array into each component

For integer $w\ge0$ first allow signed counts. Define $U_0(w)=w$ on the empty tag. For a suffix $x$ and $v=\lfloor w/2\rfloor$ put

```math
U_{j+1}(w)(0,x)=U_j(w)(x)-U_j(v)(x),\qquad
U_{j+1}(w)(1,x)=U_{j+1}(w)(2,x)=U_j(v)(x).
```

Write $N_j(w)$ for the sum of these counts. Three facts give the required balance.

1. Every side sum is at most $w$. A center beginning with zero doubles a side sum at $v$. Each other first symbol gives the side sum at $w$ in the preceding depth.
2. At each tag, $`3|2^j U_j(w)(x)-w|\le4^j-1`$. At a zero prefix the new error inside the absolute value is twice the difference of the two previous errors plus $w-2v$. At the other prefixes it is twice the error at $v$ minus $w-2v$. This proves the bound by induction from zero. Thus $3w+1\ge4^j$ ensures genuine nonnegative integers.
3. The total satisfies $N_{j+1}(w)=N_j(w)+N_j(v)$. Consequently

```math
N_j(w)\ge a_j(w+1)-2^j . \qquad (2)
```

Indeed the induction uses $v+1\ge(w+1)/2$ and equality at depth zero.

Choose $w=W-2j$ when nonnegative and satisfying the second test. For $j\gt0$ give each distinct symbol an independent uniform column of height $W$ over the binary field. On any given side of size $s\le w$, the probability that some nonempty sum of columns vanishes is at most $(2^s-1)2^{-W}$. Across at most $3^j$ sides the total is below one since $3^j 2^{-2j}\lt1$. Fix a successful matrix. Taking the inner products of a report with its columns realizes every restriction by full rank. At depth zero use the identity. All component matrices use the same $W$ input bits. Randomness only proves existence.

**Direct test.** Take any multiset of depths with $2R^t\le M$. If all the above nonnegativity tests pass and $\sum_j N_j(W-2j)\ge h$ with multiplicity, then $Q\le W$. Delete surplus symbols throughout the construction. The matrices concatenate to a single binary matrix, with no component selector or supplier label in the report.

## Choosing depths for every alphabet size

Write $k=K$, $\alpha=h/k$ and $\beta=\alpha/2^{1/t}$. If $\beta\lt1$, reporting all $h$ bits gives $Q-k\le k/t$ since $(1+1/t)^t\ge2$. Otherwise choose $n=2^d$ to be the largest power of two at most $\min(\beta,\sqrt k)$. Put $m=\lfloor n\beta\rfloor$ and $R=m/n$. Thus $n\le R\le\beta$ and $2R^t\le\alpha^t\le M$.

Represent $R$ by any number of depth-zero components and at most one each of depths $1,\ldots,d$. Indeed, for $j=d,\ldots,1$, subtract $3^j 2^{d-j}$ from the remaining numerator if its quotient by $2^{d-j}$ is odd. The result is divisible by the next power of two. The total possible subtraction is at most $n^2\le m$ since

```math
\sum_{j=1}^d a_j=3((3/2)^d-1)\le 2^d .
```

Check $d=0,1,2,3$ directly, then use $3(3/4)^d\le1$ for $d\ge4$. Pay the remainder in multiples of $n$.

Take $W=\lceil h/R\rceil+7$. Then $W\ge k+7\ge 4^d+7$, so $w=W-2j$ passes both tests for all $j\le d$. By (2) the loss in total symbol count relative to $WR$ is at most

```math
\sum_{j=1}^d\big((2j-1)a_j+2^j\big)
=(6d-15)(3/2)^d+15+2^{d+1}-2\le7n.
```

For the last inequality divide by $2^d$ and check $d=0,\ldots,6$. From $d=6$ onward both $(6d-15)(3/4)^d$ and $13/2^d$ decrease. As $R\ge n$, this leaves at least $h$ symbols. Applying the direct test gives

```math
Q-k \le 8+\frac{k}{t}+\frac{2k}{n^2}.
```

Here $h/\beta\le k(1+1/t)$ and $h/R-h/\beta=(h/\beta)(\beta-R)/R\le2k/n^2$. Since $n\gt\min(\beta,\sqrt k)/2$ and $\beta\ge\alpha/2$, this proves (1). No simultaneous optimum of the two costs was assumed.

## Finite control and verification

Take $h=9,t=4,p=6$. Use one component of depth two with one copy of every tag. Each side has size four. Tensor the three distinct nonzero binary columns of height two with themselves. Every allowed pair of columns in a factor is a basis, so every product side gets a basis of height four. The [replay](lift.py) supplies an explicit 51-center version of the Barnes–Jaffe graph construction. It checks all 6561 words, all nine side restrictions and all 16 reports. Width three would require at least 81 labels by volume. Disjoint blocks of width four also need 81. Thus $K=Q=4$ with 64 labels available.

[Rounding.lean](Rounding.lean) checks the signed recursion, width, pointwise bound, nonnegativity and (2), with recursive sums over the three branches or the two allowed ones. It does not certify the ternary covering ingredient, matrix argument or budget selection. [lift.py](lift.py) checks 81 rounding cases through depth five and every numerator residue at depths zero through fifteen, 65535 in total. These finite tests are separate from the uniform hand proof. Priority and independent review are open.
