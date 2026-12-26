# Recovering a dense block on a shifted interval

A growing-width case for [CHAIN's question](https://github.com/amcnamara/research-complexity/blob/f35d16185be945b234f5f423bb4f00bc65799a79/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-shift/shift.md). It uses new local constraints after contraction. Neither the rank filters nor the parity sites of the cited obstruction supply that interface.

## Claim

Fix side length $n$ and integers $`2\le p,q\le n`$. Write

```math
a=(p-1)(q-1),\qquad 0\le D\lt\min(p-1,q-1).
```

For a simple bipartite graph $G$ on the two labelled shores, let $`d(G)=|E(G)|-2n+c(G)`$, counting all components including isolates. Let $P$ be perfect matching (PM) or the property that every component has even order (EVEN). On the ordinary $`n^2`$ positive edge bits there is a deterministic binary AND/OR DAG with constants of size $`2^{O(D)}(n+1)^{O(1)}`$ for the total monotone function

```math
[d(G)\ge a+D+1]\ \lor
\bigl([G\text{ contains }K_{p,q}]\land P(G)\bigr).
```

Here $p$ names the number on the left. The size exponents are absolute. There is no advice identifying any vertex of the block, no bound on the number of attachments, no random input and no NOT. The construction uses the [deterministic list](masks.md) and its stated external premise. With $`p=q=\lfloor n/2\rfloor`$ and $`D=\lfloor\log_2 n\rfloor`$ for large $n$, this covers a logarithmic interval at an interior nullity **on graphs containing such a block**. With the block promise removed it computes the displayed function, which can reject a graph satisfying $P$ on the interval.

## Read both signs of the block

Try every left anchor $u$ in separate parallel branches. In its branch mark $u$ and each other left vertex having at least $q$ common neighbors with $u$. Each such additional vertex contributes at least $q-1$ to a lower bound on nullity. Indeed, start with the star of $u$ and for each marked vertex add $q$ edges to those neighbors. One edge joins it to the component and the other $q-1$ create cycles. Nullity is nondecreasing under adding edges.

On $`d(G)\le a+D`$ at most $p$ left marks can occur, since $`p(q-1)\gt a+D`$. Guard the branch by at least $p$ left marks. Mark each right vertex adjacent to at least $p$ marked left vertices. Conditional on the guard this means adjacency to every one. If at least $q+1$ right vertices are marked then $G$ contains a $`K_{p,q+1}`$, costing $`(p-1)q\gt a+D`$. Require at least $q$ right marks as well.

On the promise and both guards we now have exactly $p$ left and $q$ right marks and every edge between them. Conversely if a block exists, choosing any of its left anchors marks at least that block, so the guards pass. For a left vertex the threshold of $p$ marks among the **other** left vertices now gives the negative sign of its mark. Use $q$ on the right. Every gate so far is positive. Failure of either guard disables the branch. Outside the nullity promise a positive overflow test suffices. In a fixed edge order count the present edges whose endpoints are connected by earlier present edges, using positive transitive closure for each prefix. The count is $d(G)$ since exactly $2n-c(G)$ edges join components. All thresholds here have polynomial size by counting prefixes up to the desired threshold.

## Change the local relations

Contract the marked block $C$ to one node and discard its internal edges. Retain **distinct labels** on the remaining edges of the loopless multigraph $H$, including parallel ones. The component count is unchanged. Thus

```math
d(H)=|E(G)|-pq-(2n-p-q+1)+c(G)=d(G)-a\le D.
```

Use a Boolean witness bit per original edge, with zero always permitted and one initially permitted for present noninternal edges only. An unmarked vertex retains CHAIN's exactly-one or odd constraint. Use one additional local constraint at $C$.

* For EVEN require parity $`|C|\bmod 2`$ on all selected boundary edges. The sum of required parities on each component of $H$ is its original order modulo two. An assignment exists exactly when every such sum is even. Pair up the vertices of odd demand within a component and take the sum modulo two of paths between paired vertices.
* For PM group boundary edges by their **original marked endpoint**. A vertex may have zero or one selected external edge. Let $`u_L,u_R`$ count the used vertices on the two shores of $C$. Require $`p-u_L=q-u_R`$. A matching on the exterior then extends precisely because the unused vertices induce a complete bipartite graph. This constraint entails $`u_L+u_R\equiv p+q\pmod 2`$.

Each constraint therefore forces a fixed parity on the sum of its incident bits. All checks must refer to the same exterior assignment.

### Positive supports without a supplied decomposition

For PM, in each group compute two attainability bits for counts zero and one using the permission wires. Drop counts above one. Combine the groups by keeping attainable pairs of total counts on the two shores. A table entry is the OR over pairs of compatible previous entries of their AND. Take the OR over final pairs satisfying the required equality. This is polynomial even with all $2n$ possible groups. EVEN needs just two parity states. To test support for one edge value, run the same test with that edge clamped to the value and keep its current permission as a conjunct. Repeating for each edge and value only adds a polynomial factor.

All lists of positions in these descriptions can be taken over the fixed universe. A positive switch with the two known signs of a condition selects either a pair of permission wires or the neutral pair $(1,0)$. For example the group at vertex $v$ includes an edge to $w$ when $v$ is marked and $w$ unmarked. The complementary signal is the OR of the opposite two signs. Inactive positions receive neutral values in tables and unconditional support in updates. Skip the original vertex check at a marked vertex in the same way. Keep the discarded internal edges fixed to zero, including in the masks. Thus the circuit need never branch on an unavailable negative input.

### Charge only the residual cap

Apply the [base support and class argument](https://github.com/amcnamara/research-complexity/blob/a9042377fa3345a31092e041a0a60c1460a49680/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-bottom/bottom.md#how-many-paths-can-remain) to these local relations. One free incidence is impossible because the fixed parity would determine it. With two free incidences fixing one determines the other at any further passing fixed point. In the free multigraph every nonisolated component therefore has minimum degree at least two. In a cycle, including a two-edge parallel cycle, all edges are one class. Otherwise suppress degree-two paths. In a component of nullity $r$ the sum of degrees at vertices of degree at least three is at most $`3\sum_v(\deg v-2)=6(r-1)`$, and each remaining class consumes two of these incidences. A path returning to the same node still uses two. Thus the number of classes is at most $3D$. This extension needs no simplicity of $H$.

For each anchor use [the mask circuit](masks.md#operation-for-chain) with $`N=n^2`$ and $`k=\min(N,3D)`$. Both relations above retain every genuine witness. A passing word of a covering sequence fixes all exterior edges, hence gives a genuine exterior assignment satisfying all relations, including the extension condition at $C$. Thus the AND of schedule answers on a guarded branch is exact under the cap. OR the guarded branches with the overflow wire. The $n$ branches, support tables and $2N$ simultaneous rounds per word add only fixed polynomial factors. This proves the claim.

## What is saved by recovering the labels?

Consider $`p=q=s=\lfloor n/2\rfloor\ge 2`$, with a hidden $`K_{s,s}`$ and an isolated matching on the remaining pairs. All these graphs have nullity $`a=(s-1)^2`$ and satisfy both predicates. A simpler contraction certificate would list fixed partitions of the labels, require each block connected in the input, and retain at least $a-D$ nullity **inside** the blocks, enough to leave at most $D$ outside on these examples. Even this weaker internal threshold forces the entire dense component into one block when $`D\lt s-1`$.

Indeed a proper split loses at least $s-1$ nullity. With $`l_j,r_j`$ vertices of the core shores in part $j$, its internal nullity is $`(l_j-1)_+(r_j-1)_+`$, where $`x_+=\max(x,0)`$. If the left shore is split then $`\sum_j(l_j-1)_+\le s-2`$ and the total is at most $(s-2)(s-1)$. A right split is identical, and separating the two entire shores gives zero. The outside matching contributes nothing. A connected block containing the core cannot include any other vertex, and no other component can contain a block of this size. Hence each partition works for at most one choice of the two shores. A covering list needs at least $`\binom ns^2`$ entries. The positive anchor tests replace that enumeration here.

This counts fixed connected partitions with an internal nullity certificate. It gives no lower bound on general positive DAGs. For arbitrary shifted instances there need not be a block of this type. A more general contraction would need recoverable membership, enough internal nullity and a positive test for local extendibility on the **same** boundary assignment. For EVEN a connected block always supplies that last condition by parity. For PM a mere parity condition loses the matching restrictions.

Two small controls illustrate the hypotheses. With $n=8$ and $p=q=4$, the disjoint union of two $`K_{3,3}`$ and one $`K_{2,2}`$ has nullity $4+4+1=9=a$ and both predicates hold. The guarded branches reject it because there is no $`K_{4,4}`$. Separately, attach two private leaves to one left vertex and two to one right vertex of $`K_{3,3}`$. The resulting connected graph has ten vertices and nullity four. The four leaf edges satisfy the contracted parity condition together, but the two leaves at a single vertex prevent a perfect matching.

## Matching the receiver's starting rank

For CHAIN's [specific interior start](https://github.com/amcnamara/research-complexity/blob/74036c8437a524ba69a0c909c61bf316a9653d47/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-shift/result.md), put $`r=\lfloor(n+1)/4\rfloor`$, $p=r+1$ and $q=n-2r+1$ for $`n\ge 8`$. The integer $r$ is within $1/2$ of $n/4$. Consequently

```math
(p-1)(q-1)=r(n-2r)=\frac{n^2}{8}-2(r-n/4)^2=\left\lfloor\frac{n^2}{8}\right\rfloor.
```

The last equality holds because the integer on the left is below or equal to $`n^2/8`$ by at most $1/2$. Here $`r\le n-2r`$. The width in **levels** is $D+1$, so the condition permits all widths up to $r$ and the construction is polynomial for logarithmic width. These parameters admit yes instances even for PM. Match $p$ pairs inside the block, attach one new left leaf to each of its other $q-p$ right vertices, and pair the remaining vertices off the block. Those attachments add zero nullity.
