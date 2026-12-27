# A family with an exact threshold of four adaptive erasures

[One erasure on the earlier family and six in general](one.md) · [Verification and prior work](evidence.md)

**Claim for circuit.** Subject to the same [external Walsh theorem](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/WalshCircuit.lean#L149-L157), for every sufficiently large multiple $N$ of three there is a deletion-minimal unsatisfiable triple formula on $N$ variables, each used exactly four times, for which

```math
g_k=2^{\Theta(N)}\quad(0\le k\le 3),\qquad
g_k=\Theta(N)\quad(4\le k\le7),\qquad g_k=7\quad(k\ge8).
```

Here $`g_k`$ minimizes binary monotone gates over circuits **and** one arbitrary word map losing at most $k$ ones per distinct negative. Every positive remains unchanged. Inputs have length $`L=32N/3`$ and shared fan-out is free. All answers are exact on the full two-address product. The [definitions, graph convention and basic estimates](one.md#what-may-change) apply. This family changes the starting list in the earlier regularization. Its threshold need not be universal. Even if arbitrary insertions were allowed along with the losses, the optimum would be the same. Intersect the transformed word with the original word. This removes all insertions without increasing losses and preserves rejection by monotonicity.

## Starting list with two varying addresses per triple

Fix the Walsh input as in [the one-erasure proof](one.md#choosing-the-old-hard-family), with $n$ vertices and fixed alphabet. Here $`n=4^h\ge384`$ and the source bound is $`D\gt 2^{8n}`$. Use the same [event lists](https://github.com/amcnamara/research-complexity/blob/348a2a18a9138e7a22776c01117b1f71422e6c81/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-projections/source.md). We change how selector events are represented. For each fixed Walsh row we describe a finite uniform list of alternative encodings. Bob's tables depend solely on his Walsh column. The proof only needs the existence of alternatives.

Use two kinds of variables.

* Alice supplies a wire's value as its address with Bob table $(0,1)$. A signed copy can complement the table. Each such address will be fair over the alternatives for **each fixed** Walsh row.
* A variable holding a constant or a value computed by Bob has a repeated table. Give every such physical variable a fresh independent fair address. This also applies to copies, even if their tables coincide.

Call two distinct slots **independent** if their address pair is uniform on four values for each fixed Walsh row. The invariant for a triple is that every slot has an independent neighbor. In particular any one tuple has probability at most $1/4$. The same choice of neighboring slots must work for all source rows.

### Selector event gates

Represent each logical selector bit $x$ by variables $`x_0,x_1`$ with $`x=x_0\oplus x_1`$. Choose the first freely and independently per bit and derive the second. Represent literal complementation by flipping one share in its uses. The logical bits are any fixed encoding of the Walsh addresses, shared consistently across events. A dummy selector may be fixed logically as well. All the following clauses are ordinary Boolean clauses. Impose a three-variable XOR definition by forbidding its four wrong triples.

For each binary AND in a selector tree, write its **logical** inputs as $`x=x_0\oplus x_1`$ and $`y=y_0\oplus y_1`$. For each $`i,j\in\{0,1\}`$ take a fresh unconstrained input $`r_{ij}`$ and impose

```math
a_{ij}=r_{ij}\oplus y_j,\qquad
w_{ij}=\begin{cases}r_{ij}&x_i=0,\\[0pt]a_{ij}&x_i=1.\end{cases}
```

The second definition uses four triples, two clauses for equality conditional on each branch. For instance the zero branch has $`x_i\lor\neg r_{ij}\lor w_{ij}`$ and $`x_i\lor r_{ij}\lor\neg w_{ij}`$. The one branch replaces the control with its negation and the other input with $`a_{ij}`$. Use two separate binary XOR chains to produce the output pair

```math
p_0=\bigoplus_{i,j}r_{ij},\qquad
p_1=\bigoplus_{i,j}w_{ij}.
```

For **any** assignment satisfying these definitions, $`w_{ij}=r_{ij}\oplus x_i y_j`$ and $`p_0\oplus p_1=xy`$. Each logical AND uses 56 triples, from four groups of eight and six further XORs. Variables within each triple are distinct. The selector tree has disjoint leaf sets below its two children because each prescribed selector bit occurs once in the event.

For the list of alternatives take the $`r_{ij}`$ independently fair at every gate. Condition on a fixed source row. The two input subtrees use disjoint random choices, so any $`x_i,y_j`$ are independent fair bits, even though the two shares of one logical bit may determine each other. In the first XOR all pairs are uniform. In either conditional equality triple the control is independent of both other variables, since each uses the fresh fair $`r_{ij}`$ additively. For the two output chains, condition further on the incoming wires. The four $`r_{ij}`$ are independent, and the four $`w_{ij}`$ separately have this property. Within a chain the next bit is independent of the previous parity, so each XOR triple has all pairs uniform. Both output shares are fair. This proves the induction. Reuse of a raw selector in **different** event trees requires no independence between those trees.

### Crossing to the data side

Keep each data tree as an ordinary AND tree of signed data literals, with two binary clauses and one triple per gate. The data addresses are those prescribed in the event, so all of these variables can use repeated Bob tables. For an event let $D$ be the data root literal and $`p_0,p_1`$ the selector root pair. Impose $`D\Rightarrow (p_0=p_1)`$ by two triples. This forbids simultaneous event truth. The independent address for $D$ is a neighbor of both selector slots. Keep one positive binary clause on fresh inputs per vertex as before, satisfied by repeated ones in the encoding.

Call this base list $B$. With arbitrary helpers, every satisfying assignment to the definitions decodes to ordinary selector bits and data. The incident arc selections are consistent at the two ends, so the odd total charge forces a wrong vertex. Its actual strings and selected word occur among the event prohibitions. Hence $B$ contradicts. On the encodings the definitions and padding are satisfied. Every possible violation identifies a wrong vertex by its label alone. This remains true for any choices of the unconstrained bits in the encodings, with the same Bob tables.

## Arranging a comparison that can be erased

For each used variable $u$ of $B$, adjoin two new variables $`v_u,d_u`$ and three clauses

```math
(d_u\lor\neg u\lor v_u),\qquad
(\neg d_u\lor\neg u\lor v_u),\qquad
(u\lor\neg v_u).\qquad (2)
```

They force equality of $`u,v_u`$. In the encoding copy the value of $u$ to $`v_u`$ on the same side. Give $`d_u`$ a repeated zero table. This preserves the neighbor property in every ternary clause. Place the first clauses of (2), with flags first, before the other base and comparison occurrences.

Use this enlarged list as the starting contradiction for the [two-sign construction](https://github.com/amcnamara/research-complexity/blob/b6f7cbf99a1826b720642da0b24639fa19c6b7b6/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signs/pair.md), taking the hard square signing, with its common signed filling. For clarity, three choices govern the transfer.

1. In the first clause of (2) the split Main blocks are the flag test with switch $A$, then the guard alone, then the tests $`u=1,v_u=0`$. The last triple also contains the second split bit, denoted by $z$. Choose these two tests as chain heads for their respective signs, so they retain the actual representatives $`u,v_u`$. Each of the variables has at least two underlying occurrences, each supplying a Main and an opposite Test. Hence both sign chains have tails and both representatives have four uses. The split bit $z$ has two opposite occurrences and no copies. Assign its two deficit repairs to the **preceding** block. The final triple with violation $`z=1,u=1,v_u=0`$ remains intact. Call it $`C_u`$. No other variable in this triple needs a repair.
2. For signed copies of Alice wires use their row address, changing the table polarity when needed. Signed copies of repeated values still use independent fresh addresses. Before repairs Main's last ternary payload represents the three old tests, since the split copies the first test. A binary payload has the extra repeated guard in the last triple. Every earlier Main block contains a repeated switch or guard. Each Test block contains a repeated slot and all other auxiliary groups use repeated values. Every implication triple has a repeated enforcer variable, and enforcer clauses use repeated variables throughout. Thus all triples have the neighbor property. This argument uses fairness of **every** Alice wire, including intermediate wires.
3. At any repair let $X$ be the variable gaining a use. Put an independent neighbor in slot $Y$ and the remaining slot at $Z$. In the [repair rule](https://github.com/amcnamara/research-complexity/blob/b6f7cbf99a1826b720642da0b24639fa19c6b7b6/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signs/pair.md#coupling-the-two-signings) both new variables occur in every child. Their values copy the two literal truths at $X,Y$. Their addresses retain the old independent pair. The third slot, inherited from $Z,Y$ or $X$, still has a neighbor among this pair. If a value is repeated, each new variable again gets its own independent address. This permits every subsequent repair in the same order of targets. All triples involving the square representative have repeated values, so the old reservation of slot $Z$ there is compatible.

In the last step independence can be treated as a symmetric relation on address types. The type for repeated tables is compatible even with itself on distinct physical variables. Copies of an Alice type keep the same neighbors. This is the interpretation of `repaired` in [Threshold.lean](Threshold.lean).

The private-witness and propagation arguments of the cited construction allow these orders. They prove deletion minimality and exact four occurrences on the full product. In particular the added clauses are indispensable **after** regularization. For $m$ clauses, $`\ell`$ literal slots and $u$ variables before the square, all three counts are $`\Theta(n)`$ for fixed alphabet. The size is

```math
N=435m+60\ell-15u+2190+525b+12j.
```

Here $b$ counts extra disjoint positive pairs and $`0\le j\le174`$ counts optional chain subdivisions away from the comparisons. Both maintain the neighbor property. As in the cited sizing proof, choose the largest power of four $n$ with a fixed upper estimate $`Cn\le N/2`$ for the unadjusted size. Then $`n\gt N/(8C)`$. For the remaining multiple of three $`R\ge2088`$ take $`j=44(R/3)\bmod175`$ and $`b=(R-12j)/525`$. The coefficient of $j$ after division by three is four, with inverse 44 modulo 175.

## Three losses leave exponential cost

Fix a Walsh row and any three or fewer lost ports anywhere in the final word. The probability that the row selects any one specified port is at most $1/4$ by the independent pair in its triple. The union has probability at most $3/4$, with no assumption about dependence between clauses. The alternatives are all Alice choices and the independent addresses of repeated-table variables. Bob's column is identical across them. The occurrence decoder first uses the simultaneous filling to recover a failed base occurrence, then returns its defective vertex. Every original directed answer works.

Apply [(1)](one.md#a-transfer-that-pays-for-the-column-classes) to the full Walsh product. The overhead is at most $`1+L+\binom{L}{2}+\binom{L}{3}`$ copies, with one binary split per copy after the first. Since the required source size exceeds $`2^{8n}`$ and $`L=\Theta(n)`$, this proves the exponential lower bound for every admissible erasure function. The common positive upward closure gives the matching exponential upper order.

## Four losses give a linear graph on arbitrary inputs

For each distinct original negative $y$ fix the first table preimage $b$ in a public order. This is a mathematical choice function with no computational bound, as permitted for the word map. The following rule uses that preimage for every occurrence of $y$.

* If every representative of $B$ has a constant table, make no losses. The constant values already violate some base clause. Bob can choose the label using those tables alone.
* Otherwise take the first representative $u$ of $B$ with a mixed table. In the eight ports of $`C_u`$ erase precisely those where $`b_u(t_u)=b_{v_u}(t_{v_u})`$. For each address of $`v_u`$ there is exactly one matching address of $u$. The two choices for $z$ give four ports in total. All four were ones since equality satisfies the clause on the two representatives regardless of $z$.

Here is a binary rectangle graph giving the circuit upper bound. Work on the full rows times the chosen preimages. Reuse the [arbitrary-helper graph](https://github.com/amcnamara/research-complexity/blob/348a2a18a9138e7a22776c01117b1f71422e6c81/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-projections/transfer.md#graph-on-arbitrary-rows-and-tables) except where it needs a failed underlying occurrence. Its switch scan finds a violated guarded group in linear total size outside the case with both switches and the common guard bit on. In this last case branch on Bob's chosen label or comparison index. There are $O(N)$ choices, with a binary branching tree per constant-size switch state.

In the constant case query the named occurrence's boundedly many selected bits to certify its failure. In a comparison branch query the three addresses of $`C_u`$ and their selected bits. If the representatives agree, output that exact port. It is a true row bit and a zero in the edited column. If they differ, the binary clause of (2) fails for $`u=0,v_u=1`$. For the other direction read the flag and select the failed ternary occurrence of (2). Thus every branch costs constantly many nodes to finish or to supply a violated underlying label. For such a label use Main if its guard is on, Equality otherwise.

From the located group, the bounded split search and backward walk to a broken implication work on arbitrary helper values. The walk shares states by signed chain, current position and the two endpoint addresses. It forgets the comparison branch and other restrictions. Each step goes to a smaller position or a link check. Enforcer checks and at most six local repairs per starting triple have bounded size. Charge these shared phases once, as in the cited proof. At every ordinary failed clause terminal split on its attained address tuples at cost at most seven internal nodes and eight leaves. Its original zero remains zero under erasures. The new comparison terminals already name their tuples. This totals $O(N)$ physical vertices including leaves.

Finally take separate images under $X$ and the **edited** column map. Restrict all rectangles to the chosen preimages first. Each binary cover remains a cover and every labelled leaf remains valid, even if distinct preimages yield the same edited word. The [binary cover conversion](https://github.com/amcnamara/research-complexity/blob/b6f7cbf99a1826b720642da0b24639fa19c6b7b6/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signs/separator.md#the-promise-and-all-legal-outputs) uses at most one AND or OR per internal node. This argument charges no decoder of Bob's preimage to the circuit. The circuit is built on port inputs alone. The [private-column lower bound](one.md#lower-baseline-and-six-erasure-control) gives $`g_k\ge(8-k)p-1`$ for $`4\le k\le7`$, proving the remaining orders.

For $`k\ge8`$ zero a fixed block on every negative. Its eight-input OR costs seven gates. A circuit using fewer than eight inputs misses a row on all its used ports, since each port covers exactly one eighth of the rows. Accepting that row would accept every negative by monotonicity. Binary connectivity forces seven gates. This last threshold applies to every nonempty instance in the model.
