# A symmetric test at the binary degree

Take a threshold on independent Boolean votes with $m=X+Y+1$ and $`X,Y\ge0`$,

```math
 T(v)=[|v|>X],\qquad |v|=\sum_{i=1}^m v_i.
```

We want the exact multilinear degree on the entire cube, with no restriction on how coefficients depend on the individual votes. The real degree is $m$. The degree over $`\mathbb F_2`$ is

```math
 J(X,Y)=1+\max\left\{x+y:0\le x\le X,\ 0\le y\le Y,\ \binom{x+y}{x}\text{ is odd}\right\}.
```

In particular an integer test, symmetric in all $m$ votes, can kill every real polynomial of degree below $J$ **exactly** and still have **odd** pairing with the threshold. The largest degree at which this is possible is precisely $J$, even if symmetry is dropped.

## Pascal rectangles

Call a cell $`(x,y)`$ live when its binomial coefficient above is odd. Every live cell of positive sum has a live predecessor one step toward an axis by Pascal's identity, or along the axis by the boundary values. Thus every diagonal of sums from zero through $`J-1`$ is represented, and no larger one is. This identifies $J$ as the classical Hopf–Stiefel function $`(X+1)\circ(Y+1)`$, the first diagonal missing the rectangle in odd entries. See [Eliahou and Kervaire, 2005, Sections 1 and 2.1](https://www.sciencedirect.com/science/article/pii/S072308690500006X). Equivalently it is the least exponent killing $`(u+v)^J`$ in $`\mathbb F_2[u,v]/(u^{X+1},v^{Y+1})`$. No novelty is claimed for this function.

A cell is live exactly when the binary digits of $x$ and $y$ never both equal one in the same place. Indeed $`(1+z)^s`$ modulo two is the product of $`1+z^{2^i}`$ over the one bits of $s$. The coefficient of $`z^x`$ is odd precisely when those bits contain all the one bits of $x$, leaving the others to form $`y=s-x`$. This is the binary case of Lucas's theorem.

We need two consequences of this count.

1. Suppose $Q$ is the least power of two at least $`n\ge1`$. In the square $`0\le x,y\lt n`$, the largest live sum is $`Q-1`$. Both numbers use only positions below $Q$ and have no shared one. The pair $`(n-1,Q-n)`$ attains the bound, since $`Q\lt2n`$ and their sum has every lower bit set.
2. For any rectangle, both $`\binom{J-1}{X}`$ and $`\binom{m}{J}`$ are odd. Here is an explicit way to locate $J$. If $X$ and $Y$ have no shared one bit, take $`J=m`$. Otherwise let $R$ be the power of two immediately above the highest shared one bit. Write $`X=aR+u`$ and $`Y=bR+v`$ with $`R/2\le u,v\lt R`$. Then $a$ and $b$ have disjoint one bits. A live sum is at most $`(a+b)R+R-1`$, since the parts below $R$ add without a carry. Equality is attained by $`x=X`$, $`y=bR+R-1-u\le Y`$, whose low bits complement those of $u$. Thus $`J=(a+b+1)R`$ and $`0\le m-J=u+v+1-R\lt R`$. The first claimed odd coefficient comes from the attaining pair, the second from the disjoint bits of $J$ and $`m-J`$.

## From one face to a symmetric signed test

For $`1\le i\le m`$, take any set $S$ of $i$ vote positions. Vary them independently and fix all other votes to zero. Write $`\mathbf1_A`$ for the word with ones exactly on $A$. Applying the alternating test gives

```math
 \sum_{A\subseteq S}(-1)^{i-|A|}T(\mathbf1_A)
 =\sum_{k=X+1}^{i}(-1)^{i-k}\binom{i}{k}
 =(-1)^{i-X-1}\binom{i-1}{X}
 \quad (i>X).
```

Pascal's identity telescopes the last sum. When $`i\le X`$ it is zero. A monomial has pairing one exactly when its set of variables is $S$, and zero otherwise. This proves the coefficient formula by multilinear expansion. Those coefficients also reconstruct the function by summing over all subsets of a word's support, since every proper subset cancels in the double sum.

Over the reals the coefficient at $`i=m`$ is nonzero. Over the binary field every odd coefficient at $`i>X`$ yields a live cell $`(X,i-1-X)`$ in the rectangle, so $`i\le J`$. At $`i=J`$ the first oddness assertion above gives a nonzero coefficient. This proves the degrees.

Now **sum**, without averaging, the integer alternating tests over every set $S$ of size $J$. The weight at a word of weight $`k\le J`$ is $`(-1)^{J-k}\binom{m-k}{J-k}`$, and words of larger weight get zero. Each summand kills degree below $J$. The pairing is

```math
 (-1)^{J-X-1}\binom{m}{J}\binom{J-1}{X},
```

which is odd by both assertions. Reducing the weights modulo two gives a binary obstruction. Conversely **any** integer weights killing all real degree at most $J$ must pair evenly, since the threshold has a binary representative of that degree. Lift its coefficients to integers and reduce the pairing modulo two. This is a sharp barrier for odd detection by integer weights. It makes no claim about real coefficient mass or about separating arbitrary completions of a partial promise.

For instance, majority on seven votes has top alternating coefficient of magnitude $`\binom{6}{3}=20`$. Reduction modulo two loses that witness. The four-position sum gives pairing $`\binom{7}{4}\binom{3}{3}=35`$, proving degree four. Symmetry here is on the vote cube. The threshold is prescribed even at mixed votes. If the answer were required only at the two unanimous words, a single vote would suffice.

## Formal checks

[Cells.lean](Cells.lean) checks descent to every smaller live sum (`shrink`), the square cap (`ceiling` and `attain`), both oddness assertions (`symmetric`), enlargement of a crossing interval (`extendWidth`) and the asymmetric quota bounds (`reserves`). The oddness proof there halves a maximal cell and its rectangle. When the cell sum is even, both ends must already be saturated, since the two coordinates are even and incrementing either preserves liveness. When the sum is odd, halving leaves another maximal cell, since any larger cell could be doubled. Induction proves oddness of $`\binom{s}{J}`$ for every $`J\le s\le m`$. The six declarations use only subsets of `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0 and the pinned Mathlib. The interpretation via the polynomial and the test is a hand argument.

Run `python3 -B rectangle.py` here to check the integer and binary transforms, the symmetry sum and the changes of width on small rectangles.
