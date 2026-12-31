# How much a union of child images can express

**TRANSFER · author result.** Consider one register-pair price at a time inside every primary face, allowing an arbitrary retained perturbation at the same time. A common virtual union works including all boundary ties. We obtain a matching order for the number of child images in this construction. Its linear overhead in **copies** for Boolean queries makes the straightforward implementation miss the cubic storage budget. The general bound is on **distinct differences of winning vertices**. It does not require any control on negative winners.

## The price test

Let $`C_j`$ be the hull of all single bits and distinct unordered products of $j$ bits. Write $`p(X)`$ for the point of a word $X$, $`h_D`$ for support of a polytope $D$, and $`D_w`$ for its full maximizing face. Use $`u=\lfloor n/5\rfloor`$, $`r=\lceil5\log_2u\rceil`$, $`n/2\le m\le n`$, $d=m-r$ and $`K=C_d`$, for sufficiently large $u$. The retained word $X$ contains two banks $x,y$ of $u$ bits each and the other nonregister bits. The unsigned register $`U=\sum_{k=0}^{r-1}2^k U_k`$ is deleted by the projection $P$ onto retained singles and pairs. For a retained bit $b$ let $`E_{kb}`$ denote the price of its product with register bit $k$.

Use [the primary prices](../slq-heights/heights.md) from the [transfer](../slq-transfer/transfer.md). For $`a\in\{0,\ldots,u^4-1\}^u`$ and $`\tau\ge\|z\|_1`$ let $`w=w_a(\tau,z)`$ score the following function after reducing bit squares to singles,

```math
 -\tau\,\delta^2+\delta z^\top y,\qquad \delta=a^\top x-U.
```

All words score at most zero. Every $X$ has a completion $`U=a^\top x\lt 2^r`$ of score zero. It is unique for $`\tau\gt\|z\|_1`$. At a nonzero boundary price the only additional winners have $`|\delta|=1`$ and $`z^\top y=\tau\delta`$. The origin leaves every word. These assertions follow from integrality and $`|z^\top y|\le\tau`$.

Take **one** fixed pair $R,Q$ satisfying for every test, every retained price $v$, both signs and all magnitudes of $t$, and the specified register pair,

```math
 h_R(w)-h_Q(w)=0,\qquad\space
 h_{R_w}(P^\top v+t E_{kb})-h_{Q_w}(P^\top v+t E_{kb})\space
       =h_{(C_m)_w}(P^\top v+t E_{kb}).                         \qquad (1)
```

A physical pair $`R=C_m+Q`$ necessarily passes by the face law for sums. Passing does not itself give that identity. Inside a unit-query face with $`a=e_i`$ and strict penalty, $`U_0 b=x_i b`$, including $`x_i^2=x_i`$. With Boolean $a$, the low-bit response is $`b(\sum_i a_i x_i\bmod 2)`$. In particular no choice of a negative winner may be fixed across different tests without proof.

## What a pair of winning vertices records

Here the first equality of (1) and open primary prices are included. The next bound needs only **one** register-pair test per primary price. For each word $X$ choose a generic retained price $v$ exposing it uniquely in $K$. Take a small perturbation of signed singles avoiding all ties between distinct projected vertices in either lift image. This finite avoidance works simultaneously on every primary face. For each $a$ choose a nonempty open patch of $`\|z\|_1\lt1`$ on which $`R_w,Q_w`$ at $`\tau=1`$ are fixed. Such a patch exists by the finitely many pairwise vertex comparisons, keeping identically tied comparisons. The correlation face is fixed there too.

In each of the first two faces maximize $`P^\top v`$, then $`E_{kb}`$ on that secondary face, choosing **any** resulting vertices $`r_+,q_-`$. Put $`g=r_+-q_-`$. Then

```math
 Pg=p(X),\qquad g_{U_k b}=U_k b,\qquad\space
 \sum_l 2^l g_{U_l y_j}=(a^\top x)y_j\quad\text{for every }j,    \qquad (2)
```

