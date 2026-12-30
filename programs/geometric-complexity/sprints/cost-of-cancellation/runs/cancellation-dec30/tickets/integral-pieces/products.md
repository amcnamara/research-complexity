# One inequality across all ties

**Strengthening of [the first count](faces.md).** Use its prices (2), common lift $Y$ of $`R=P+Q`$, anchor $o$, columns $`p_X`$, negative optimizers $`q_A`$ and positive dual supports $`I_A`$. Take $`P=C_n`$ or the original target with the pulled-back prices. The slopes, primary face and anchor are fixed before testing the lift. All choices of tied negative optimizers and optimal dual certificates are allowed. In particular, no joint maximizer has to be selected by a rule.

For positive inequality $i$, consider pairs $`(p,q)\in P\times Q`$ for which **every** lift of $`p+q`$ makes $i$ tight. Call the set of such pairs $`H_i`$. For every row $A$ using $i$ the product of the two whole maximizing faces belongs to $`H_i`$. This follows by support additivity and the dual slack identity. One can replace $`I_A`$ throughout by all inequalities forced over that row's maximizing face.

## The bound

Let $`k_i`$ be the number of maximal forced faces in the original positive image. Then

```math
 \sum_{i=1}^b k_i \ \ge\ (3/2)^{n-1}. \qquad (3)
```

For a more local charge, take **any** list of $`c_i`$ rectangles $`S\times T\subseteq H_i`$, with no convexity or encoding restriction on the two sets. Suppose for every row $A$ using $i$, at most $`d_i`$ of its rectangles suffice to contain the following pairs in their union,

```math
 (p_X,q_A)\qquad\text{for every }X\text{ with }|A\cap X|=1 .
```

Only rectangles containing $`q_A`$ on the second side need be retained for that row. Different rows may use different sublists. Then

```math
 \sum_{i=1}^b\sum_{j=0}^{\min(c_i,d_i)}\binom{c_i}{j}
 \ \ge\ (3/2)^{n-1}. \qquad (4)
```

If exactly one rectangle with $`q_A`$ on the second side suffices and is chosen even for a row with no such ties, the left side can be replaced by $`\sum_i c_i`$. A uniform bound $c$ on this latter cost forces at least $`(3/2)^{n-1}/c`$ **actual positive inequalities**, irrespective of the negative budget. In particular a polynomial number of rectangles per inequality and a polynomial positive lift require some row at some inequality to split its ties among $`\Omega(n/\log n)`$ rectangles. This last statement assumes a covering list exists.

**Proof.** For each disjoint $`(A,X)`$ choose an available inequality $i$ as in the first count. Its slack is positive at some lift of $`p_X+q_A`$. Label the cell by $i$ and the selected sublist for row $A$. If $`(B,W)`$ has the same label and $`|B\cap X|=1`$, some rectangle in the sublist contains $`(p_X,q_B)`$. It includes $`q_A`$ on its second side and hence contains $`(p_X,q_A)`$, impossible. Reverse the two cells for the other cross. As before, each label covers at most $`2^{n-1}`$ of the $`3^{n-1}`$ disjoint cells. This proves (4) and the one-rectangle statement.

For (3), take one rectangle for each maximal forced face $G$ of $R$. If $v$ exposes $G$, the full preimage of $G$ in $`P\times Q`$ under addition is $`F_P(v)\times F_Q(v)`$, contained in $`H_i`$. Extend the maximizing face for $A$ to such a $G$ whenever $`i\in I_A`$. This covers all its ties in one rectangle, including the anchor. The proof still works if one counts only maximal faces actually chosen for these rows. It even works counting only their distinct $Q$ factors for each $i$. Indeed if two labels share the same $Q$ factor, the second rectangle already contains $`q_A`$ on its second side. The same applies to counting distinct $P$ factors instead.

