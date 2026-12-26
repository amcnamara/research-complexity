# Ordered corrections before a threshold

**Supervisor calculation for [saving](../../../../../OBLIGATIONS.md), awaiting independent review.** A short ordered list can expose a residual threshold even when every affine threshold on the original inputs needs exponentially many unordered corrections. This compares two sufficient conditions on **one fixed cell**. It allows the branches to share arbitrary gates and the answer to be redesigned. It puts no lower bound on the price of a new partition or on the decision.

## Sweep with two initial values

Use the [sprint costs](../../../SPRINT.md). Write the increasing bit as $`f=A\lor(B\land\neg G)`$ with positive $`A\le B,G`$ obtained from a size $s$ one-NOT circuit. The live set is $`S=\{A=0,B=1\}`$. Identify a word with its set of ones. Give an ordered list of $m$ rules, each of one of the following forms.

* Output one if $`U\subseteq x`$.
* Output zero if $`D\cap x=\varnothing`$.

Use the first match. If none matches, return a positive test $T(x)$. Require the resulting bit to agree with $G$ **only on** $S$.

Start the pair $`(L,H)`$ at $`(A(x),B(x))`$. Sweep the rules in reverse. At a one rule AND both entries with $`A(x\cup U)`$. At a zero rule OR both entries with $`B(x\setminus D)`$. Then

```math
L\le H,\qquad f=L\lor(H\land\neg T),\qquad
\text{joint binary cost of }L,H\le (m+2)(s-1)+2m.
```

For the proof, apply the updates first to the single initial bit $`A\lor(B\land\neg T)`$. At every step the value lies between $A(x)$ and $B(x)$ by monotonicity of both branches. A matching one rule therefore sets it to $A(x)$ and a matching zero rule sets it to $B(x)$. At the earliest match this is $f(x)$. With no match the initial bit already equals $f(x)$.

Consider any rule earlier than that match, or any rule if there is no match. At a one rule and a true input, $`y=x\cup U`$ is true. No earlier zero rule can trigger on $y$ since none triggered on $x$. Thus the list answers one on $y$. If live, $G(y)=1$ forces $A(y)=1$. If dead, $A(y)=f(y)=1$ anyway. The update preserves truth. Dually, at a zero rule and a false input, $`y=x\setminus D`$ is false, no earlier one rule triggers and $B(y)=0$. All such updates preserve the correct value. Applying them to both possible initial branches gives the displayed formula. Each modification of an input uses constants and wires. Share one new frozen copy across both entries per rule.

The [historical sweep](../../../../negation-budgets/runs/neg-dec25/tickets/neg-chain-distance/sweep.md) supplies the updates for a constant default. Here neither initial branch alone need be correct on the residue. The unordered [two-list correction](../tickets/sn-guard-prior/cover.md) is included by using the high words as $U$ and the complements of low words as $D$. Opposite tests then cannot both trigger. The earlier ordered-pair guard in that note already has a constant-default list.

For a nonconstant nonnegative integer threshold $T$ of total weight $W$ on $n$ inputs, put $`D_0=(n+1)W+n`$. The [independent-port construction](../tickets/sn-guard-prior/cover.md#independent-copies-with-the-full-price) uses $L$ at the upper decoded word and $H$ at the lower. It yields a total increasing bit with at most one NOT on raw majority, ties accepted, of size at most

```math
(m+2)(s-1)+2m+2D_0+3(2D_0+1)^2+10 .
```

The original bit is its positive projection. A constant terminal needs just one final branch. For a [masked cell](../tickets/sn-majority/controls.md#a-positive-result-for-different-thresholds-on-different-parts-of-the-input) first replace both branches $X$ by $`Q_j\lor(P_i\land X)`$, paying for the masks and gates. Its live set is exactly the cell. Agreement on that cell alone suffices. This does not bound the number or price of cells.

## Why order can help even against arbitrary weights

Take any increasing source $`f_*=A_*\lor(B_*\land\neg T)`$ with a live word $y$ and a threshold guard. Add $d+1$ independent blocks of four raw bits each. Call a block valid at weight two, put $C$ for every block having weight at least two and $E$ for some block having weight at least three. Use

```math
A=E\lor A_*,\qquad B=A\lor(C\land B_*).
```

Use local positions one through four, with $12$ denoting the set of the first two positions. In each of the first $d$ blocks, in order, answer one on containment of $12$, zero on absence of both positions in $12$, and otherwise continue. In the last block answer one on containment of $12$ or $34$ using two rules, zero on absence of both positions in $24$ or both in $13$ using two rules, and otherwise use $T$. Take this whole list as $G$. It is positive by backward expansion, OR with each positive one test and AND with the complement of each zero test. The cost above the seed is $O(d+1)$, with one shared NOT. There are $2d+4$ rules.

The answer is increasing. Above the valid region $E$ forces one. Below it with $E=0$ and $C=0$ the answer is $`A_*`$. On valid blocks it is one of $`A_*,B_*,f_*`$ chosen by the block values, which cannot change between comparable valid configurations. Taking every early block equal to $13$ and the last equal to $14$ recovers the seed. Thus the residual test can carry an arbitrary majority instance.

Now allow an arbitrary real affine threshold on **all** raw inputs. For its errors on the live set even allow containment tests that certify one only on live supersets and absence tests that certify zero only on live subsets. No order or exceptions to the certificate are allowed. This relaxes the two-list requirement.

Fix the seed at $y$. Choose independently $13$ or $24$ in each early block. For each of these $2^d$ prefixes the last-block high words $12,34$ and low words $13,24$ have equal vector sums across the two classes. No affine threshold separates them, including either consistent tie convention. Pick one error per prefix.

A one certificate shared by two chosen high words would be contained in their intersection. At a differing early block the intersection is empty there. Change that block of the first word to $34$, leaving all other blocks alone. The result is live, contains the certificate and gives zero. Dually a zero certificate shared by two low words must allow their union. Changing one differing early block to $12$ gives a live subset of that union with answer one for the guard. Thus every chosen error needs its own certificate. The unordered price is at least $2^d$ even with free weights.

This is a limitation of certifying errors of the supplied guard. The example itself has the ordered reduction. Neither the construction nor the lower bound assumes any matching hardness or establishes priority.

## Checks

Run `python3 -B ordered.py` here. [The script](ordered.py) tests all ordered pairs of nonempty three-bit rules and increasing cofactor and guard tables giving increasing answers with a live point. It checks all permitted terminal values locally, including disagreement off the live set. It also tests the lifted branches, seed restriction and opposite-color witnesses. The hand proof handles arbitrary length, costs and threshold separation.
