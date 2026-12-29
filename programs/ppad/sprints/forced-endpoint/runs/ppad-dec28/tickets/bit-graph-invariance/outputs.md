# When every useful prefix gate has to be an output

**Candidate gate theorem for [uniform](../../../../../../OBLIGATIONS.md).** For two Boolean matrices $`A_i(y,z)`$ with row width $p$ and challenge width $k$, both positive, put

```math
E_i\ \Longleftrightarrow\ \exists y\in\{0,1\}^p\ \forall z\in\{0,1\}^k\ A_i(y,z)=1,\qquad i=0,1.
```

We construct one ordinary graph with two specified invalid names $`w_i`$ and polynomially many invalid names in total. In **every minimum binary gate implementation** of its two maps, sharing every wire, the minimum number of further gates for the indicator of $`w_i`$ or its complement is

```math
p+[\,\neg E_i\,].\qquad (1)
```

The actual verification function is itself a successor output. The minimum below remains the same with an additional reference to verification. All counts and the construction are polynomial in the printed matrices and their widths. The graph has labelled inputs and outputs. Equivalence means equality of the two maps on all names.

Use the [ordinary relation](https://github.com/amcnamara/research-complexity/blob/790b23967a1880989666a6c128dd671d731a0c2f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-source-scope/agreement.md#removing-the-supplied-circuit) with $`P(0)=0\ne S(0)`$. A valid name has

```math
R(w)=[P(S(w))\ne w]\lor [w\ne0\land S(P(w))\ne w].
```

A forward failure at zero counts, as do simultaneous failures. No claim about an encoding that requires the first edge to be reciprocal follows just by changing the source convention.

## Why change graphs?

In the [previous example](https://github.com/amcnamara/research-complexity/blob/39fac30d14077b94d3ae469ddd1ef2e3f7d6e532/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-length-space/scope.md#a-one-line-change-in-the-graph-implementation) distribute the low-bit mask across its two selectors, in the graph and in its second evaluation for verification. Use the two compensating buffers on the original side. Now both $`u_i\land\neg D`$ are accessible at unchanged length. For **each** orientation and **any** row, $p$ more gates exclude every guard by the chosen columns. All other noncentres on that side are already masked. Thus both exceptional singletons fit even for two identically false matrices. Extending the old singleton response rule to these prints would leave no good coordinate. On predicates newly made accessible by this rewrite, invariance alone need not specify that rule. The calculation defeats the old size argument.

Here the graph instead exposes the computations as separate, necessarily distinct bits of its maps. We give each binary operand a separate extra input that can vary away from the words used in the size lower bound. These bits must themselves be checked at the exceptional names. The inverse tests below enforce this without leaving exponentially many invalid words.

## Blocks and gates

Use $t=p+2$ blocks of $2p+k+1$ bits each in $x$. Within a block put $p$ guard bits followed by a flag and fields of widths $p,k$. Use an external side bit $a$. Compute a contribution to each column $`(j,v)`$ with $`1\le j\le p`$ and $`v\in\{0,1\}`$.

| Block | Contribution |
|---|---|
| All zero | $0$ |
| Just guard bit $h$ set | $`[h=j]`$ |
| Zero guards, flag one and fields $y,z$ with $`A_a(y,z)=0`$ | $`[y_j\ne v]`$ |
| Any other block | $1$ |

The desired column result is the OR of the contributions across blocks. We use the [column argument](https://github.com/amcnamara/research-complexity/blob/39fac30d14077b94d3ae469ddd1ef2e3f7d6e532/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-length-space/gap.md#lower-bound-against-arbitrary-suffixes) with new control signals.

A vertex has fields $`(x,c,r,a,u)`$. All gates are binary truth tables with free fanout. Raw bits and two constants are free. One operation producing one bit counts once even when its result is used many times. The following description specifies which intermediate results are available.

1. First form the gates $`c\land d`$ for every bit $d$ of $`(x,r,a)`$. Add $`A_i^*=(c\land r)\land[a=i]`$ for both sides, using a single gate each after the first group.
2. Take the pairwise ANDs of the gated versions of all distinct guard positions, including pairs inside one block. Form $D$ by a running OR of all gated nonguard bits of $x$ and these pair gates. Start by combining two distinct nonguard bits. Thus for $c=1$ the zeros are exactly zero and the single guards. Add $`F=c\land\neg D`$ and $`A_F=r\land F`$. Write $`\ell`$ for the number of gates so far. Here and below $D,F$ depend on $x,c$ only.
3. Design an ordinary list of $m$ operations for the block computations and then the column ORs, with separate trees by column. Block gates can use the gated block bits, gated $a$ and $c$ as true. Use AND, OR, XOR and $`d\land\neg e`$. For negation use $`c\land\neg e`$ and for zero use $`c\oplus c`$. All operands are from these allowed inputs or earlier operations. Every table uses both inputs essentially and maps $00$ to zero. Extra operations on $c,c$ for adjusting sizes are allowed. Every column uses an actual tree with one leaf result from each block.
4. Implement step 3 with **two fresh tag bits per operation**. Write $K=2m$ and index the ports by $`1,\ldots,K`$ in order. For each operand $`V_i`$ form $`M_i=c\land\tau_i`$ and $`B_i=V_i\oplus M_i`$. Apply the operation to its two $B$ wires. An operand from an earlier operation means its implemented result. The new bits $`\tau_i`$ are raw coordinates in $u$. This costs $5m$ gates. For $c=1$ with tags zero it gives exactly the intended computations. For $c=0$ every gate in steps 1–4 vanishes.

In the rest of the proof let $`C_{j,v}`$ mean the implemented column result. All references to $`A_i^*`$ and $`A_F`$ mean control bits, independent of the matrix computations.

## Two ordinary maps

Take $u$ of width $`b=\ell+7m+7`$ with fields

```math
(\tau_1,\ldots,\tau_K,\ h_0,h_1,\ldots,h_K,\ f_1,\ldots,f_q),\qquad\space
q=b-2K-1=\ell+3m+6 .
```

Write $`u_*`$ for the word with just $`h_0`$ set. Both maps preserve $x,r,a$. The new control is $`S_c=\neg c`$ or $`P_c=r\oplus F`$, one gate each.

For predecessor padding, put $r$ at position $`h_0`$. Fill the other $b-1$ positions, in order, with these gates in group and index order, omitting the last $`J_q`$ from this output list only.

```math
H_0=c\land h_0,\quad H_i=c\land\neg h_i,\quad U_i=H_i\land\neg\tau_i\quad(1\le i\le K),\qquad\space
J_0=c,\quad J_j=J_{j-1}\land\neg f_j\quad(1\le j\le q).
```

For successor padding use the following additional gates.

```math
L_i=A_i^*\land H_0\ (i=0,1),\quad L_F=A_F\land H_0,\qquad\space
T_0=J_q,\quad T_i=T_{i-1}\land U_i,\quad T=T_K .
```

```math
Z_0=T\land L_0,\qquad Z_1=T\land L_1,\qquad Q=\neg(T\land L_F).
```

Put $Q$ at position $`h_0`$ of the successor. Fill the other positions with the $`\ell+5m`$ results of steps 1–4 in gate order, $`J_q`$, the three $L$ gates, $`T_1,\ldots,T_K`$, and the two $Z$ gates. Exactly $b$ positions are used. In particular

```math
Z_i=[c=r=1,\ a=i,\ u=u_*],\quad\space
\neg Q=[c=r=1,\ F=1,\ u=u_*].
```

There are $`g_*=2b+1`$ gates, one for each padding coordinate of each map except the raw $r$ copy, and two for the controls. This count includes the verifier, as the following direct computation shows.

## Verification on the entire cube

At $c=0$ the successor padding is $`u_*`$ and the predecessor padding is zero except for $r$ at $`h_0`$. In particular $`P(0)=0\ne S(0)`$. At $`c=1,u=u_*`$ the predecessor padding away from $`h_0`$ is all ones. The successor padding there has a zero away from $`h_0`$, since every $`M_i`$ vanishes.

* Suppose $c=0$. Forward equality requires ones in every position of $u$ away from $`h_0`$. This already fails at zero. Reverse equality would require $r=1$ by the control, in which case $P$ gives control one and padding $`u_*`$. The successor then has a zero among those required ones. So $R=1$.
* Suppose $c=1$. Forward equality is equivalent to $`r=1,\ u=u_*`$, since $P$ now acts on control zero. Given this equality, reverse equality requires $F=1$ by the control. That condition also suffices since $S$ on control zero restores $`u_*`$.

Thus $Q=R$. The complete invalid list consists of names with $c=r=1$, $`u=u_*`$, either side, and $x$ zero or a single guard. Its size is $2(1+tp)$. Use

```math
w_i=(0,1,1,i,u_*),\qquad e_i=(0,1,0,i,u_*).
```

The first is invalid and the second valid. In particular, this construction uses the permissive ordinary relation even though the tests can use $`e_0`$ away from the source.

## Why changing the circuit cannot expose another wire

All $`g_*`$ gate results are distinct functions of the raw vertex. None is a raw bit or a constant. Here are the details.

* In steps 1–2 every result is zero for $c=0$ and nonconstant at $c=1$. The gated literals have distinct coordinates. Pair gates require their two specific bits. Each running OR has at least two singleton nonguard witnesses and gains a new singleton or a new exact pair when extended. These positive functions of $x$ differ from $F$, which accepts zero and rejects a nonguard. The two side selectors depend on both $a,r$ and disagree with each other. The remaining $`A_F`$ depends on $r,x$. Of the two control outputs, $`\neg c`$ is one on the zero-control slice and $`r\oplus F`$ varies there, matching only the raw $r$ there and differing from it at $F=1$.
* For step 4 at $c=1$, fixing $x,r,a$, the transformation from tags to all $B$ values is bijective. Recover a tag from its chosen $B$ and the already determined operand. Each operand can be one somewhere, including any earlier implemented result since its inputs are free and its table nonconstant. Thus $`B_i`$ differs from $`M_i`$. Each depends on its fresh tag. The operation output depends essentially on **both** fresh tags, whereas its individual operand gates and masks use at most one of them. Earlier operations use neither. These signals vary at control one and vanish at control zero, so none is raw or constant.
* Call the $h,f$ coordinates private. For this comparison complement $Q$ and give each private raw bit the polarity accepting its value in $`u_*`$. Every remaining gate is a conjunction fixing a nonempty set of private coordinates to their target values, with an additional satisfiable condition independent of those coordinates. This set is exactly its private dependence set. The only coincidences of sets to check are the following. On $`\{h_i\}`$ for $`i\gt 0`$ the raw literal, $`H_i`$ and $`U_i`$ have respective conditions true, $c$, and $`c\land\neg\tau_i`$. On $`\{h_0\}`$ the conditions are true, $c$, and the three distinct controls for $L$. On $`\{f_1\}`$ there are the raw literal and $`J_1`$. The $J$ and $T$ chains otherwise strictly enlarge the sets, never using $`h_0`$. On the full set the conditions of $`Z_0,Z_1,\neg Q`$ are pairwise incomparable under implication. Set tags zero, $c=r=1$, and vary $a$ and whether $x$ contains a nonguard. Opposite polarities cannot coincide because all these normalized signals vanish when every private bit is off target.

Every one of the $`g_*`$ functions occurs as a specified map output. In any implementation, distinct nonraw output functions must occupy distinct gates. Consequently a prefix of at most $`g_*`$ gates has exactly this many and **every gate** has one of these functions. This counts even unused verification work, repeated wires and attempts to encode an intermediate in a different Boolean basis. We have no need to recover the original gate order.

## Exact predicate cost

Given a good row $y$ on side $i$, use $p$ gates for

```math
Z_i\land\bigwedge_{j=1}^p\neg C_{j,y_j}.
```

At $`Z_i=1`$ all tags vanish. Every active block forces a selected column to one, since a counterexample matching the row cannot occur. The result singles out $`w_i`$. With an arbitrary row, one further gate intersecting with $`\neg Q`$ suffices, since invalid names other than the centre on that side have a guard. Either polarity costs the same by changing the last truth table.

Conversely trim any suffix of at most $p$ gates to the cone of its output. With $d$ retained gates the result depends on at most $d+1$ distinct external wires, called taps. The root and the $2d$ ports name every gate and tap, including the case of a direct wire. This proof allows arbitrary sharing. Use the preceding output count to classify the taps by **function**.

Fix the comparison slice $`c=1,u=u_*`$. Every local raw bit, gated literal of $x$, or block computation, including its operand wires, can be assigned to one block. There is a block assigned to no tap, since $t=p+2$. Compare $`w_i`$ with the $p$ words putting one guard in that block. The pair gates and all partial ORs of the forbidden terms stay zero. Thus $F$, both control outputs, $Q$ and all the other noncolumn, nonlocal signals stay unchanged. Within an OR tree for column $`(j,v)`$, a wire can change only on guard $j$. This includes an operand wire that just repeats a subtree on this slice. No tag gate changes. Hence at least one column tap for each index $j$ is necessary. An input from a single block at the foot of a tree can be counted as local, or as a column contribution when it is exactly that result.

All column taps are zero at the two centres and $`e_i`$. The comparisons of $`w_i`$ with $`w_{1-i}`$ and with $`e_i`$ therefore require another tap. At most one remains, so it must distinguish **both** comparisons. Only $`A_i^*,L_i,Z_i`$ can do that. In particular the arbitrary within-block computations never use $r$, and neither the verification nor the control of $P$ uses $a$. This last tap is independent of $x$. Necessarily $d=p$ and the $p$ column taps give one choice $`y_j=v`$ per index.

If the chosen row fails, insert a counterexample with that row into the free block. All the selected column trees stay zero throughout and the last tap has its centre value. The output agrees with its value at the centre, contradicting either singleton polarity. This proves (1). The argument only counts actually available signals. Reprinting the prefix to compute them in any other order or via different truth tables is harmless at its minimum size.

## Two tests on one graph

Evaluate $C$ at $`e_0`$ and the invalid list. Test $i$ returns $`C(e_0)`$ except that it flips exactly if the set of invalid names disagreeing with $`C(e_0)`$ is $`\{w_i\}`$. A miss means that no valid name realizes the returned bit. It occurs precisely for the two polarities of the singleton on the **full** raw cube. In particular both constant functions are answered correctly, and nothing is required of either test on a mixed valid image beyond returning a realized bit. At the minimum prefix count with $p$ further gates, (1) identifies the two failure events with the two matrix conditions. Extending this rule by a correct fallback on other graphs additionally requires recognizing the two maps and controlling the split of the length budget.