This sharpens the earlier estimate for maximal faces. Its [separation by other inequalities](faces.md#counting-actual-inequalities) remains a different test. Those faces can be chosen **after** seeing a losing column, can be unrelated to the tight locus of $i$ and need only separate competitor anchors.

**Why keep the local statement?** Each facet of a full-dimensional image forces at least one nontrivial inequality, by taking a dual certificate and testing a point off the facet. Such a facet is already maximal for that inequality. Facets survive Minkowski addition since their direction spaces already have codimension one. Thus a large total count alone can reflect ordinary facet abundance. Equation (4) restricts the charge to actual row incidences on the specified translated columns and allows arbitrary products, even subsets of the forced relation selected just for this test. Neither estimate by itself improves the general bound on $b$.

## An exponential obstruction on a linear integral control

Take $`m\ge1`$. For $`a=1,2`$ consider the image $`P_a`$ in coordinates $`(l,r,t)`$ of the following lift,

```math
 0\le l_j,r_j\le a,\qquad 0\le u_j\le l_j,\quad u_j\le r_j
 \quad(1\le j\le m),\qquad
 0\le t\le\sum_j u_j .
```

It costs $`7m+2`$ inequalities on $`3m+1`$ variables. The projection is given by the displayed box and $`0\le t\le\sum_j\min(l_j,r_j)`$. Thus $`P_1+P_1=P_2`$. This is an explicit common addition to an already cheap target. Endpoints of each block are the five choices $`(l_j,r_j,u_j)/a=(v,w,0)`$ for binary $`v,w`$, or $`(1,1,1)`$. They can also be represented by the five perfect matchings of a fixed bipartite graph consisting of five internally disjoint three-edge paths with common endpoints. Exactly one path takes both end edges. The last interval can be implemented by separate intervals $`[0,u_j]`$ and addition, with all splits of a tied value allowed.

The lift itself is integral and totally dual integral. For a general signed linear objective, put the positive part of the coefficient of $t$ on its upper bound and the negative part in magnitude on its lower bound. This leaves just the independent triples with modified $`u_j`$ coefficients. Here are explicit integral certificates for one triple with coefficients $`c,d,h`$ on $`l,r,u`$. If $`h\le0`$, use $`u\ge0`$ and the appropriate endpoints of the box. If $`h>0`$, write $`h=h_l+h_r`$ nonnegatively, first assigning up to $`(-c)_+`$ to $`h_l`$, then up to $`(-d)_+`$ to $`h_r`$, then any remainder to $`h_l`$. Use these multipliers on $`u\le l,r`$. The remaining box support is

```math
 a\big((c+h_l)_++(d+h_r)_+\big)
 =a\max(0,c,d,c+d,c+d+h).
```

It is attained at one of the five choices. All multipliers are integral on integer inputs. The same certificates work with real multipliers for real prices. Equality in the certificates recovers the entire optimizing face, including both endpoints when the price on an interval vanishes. Every objective has an integral optimum by the endpoint description, proving integrality. No matching oracle or rounding step is needed. The indexed linear descriptions use $`O(m\log(2m))`$ bits, with coefficients and bounds of constant size.

Focus on the single inequality $i$ given by $`t\le\sum_j u_j`$ in the positive lift. For each binary word $`\sigma`$ choose $`c_j^\sigma=l_j`$ for a zero and $`r_j`$ for a one. Give the price $`t-\sum_j c_j^\sigma`$. Its value is zero on both summands and their sum. **Every** optimal dual uses $i$, because its coefficient on $t$ must be one after subtracting the nonnegative lower-bound multiplier.

In each copy let $`v_\sigma`$ have $`t=0`$, all chosen entries zero and all opposite entries one. It ties with the origin. The pair $`(v_\sigma,v_\sigma)`$ forces $i$. For distinct words the point $`v_\sigma+v_\tau`$ admits slack equal to their Hamming distance by setting each $`u_j`$ to its upper endpoint. Hence no rectangle in $`H_i`$ can contain two diagonal pairs. The $`2^m`$ rectangles determined by the upper prices suffice even for the whole forced relation. Indeed forced tightness means $t$ reaches the sum of minima in the positive image. Each summand then reaches its own upper bound and the coordinatewise minima have compatible choices, by equality in each superadditivity inequality for minimum. Choose those common sides.

Thus the full tied products for **one mandatory inequality** need exactly $`2^m`$ rectangles even with integral certificates and linear total size. Its maximal forced faces also number $`2^m`$ by the same argument and the upper-price cover. Removing the common copy returns the cheap target. The control tests exponential counts and whole ties, without asserting that these particular prices realize the correlation incidence table. The missing implication is a bound on the simultaneous splitting cost specific to the correlation ties that also charges inequalities under redesign.

## Checks

[Boxes.lean](Boxes.lean) checks the label count given the valid-set estimate and the column coverage and exclusion hypotheses. Its theorem uses `propext`, `Classical.choice` and `Quot.sound`. Use the toolchain and command in [the first proof](faces.md#verification-boundary) with `Boxes.lean`. Run `python3 -B programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/integral-pieces/products.py` for [87,380 ordered sign pairs and 2,375 block score tests](products.py). The polyhedral deductions remain hand proofs.