where the right sides use the true completion. Indeed at $t=0$ the projected maximizing faces of the two primary faces differ by the Minkowski summand $K$ at the level of the polytopes being optimized. In particular the retained projections of the two secondary faces differ by translation by $`p(X)`$. The generic choice makes both projected winners points, giving the first equality for any remaining choices. Within the remaining ties use the right derivative of (1) in $t$ to get the second equality. The left derivative gives the same result for two minima. These derivative statements follow by a finite vertex comparison. Finally $`\langle w,g\rangle=0`$ on the entire patch since the chosen vertices stay primary winners. Equate coefficients of $`z_j`$ using $`Pg=p(X)`$ to get the third equality. The vertices need not be common across $a$ or across words.

For an alphabet $`\{0,\ldots,M\}`$ with $`1\le M\le u^4-1`$, every integer between zero and $`M|x|`$ occurs as $`a^\top x`$, writing $`|x|`$ for the number of ones. Take words with some nonzero $y$. The first and last equalities of (2) distinguish all their word-count pairs. Thus

```math
 |\mathrm{vert}(R)|\,|\mathrm{vert}(Q)|\space
   \ \ge\ |\{g\}|\ \ge\space
 2^d(1-2^{-u})(1+Mu/2).                                        \qquad (3)
```

Here the middle set consists of the selected differences, and the count sums $`1+M|x|`$ over the indicated words. The same proof for all unit queries distinguishes two counts whenever $x$ is nonconstant. At a fixed $a$ with $s$ ones there are $s+1$ possible counts over words, but that observation alone gives no multiplier on $`2^d`$. The family and the common representation are essential. The count in (3) already follows from the primary variation in $z$ and the retained test $t=0$. The *separate* parity constraint in (2) uses $`E_{0b}`$.

## A price family with an exact copy count up to constants

Suppose the tested difference is realized as a single polytope $T$ formed as the convex hull of $q$ affine images of $`C_{d+h}`$, or of its faces. This includes arbitrary affine maps, even ones mixing the retained coordinates, and any implementation that adds an arbitrary common term to $T$ and subtracts it again. In this case apply (3) to $`T,\{0\}`$ because the summand cancels on the primary faces too. Each image contributes at most $`2^{d+h}`$ vertices. Hence

```math
        q\,2^h\ \ge\ (1-2^{-u})(1+Mu/2).                       \qquad (4)
```

This lower bound does not assume the same optimizing word in two underlying copies. More generally (3) still applies to two separate hulls. Substituting the product of their vertex counts in that case can lose the entire gain. In particular it would be invalid to divide (3) by $`2^d`$ on the positive side alone for a general pair.

**Matching upper bound.** Put $`D=Mu+1`$, or $D=2$ for the unit queries only. For $`0\le h\le r`$ take all aligned blocks of $`2^h`$ consecutive register values needed to cover $`[0,D]`$. Truncate the interval at $`2^r-1`$ if necessary. Include also the block containing $`2^r-1`$, once. Each block is the affine image of $`C_{d+h}`$ pinning the higher register bits to constants and keeping the lower $h$. The hull of all these images is $T$ with

```math
 q\le \left\lceil\frac{D+1}{2^h}\right\rceil+1 .
```

At every nonzero primary, **every** maximizing word of $`C_m`$ is included by the discrepancy calculation. Thus the full primary face agrees, covering arbitrary secondary prices there. At zero, the included register values zero and $`2^r-1`$ give both possible values of any one register bit with every retained word. Projecting to the retained coordinates and that one pair therefore gives exactly the full projection, as required by (1). The guard block matters at zero for high bits. If testing just the low bit, zero and one suffice. The construction requires no choice of which register bit will be tested. It does not assert agreement at zero for simultaneous arbitrary perturbations involving several register bits.

