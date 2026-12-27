# What a lower bound on unmasked unions does force

Use [the active comparison (1)–(2)](https://github.com/amcnamara/research-complexity/blob/b7c28f10c187d9e82f73e5ecdedcf71ea850e3e3/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-active-unions/guard.md#the-active-comparison). A positive circuit $T$ that replaces the negated guard only on active words must still agree with $K$ on **every** exact pair. So must any positive circuit for the total $f$. This note requires only exact-pair agreement, **before** adjoining either threshold or the cofactor. There is a structural lower bound on proofs in every such positive circuit if the unmasked union $U$ is hard. This does not give a gate lower bound by itself.

## Two budgets recover the query

Take a proof of $T$ by selecting one child at an OR and independently taking both at an AND, even if the wires share a node. One has empty support, zero has no proof, and a variable uses its raw label. The support is the set of labels used, split into left and right sets $S_X,S_Y$. Enabled means both sets are contained in their respective input words. A positive circuit accepts exactly when a proof is enabled, by gate induction.

```math
 U(X,Y)= D(X,Y)\land
 [\text{some enabled proof of }T\text{ has }|S_X|\le k,\ |S_Y|\le k].
 \qquad (7)
```

Indeed, a positive exact pair supplies such a proof, possibly omitting some of its labels. Conversely extend those two supports independently to $k$-sets inside the input, possible since $D=1$. The proof is still enabled there, so that exact pair is positive. This is why the argument works even for separators allowed to misbehave off the active set. Counting only total weight can fail. Take $`m\gt k`$, $`K=0`$ and $`T=[|X|\ge k+1]`$. A proof with $`k+1\le 2k`$ left labels and no right label passes the total test but cannot be completed. [Lift.lean](Lift.lean) checks the set-level equivalence and this control.

## Charging physical edges

Choose *any subfamily* of the accepted exact pairs and for each choose just one enabled proof in the same positive circuit of size $b$. For each occurrence let $E$ be the labels used both inside and outside. Record the distinct values per physical node. At each physical edge, counted by parent and ordered slot, record just the **pairs** of parent and child values $`(E,A)`$ seen there. Here $A$ is a local set, unrelated to the cofactor. Write $z$ for the total number of such records, and $w$ for the largest number of distinct values at one node, at least one by convention.

There is a positive circuit $J$ with $`J\le U`$ everywhere, accepting the chosen pairs, at price

```math
 O\big(mk+(k+1)^4(1+z)\big),\qquad z\le 2bw^2. \qquad (8)
```

Use [the earlier grouping by set difference, (6)–(8)](https://github.com/amcnamara/research-complexity/blob/51597226dc4dbe7db5cc4934343ecc575f7fe720/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-support-overlap/groups.md#charge-the-common-remainder-once) with **two separate bills**. Here is the argument so that the role of partial coverage is explicit. At node $v$ and recorded set $E$, keep a wire for each pair of integers from zero through $k$. A proof of the wire has to reproduce a proof at $v$ whose left and right support sizes **outside** $E$ are at most the two bills. Use the actual input at a leaf, billing its label on its own side unless in $E$. Constants cost zero with no proof for zero. At an OR transmit each recorded child at the same bills, with the same crossing set.

At an AND use parent set $E$ and group each child list by $`D'=A\setminus E`$. These keys match on actual siblings. Indeed for supports $S,T'$ and exterior $O$ their sets are

```math
 E=(S\cup T')\cap O,\quad A=S\cap(O\cup T'),\quad B=T'\cap(O\cup S),
 \quad D'=A\setminus E=B\setminus E .
```

OR candidate wires separately on each side within a group at fixed bills. AND the two resulting wires and add their bills and the two counts of $`D'`$, dropping overflows. For **arbitrary** supports $P,Q$ at a mixed join from that group,

```math
 (P\cup Q)\setminus E\ \subseteq\ (P\setminus A)\cup(Q\setminus B)\cup D' .
```

This is sound on each raw side separately. In an actual recorded proof it is a disjoint equality. The three parts are the unique left-child labels, the unique right-child labels and the shared labels, all outside the exterior. Thus each chosen proof attains its exact bills at every occurrence. These fit because its whole support fits. At the root take all bills at empty crossing and AND with $D$. Now (7) proves soundness even if the mixed joins generate additional proofs. For an empty selection just use zero.

Prefix thresholds cost $O(mk)$. Each edge record costs $`O((k+1)^2)`$ for collection, each group $`O((k+1)^4)`$ for bill combinations and output ORs, and the number of groups is at most $z$. No lists of proofs become inputs or separately charged copies. This proves (8).

## A consequence for every cheap redesign

On selecting **all** accepted pairs, $J=U$ by monotonicity. In particular [REDESIGN's lower bound (1)](https://github.com/amcnamara/research-complexity/blob/f664ce486f3d2383be5c6604ca8306f867a63f6b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-layer-unions/lower.md) implies, conditionally on its hand proof, that every polynomial-size positive exact-pair classifier in that family, with **any** choice of enabled proofs, requires

```math
 w\ge 2^{\Omega(m^{1/8}/\sqrt{\log m})},\qquad
 \max |E|\ge\Omega\left(m^{1/8}/(\log m)^{3/2}\right). \qquad (9)
```

The last implication uses at most $`(2m+1)^d`$ sets of size at most $d$, by listing and padding. For each classifier some accepted pair forces the large crossing on **every** enabled proof. Otherwise choose a proof of small maximum crossing for each pair. The physical occurrence need not be the same.

**Most positive tests.** More follows from [the receiver's estimate (8) and parameters (9)–(10)](https://github.com/amcnamara/research-complexity/blob/f664ce486f3d2383be5c6604ca8306f867a63f6b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-layer-unions/lower.md#parameters-and-the-positive-lower-bound). Use its **unpadded** positive-size comparison with $`\theta=1/2`$. Denote its exact-pair law by $P$ and its negative law by $N_1$. Here $P$ is supported on consistent tests, $`\Pr[K(P)=1]=1-o(1)`$, $`U(N_1)=0`$ surely and $`r=\Theta(m^{1/8}/\sqrt{\log m})`$. For a positive circuit of at most $`2^{4r}`$ gates vanishing on the negative tests, the first alternative of the cited (8) is excluded for large parameters. Its acceptance probability on $P$ is at most

```math
 \frac{\gamma+2^{4r}\gamma^{r+1}}{1-\gamma}
 \ \le\ \frac{1+2^{-8r}}{4095},\qquad \gamma\le1/4096 . \qquad (10)
```

For each physical node of a polynomial-size classifier, prescribe *any* menu of at most $`2^r`$ allowed crossings. Select all accepted exact pairs with even one enabled proof respecting all the menus, and choose such proofs. By (8), $J$ has at most $`2^{2r}m^{O(1)}\le2^{4r}`$ gates eventually, and it vanishes on the negative tests. So (10) bounds the total probability of the selection. In particular put every set of size at most $`\lfloor r/\log_2(2m+1)\rfloor`$ on every menu. With probability at least $`1-1/4095-o(1)`$ the sampled pair is accepted and **all** its enabled proofs have a larger crossing somewhere. The probability statement uses the specified law, not uniform pairs on the full layers. It applies separately to every classifier and choice of menus.

This is a transfer of an already stated **separator estimate**, without additional hypotheses on the negative construction or any independent verdict on it. The two OR section conditions are satisfied by the cited family but unnecessary in (7)–(8). The [easy increasing output](https://github.com/amcnamara/research-complexity/blob/c86a0f278091acefc738def625d6bf1ac2f91778/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-layer-unions/application.md#the-hard-query-occurs-at-a-forced-miss) at its main tag fixes $D$ as in (1) and takes $A$ true throughout the strict upper band inside $D$. At an accepted exact pair there is just one active extension, so [the local cover criterion](https://github.com/amcnamara/research-complexity/blob/b7c28f10c187d9e82f73e5ecdedcf71ea850e3e3/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-active-unions/guard.md) holds with one word. The active answer can be cheap while every positive classifier still pays the proof complexity in (9). The lower bound on the independent union query transfers to a **gate** bound through (8) only with an additional bound on the records. Neither positive size nor the number of guard-zero covering words supplies such a bound.
