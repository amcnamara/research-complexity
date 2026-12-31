# How many ordinary pins preserve the same strict comparisons?

**RESTRICT · author argument · [signed](../../../../../../OBLIGATIONS.md)**
[Brief](../../../../SPRINT.md) · Starting revision `81a9c69df9ff40ecefe28213ffb707354b12f65e`

## Result

Write $`C_m`$ for the hull of all words in singles and distinct pair coordinates and $`D_m=m(m+1)/2`$. A price is a quadratic score on bits, up to a constant. Let $F$ be its full maximizing face. Call a face obtained by prescribing $r$ bits and leaving **all** other bits arbitrary a pinning face. It is affinely a copy of $`C_{m-r}`$.

Suppose $F$ projects onto $`C_{m-k}`$. Then $F$ contains a pinning face $H$ with the following bounds on $r$, capped at $m$.

| Projection | Sufficient pins |
|---|---|
| Arbitrary affine image | $`k+O(4^k)`$ |
| Keep all singles and pairs on the retained labels | $`k+8(2^k-1)`$ |
| Same, one label removed | Three, or two for the product in the brief |

For coordinate projection, the exponential dependence on $k$ is necessary. In particular, having no positive-dimensional pinning face requires $`k\ge\log_2 m-O(1)`$. A binary sum register attains this threshold. The result concerns one face at a time. There is no requirement that the circuit use the same linear pieces on different cones.

