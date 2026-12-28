# What a first-row observation and row ties recover

Use the [same ball laws](continuation.md) and the equivalence relation of [LOCAL's ties test](https://github.com/amcnamara/research-complexity/blob/354893a58a6e655c1118b5063c4f043848118d2e/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-ties/ties.md#a-row-without-an-observed-time-order) on queried checked roots, restricting with the balls. Horizontal steps tie their ends. Vertical steps separate them and two vertical steps have tied sources exactly when they have tied targets, including the inverse tests. Roots flagged $Y$ tie to each other and to no others. Drop the inventory and all prescriptions of nonisolated winners. These statements are consequences of the laws at effective logarithmic level.

* After **any retained first-row reading** the mean is at most half. Equality forces zero split under that reading.
* For the unconditioned laws, **zero split implies mean exactly half**. In fact unit corner mass and the two axis second moments can be recovered after further observations. This rules out the first counterexample in [the ordinary test](continuation.md#nonnegative-laws-and-two-distinct-failures), including any other way of adding ties to the same laws.
* The following single weighted objective has maximum at most zero. It attains zero on precisely the families with zero split.
```math
 L[(W_Y+U+2F)(2B-n)]. \qquad (1)
```
Here $`W_Y`$ counts first-row roots, $U$ counts uncovered nonisolates and $F$ missed eligible tail votes. These are sums of unary indicators. Thus (1) uses pairs, including their diagonal. The unweighted upper bound and its equality case for arbitrary tied laws with **positive** split remain undecided here.

## Conventions

All sums are formal. Expectation $L$ uses each joint observation separately. Equality in mass, written $`\doteq`$, continues to hold after any further indicated readings with enough room. In particular it may be tested against each term of a sum before adding. Follow names in the answers, retaining all ties on the union. The probability of a branch is the probability of its fixed readings, by restriction, so paths and fixed tests can be combined in either order.

By [two-way slot counting](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/reweight.md#recovering-the-two-counts-that-come-first), with $M$ checked roots and $A$ corners,
```math
 2cM-A+U\doteq n-1,\qquad D=A+U+2F\doteq n+1-2B.
```
A slot and its owner agree on joint readings, since cells in any common extension are equal or disjoint. A root is good if any eligible tail succeeds. Check its tails. It then certifies the letter rules, neighbours and commutation there. Write $H$ for bad checked roots. They each pay $`2(c-1)`$ or more in $`2F`$, by the same incidence test. In either direction the forward steps of good sources inject into checked targets, using reciprocal joins. The count of targets missing such an incoming step is $H$ in mass by summing the edges at each end. This count uses a bounded reverse test even at a bad target.

The [split penalty](https://github.com/amcnamara/research-complexity/blob/54727d893f05e7bbf031e208c3806b22afcdaa17/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/ball_moments.md#the-local-accounting-identity) is
```math
 P=L[(n-2B)(n+1-2B)]=L[D(D-1)]\ge0,
```
by multiplying the identities by the unary terms. Each unit of $D$ is an indicator. Count ordered pairs of distinct units, using two copies for each failed vote. An uncovered name forces two units after extending to a neighbour. Either the neighbour is also uncovered, or it has a bad owner since all joins from a good owner meet covered cells. Hence $`P=0`$ excludes $U,F$ and distinct corner pairs on support. These exclusions persist on every refinement. They do not on their own give unit corner mass.

## A retained strip costs one start in conditional mass

Take $`l=2\lceil\log_2(2^{15}n)\rceil`$. Fix a retained good list $`b_0,\ldots,b_l`$ ascending by uncut vertical steps. Count checked roots tied to $`b_0`$ with a good forward strip through height $l$, and keep horizontal steps between them avoiding a target with $X$. The trial up to a bad target is legitimate because each previous source is good. All tested heights tie their counterparts on the list by induction, so no cut intervenes. Let $S$ count starts, the strips without a kept incoming step. Then
```math
 L[S]\ge1. \qquad (2)
```

Here are details of the exact lower bound, following the supervisor's remote-coverage observation. The [carry telescope and edge cancellation](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md#coverage-on-a-large-circle) require only the two intact strips for each kept edge. Diamonds along the source align the heights. The multiplier word is preserved, as the target avoids $X$ at all heights. For the word of $`b_0`$, multiply the successive carry equations by the products of earlier denominators and later numerators. The sum of left carries with these weights changes by $`P_0d_0-Q_0d_l`$ on the step, for the numerator and denominator products and endpoint digits. Modulo $`m=\max(P_0,Q_0)\ge2^{l/2}`$, scale by the inverse of the smaller product, with a minus sign if $`m=P_0`$. Each strip now covers consecutive residues starting at this scaled value of the carry sum and of length the remaining digit in $`[1,6]`$. Each kept edge takes the first uncovered residue to the next beginning.

Write $`C_z`$ for coverage of residue $z$ in the word. For an arc $`(r,p]`$, the difference $`C_p-C_r`$ equals starts marked in it less ends marked in it, in mass. Mark a start at its beginning and an end just after its interval. Sum over endpoints of kept edges to cancel equal marks. Take $p$ the retained beginning and average $`r=p-t`$ over integer $`m/3\le t\le m/2`$. Write $V$ for the average $`C_r`$. Then
```math
 S-1\doteq R_*-V
```
where $`R_*`$ averages the sum of starts outside the arc or of another word, ends of this word inside it, and $`C_p`$ with the retained interval deleted. Both terms are sums of nonnegative observations. The average coverage over any at least $`m/16`$ residues is at most $`96n/m\le1/4`$, also after any further reading, since each name contributes at most six to the total.

Retain any contributing term of $V$, fixing its distant residue $r$. Use two disjoint backward arcs ending at $p$ and $r$, both of lengths averaged over integers in $`[m/8,m/4]`$. Apply the same cancellation. At least one interval covers each end, and each subtracted average costs at most $`1/4`$. The two sets of starts are disjoint, giving $`L[S-1]\ge1/2`$ there. Multiplying the identity by $V$ termwise gives
```math
 \tfrac12 L[V]\le L[V(S-1)]\le L[VR_*]\le\tfrac14 L[R_*].
```
The middle step uses nonnegative joint products in $`V^2`$. The last step conditions on each term of $`R_*`$ and uses the entire averaging range in $V$. This proves (2) with no distinct-height assumption.

## The price of a missing predecessor

Let $`T_b`$ count $X$ roots tied to $b$. In (2) all starts either carry $X$, lack a good horizontal predecessor, or have a good predecessor whose strip first reaches a bad cell at some height $`i\in[1,l]`$. For a **fixed** $i$ the latter charge is at most $H$. From a bad cell reverse exactly $i$ vertical steps through good predecessors, then take the horizontal step, test the retained class, the intact target and the original first failure. This is a partial inverse on joint readings, so summing over both endpoint names bounds that charge. If the list has distinct classes, only the one height tying to the bad cell can occur, and the sum over all heights costs only $H$. In general the argument gives
```math
 S\ \le\ T_{b_0}+(l+1)H
```
in conditional mass, with $2$ in place of $`l+1`$ for distinct classes.

For example, take heights with ties alternating modulo two and no $Y$. Give a column one bad cell at height $l$ and its right neighbour no break. On a sufficiently long stretch with horizontal steps to targets without $X$, the bases at heights $`0,2,\ldots,l-2`$ in the right column all have the same retained class. Their left predecessors charge the very same failure at different distances. This is a local test of the inverse, not a global law. Only the strip incidence and tie tests are asserted in this example. No verdict about actual multiplicities in a global law follows from the partial inverse alone.

Now retain a $Y$ root $b$ and try the forward list until length $l$, stopping before a new $Y$. Stop also on any bad cell, which already pays at least two. Until a wrap, all the classes on the list are distinct. A repeat can be pulled back by the inverse tie tests to tie an intermediate unflagged root with the initial $Y$. Thus a completed list has $`T_b=A`$, and (2) gives $`L[D]\ge1`$ since $`2F\ge2H`$ in mass. This covers a broken predecessor at the last tested height. When the next **target** is $Y$ we use the short segment instead and never continue the comparison across that cut.

If the trial wraps early, the observed signs from first to last row include a zero, at some $z$. Indeed they start nonnegative, end nonpositive, and cannot jump over zero. The horizontal identity on good-to-good edges is
```math
 {\bf1}_+(hx)+X(hx)={\bf1}_+(x)+Z(x)
```
where $Z$ indicates zero sign. Summing within the class of $z$ gives $`1\le L[T_z+4H]`$. At most $`2H`$ source mass and the same target mass are omitted, and each omitted side costs at most two per name. To bound $`T_z`$ by $`T_b`$, go along the observed list. Good vertical sources preserve $X$, and incoming good edges into each next class must come from its preceding class by reflection of ties. Thus each increase costs at most the missing incoming mass there. These target classes are **distinct**, so $`T_z\le T_b+H`$ in mass. Hence $`L[D]\ge1`$ also on this branch since $`2(c-1)\ge5`$. Average over branches.

The same mean bound holds with an additional nonisolated winner retained. Summing against those indicators in the law with $b$ gives the supervisor's implication
```math
 0\le 2L[(B-1)(D-1)]
   =(n-1)L[D-1]-L[D(D-1)].
```
This proves the first assertion.

## Recovering the missing unit with zero split

Assume $`P=0`$. Now $`D=A`$ on support. All roots are good, so all moves are available and invertible under bounded tests. Write $`W_X`$ for first-column count. We use the simultaneous step from [LOCAL's second moving root](https://github.com/amcnamara/research-complexity/blob/354893a58a6e655c1118b5063c4f043848118d2e/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-ties/ties.md#a-second-moving-root), keeping the masses variable throughout.

For **every** retained root $b$ one has $`L[T_b]\ge1`$. Try the forward strip until just before a wrap. If this fails, try backwards from $b$ without crossing the cut, using the ascending list if successful. On either completed list (2) suffices since $H$ vanishes and $`T_b`$ transports unchanged between successive retained classes. Repeated classes cause no loss now. If both trials fail, the observed segment from a first row to a last row contains a zero. The same horizontal identity and transport give the unit.

Two distinct tied first-column roots cannot occur. For detail let $a$ be such an ordered pair, and sum over these pairs and roots $x$ tied to them. Reindex by moving all three vertically. The restriction to these triples is preserved and reflected. With $N$ the negative-sign bit, the vertical identity
```math
 N(vx)-N(x)=Z(x)-Y(vx)
```
shows that the sum of $`Z(x)`$ is zero, since arrival in $Y$ would produce two distinct corners. Moving just $x$ horizontally equates this sum to that of $`X(x)`$. The diagonal with $x$ the first member of $a$ excludes the pair. Hence after any observation of a tied first column, it contributes exactly one and no other one can occur.

The last sentence alone does **not** bound the unconditioned sum of many mutually exclusive indicators in a family of small marginals. Here is the additional argument. In laws with $b$ retained subtract from each smaller table the sum of its joint entries with one tied first column. The [strip lower bound above](#recovering-the-missing-unit-with-zero-split) at **each** further observation makes the resulting entries nonpositive. Reverse the subtraction, giving nonnegative tables of total mass $`L[T_b]-1`$. If the mass is positive, normalize. In these tables no tied first column is possible by the preceding pair exclusion and the diagonal. The retained $b$, good-root properties, restriction consistency and all tie conditions persist since every new positive entry had positive original probability. Apply the same strip lower bound once more with $b$ retained. This contradiction proves $`L[T_b]=1`$ at every affordable conditioning, including after one additional corner test.

Now sum over all tied pairs $`(b,x)`$. Move only $x$ horizontally and then move both vertically, using the sign identities. With or without one external corner indicator this gives
```math
 M \doteq \sum_b T_b
 \doteq \sum_{b\sim x} Z(x)
 \doteq W_Y^2.
```
The first sum ranges over checked roots, and all ordered pairs in $Y$ are tied, including the diagonal. Under a retained $Y$ the first assertion and corner pair exclusion give $`L[A]=1`$ since $`T_b=A`$ there. Consequently $`L[W_Y^2(A-1)]=0`$ by conditioning on both first-row readings. This yields $`L[M(A-1)]=0`$. Substitute the unsigned count and $`A(A-1)\doteq0`$ to get $`(n-1)L[A-1]=0`$. Thus
```math
 L[A]=1,\qquad L[M]=L[W_Y^2]=L[W_X^2]=s^2 .
```
For the last equality sum both sign identities without a tie restriction, also against each unary axis term. The proof works after retaining any affordable further observation.

## Weighted objective and remaining case

For each contribution to $`W_Y`$ we proved $`L[D-1]\ge0`$ after retaining it. For each contribution to $`U+2F`$ the bound is at least one by the neighbour or tail test. This proves the sign of (1). If equality holds, $`U,F`$ vanish and every positive $Y$ reading forces zero conditional split. Any pair of distinct corners already includes a $Y$ reading, so the global split vanishes. Conversely zero split gives equality by the conditional conclusion of the preceding section. An accepting square supplies the extremal value, using its true rows.

This argument identifies a concrete loss in trying to use the unweighted mean. Without the split hypothesis a retained first column need not exclude a second one in its class. Subtracting the observed unit after size bias can leave other first columns there. Also, (2) only pays for starts in the chosen class. An arbitrary retained list need not start at a $Y$ class. No identity here replaces its first-column mass by $A$ in the presence of multiple corners or missing edges. This differs from the [ordered prefix identity](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md#charge-failed-steps-explicitly).

## Level

For example $`\min(n,10^6(c+2)(l+2))`$ suffices at large sizes. If the level is full, use the actual integer defect in a common extension. For the local proofs one path of length at most $`2l+2`$ including tail tests costs at most $`(2l+3)(c+1)`$ centres. The first trials use at most two paths. An intact edge uses two more with their horizontal confirmations. A start or end needs the adjacent strip and predecessor or successor. A broken inverse goes back once and repeats those tests. Even with both arc readings, two products and reverse checks, one hundred such paths suffice per application of (2). The moving triples and slot counts use fewer than ten more paths per application. The subtraction uses one extra name per entry. Reserve the budget for a full additional application to the residual tables and for testing each asserted identity against the indicated extra readings. Ten copies of the preceding bounds fit the displayed allowance. No comparison or summation presupposes a sample of all names.
