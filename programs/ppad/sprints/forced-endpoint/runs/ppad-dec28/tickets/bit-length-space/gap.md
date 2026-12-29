# One more binary gate changes the available forced predicates

**Candidate for [uniform](../../../../../../OBLIGATIONS.md).** In an explicit shared gate list the [same-length capacity hypothesis](https://github.com/amcnamara/research-complexity/blob/4128eea6056f6998d40494e911a0a90b56beac7b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-calibration/invariance.md#reprinting-a-forced-function) matters even if the tests are extensional, know **all** invalid names and consult only predicate values. We give one printed graph for two matrices. With $p$ new gates the two failure events realize their two existential-universal conditions exactly. With $p+1$ gates either target truth table always fits. This latter size comparison concerns individual truth tables, with no menu promise at the extra gate.

## Model and result

Use the [ordinary agreement convention](https://github.com/amcnamara/research-complexity/blob/790b23967a1880989666a6c128dd671d731a0c2f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-source-scope/agreement.md). A vertex $w$ passes the witness check when

```math
R(w)=[P(S(w))\ne w]\lor [w\ne0\ \land\ S(P(w))\ne w].
```

We require $`P(0)=0\ne S(0)`$. A prediction for a Boolean predicate $C$ misses if no passing vertex gives that bit. Mixed predicates admit both bits independently of other queries.

Fix a printed graph at a given length. Use a single acyclic list of binary Boolean gates with arbitrary truth tables, free fanout, explicit references to earlier wires and separate output references. The graph gates come first. Every gate is paid for once. Allow the predicate to refer to **any** raw input or prefix wire, including any intermediate graph computation. We prove the bound even with the full printed verification circuit specified below in the fixed prefix. The rest is an unrestricted suffix of $s$ gates, including unused slots, and an output reference. For any fixed prefix we admit **every** fitting suffix. There is no recognition test on predicate syntax. A test is extensional at this printed graph and length if it gives the same bit on any two predicates computing the same function on all raw words.

This is an ordinary joint circuit description of $`(S,P,C)`$. Each output can be read as a circuit on the raw vertex by keeping its ancestor subgraph. Charging the union of the gates allows sharing between the graph and predicate. Copying the ancestors into a disjoint standalone predicate field need not preserve length. The result uses this distinction.

Let $`p,k\ge1`$ and let $`A_0,A_1`$ be any two explicit circuits on a string $y$ of $p$ bits and a string $z$ of $k$ bits. Write

```math
H_i\ \Longleftrightarrow\ \exists y\ \forall z\ A_i(y,z)=1 .
```

**Gate theorem.** In polynomial time print one ordinary graph with two specified invalid names $`w_0,w_1`$. There are polynomially many invalid names in total. For both $i$, the minimum number of extra binary gates needed to compute the indicator of $`w_i`$ or its complement is

```math
\begin{cases}
p & \text{if } H_i,\\[0pt]
p+1 & \text{otherwise}.
\end{cases} \qquad (1)
```

The two tests will need only an evaluation at one fixed valid witness and evaluations on the invalid names. At $s=p$, test $i$ fails somewhere **exactly** on $`H_i`$. Thus mutually exclusive conditions give a coordinate menu. In particular, the argument does not infer computational difficulty of the underlying agreement problem on this family.

## Blocks and shared signals

Let $`J=\{1,\ldots,p\}`$ and use $t=p+2$ blocks in a string $x$. Each block has $`2+p+k`$ bits with the following disjoint meanings.

* The entire zero word is inactive.
* The word $`01\,e_j\,0^k`$, where $`e_j`$ is the $j$th unit vector, is guard $j$.
* A word $`10\,y\,z`$ with $`A_a(y,z)=0`$ is a counterexample for side $a$.
* Every other word is in the remaining case.

Here $a$ is a separate input bit. For each $`j\in J`$ and $`v\in\{0,1\}`$, a block contributes the following bit to column $`(j,v)`$.

| Block | Contribution |
|---|---|
| Inactive | $0$ |
| Guard $h$ | $`[h=j]`$ |
| Counterexample $`(y,z)`$ | $`[y_j\ne v]`$ |
| Remaining case | $1$ |

Compute these bits inside each block, using only that block, $a$ and constants. Arbitrary sharing inside a block is fine. Compute $`L_{j,v}`$ as the OR over the blocks **within this column**, in any binary tree for that column. Put all $2p$ results in a fixed order at the beginning of a vector $`E_a(x)`$ of the same width as $x$, followed by zeros.

Let $D(x)=0$ precisely on zero and on words with just one nonzero block which is a guard. Use the following particular cheap circuit for $D$. Within each block compute activity and whether it is active and not a guard. Take all pairwise ANDs of activities in distinct blocks. OR these pairwise results and the local active nonguard flags. In particular, an OR of **activities** is never needed. This implementation detail will protect the lower bound when all the intermediate wires can be reused.

## The graph and every verification wire

A vertex is $`(x,r,a,b)`$ of total width $n=t(2+p+k)+3$. The two bits $r,a$ are preserved. The successor flips $b$ and leaves everything else alone. For the predecessor compute

```math
u_i=r\land[a=i]\land\neg b,\qquad\space
m=(u_0\lor u_1)\land\neg D(x),\qquad\space
q=\neg b\land\neg m .
```

Use the following bitwise mux, with the indicated ANDs before OR, and output $m$ as the last bit.

```math
P(x,r,a,b)=\bigl((q\land E_a(x))\lor(\neg q\land x),\ r,\ a,\ m\bigr).
```

These are genuine predecessor data wires. When $b=0$ and $D(x)=1$, the predecessor exposes $`E_a(x)`$ on its data outputs. On $b=1$ it always returns $`(x,r,a,0)`$. At the all-zero vertex $`E_0(0)=0`$, so the required source condition holds.

When $r=1$ and $D(x)=0$, the predecessor just flips $b$. Both compositions are identities there. Otherwise the predecessor returns low bit zero. For $b=1$ the forward composition has low bit zero and for $b=0$ the reverse composition has low bit one. The other composition passes in each case. Only the reverse check exempts the source. Thus the full invalid set $Z$ consists of the source together with

```math
(x,1,a,b),\qquad D(x)=0,\quad a,b\in\{0,1\}.
```

It has $1+4(1+tp)$ elements. The condition at zero and the two-cycles among invalid vertices introduce no additional solutions. All other vertices are non-isolated endpoints. Fix

```math
e=(0,0,0,1),\qquad w_i=(0,1,i,0),\qquad w_i^+=(0,1,i,1).
```

The word $e$ is valid. Both $`w_i,w_i^+`$ are invalid.

For the stronger version print $R$ as well. Reuse $`E_a,D`$ when computing $P(S(w))$ with the low bit flipped. Apply $S$ to $P(w)$ by flipping its low bit. Compare bitwise by XOR and then OR, and compute $`w\ne0`$ by an OR chain **starting with** $r$ and adding one bit at a time. Combine these tests as in $R$. This is exact shared verification. All wires, including comparison wires and the final result, can be read by the predicate. We fix these prints as we fix the graph. The same proof works with just the graph gates, omitting the additional verifier, as described below.

## Upper bounds

If row $y$ works on side $i$, use

```math
C(w)=u_i\land\bigwedge_{j\in J}\neg L_{j,y_j}(w).
```

This needs exactly $p$ binary gates by accumulating from $`u_i`$ with the truth table $`(\alpha,\beta)\mapsto\alpha\land\neg\beta`$. It accepts $`w_i`$. On that sector every nonzero block is eliminated by some selected column. A counterexample block matching all chosen bits would contradict the hypothesis on $y$. Thus the circuit is exactly the point indicator.

For arbitrary $y$, the same expression intersected with $`\neg R`$ accepts exactly $`w_i`$. Indeed among invalid names with $`u_i=1`$ every other one is a singleton guard and is eliminated. This uses one additional binary gate. Without the verifier wire, intersect with $`\neg D`$ instead. Either output polarity is obtained by changing the last truth table.

## Lower bound against arbitrary suffixes

Trim the output cone in a suffix with at most $s$ gates. If it contains $g$ gates and $l$ distinct input wires from outside the suffix, then

```math
g+l-1\le 2g,\qquad l\le g+1\le s+1 . \qquad (2)
```

Indeed the cone is connected when directions are forgotten, with at most two input edges per gate. A direct wire has $g=0,l=1$. Repeated operands and internal sharing cannot increase the bound. The result of the cone depends only on those $l$ taps. We can even grant an arbitrary function of that many taps for the impossibility argument.

Fix side $i$ and suppose $`s\le p`$. The following comparison uses just one block at a time. Compare $`w_i`$ with a word differing only by setting block $h$ to guard $j$, and also compare $`w_i`$ with $`w_i^+`$. We need to handle **all** available taps.

* Assign each raw data bit and block-local wire to its block. Assign each mux arm copying a raw bit and its final data output to the block of the **copied bit**. Do this also for the repeated predecessor. At the guard comparisons $m=\neg b$ and $q=0$ in each corresponding call. Thus the data arm involving $E$ is zero and the mux output is the copied bit. Each assigned wire can change at guard comparisons only for its assigned block. This includes the output even if the data wire from $E$ is a function of every block.
* Label each column aggregation wire by its own $`(j,v)`$. This includes the final $`L_{j,v}`$. At a singleton guard it can differ from the value at $`w_i`$ only for guard $j$, and only when its tree includes the chosen block. At $`w_i^+`$ its value agrees with that at $`w_i`$ because $a,x$ agree. With a singleton counterexample $`(y,z)`$ in place of the guard, **every** aggregation wire in column $`(j,y_j)`$ agrees with its value at $`w_i`$.
* Every other wire agrees between $`w_i`$ and every singleton guard on that sector. In particular the activity products and ORs forming $D$ are zero. Control gates have unchanged inputs or depend only on $r,a,b$. The arms multiplying $E$ by $q$ vanish. All bitwise composition differences and their ORs are zero there. Every prefix in the nonzero chain containing $r$ is one. The final verifier returns zero. Raw bits fed into these checks have already been counted.

At most $p+1$ blocks have assigned taps. Choose an unassigned block $h$ among the $p+2$ blocks. To isolate $`w_i`$ in either polarity, the output must change on each of the $p$ guard comparisons there. Only column wires can distinguish these pairs, and each covers at most its own index $j$. Also at least one **noncolumn** tap must distinguish $`w_i^+`$. Hence at least $p+1$ taps are needed. This proves the lower bound $p$ in (1).

At equality there is exactly one tapped column wire per $j$, say of type $`(j,y_j)`$, and a single other tap that distinguishes the low-bit pair. Check that last tap carefully. At $x=0$ all data and mux arms are zero for either low bit, the block computations ignore $b$, both compositions agree with the input on the whole invalid sector and the nonzero chain already contains $r=1$. The only possible changing wires at that pair are the low bit and control wires. Some control wires such as $m$ depend on $D$. Using just this comparison would leave a way to remove all counterexample blocks.

**A second comparison forces independence from the data.** The output must also change between $`w_i`$ and $`w_{1-i}`$. Every column wire is zero on both. The **same** last tap must therefore distinguish both pairs. All control wires involving $D$ have forgotten the side before combining with $D$, since $`u_0\lor u_1=r\land\neg b`$. They cannot distinguish the second pair. The same fact holds in the repeated predecessor with flipped low bit. Thus the last tap can only be a function of $r,a,b$ independent of $x$. The order of combining the control gates is part of the fixed prefix.

If $`A_i(y,z)=0`$ for some $z$, insert $`10\,y\,z`$ in the chosen empty block of $`w_i`$. Every tapped column agrees with its value at $`w_i`$ and the last tap does as well. The result cannot change. The new name has $D=1$ and is a valid witness, contradicting isolation. Therefore the selected bits form an actual successful row. This proves (1), with recovery of a row even from a redesigned suffix that succeeds at $p$ gates. No enumeration of possible truth tables of the suffix is necessary.

## Two extensional tests

Let $c=C(e)$. Test $i$ returns $`1-c`$ just when $`w_i`$ is the **only** name in $Z$ at which $C$ differs from $c$. Otherwise it returns $c$. This rule just evaluates the predicate at $`2+4(1+tp)`$ explicitly known names. In particular both tests agree on constants. If test $i$ misses, all valid names must have colour $c$ and the rule must have taken the opposite bit. Hence the function must be the point indicator at $`w_i`$ or its complement on the entire raw cube. Conversely either function makes test $i$ miss. This works with no restriction on any mixed input.

By (1), at the exact budget $s=p$, the two existential-universal events and the two test failures somewhere are identical. The proof uses two genuine comparisons between invalid names. For instance omitting the comparison to the other side would allow the shared mask $m$ to select both low-zero special names and remove all nonguard blocks. Testing every invalid name makes the reduction insensitive to that shortcut.
