# Constant records on each cut can coexist with the entire decision

**Countertest on the previous laws.** Use the [one-port laws](../l3-weak-cuts/balance.md) at `0290388e5ba7ff4cd88fd8e5ebc6799e9c8cfdf6` and the [two counts](scores.md). Start with **any** order-compatible full residual receiver of joint positive producer size $`s`$, length $`T=O(P)`$ and $`R`$ disjoint conflicts. We give another such receiver with

```math
 T'=O(T+1),\qquad R'+1=O(R+1),\qquad
 s'\le C s+O(P^4)
```

for an absolute fixed copying factor $`C`$. Every single producer admits its own almost bisecting physical cut with **one possible crossing record** on the union of the supports of the two laws. This counts both directions and every raw bypass. There is no need to omit filters. The output tables have unrestricted crossings. The receiver still answers all of $`X,Y`$, including words that do not resemble a sampled layout at all.

This is a transfer with size slack. It shows why a lower inference based only on cheap individual records on these laws, with arbitrary unrelated cuts, would have to solve the general score problem up to that slack. We do not assert the existence of an unrestricted sublinear-conflict receiver.

## What the unmarked ports tell us

For clarity we detail the local convention of [the permission placement](../l3-weak-cuts/balance.md#single-ports-at-two-sites). Call the one optional star per data socket marked. Denote their vector by $`z`$ and all other raw bits by $`u`$. Each active data path has two permission positions, one at the initial and one at the far endpoint. Exactly one is enabled for a label. Two paths linked by a core path make one product. There are $`D`$ products in a sampled layout. Thus $`|z|=2D`$. On both laws all inputs have one common total weight $`w`$.

The socket's programmable linear relation uses binary coefficient gates with allowed wire pairs $`(0,0),(1,\alpha)`$ for $`\alpha\in\{0,1\}`$. The star for $`(1,1)`$ is an unmarked positive test of coefficient one. On a valid encoding the supply variable occurs with nonzero coefficient in some equation precisely at a sender, since elsewhere it is free in this local relation. The separate supply distribution tree is fixed. Let $`s_i(u)`$ OR the indicated flags in the supply column at socket $`i`$. This is a positive bounded-size test. The integer

```math
                     W(u)=|u|+2\sum_i s_i(u)
```

is strictly increasing on comparable distinct unmarked words and equals $`w`$ on both supports. Require $`W\ge w`$ as one lower check and $`W\ge w+1`$ as its paired upper check. On $`W=w`$ the opposite of any unmarked bit is available by threshold $`w`$ on the same sum with just that raw occurrence removed, retaining even its uses in the $`s_i`$. This costs $`O(P^3)`$ for all unmarked complements by positive triangular counts. Thus **any signed computation on unmarked inputs** can be simulated positively on this slice at most doubling its binary size, using both rails and exchanging them at negations. Outside the slice the resulting function remains positive.

Here is a specific unmarked syntax check sufficient for the transfer. It need only recognize a superset of the sampled encodings on which the same sign rule holds.

1. Check the fixed pins, stem, tree relations and unused legs of [the installation](../l3-weak-cuts/host.md#one-bit-with-two-hard-controls), including all mandatory zero stars at the marked sockets. Check auxiliary choices and the forms of the two hard pieces, reading their permission bits. Require failure of the first and success of the second by the [signed cubic feasibility bound](../l3-projected-budget/budget.md#physical-circuit-cost) at unit one.
2. At each data socket check each coefficient relation and the fixed copy and XOR wiring. Read its local homogeneous relation by testing the at most seven-bit boundary values. Identify its role and used incidences. At a sender the supply is the sum of local and returned coefficients and the request equals the returned one. At a receiver the request is their sum and the contribution the returned coefficient. A far endpoint joins its coefficient to its single active wire. A transit joins two wires, with coefficient zero. Unused incidences are zero as in the placement. These relations distinguish all incidences being used, by their projections onto the data wires and the supply, request and contribution. Check the core equality relays, including the two endpoint requests per core path.
3. Require a disjoint union of paths in the data graph pairing each initial with exactly one far end and in the remaining core pairing each sender with exactly one receiver. Require no stray active components. One can form the two reachability tables by successively allowing each vertex as an intermediate, with cubic binary size. Check degrees, endpoint types and counts in each component and recover all relevant endpoints. No need to verify the walk samples, processing order or the probabilities of the controls.

This uses only $`u`$, because **the optional marks at the permission vertices are the sole unchecked bits**. On the fixed subcubic implementation every equation has fixed position, including its coefficient gates. Even if some row order is redundant the relation itself identifies the roles. The syntax and all triples of associated endpoints can be computed with $`O(P^4)`$ gates, allowing explicit enumeration of four endpoint indices. Every constant-size operation is at the fixed graph parameters. Use one lower check for syntax and an identically zero upper mate.

## Finitely many local checks

Split the designated marks into eight classes of sizes differing by at most one. For each of the $`K=\binom84=70`$ unions of four classes, use the physical cut putting all unmarked bits and these four classes on the local side. Each side contains half the marks up to a bounded error. Assign every product to the first such union containing all four of its permission positions, by the recovered unmarked data. Assign every unused mark to the first union containing it. This assignment may depend on $`u`$, but the **cuts themselves are fixed** before input. Every condition selecting an assignment or its opposite uses the unmarked simulation above.

For each union make the following positive tests in addition to the unmarked ones.

* A lower flag $`L_j`$ requires at least one enabled mark in each assigned endpoint pair. An upper flag $`U_j`$ detects both marks enabled in any assigned pair or any assigned unused mark high. Conditional AND tests use the opposite of the **unmarked assignment condition**. For impossible assignments the requirement is vacuous.
* Compute the parity bit $`p_j`$ of the products assigned to this union. On a valid input both rails of each label are local. A product has one rail given by AND of the one rails and the other by OR of the zero rails. Unassigned terms use rails for zero. XOR by folding equality and difference costs six gates per step for both rails. These formulas define positive functions on every word.

All lower and upper flags, including the two unmarked pairs, now have a common number $`H=K+2`$. Denote their sums by $`l`$ and $`u_1`$ respectively. On the laws every lower flag is one and every upper flag is zero. Conversely if $`l=H,u_1=0`$, the weight checks force the correct unmarked slice, so syntax is genuine. Each selected path has exactly one permitted choice, and unused marks are zero. The [full sign proof](../l3-weak-cuts/host.md#exact-signs-and-fixed-responses) gives precisely

```math
               \text{accept}\quad\Longleftrightarrow\quad
                 p=\sum_{j=1}^K p_j\ \text{ is even}.
```

In particular a middle-score example on these laws alone uses $`a=b=p`$ with at most $`K`$ pairs. Every producer is local. The total count tables can recover parity. The score difference has identical distribution on both signs, even pointwise zero. This illustrates the role of the order condition without the additional positive-gap requirement.

## Preserve arbitrary off-layout behavior

Let the original outputs be $`A_i,B_i`$. For each lower flag make a copy of the original bank whose outputs are $`L_j\lor A_i,L_j\lor B_i`$. For each upper flag use $`U_j\land A_i,U_j\land B_i`$. To implement a lower copy, first OR **every raw input** with $`L_j`$ on its own side and run the copied bank on these inputs on the local side. Still OR its outputs with $`L_j`$. Use AND at both stages for the upper copies. This is exact on every word, including at the constants of the original bank. Inside a copy share all original gates.

In the cut for any output of this copy, compute the flag entirely on the local side. Send only the flag to the other side and only gated inputs back. On the law these are all constants, including in malformed cases of the **original** circuit's behavior off the promise since its input is now constant. Every raw bypass has been gated. For the unmarked flags choose any one of the same almost bisections. Duplicate the local flag computations if needed. The individual producer cuts are cuts of their computing cones before the unrestricted tables. The same shared raw port can be placed differently for different producers. No argument here asserts one common small cut of the joint DAG.

Use $`Q=K+1`$ copies by fan-out of each resulting pair in the counts and include each $`p_j`$ diagonally. Put $`m=H-l+u_1`$. Before adding a prefix, the scores are

```math
           Q(lT+m a)+p,\qquad Q(lT+m b)+p .                           \qquad (11)
```

They are sums of positive pairs satisfying the global pointwise order. If desired, when the original $`d`$ is a common $`c`$ on all negatives, append $`Qc`$ copies per flag of $`(L_j,0)`$ and $`(1,U_j)`$. Then on all negatives the difference is

```math
                Qmc+Qc(l+H-u_1)=2QHc.
```

These optional corrections add constants within each fixed flag-count pair and preserve the separate cuts. They can be omitted for $`c=0`$.

Take $`N=4QH(T+1)+K+1`$, larger than either count so far even with corrections. Add the same positive prefix $`N((H+1)l+u_1)`$ to both counts by diagonal copies of the flags. Distinct pairs $`(l,u_1)`$ now occupy disjoint ordered ranges on both axes. In one range with $`m\ge1`$, the term $`p`$ cannot overturn a strict difference of old integer scores, because $`Qm\gt K`$. Thus any new positive-negative comparison satisfying the antecedent of (1) in [the score calculation](scores.md) had the corresponding old comparison. The strict inequality on the second count persists. With $`m=0`$ the parity rule applies and the two counts are constants plus $`p`$, with opposite signs at distinct parities. Condition (1) holds throughout.

For an explicit conflict bound, within an $`m\ge1`$ range each old hitting point $`t`$ gives the new hitting point equal to the range's second-coordinate offset plus $`Qmt`$. Indeed $`b(x)\lt t\le b(y)`$ and $`0\le p\lt Qm`$. In the central range at most $`K`$ integer points suffice. A boundary point at the start of every later range hits all cross-range comparisons entering it. Hence $`R'+1\le(H+1)^2(R+1)+K`$. No output other than the two final unary scores is used.

The length is $`O(T+1)`$ with absolute constants. The producer price is at most $`2Hs+O(P^4)`$ with local copies of the flags and all masking gates. Count tables and the fused full decision add $`O(P^{7/2}+(T+1)^2)`$ by the [score calculation](scores.md#conflict-count-and-physical-conversion). In particular $`s=o(P^8)`$ suffices at the literal cap. A size exactly $`P^8`$ before copying has no automatic slack. At any higher fixed degree the same fixed-factor qualification applies. On every subsequence the NOT cost from the conflict count increases by at most a constant. The construction is a restriction test, with **no growing gain** on its own.

## The reviewed circuit as a full test

For any raw exact signed decision of size $s_0$ and $k$ NOTs, let $p_0$ be its ordered actual NOT-input integer and $G$ its answer. The [supervisor comparison](../../reports/2026-12-29-030129-alignment.md) at `c0fad9df6063989ac94b757b4d8c18414b8bd0ec` gives the threshold banks of $a=p_0+G$, $b=p_0$ at size at most $2\cdot 2^k(s_0+O(1))$ jointly by copying. Each threshold pair is ordered on the cube. Take $2^k$ pairs, including the final constant threshold for $b$. They have $d=G$ and $R\le2^k-1$. Apply the construction to the [reviewed all-order decision](../l3-review-windows/review.md) with $s_0=O(P^6)$ and $k\le\lceil\ell\rceil-17$. The resulting **full** implementation has $T'=O(P)$, joint cost $O(P^7)$ and constant records for every individual producer on both laws. It has $d'=0$ on all negatives and also on positives of the central band, where the two equal scores alone still decide. It demonstrates why absence of negative hits needs positive coverage in the [hit argument](scores.md#zero-leakage).

More generally any signed decision with growing saving and $s_0=O(P^7)$ gives $2^k=o(P)$ and thus a full $o(P^8)$ solution through this transformation, still with growing saving after fusion. If the aim is a **lower test on the individual sizes** of score producers alone, each can use a copy of one old threshold with $O(P^4)$ extra gates. This changes the maximum individual size by an additive term even when the joint count over all copies would lose a degree. It does not guarantee exact slack for arbitrary $s_0=P^8$. The transfer shows a logical obstacle for this particular law and these cuts, independently of whether such a growing saving exists.