**Consequence.** On the same graph one price exposing $H$ keeps every comparison strict that was strict at the given price for $F$, and allows at least $`\dim F-D_{m-r}`$ additional deletions. This also holds for rows tight throughout the pulled-back faces of two arbitrary lifts at the same price. Section 5 prices the change of child. The loss of labels matters when using [test (2)](../../../../SPRINT.md#the-test-at-a-hard-length).

## 1. Arbitrary image

Every projected vertex has a preimage vertex, so a uniform word wins with probability at least $`2^{-k}`$. Change to independent uniform signs. Apply [Kwan and Sauermann, Theorem 1.1, v1, 21 December 2023](https://arxiv.org/pdf/2312.13826v1#page=3) ([published](https://doi.org/10.1112/S0010437X25102789), external). For a real quadratic whose value cannot be fixed by any choice of $`b-1`$ signs, every atom has probability at most $`C/\sqrt b`$ for an absolute $C$. Take $`b=1+\lfloor C^2 4^k\rfloor`$. If $`b\gt m`$ use a single winner. Otherwise some set of at most $`b-1`$ bits meets every nonzero quadratic pair. Indeed one assignment there makes the quadratic constant, and an untouched pair coefficient would persist.

This is the cover argument in [motion](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-geometry/motion.md) at `af6431a02646610fb66bba03ae6e403016e486a1` and [faces](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-red/faces.md) at `12fcbeb6a0e28400ddc758bef0b836baf10aabf8`. The constant need not be optimal. **Reassign this same set** to maximize the fraction of global winners among its completions. The fraction is at least $`2^{-k}`$ by averaging. On that slice the score is affine. Its winners fix precisely the bits with nonzero coefficients, at most $k$ more. This gives $H$.

## 2. A common quadratic on the retained words

For the coordinate case let $`n=m-k`$ and $`d=2^k`$. For each auxiliary word $a$ subtract the optimal score from its score, obtaining

```math
 p_a(x)=Q(x)+\ell_a(x)\le 0,\qquad
 Q(x)=\sum_{i\lt j}q_{ij}x_i x_j ,
```

with $`\ell_a`$ affine. Every retained word $x$ has some $`p_a(x)=0`$, since all the child vertices occur. The next claim permits arbitrary affine parts and any $d$ covering labels, including repeated ones.

**Claim.** One $`p_a`$ vanishes identically on a subcube fixing at most $`8(d-1)`$ variables.

First, in the square-zero algebra $`\mathbb R[X_i]/(X_i^2:i\in[n])`$ we have $`Q^d=0`$. Indeed $`\prod_a p_a`$ vanishes on the whole Boolean cube. Its reduction using $`X_i^2=X_i`$ is zero by multilinear uniqueness. Its degree $`2d`$ part comes entirely from squarefree terms of $`Q^d`$, exactly the surviving terms in the square-zero algebra. Compare [Boros, Crama and Rodríguez-Heck, Theorem 3, (10)](https://orbi.uliege.be/bitstream/2268/229971/1/article_quadrat_bounds%20ORBI.pdf#page=9) ([journal](https://doi.org/10.1007/s10878-019-00511-0)). They take the product over auxiliary words to force degree from a nonzero value. Here the product vanishes everywhere and its top coefficients constrain the common quadratic.

**Deletion at high degree.** At a stage with $`Q^e=0`$ put an edge at each nonzero pair. If a vertex $i$ has more than $`4(e-1)`$ neighbors, write $`Q=Q_0+X_iL`$ with both parts on the right independent of $`X_i`$ apart from the displayed factor. The coefficient of $`X_i`$ gives $`eLQ_0^{e-1}=0`$. Multiplication by a linear form with more than $`2s`$ nonzero coefficients is injective on square-zero degree $s$. Hence $`Q_0^{e-1}=0`$. Pinning $i$ arbitrarily removes its incident pairs and leaves all the covering labels available, possibly with empty zero sets.

Here is a proof of the injectivity used at $`s=2(e-1)`$. Write $`L=\sum w_iX_i`$ and let $`g(T)`$ be the coefficients in degree $s$. The equations are

```math
 \sum_{i\in U} w_i g(U\setminus\{i\})=0\qquad (|U|=s+1).
```

This is the weighted form of the [Gottlieb inclusion rank theorem](https://doi.org/10.1090/S0002-9939-1966-0204305-9). For degree zero it is immediate. For degree $`s\gt0`$ fix an $s$-set $T$ and $`j\notin T`$ with $`w_j\ne0`$. For $`i\in T`$ compare the equations on an $s$-set disjoint from $i,j$ extended by $j$ or by $i$, multiplying by $`w_i`$ and $`w_j`$ respectively and subtracting. This gives the same kernel equations one degree lower on the remaining variables for

```math
 R\longmapsto w_i g(R\cup\{j\})-w_j g(R\cup\{i\}).
```

More than $`2(s-1)`$ nonzero weights remain. Induction at $`R=T\setminus\{i\}`$ makes all terms of the equation on $`T\cup\{j\}`$ equal to $`w_jg(T)`$. Thus $`g(T)=0`$.

**Halving at low degree.** Induct on $d$. If $`d=1`$, that label covers the whole cube. Begin with $`e=d`$ and make $h$ high-degree deletions as above until the maximum degree is at most $`4(e-1)`$, with $`e=d-h\ge1`$. If no edge remains, the zero sets are empty or subcubes since all scores are affine and nonpositive. At least one has density $`1/d`$ or more, so the total pins are at most $`h+\lfloor\log_2 d\rfloor\le 8(d-1)`$.

Otherwise take a nonisolated $i$. Set its neighbors in two ways making the coefficient of $`x_i`$ strictly lower and strictly higher, in that order, for every $a$. This is possible by varying just one nonzero neighbor. At the lower field set $`x_i=1`$, requiring its coefficient to be nonnegative for any winner. At the higher field set $`x_i=0`$, requiring a nonpositive coefficient. The two lists of possible labels are disjoint even with ties. Choose the smaller list and its corresponding pins. All remaining words are covered by this list, of size $`1\le d'\le d/2`$. The induction uses the original hypothesis on the smaller cube, with a fresh product of the $`d'`$ scores. In total we pin at most

```math
 h+4(e-1)+1+8(d'-1)\le 8(d-1).
```

This proves the claim. Pin also the $k$ bits of the final auxiliary word. No auxiliary word has to work uniformly before the subcube is chosen.


## 3. The precise one-label alternatives

Use spins $`\pm1`$ and denote the discarded spin by $z$. Write the score as $`R(s)+zL(s)`$ where $R$ is quadratic and $L$ affine on retained spins. Full projection is equivalent to $`R+|L|`$ constant. In particular $`|L|`$ has degree at most two. Include the constant coefficient of $L$ as a weight of an extra spin $`s_0`$. This extension still has degree at most two after taking absolute value. Indeed replace each retained spin by $`s_0s_i`$ in the degree-two expression, using $`s_0^2=1`$. Signs of the spins absorb signs of the coefficients. Omit zero weights.

Let $`a\ge b\gt0`$ be the two largest weights when there are at least two. With the other signed sum denoted by $t$, the mixed difference in those two spins is

```math
 |t+a+b|+|t-a-b|-|t+a-b|-|t-a+b|
   =2\left(\max(|t|,a+b)-\max(|t|,a-b)\right).
```

It must be constant. If at least two other weights remain, the maximum $`T`$ of $`|t|`$ strictly decreases on flipping one of them from all positive. Some choice also has $`|t|\le b`$ by successively opposing the current partial sum. Thus the constant is positive, $`T\lt a+b`$, and strict decrease on the interval $`[a-b,a+b]`$ forces $`T\le a-b`$. This gives weak dominance of the largest weight.

With weak dominance, copying the signed dominant spin into $z$ always wins, including at zero field. The same conclusion is immediate with a single weight, and with no weights either choice works. Fixing the copied spin if necessary and $z$ costs at most two pins. With no dominance the only possibility is three weights satisfying the strict triangle inequalities. The unique winning spin is their signed majority, since any two outweigh the third. These cases really occur since the absolute form on three signs is even and hence quadratic. Return the extra sign to its prescribed value. Fix two agreeing votes and $z$, using the constant vote if present. This costs at most three pins. Three are necessary for majority of three independent spins since fixing the output and one vote leaves two free votes.

For the product $`z=x_i x_j`$ in bits one can simply pin $`x_i=z=0`$. Its normal span has dimension three. Substitution leaves all ordinary readings, gives $`z=zx_i=zx_j=x_i x_j`$, and creates the distinct cubic readings $`x_i x_j x_l`$ for $`l\ne i,j`$ retained. Multilinear independence gives exactly the three relations. Pinning any one bit instead gives normal dimension $m$. The extra readings on the product face reduce the dimension available for a strict rank charge.

## 4. When the price of pins grows

Take $`n=2^k-1`$ retained bits and the binary register $U$ on $k$ more. The face at $`-(U-\sum_i x_i)^2`$ has a unique completion for each retained word. A subcube of its winners cannot vary any single bit, since changing just that bit changes the equality. So $`r=m`$. The same holds for any positive integer weights fitting the register. With $`n=2^{k+1}-1`$ the score $`-(\sum_i x_i-2U)(\sum_i x_i-2U-1)`$ permits exactly two consecutive counts per register word. No register bit can vary alone and at most one retained bit can be free. This gives $`r=m-1`$, attainable at $`U=0`$. One cannot replace the exponential in Section 2 by a polynomial in $k$.

## 5. One price, one graph, two separate costs

Work with the [full model](../../../../SPRINT.md#one-decision), after taking the homogeneous limit for bounded uniform error. Write $`h_F`$ for the support of $F$. Choose a second price $v$ exposing $H$ within $F$. Within the linear space $W$ of prices constant on $H$ these choices contain a relatively open set, by strict separation of the finitely many other vertices. Write $`U_F`$ for the space of prices constant on $F$. The difference of dimensions $`\dim W-\dim U_F=\dim F-D_{m-r}`$ will be charged only once.

**Circuit.** If $s$ of $M$ physical maxima are strict at the given price $q$, their winning derivatives pass for free and the tied maxima remain shared. The scalar graph so obtained computes $`h_F`$ on the entire price space, by [directional specialization](../../../../SPRINT.md#expose-a-smaller-problem-and-eliminate-strict-comparisons). Use a generic $v$ as above avoiding the zero sets of all formal resolved derivative gaps nonzero on $W$. If the new gap matrix is $`B'`$ before resolution, its kernel lies in $`U_F`$. On the kernel all gaps vanish by triangularity, so the support is linear there and all vertices agree. Every resolution left-multiplies $`B'`$ by an invertible matrix, so the rank on $W$ is at least $`\dim F-D_{m-r}`$. At the chosen $v$ at least this many comparisons are strict in the actual resolution. For sufficiently small $`\epsilon\gt0`$ the price $`q+\epsilon v`$ exposes $H$ and realizes both disjoint strict sets. This follows by induction over gates, using the exact first-order formula along each fixed ray. The final derivative on ordinary retained prices is exact for all child prices including ties. Hence

```math
 G(m-r)\le M-s-(\dim F-D_{m-r}).
```

The same last rank deduction applies after any redesign of the full $`h_F`$ with its new cost in place of $`M-s`$. A redesign already projected to $`C_{m-k}`$ need not retain $H$.

**Two lifts.** Let $`R=C_m+Q`$ and use arbitrary real lifts of the two polytopes of total size $L$. Pull back both faces at $q$, turning the $t$ rows tight throughout them into equations. Their images are $`F_R=F+F_Q`$ and $`F_Q`$. Choose $v$ as above also in an open patch of $W$ with fixed winning face $J$ of $`F_Q`$ by avoiding nonpersistent vertex equalities. The new positive face $`H+J`$ is constant in score for each price in that patch, so its direction space annihilates $W$. Its codimension inside $`F_R`$ is at least $`\dim F-D_{m-r}`$ since the directions of $`F_R`$ include those of $F$. Pullback cannot decrease that codimension by surjectivity on affine hulls. A face of codimension $c$ forces at least $c$ additional inequalities tight throughout it, since its affine hull is cut out in the old affine hull by those rows. To see the last fact, average one witness strict for each remaining row. All sufficiently small displacements in the indicated intersection stay feasible and thus in the face by extending in both directions. This allows unbounded fibers. Both refinements again occur at the same $`q+\epsilon v`$. Projection onto the unfixed labels and all their pairs gives

```math
 V(m-r)\le L-t-(\dim F-D_{m-r}).
```

One may likewise start the second step from fresh lifts for the full summand $F$. The two estimates are separate. If $`r=m`$ the descendant is a point and gives no positive-length record test.

**Rate.** For bounded $k$ this transfers any fixed fractional strict deletion, or a coefficient growing without bound relative to $`kM/m`$, to ordinary pinning with bounded overhead. For the product a factor two in the denominator already matters for cubic. A sum register can lose the entire useful child this way. Neither estimate establishes (2) at records without a lower bound on the first deletion or a stronger simultaneous simplification. The unrestricted rates remain **Open**.

## Verification

[Star.lean](Star.lean) proves weighted injectivity, disjoint-field halving and the recursive budget inequality. It uses Lean 4.19.0 with at most `propext`, `Classical.choice` and `Quot.sound`. The polynomial application, induction on covers, one-label classification, geometric arguments and rates are by hand. [checks.py](checks.py) checks the degree criterion on 791 sorted positive weight lists through seven signs, 59,049 signed leaf graphs with a five-edge star, the four-neighbor linear kernel and 1,020 two-layer counts. These are finite tests. No independent verdict or priority claim.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-restrict
python3 -B "$d/checks.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Star.lean")
node graph/github_math.cjs "$d/pinning.md"
```
