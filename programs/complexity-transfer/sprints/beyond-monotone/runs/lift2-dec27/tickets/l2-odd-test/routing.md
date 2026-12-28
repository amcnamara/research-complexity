# One block at a time suffices after a change of order

**SUPPORT · circuit · candidate hand theorem.** At all sufficiently large orders the [single-law question](exposure.md#experiment) has the following equivalent form, preserving the two exponents **separately** up to vanishing losses. This uses a different reduction from [the one-order modular construction](restricted.md). It also gives an obstruction to treating the remaining positive inputs as an intrinsically easy instance on account of their small fraction.

Fix **any** positive integer function $`b(P)=P^{o(1)}`$. For each admissible matrix permit an arbitrary partition into $b(P)$ blocks, chosen before the law. For each **individual** block $J$ in this partition and every paired law, ask for a test with both signs allowed elsewhere and only positive inputs on $J$. Use [the signed input accounting](restricted.md#statement), counting every physical gate including all unary complements. The test may depend on the block and the law. There is no requirement to succeed simultaneously with one test, or even to use a common ordering of the other inputs. One may require balanced blocks. The converse below needs only that the blocks cover all positions, with overlaps permitted.

* If fully monotone tests of size $s(P)$ and advantage $`\gamma(P)`$ exist for all the matrices and laws, these block tests exist for **every** partition at the same cost.
* Suppose such block tests exist at all sufficiently large orders with $`s(P)=O(P^\sigma)`$, $`\gamma(P)=\Omega(P^{-\eta})`$. At each sufficiently large smaller order $`P_0`$ the original problem has a fully monotone test of size at most $`P_0^{\sigma+o(1)}`$ and advantage at least $`P_0^{-\eta-o(1)}`$. In fact there is no extra gate or loss of advantage relative to the test used at the enlarged order.

Thus this question with individual blocks is equivalent both for **some** fixed polynomial and for the strict inequality $`\sigma+2\eta\lt6`$. For instance one may take $`b(P)=\lceil 2^{(\lg P)/\sqrt{\lg\lg P}}\rceil`$, much larger than needed for the same-order construction. The finite statement uses only the orders indicated below. An arbitrary sparse sequence of available orders does not imply coverage at all orders. This is a change of scalar matrix dimension. It does not substitute a different graph or charge at a given host budget.

## Place one fixed list in many possible slots

Take the smaller complementary matrix at $`P_0`$ and put $`g_0=\lceil\lg\lg P_0\rceil`$, $`d_0=g_0+1`$, $`h=3P_0+2d_0+1`$, $`q_0=2h+g_0`$. At the larger $`P\ge P_0`$ take $`g=\lceil\lg\lg P\rceil`$, $`d=g+1`$. We first construct the ordinary independent-endpoint list with parameter $P$ **before** orthogonal augmentation.

View the smaller matrix as an ordinary list of rank $`h+d_0`$. Its positives are independent $h$-sets spanning a complement to the designated $F$ and containing the target in their span. Their complements are independent $`(h+g_0)`$-sets spanning a hyperplane through $F$ missing the target, by [the parent basis calculation](https://github.com/amcnamara/research-complexity/blob/fbb8ebc3faa931178eea409e656ea0255df6c483/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-basis-gap/duality.md#the-scalar-test). Add $`g-g_0`$ independent new designated unit directions, each with one variable copy. These copies are low at positives and high at negatives, giving the required endpoints at gap $g$. There are $`n=q_0+g-g_0=2h+g`$ variable labels to place. The target and old designated columns stay unchanged.

Choose a power of two $N$ with $`j=\lg N`$, $`l=j(j+1)/2`$, satisfying

```math
 N\ge b(P)n,\qquad h+N(l+1)\le P . \qquad (1)
```

Pad the $n$ variable labels by zeros to a list $`a_1,\ldots,a_N`$. Keep the designated columns, but **replace** the variable labels by the following fixed matrix columns. Use a reversed binary sorting network on $N$ positions with $l$ layers of disjoint comparators, for instance the [network in the parent](https://github.com/amcnamara/research-complexity/blob/fbb8ebc3faa931178eea409e656ea0255df6c483/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-basis-gap/duality.md#exact-equivalence-and-one-sided-weak-testing). It specifies the possible straight and crossed settings of each pair. No sorting gates are asserted free inside a test. Here the network specifies the **matrix**, and settings will be fixed input constants in a restriction.

Give every wire $s$ at each level $`i=0,\ldots,l`$ a new axis $`e_{i,s}`$, altogether $`T=N(l+1)`$ private axes. Use these variable columns.

* At level zero use $`e_{0,s}+a_s`$, always enabled in the restriction.
* At level $`i\ge1`$ each output $s$ of a pair can receive either of two input wires $u$. Supply both $`e_{i,s}+e_{i-1,u}`$ columns. Enable one per output with the two choices forming the chosen permutation of the pair.
* At level $l$ also give one slot column $`e_{l,s}`$ for each $s$.

This uses $`N+2Nl+N=2T`$ variables. Add $`P-h-T`$ independent filler axes with two copies each, one high and one low, and $`2h+g`$ zero variables, all low. Thus the total number of variables is $`2P+g`$. The selected $T$ helper columns have triangular private pivots. Contracting them identifies slot vectors with the propagated labels, in the specified permutation. The ambient rank is $`P+d`$ since with all slots available the old full rank is recovered, and fillers supply their own directions. The designated columns are independent.

Any given $n$ of the $N$ slots can receive the first $n$ labels in some known order. Run the **forward** sorting network on the indicator of those slots, with ones first. Record swaps with any fixed tie rule. The flagged slots are carried to the first $n$ positions. Reverse those settings to get the desired route. The resulting ordering among these slots only dictates which wire goes to which slot. Once the slots are chosen no setting depends on the small input.

Now apply [orthogonal augmentation](exposure.md#an-admissible-law-with-scattered-relevant-positions) at parameter $P$ to this whole list once, retaining those $N$ slots as variable positions. This gives an admissible complementary matrix at exactly $`H=3P+2d+1`$. It is fixed **before** any choice of partition.

## Use the partition against the signed test

Among any $`b(P)`$ covering blocks, one $J$ contains at least $`N/b(P)\ge n`$ slots. Choose $n$ of them. With the routing just fixed, write $`E(u,c)`$ for the larger variable word on small input $u$ and common bit $c$ for the gap-padding positions. Enable only the helper and filler choices described above and the prescribed augmentation constants outside those slots. All changing bits, including padding, occur in $J$, each as a positive wire or a fixed constant. Contraction recovers the smaller list with padding. Enabled size and rank each increase by $`P-h`$ before the augmentation and by its fixed number of new pivots in the augmentation. Hence $`E(X,0)`$ is positive and $`E(\bar X,1)`$ is a required negative.

For **any** small positive law let the large positive law be the equal mixture

```math
 E(X,0),\qquad \overline{E(\bar X,1)} .
```

It is legal by complementarity. Choose the promised block test $T$ for this law and $J$. On smaller variables form the two restrictions

```math
 T_0(u)=T(E(u,0)),\qquad
 T_1(u)=T(\overline{E(\bar u,1)}) .
```

The double complement leaves just the original positive input wires in the chosen slots, even in the second restriction. Outside $J$ all literals are constant separately in each orientation. Each restriction is fully monotone of size at most $`|T|`$. The constants outside $J$ differ **between** orientations. This is why one uses both in the large law.

In the first orientation, $`T_0(\bar X)\le T(E(\bar X,1))`$ by raising only the padding positions. In the second, $`T_1(\bar X)\le T(\overline{E(X,0)})`$ by the same argument after complementation. These comparisons do not reverse or change any signed outside literal. Consequently

```math
 \tfrac12\left(\Delta_{\rm small}(T_0)+\Delta_{\rm small}(T_1)\right)
 \ \ge\ \Delta_{\rm large}(T).
```

Select the better restriction at design time. No additional OR, selector, or fan-out cost occurs. This argument permits the partition to be chosen adversarially after seeing the matrix. If the partition could be changed in response to the law, the choice of slots and then of the law would no longer be justified.

## Orders and first missing implication

For every sufficiently large $`P_0`$ divisible by 16, put

```math
 \epsilon=\sup_{P'\ge P_0}\frac{\lg b(P')}{\lg P'}
             +\frac{10\lg\lg P_0}{\lg P_0},
 \qquad P=16\left\lceil P_0^{1/(1-\epsilon)}/16\right\rceil ,
```

where the supremum is over admissible orders. Then $`\epsilon=o(1)`$, $`P=P_0^{1+o(1)}`$, $`P_0=o(P)`$ and $`P/b(P)\ge P_0(\lg P_0)^{10}`$. Take the largest power of two at most $`P/(4(\lg P)^2)`$ for $N$. We have $`N(l+1)\le P/4`$ eventually. Also $`N/b(P)\ge P_0(\lg P_0)^{10}/(8(\lg P)^2)`$, exceeding $`2h+g`$ eventually. This proves (1) and the two exponent claims by substitution.

This is a limitation on using the small number of positive-only variables as a reason to expect an easy algorithm. Testing the smaller block with arbitrary signed access elsewhere still has to handle whole smaller instances hidden behind fixed settings, at almost the original order. It leaves open both the weak tests themselves and a lower bound against unrestricted monotone recombination. The [same-order construction](restricted.md) is useful separately when rescaling the order or the available size sequence is not justified.
