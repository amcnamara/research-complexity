# A prescribed polynomial price permits a power gap or linear elimination

We use the total binary DAG model of [the comparison](matched.md), with one output and every gate counted. The hard side assumes the same [reviewed pair separation](../neg-check-pairs/review.md) at `9d546129ebf3c11539b34d0194ca490a6ce52d2f`, including its external sparse matching premise. The control and the estimate on the mixed formula below are unconditional.

**Consequence.** There are a fixed $`\delta\gt0`$ and infinitely many even $n$ such that the following holds simultaneously for **every** integer $`N\ge10n`$ and **every** integer $q$ in

```math
n\le q\le\min\{2^{n/2},2^{N/10000}\}.
\qquad (1)
```

Both guards have exactly $`P_N=q+1`$, achieved at disagreement height zero, and depend essentially on all $N$ inputs. Each has an exact linear-size positive implementation before applying the NOT.

* **Hard.** Some increasing output essential in all $N$ inputs has a linear-size source with just this NOT. Every pointwise two-thirds correct distribution of positive circuits has cap greater than $`n^{1+\delta}`$. The bound survives arbitrary redesign.
* **Control.** Every increasing output with a size $s$ one-NOT source at the control guard admits positive size at most $`(8w+3)s`$, where
  $`w=\min\{i\ge1: V_N(i)\ge q\}`$ and $`V_N(i)=\sum_{j=0}^{\min(i,N)}\binom Nj`$.
  The quantity $w$ also lower-bounds the charged copy count in the particular mixed rule below for any guard at this price.

For example set $`N=10n`$. For every fixed $`D\ge1`$, the same infinite length sequence eventually works for every $`N/10\le q\le N^D`$. Since $`w\le \lceil D\rceil+1`$ eventually, the control has linear elimination with a constant depending only on $D$. The hard lower bound exceeds $`N^{1+\delta/2}`$ eventually. This example accommodates **any fixed polynomial degree** in the price on these lengths.

The gap also covers sublinear prices. For fixed $`0\lt\eta\lt\delta`$ take $`N=\lceil n^{1+\eta}\rceil`$, $`q=n`$. The price is $`N^{1/(1+\eta)+o(1)}`$ and the lower bound is $`N^{(1+\delta)/(1+\eta)-o(1)}`$, still superlinear. Here $`w=1`$. Further padding can destroy the power gap, which is why (1) states the lower bound in the original length.

## Hard side

Start with the verified paired guard and output on $n$ inputs, **after** the essential pair padding. Dualize the entire circuit. For a function $f$ the dual is $`f^*(x)=\neg f(\neg x)`$, implemented by exchanging AND and OR and constants while retaining any NOTs on the same wires. Dualization is involutive and preserves size, essentiality, total monotonicity and pointwise success. In particular the positive randomized lower bound holds for the dual output $h$. The resulting guard is

```math
G=\bigwedge_{i=1}^{n/2}(x_{2i-1}\lor x_{2i}),
\qquad (u(G),v(G))=(2^{n/2},n/2).
```

Use $`b=q-1-n/2`$, positive for large $n$. Conjoin $G$ with the [binary construction](matched.md#matching-the-two-boundary-counts) $`S_b`$ of counts $`(l,b)`$ where $l$ is the binary length of $b$. Its support has size at most $`3l\le3(1+N/10000)`$. The combined core has length $`m\le n+3l`$ and counts $`(l\,2^{n/2},q-1)`$. Conjoin one OR of all $`L=N-m`$ remaining bits. For large $n$ we have $`L\ge2m+4`$. Thus [the section calculation, (6)](price.md#two-ways-to-pad-a-guard) gives price $`1+\min\{Ll\,2^{n/2},q\}=q+1`$.

Use (5) of [the matched construction](matched.md#preserving-the-expensive-output-on-the-entire-cube) with $J$ the conjunction of $`S_b`$ and that last OR. The same proof shows essentiality and recovers $h$ at $`J=1,e=0`$. This costs the two frozen copies of the original linear circuit, the dual guard, $J$, one complemented wire on $`G\land J`$, an OR of the $n$ old bits and constant further work. Total size remains $`O(N)`$. The restriction works for every draw simultaneously.

## Control at any prescribed price

We can in fact use every $`8\le q\le2^{N/10000}`$ for all large $N$. Take $w$ as above, $`g=4w`$ and $`B=\lfloor N/(64w)\rfloor`$. Then $`w\le\lceil\log_2 q\rceil\le N/5000`$, since all subsets of a fixed set of that size are counted. In particular $`B\ge N/(128w)`$. We have

```math
q\le V_N(w)\le(eN/w)^w\lt B^g.
```

The middle bound follows from $`(1+w/N)^N\le e^w`$, weighting terms through $w$ by at least $`(w/N)^w`$. For the strict inequality use $`(x/128)^4\gt ex`$ at $`x=N/w\ge5000`$. Also $`b=q-1-g\ge1`$. Indeed if $`w=1`$ use $`q\ge8`$, and otherwise $`q\gt N+1`$.

Write $b$ in base $B$ with $`l\le g`$ digits. Starting with the AND of as many fresh bits as the leading digit gives counts $`(1,\text{leading digit})`$. At each new digit OR with an AND of $B$ fresh bits. This increments the first count and multiplies the second by $B$. Then AND with a fresh bit for each unit of the digit, adding exactly the digit to the second count. The resulting $S$ has counts $`(l,b)`$ and fewer than $`2gB`$ essential bits. For the other factor take $T$ to be the AND of $g$ disjoint ORs of $B$ bits each. Its counts are $`(B^g,g)`$.

The guard $`S\land T`$ uses $`m\le3gB\le3N/16`$ inputs and has counts $`(lB^g,q-1)`$. Conjoin an OR on the other $`N-m`$ bits, giving the price $`q+1`$ by the same section calculation. Apply [the mixed rule, (3)](matched.md#the-mixed-control) to $S$ and the enlarged second factor. The two lists have lengths $l$ and $`g+1`$. This gives the claimed cost including the combining gates. The construction uses just disjoint ANDs and ORs so the guard needs $`N-1`$ gates. Taking the OR of all inputs for the output with frozen answers $`C\land F,C\lor F`$ gives an essential linear-size example.

## The scale forced on this mixed rule

Suppose a nonconstant increasing guard has a representation $`C=S\land T`$ with $`u(S)=i`$ and $`v(T)=j`$ on the same $N$ bits, now allowing overlap. A maximal zero of $C$ is a maximal zero of at least one factor. A maximal zero of $S$ omits a minimal hitting set of its $i$ minimal ones. Every element in a minimal hitting set has a private term hit there alone. Distinct elements require distinct terms, so each such set has at most $i$ members. This also gives the bound for constant factors by direct inspection. Hence

```math
P_N(C)-1\le v(C)\le V_N(i)+j.
```

If $`i+j\le N`$, then $`V_N(i)+j\le V_N(i+j)`$ by counting at least one new set at each size. If $`i+j\gt N`$ then $`w\le N`$ already. Thus for $`P_N(C)=q+1`$ in the range above, the charged $`2+i+j`$ evaluations of the rule must be at least $w$. This constraint also holds on the dual rule and on the product of the copy count with $`V_N(t)`$ after a preliminary height repair, since $`t\ge1`$ already costs at least $`N+1`$. This is a bound on a description of a simulation. It gives no lower bound on the number of distinct gates left after optimizing that simulation.
