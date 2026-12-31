# Paying for common lift directions after regrouping inequalities

**Supervisor working result · [faces](../../../../../OBLIGATIONS.md) · Open for $V$ and $G$.** In the unrestricted two-lift model a common choice of directions can certify many deletions. Starting from **any minimum pair**, adding at most $6m$ inequalities makes the test using individual inequalities certify at most one deletion per block, even with free choice of certificates. Adding the slacks in pairs restores any single original family of directions up to a factor of three. The surviving test charges these sums against real inequalities. Its rate at minima remains unresolved.

## A two-layer test at one node

Use the [join](../tickets/ir-lift/deletion.md#a-face-offering-many-tests-in-series) at `ab6cd2766ddd1128a836b1289ed1ae8088ce63b2`. Take $`p=2^\ell`$ blocks with $s$ free indices and two additional indices $e,f$ per block. Thus
```math
       k=s+\ell+3,\qquad n=m-k\ge p(s+3),\qquad s\ge1 .
```
The initial exposure leaves one full base projecting onto $`C_n`$ and $p$ competitor blocks. Keep the ambient coordinates through all block exposures. Write $`c_*`$ for a base point, $`c_B`$ for the selected block's point with word $`B\subseteq[s]\cup\{e,f\}`$ and $`v_B=c_B-c_*`$. The original flag coordinate $r$ is zero on the base and one on all competitor points. The block has its own linear readings of its constant one, singles and pair products, all vanishing on the other parts.

For $`A\subseteq[s]`$ let $`L=A\cup\{e,f\}`$. Use the price $`w_A`$ zero on the other parts with value $`-H_A(B)`$ on this block, where
```math
 H_A(B)=1-t+\binom{t}{2}=\frac{(t-1)(t-2)}2,\qquad t=|L\cap B|.
```
This is a legal quadratic reading with zeros exactly on layers one and two. Subtract a small positive multiple of the block's own constant to get $`q_A`$. This drops just that block of the target. Use the same prices on the two current summands $`Q_0`$ and $`R_0=C+Q_0`$, with $C$ the remaining target. A sufficiently small perturbation only shrinks each maximizing face by finiteness of the projected vertex lists.

In the current positive lift let $`T_A`$ and $`I_A`$ be the remaining inequalities tight throughout the maximizing preimages at $`w_A`$ and $`q_A`$. Thus $`T_A\subseteq I_A`$. Write $D$ for the direction space of the affine hull of the current positive lift, $`\pi`$ for the linear part of its projection and $`S_i`$ for the linear part of slack $i$. All equations and all old exposures are in force.

**A rigid normalization.** Consider any nonnegative combination of the $`S_i`$ supported on $`T_A`$ that vanishes on $`D\cap\ker\pi`$. It induces a linear functional $g$ on $`\pi D`$. If nonzero on some $`v_B`$, it can be scaled positively to satisfy
```math
                         g(v_B)=H_A(B)\quad\text{for every } B.         \qquad (1)
```
Indeed choose any $`z_A`$ maximizing on $`Q_0`$ at $`w_A`$. Evaluate the combined slacks at preimages of $`c_B+z_A`$ and subtract their value at a preimage of $`c_*+z_A`$. The latter value is zero. The difference is $`g(v_B)\ge0`$ and is zero whenever $`t=1,2`$. This argument allows unbounded fibers. The difference is quadratic in the block bits. Fix all bits outside $L$. If its constant term is $c$, all the singleton coefficients in $L$ equal $`-c`$, and every pair coefficient in $L$ equals $c$. There is a pair, and its coefficient cannot depend on the other bits since the total degree is at most two. Hence $c$ is common and positive for a nonzero restriction. This proves (1). At least one such combination exists, by pulling back $`-w_A`$ and using optimal nonnegative multipliers at the attained finite optimum. Every row with positive multiplier is tight throughout the face.

## A charge that allows sums of slacks

Draw $A$ with probability $`\mu(A)=2^{s-|A|}/3^s`$, the first marginal of a uniform disjoint pair on the **free** indices. Let $`f_i=\Pr(i\in I_A)`$. At this node use any finite list of families. Family $j$ has a subset $`\mathcal F_j`$ of the tests, a list of readings $`R_{jh}=\sum_i b_{jhi} S_i`$ with nonnegative coefficients, and the following witnesses.

* For each $`A\in\mathcal F_j`$ give a nonnegative combination of these readings as in (1). Every physical row used with positive coefficient must be in $`T_A`$. Omit unused readings.
* For each $`B\subseteq[s]`$ give **one** $`d_{jB}\in D`$ projecting to $`v_B`$ with $`R_{jh}(d_{jB})\ge0`$ for every reading. The direction can depend on the column and family. It need not itself be the difference of feasible witnesses. Only the combination in (1) has to work on the two extra indices as well.
* Charge each reading to one actual index $`i(j,h)`$ with $`b_{jhi}\gt0`$. For family weights $`a_j\ge0`$ require
```math
            \sum_{j,h:\ i(j,h)=i}a_j\le f_i\qquad\text{for every }i .
```

Then
```math
 \mathbb E |I_A|\ \ge\ (3/2)^s\,\eta,\qquad
                  \eta=\sum_j a_j\mu(\mathcal F_j).                  \qquad (2)
```

For each family, factor (1) on the free columns using the coefficients of its combinations and the nonnegative evaluations of its readings. Every disjoint pair in its rows has value one, so some product is positive. No product is positive on any singleton hit. The disjoint pairs covered by one product therefore form a valid set in the sense of [Kaibel and Weltge, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). Their cap is $`2^s`$. To see it directly, split by last bits into $00,01,10$ and drop those bits. The latter two projected lists cannot overlap since that would give a crossed singleton. The union of the first with either other list is valid on $s-1$ bits. Their two union sizes sum to at least the original list size. Induct from one empty pair. Thus family $j$ uses at least $`(3/2)^s\mu(\mathcal F_j)`$ readings. Multiply by $`a_j`$, sum and use the physical charge constraints.

**One actual descendant.** Impose both maximizing equations at the selected price and replace the tight inequalities by equations. Nested exposures count each original row at most once. Let $`\bar\eta`$ be the average over the $p$ stages of expected $`\eta`$ at their actual reached nodes. Take the expectation along this one random path and select one realization. The cost from an original pair of size $M$ is at most
```math
                     M-p(3/2)^s\bar\eta .                              \qquad (3)
```
Finally project to the retained singles and pairs. Support deficits on the two summands add, so the support difference is exactly $`h_n`$ at all real prices. The readings are proof witnesses. No extra inequality or nonlinear operation is used in this child.

At $`M=V(m)`$ compare the loss with $`M(1-f(n)/f(m))`$ in the [record test](../../../SPRINT.md#the-test-at-a-hard-length). For each fixed $`A_0\ge4`$ with no upper limit, a sufficient condition is $`\bar\eta\ge m^{-\beta}`$ at the relevant records for some fixed $`\beta\ge0`$ with
```math
 s=\left\lceil\frac{(A_0-2+\beta)\ln m+2\ln\ln m}{\ln(3/2)}\right\rceil
```
and $p$ the largest power of two at most $`m/(2(s+3))`$. Then $`k=O(\log m)`$ and (3) saves $`\Omega(m^{A_0-1}\ln m)`$, beating $`A_0 kM/m`$ on records tending to zero after normalization. The same calculation with $`A_0=3`$ suffices for cubic, or omit the $`2\ln\ln m`$ for $`m^3/\log_2^2(2m)`$. A fixed fractional loss needs $`p(3/2)^s\bar\eta\ge\delta M`$ at all large minima without a polynomial promise. There is no proof of these premises.

## A change costing six inequalities per free bit

Here is a limitation **when each reading is an individual physical slack**. Start with any original pair $`Q,R=C_m+Q`$ before the join exposure, including one attaining $`V(m)`$. For each block and each free index $h$ of that block, add the same segment on both sides with generator
```math
              d_h=2v_{\{h\}}-v_{\{e\}}-v_\varnothing .
```
The generator has flag zero, is killed by the join price and by other block tests, and satisfies
```math
        H_A\text{ evaluated linearly on }d_h
        =2H_A(\{h\})-H_A(\{e\})-H_A(\varnothing)
        =1-2\mathbf1_{\{h\in A\}} .                                    \qquad (4)
```
In (4) the linear functional means any one normalized as in (1). The current price $`w_A`$ has the opposite sign and its perturbation keeps that sign.

On the negative side use a separate $`0\le Z\le1`$ for each segment. On the positive side write $x$ for the old projected point and choose $`\rho(x)=a+\epsilon r(x)`$ strictly between zero and one on all of $R$, with $`\epsilon\gt0`$. This is possible by boundedness of the projected body. Project to $`x+\sum_h Z_h d_h`$ with the sum over all these segments. For each use two new variables $Z,V$ with four nonnegative slacks in this order,
```math
               V,\qquad Z-V,\qquad 1-\rho-V,\qquad \rho+V-Z .           \qquad (5)
```
They imply both interval bounds by addition. Every allowed $Z$ extends by $`V=Z(1-\rho)`$. This product describes a witness only. All inequalities are affine. The new total cost is exactly $`M+6ps\le M+6m`$. The represented bodies have gained the same summand and the target is unchanged.

At every reached node before its block is tested, the current segment is free at fixed old lift point. Both $Z,V$ can vary independently in the affine hull by using a strict interior choice. At $`w_A`$ and $`q_A`$, if $`h\notin A`$, the whole face has $`Z=V=0`$, with precisely the first two rows tight. If $`h\in A`$, the whole face has $`Z=1,V=1-\rho`$, with precisely the last two tight. No earlier test on another block interferes with this.

Every combination (1) is **forced** to use both of the tight rows for each $h$. Indeed, on a pure $V$ direction its value must be zero, so their two coefficients agree. On a pure $Z$ direction its value must be (4), so both coefficients are one. This holds even for a minimal positive dependence sensing just one column, by the two-layer normalization.

If a family contains two different sets $A$, choose a differing $h$. Its list must use both the first and third physical rows of (5). On **every** lift direction projecting to any $`v_B`$, the sum of these two slack derivatives is $`-\epsilon`$ since $r$ kills every segment generator. They cannot both be nonnegative. Thus each nonempty family has just one row test, regardless of certificate, column directions or preimages. Fix any one $h$. The families using the first slack have total weight at most $`2/3`$ by its removal frequency. Those using the third have total weight at most $`1/3`$. As $`\max_A\mu(A)=(2/3)^s`$, the physical-slack right side of (2) is at most **one**. This upper bound concerns the certificate, never the actual number of deletions.

## How the obstruction breaks

For **one** original family of weight $a_0$ carry over all old readings and coefficients on the old part of the lift. For each current segment use the sum of its first two slacks or the sum of its last two, or both as needed. For a given test add just the sum corresponding to the tight pair with coefficient one. These are the interval slacks $Z$ and $`1-Z`$. They supply exactly (4). The old functional vanishes on every generator from another **still free** block, since all points of that block and the base translated by the same maximizing negative point win at $`w_A`$. Earlier segments have fixed $Z$. Thus on the enlarged direction space the new combination is exactly the old visible functional applied to the new projected direction. It kills every new hidden direction.

Lift the original family directions with all $Z$ increments zero. For earlier segments keep the forced $V$ identity, and for free segments use any $V$ increment. This is possible since at each old point all the free factors admit simultaneous strict interior choices and all earlier factors extend affinely. The two added readings per current segment have zero derivative on these directions. Charge them to the first and third slots respectively, omitting unused readings. Old removal frequencies are unchanged because the entire old maximizing preimage still extends. Weight $`\min(a_0,1/3)`$ suffices and retains at least a third of the old weight for a nonempty family, as $`a_0\le1`$. This comparison is for a single family. Different families could compete for the new slots.

Complete redesign can simply drop all the segments on both sides, including after following the same block path, since both projections received exactly the same summand. Thus dropping the added systems pays for the initial excess and gives **zero** net credit over the original pair. Starting at a true minimum, the excess $`6ps`$ is $`O(m)`$. For $`k=\Theta(\log m)`$ it is even $`o(kV(m)/m)`$, since a lift of the full-dimensional positive body needs at least $`D_m`$ rows. Indeed a direction in the affine hull killing every slack must project to zero by boundedness. This is still a supplied-pair obstruction. A conclusion about every minimizing pair would require an additional argument.

**Reopening test.** At a true record force enough simultaneous nonnegative directions for charged sums in (2), or use the incompatibilities to produce a cheaper presentation on that very path. An appeal to near minimality alone cannot justify doing this with the individual slacks. The missing estimate is on $`\bar\eta`$ after regrouping. Even a failure for one chosen join would leave other exposures available.

## Attribution and verification

The [earlier conflicts test](conflicts.md) uses actual preimages and counts inconsistent column sets per inequality. Here the column witnesses can be arbitrary affine-hull directions, and one nonnegative reading can combine physical rows. The [positive dependence argument](../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-barycentres/circuits.md) at `eeb4e5807b341e9c669e870a66f6f60945b5a80e` counts fresh supports after fixing old rows and measures changes on those rows. Its rank alternative gives no simultaneous direction for our tests. The [endpoint obstruction](../tickets/ir-endpoint/adaptive.md) at `131937f7fc4cbdba5667b0bdcf729ce3ab35031f` covers adaptive short projections and one inherited reweighting at larger excess. The example above concerns one join and allows all choices of its block order and row tests. The [hour-one comparison](2026-12-31-161230-hour-one.md#review-prior-work-and-verification) records the distinct Boolean stability hypotheses. No priority or class conclusion follows.

[BlockDirections.lean](BlockDirections.lean) verifies the coefficient calculation, both forced weights, the directional incompatibility, the two regrouping identities and the capacity addition. [Exact checks](direction_checks.py) cover 87,376 block entries, 1,538 generator evaluations, 3,279 disjoint pairs and 2,122 switch positions or directions. The lift geometry, factor count, projection argument and rates are hand proofs awaiting scrutiny. The unrestricted estimates stay **Open**.
