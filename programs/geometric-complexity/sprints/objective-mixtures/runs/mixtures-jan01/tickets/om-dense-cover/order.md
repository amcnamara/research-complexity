# Ordering the signed responses of every perfect matching

DENSE · [faces](../../../../../../OBLIGATIONS.md) · author result. Use the published edge test at `3f3376a4f86bde944fa91a25a657cf7ba607685d`. All constructions concern [the direct mixtures](../../../../MODEL.md) with their fixed target winner.

**Result.** One projected body on $`N=2l\ge6`$ labels costs $`O(N^2\log N)`$ inequalities. At any one winning point it admits **only one pattern** under the following two hypotheses.

* For the chosen perfect matching each pair consists of one literal and its complement on a distinct free bit.
* At least one row sharing the point has every matched pair frequency larger than every other frequency in its row by $`1/(2N)`$ or more. This includes the whole $`1/(16N)`$ ball in total absolute probability around the uniform matched law.

The anchor row need not be usable. **Every** usable row at the same point counts, with completely independent tight background, and with no lower bound on its positive mass. All maximizing preimages are covered. Below we also allow constants, unused bits and repeated copies. With two matched pairs per free bit the very same body admits **all four patterns on every triple**, arbitrarily near each uniform matched law, with four changed weights per pattern and fixed singletons. Thus this proposed improvement to [the independent intervals](../om-dense-triples/projection.md#5-the-missing-cost-on-this-projection) fails under the full labeling rule.

## 1. Prices and contacts

At a pure mask with hit count $j$ the loss by substitution is

```math
 t(1-s)+(s-t)j+\binom j2
   = (s-t+j)(s-t+j-1)/2 .
```

**Correction to the first posting.** The second factor has a minus one. For $`(s,t,j)=(1,0,0)`$ the two expressions are both zero. The earlier plus one gave one on the right. The identity follows by expanding with $`s^2=s`$ and $`t^2=t`$. The [finite control](check.py) also checks all four modes and the monochromatic specialization.

Consecutive integers have nonnegative product here and zero word loss is zero. This persists under every mixture. Fixed preimages of all word and negative vertex sums, with support dual multipliers, give $`B(n)\le V(C_n)`$ even with unbounded fibers, since the optimum is attained and equation slacks vanish. This gives no inherited floor for $B$. With the specified old extension at one fixed order both reading spaces are the quadratic mask functions. For the direct prices use the constant, singleton and pair slots. For the extension use quadratic dependence and differences of second-part words from the common winner, taking singles and doubletons to span the moment coordinates. A linear section identifies readings and fixed interpolation gives columns. In the reverse direction one additional factor handles the first-part target losses. This comparison is only for the one order.

Fix a core of size $`r-3`$ and use mode $`(0,1)`$ with core bits off. A triple of outsiders has loss one exactly when monochromatic. Write $W$ for the symmetric matrix of pair frequencies, with zero diagonal. Use edge readings $`\sum_{i\lt j} W_{ij}q_{ij}`$ via reversed label-pair slots. These are exactly the rows in [the reviewed edge comparison](../om-check-edges/review.md#i-cost-in-both-directions). All masses below are actual laws on these triples. A law determines the word loss because a nonconstant triple cuts two edges.

Fix one labeling by constants and signed literals of free bits. Call a triple tight if it is never monochromatic. This means that it contains two opposite constants or two opposite literals of the same bit. Indeed, absent such a pair, every label in the triple can be made equal to the same value. A pattern uses three distinct free bits with prescribed signs up to simultaneous reversal. A usable law has positive mass on triples of that pattern and all remaining mass tight. Write $`H(R)`$ for the largest number of distinct patterns with usable laws sharing one maximizing point of $R$ under one fixed labeling. One common vertex suffices by taking a vertex in the intersection of the exposed faces. This is a contact count only. It does not supply any joint dictionary.

## 2. One body for all matchings

Put $`d=N^2`$. Let $Z$ have its $d$ entries in the signed permutation hull of the positive levels $`1/(4d),2/(4d),\ldots,1/4`$. Equivalently, choose a vector $v$ in the ordinary permutation hull and take $`-v_i\le Z_i\le v_i`$ after flattening. To check sufficiency, decompose $v$ into permutations and multiply each coordinate by independent signs of mean $`Z_i/v_i`$. Conversely take absolute bounds in any convex combination. The [Goemans lift, Theorem 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) and [AKS comparator bound](https://doi.org/10.1007/BF02579338) give $`O(d\log d)`$ inequalities.

Take a doubly stochastic $D$. Apply exactly the two transports of [the matching lift](../om-dense-triples/projection.md#1-one-lift-transports-the-same-matrix-in-both-coordinates) at `c458f12f5b10af9fd7189ddad128f38151a58c61`. Use no diagonal or symmetry restriction on their final matrix $B$. In detail, sort the keys $`D(1,\ldots,N)^\top`$ with final outputs fixed at $`1,\ldots,N`$. At a comparator of inputs $a,b$ and outputs $c,d'$ impose $`c\le a,b`$ and $`a+b=c+d'`$. For vectors $U,V$ at its outputs the returns $X,Y$ at its inputs satisfy, entry by entry,

```math
 |X-U|, |Y-V|\le a-c,\qquad
 |X-V|, |Y-U|\le b-c .
```

Bound all transported entries by $`1/2`$ in magnitude. Return the rows of $Z$ to obtain $`Z-A`$, then the columns of $A$ to obtain $`A-B`$. These are linear constraints. The image defining $R$ is

```math
 q_{ij}=(D_{ij}+D_{ji})/2+\eta (B_{ij}+B_{ji})/2,
 \qquad \eta=1/(1024 N^3),\quad i\lt j.                            \qquad (1)
```

The keys are bounded by working back from the sorted outputs. The lift is bounded, with $`O(N^2\log N)`$ inequalities including $`O(N)`$ per key comparator. At any permutation $P$ the keys are exact, since their squared norm increases by $`2(a-c)(b-c)`$ per gate and total increase is zero. Distinct integral keys at each gate force the exact returns and allow every $Z$. Thus

```math
                 D=P\quad\Longrightarrow\quad B=(I-P)Z(I-P)^\top .
```

## 3. Fractional choices and a single order

Write $P$ also for the permutation swapping the two endpoints of every matched pair. Suppose every row of $W$ has its matched entry greater than all the other entries by at least $`1/(2N)`$. At the uniform law on all $`l(N-2)`$ triples containing a matched pair, the counts are $`N-2`$ and two, giving gap at least $`1/N`$. Moving by the stated radius preserves the premise.

For any feasible point put $`\rho=\sum_i (1-D_{i,P(i)})`$. Replace $D$ by $P$ and keep exactly $Z$. The first term gains at least $`\rho/(4N)`$. For the second use [the two-pass estimate](../om-dense-triples/radius.md#quantitative-return-through-the-wires) at `5d40a474e451e2d980dce4039b5347de0ad4b018` before the diagonal repair. For clarity, the sum $T$ of $`(a-c)(b-c)`$ over the keys is at most $`N^2\rho`$ by telescoping, since initial total key error is at most $`N\rho`$ and keys are bounded by $N$. If $`16N^2\rho\le1`$, forward key errors stay at most $`N\rho+2T\le3/16`$. This follows inductively since the inputs stay separated by at least $`1/2`$, making the extra sorting displacement $`\min(a,b)-c\le2(a-c)(b-c)`$. Each return in the correct order has at most the same extra error. A complete pass costs at most $`2T`$ in maximum entry norm. The first error enters twice in the second difference, giving $`6T`$. Otherwise both matrices have entries of magnitude at most one, so their distance is at most $`2\lt32 N^2\rho`$. Symmetrizing cannot increase the error. At three edges per triple the loss is therefore at most $`3\rho/(32N)`$. The net gain is at least $`5\rho/(32N)`$. Thus every maximizing preimage has $`D=P`$.

Once **one** preimage at a point uses $`D=P`$, use that preimage for **all** laws sharing the point. With $D$ fixed there, every competing $Z$ is feasible. Therefore the same $Z$ must maximize the entrywise pairing against

```math
                         Y=(I-P)W(I-P)                                \qquad (2)
```

for every such law, since $P$ is symmetric and the prefactor is $`\eta/2\gt0`$. Fix a convex decomposition of $Z$ into signed permutations. Each term of positive weight must maximize each pairing. Choose any one. A sign flip and a swap of levels now show that it specifies the signs at nonzero entries and a common weak order of **all** magnitudes for all the laws, including ties. In particular on any fixed sublist, the nonzero positions form an initial segment of that order.
## 4. What this settles at a matched point

Suppose the labeling makes each matched pair opposite. Represent a free bit with its two signs, and orient each corresponding pair positive first. Call a bit single if it occurs on one matched pair, and repeated if it occurs on two or more. Ignore unused bits. Let $h$ count the repeated bits and $m$ all occurring free bits.

On one coordinate of (2) between the positive endpoints of each two single bits, every tight triple contributes zero. Indeed if the triple includes a member of each pair then it must include one mate, canceling the two terms. For a usable pattern with positive mass $p$, its three pair products restricted to these single bits therefore give the entire sublist, multiplied by $p$. Global reversal makes no difference.

* Three singles give exactly three nonzeros. By the initial segment property they are the same three pairs with the same signs on any such row. This determines one pattern.
* Two singles give exactly one such pair, with its sign determined. With the repeated bit chosen, at most two patterns remain.
* At most one single requires two or more repeated bits. Even counting all four patterns on each such triple costs at most $`4m\binom h2`$.

Thus the count at a common point with this preimage is at most

```math
                         1+2h+4m\binom h2 .                          \qquad (3)
```

The single-copy case gives at most one even with arbitrarily many pairs carrying fixed opposite constants. It is attained for three or more free bits by any one usable row mixing a positive pattern into the uniform matched law with sufficiently small mass.

The assumption of opposite labeling is automatic if there are at least six occurring free bits and **one usable law** gives positive weight to every matched triple. If two mates can be made equal, take the third label on a bit outside their two bits and outside that law's three-bit pattern. This is possible since at most five bits were excluded. This triple can be monochromatic and does not display the pattern. This contradicts usability. The same reasoning works if a usable price has **another** law with full matched support. Choose the two mates equal, complete the pattern bits to avoid monochromaticity (at most two are set), then choose the extra free bit to agree with the mates. The word loss is zero on the usable law and positive on the other law at the same price. For fewer than six bits there are at most forty possible patterns.

## 5. Two copies suffice to restore a cubic count

Take $`N=4m`$, $`m\ge3`$. Fix **any** perfect matching $P$. Split its $`2m`$ matched pairs into $m$ groups of two pairs, each pair carrying the two signs of its group's bit. In addition to all matched triples, take all triples consisting of two opposite representatives of the two different pairs in one group and any third label of another group. These added triples are tight for the labeling, and use three distinct matched pairs.

In (2) the entries within a matched block are $`\pm2W_{i,P(i)}`$. For two distinct pairs $A,B$ retain the entry $`y_{AB}`$ between their positives. It is the signed sum of the four cross weights. All other entries of that block and its transpose are determined up to fixed signs. On a triple using three distinct pairs, each of its three such readings is the corresponding sign product. Every matched triple gives all cross readings zero.

Take a positive law on this enlarged tight list arbitrarily near uniform on the matched list alone. We may require that the magnitudes of **all** the representative readings, one per diagonal block and one per unordered cross block, be nonzero and mutually distinct.

* The diagonal magnitudes can be separated and are positive by the independent matched triples. They stay larger than every cross magnitude near uniform.
* For two pairs in one group, an added triple can use them with any pair outside the group. For two pairs $A,B$ in different groups we can take the additional pair from either group. Thus every cross reading has a witness and, for any other distinct cross reading, a witness avoiding that other edge. For example if the other edge uses $A$ and the other member of $B$'s group, complete the triple in $A$'s group. The two possible completions have only the original edge in common. This excludes equality up to sign as an identity.

Avoiding this finite collection of proper hyperplanes gives the asserted law $`\mu`$. Even the original physical pair frequencies can be made strictly ordered, since their occurrence lists already differ on the matched triples. The two incident matched pairs and the third labels identify a cross edge from its two occurrences. Matched edges have larger, mutually disjoint lists.

Now take each pattern on each three groups, using the corresponding signs of one pair per group. Name that triple $abc$, and write $`a',b'`$ for the actual mates. Apply [the four-atom change](../om-dense-triples/radius.md#the-smallest-possible-change-with-fixed-singles) at `e600d06310748187831d1aab01fa86769a39f6b5`,

```math
  \mu+\epsilon(\delta_{abc}+\delta_{bb'a'}-\delta_{aa'b}-\delta_{bb'c}).
```

The last three triples contain matched pairs. The change has zero mass and singleton changes, and its edge displacement divided by $`\epsilon`$ is $`e_{ac}+e_{a'b'}-e_{aa'}-e_{b'c}`$. One sufficiently small positive step preserves nonnegativity, the matching gap, and all the strict signs and orders. The unavoidable ties within blocks remain identities for every symmetric $W$. Hence one fixed signed permutation maximizes on the entire list with $`D=P`$. By section 3 its image is an actual common optimum. This proves

```math
                             H(R)\ge4\binom m3 .
```

In particular the failure occurs inside each of the neighborhoods used in the one-copy result. Independent background choices cannot reduce this witness, which uses just one starting law. Even for a prescribed pairing, giving the comparison body a complete order on signed pair responses only resolves the first level of possible identifications.