For a one-copy version with $`D+1\le 2^{r-1}`$, let $`h=1+\lceil\log_2(D+1)\rceil`$. Send $h-1$ bits to the low positions and repeat the last bit in every higher position. All products so generated are linear readouts, reducing duplicate-bit products to singles. This includes the interval and both extreme words. In particular the Boolean family can use one supplied pair on $`d+1+\lceil\log_2(u+2)\rceil`$ labels. That is a smaller dimension than $m$ and **larger than $d$**. For a low-bit test alone the guard bit may be dropped. At the full grid scale (4) requires $`q2^h=\Omega(u^5)`$, comparable with the number of register values.

## Paying for the pair, and for its activity

Take a supplied pair $`A=C_{d+h}+B`$ with lifts of sizes $`l_A,l_B`$. In the block construction write the maps as $`p\mapsto L_i p+c_i`$. The pair can be used without assuming any special negative face. For $q=1$ simply map the pair and translate on the positive side. Every active count is then that of the supplied lift at the pulled-back prices. It need not be small. For $`q\gt1`$ set

```math
 Q=\sum_i (L_i A+2L_i B),\qquad R=T+Q .
```

For $R$ use variables $`\lambda_i\ge0`$ summing to one and project the following sum of scaled systems,

```math
      \sum_i \big[\lambda_i c_i+(1+\lambda_i)L_i A\space
                                     +(2-\lambda_i)L_i B\big]. \qquad (5)
```

At fixed weights this is exactly $Q$ plus the corresponding convex combination of the target images, by convexity and $`A=C_{d+h}+B`$. Use copies of the given lifts with right sides and affine projection offsets scaled by the indicated factors. Every factor is at least one, so division proves the description with arbitrary free equations, affine projections and unbounded fibers. The total printed count is at most $`2q(l_A+l_B)+q`$ and the positive count is at most $`q(l_A+l_B)+q`$. This is a construction for supplied **pairs**. It uses the negative description even in the new positive lift.

For any primary and subsequent price sequence let $I$ be the nonempty set of target images attaining the best score tuple in lexicographic order, maximizing each price within the previous face. Let $`a_i,b_i`$ count the rows tight throughout the corresponding optimizer preimages of the original lifts at the pulled-back sequence under $`L_i^\top`$. With the displayed presentations, the active counts are

```math
 \#R_{\rm active}=q-|I|+\sum_i(a_i+b_i),\qquad\space
 \#Q_{\rm active}=\sum_i(a_i+b_i).
```

Indeed every factor is positive, so each summand must maximize separately at each stage. The weights are then precisely the simplex on the surviving images. The second and all later comparisons are still affine in the weights with the corresponding target differences of supports on the previous faces, by the maximizing-face sum identity. Every tie survives. Choose weights positive on all surviving images and combine simultaneous slack witnesses in all factors to see there are no further tight rows. This avoids charging all rows of a vanishing scaled system as active.

For the graph analogue, given a physical signed network for $`h_{d+h}`$ of size $g$, the support of $T$ uses $qg+q-1$ physical maxima by substitution into $q$ copies and a final maximum. This particular schedule prints the copies separately. Uniformly bounded absolute error on all prices can first be removed by scaling, as in [the earlier graph proof](../slq-transfer/transfer.md). Exact support on the tested faces and their secondary directions only gives a restricted computation.

**Budget.** With $h=0$, three images suffice for the low-bit unit test even at nonzero boundary prices, with one further guard covering the zero-price high-bit tests. For Boolean queries the order is $`\Theta(u)`$ images. Independently printing a full supplied child pair or graph each time costs $`\Omega(u^3\log u)`$ by the [reviewed counting bound](https://github.com/amcnamara/research-complexity/blob/7995a80a3cfed3df6e40979c78ce22c4dbd83a79/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) on $`d=\Theta(u)`$ labels. This exceeds $`u^3`$. Likewise an implementation that prints a full pair per image with the same $h$ needs $`2^h=\Omega(\log u)`$ under the Boolean cubic cap by (4). This last necessary condition is for equal $h$ and separate copies. The one-copy upper bound fits if the actual **larger** supplied child fits. Nothing in this argument lower-bounds the cost of sharing rows between images or representing their hull directly. Only the vertex bound (3) is asserted for arbitrary pairs.
