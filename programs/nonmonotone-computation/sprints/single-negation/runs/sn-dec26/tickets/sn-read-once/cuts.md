# How much must a redesign change the two cofactors?

A natural way to tie two inputs is to keep the answers computed with the NOT output fixed at zero and one, but look for a new guard and new circuits for those two answers. Even allowing changes to **both** answers, this strategy encounters a quantitative obstruction. On the family below the obstruction has a matching construction.

Use the [sprint conventions](../../../../SPRINT.md#opening-independent-review). The input is a DAG computing one increasing bit on the whole cube with at most one NOT. Count all binary AND and OR gates including the guard. Wires, inputs, constants, depth and reuse are free. In the high cofactor replace the NOT by one throughout and keep the syntax. Unfold a proof by taking both ordered children of each AND and one tagged child of each OR, ending at raw labels or one. Zero has no proof. The guard is tested at the set of raw labels used. A proof passes if that guard is zero. A physical gate's matrix tests subproofs against single-hole contexts across all occurrences, allowing independent choices on repeated visits.

Write the redesigned answer as $`F=H'(x,\neg G'(x))`$. Its positive cofactors are $`A'=H'(x,0)`$ and $`D'=H'(x,1)`$. Thus $`A'\le F\le D'`$. Use a dummy zero guard and identical cofactors for a positive circuit. Write $`B'`$ for the new binary size and $`w'\ge1`$ for a bound on the number of all-one rectangles covering the ones of each new matrix. Let $`R\le B'w'`$ sum these counts over binary gates of the high cofactor. No new guard, gate, proof, table type or cofactor is prescribed in the lower bound.

## A cut bound for every redesign

Let $L$ be a simple graph with $m$ vertices and maximum degree at most a fixed $`\Delta\ge1`$. Each vertex has two raw ports $`o_i,d_i`$. Use

```math
P=\bigwedge_i(o_i\lor d_i),\qquad
Q_C=\bigvee_{ij\in E(C)}o_i o_j,\qquad Q=Q_L.
```

For a spanning subgraph $C$ let $`\mathrm{cw}(C)`$ be its carving width. Use a rooted binary tree with the vertices as leaves, minimizing the maximum number of edges of $C$ leaving a descendant leaf set. The root cut costs zero. This is the unrooted convention with an edge subdivided for the root. For one vertex use zero.

For an independent set $I$ of $L$, its orientation selects exactly the ports $`o_i`$ for $`i\in I`$ and $`d_i`$ otherwise. Suppose the following conditions hold for the redesigned circuit.

1. On a fraction $`\alpha\gt0`$ of the **uniform independent sets** of $L$, there is an input at that orientation with $`F=1`$ and $`A'=0`$. Choose one per such orientation. Other inputs may vary. Every true subset of the chosen word contains all its selected ports and a fixed set of $b$ additional raw markers. A common set of mandatory inputs implied by $F$ globally can be left out of the marker count.
2. Put an edge $ij$ of $L$ in $C$ only if $`G'`$ is high whenever both $`o_i,o_j`$, the markers and the globally mandatory inputs are present. It suffices to test with everything else zero. A sufficient witness is a subset of that test word on which $`D'=1,F=0`$. Indeed the new guard must be high there and stays high.

Then

```math
\mathrm{cw}(C)\le O_\Delta\left(1+b+\log_2\frac{R+1}{\alpha}\right). \qquad (1)
```

The point of $C$ is that the redesign may choose which conflicts to fix. The proof never requires all conflicts to be high. In particular a splice may use a different conflict and fail to occupy every vertex.

### Large groups of occurrences

Put $`p=1/(1+2^\Delta)`$. Under the uniform independent-set distribution any fixed $j$ vertices are all avoided with probability at most $`(1-p)^j`$. Condition on earlier avoidances by deleting those vertices. At the next vertex, deleting its neighbors from the independent set and inserting it maps omitting sets to containing sets with multiplicity at most $`2^\Delta`$.

For any specified $`U\subseteq V(L)`$ of size $s$ let $`Y=|I\cap U|`$. Taking a random half of $U$ by independent fair coins in the avoidance bound gives

```math
\mathbb E\,2^{-Y}\le (1-p/2)^s,\qquad
\Pr[Y\lt ps/4]\le 2^{ps/4}(1-p/2)^s\le e^{-ps/4}. \qquad (2)
```

Take $`K=\lceil(16/p)\ln(4\cdot 2^b(R+1)/\alpha)\rceil`$. If $`s\ge K`$, a fraction at least $`\alpha/2`$ of all independent sets have both the failure in condition 1 and $`Y\ge ps/4\gt3`$.

On each such word $`G'`$ is low and $`D'`$ has an enabled proof. Its support is low by positivity of the guard and true by high-cofactor evaluation. It contains all indicated ports and markers. Weight an occurrence by the number of **distinct** $`o_i`$ it supplies for $`i\in U`$. The root has weight $Y$, leaves at most one, OR preserves weight on the chosen child and AND is subadditive. Descend by the heavier child of ANDs to the first occurrence of weight at most $`2Y/3`$. Its weight exceeds $`Y/3`$, so it is binary.

Group the selected incidences by physical gate, a covering rectangle and the subset of markers supplied inside. If there are any such incidences then $`R\ge1`$. Some group has mass at least $`\alpha/(2^{b+1}R)`$ in the original distribution. Within the group every splice is syntactically legal and passes. It retains the markers because every marker missing inside is supplied by every exterior. It is low and true on its support, hence contains all globally mandatory inputs.

Let $S$ be the set of vertices whose positive port $`o_i`$ occurs inside **some** group member, and $T$ the corresponding union outside. There is no edge of $C$ between $S$ and $T$, even if they overlap. Otherwise splice the corresponding interior and exterior, contradicting condition 2. The omitted set $`Z=V(L)\setminus(S\cup T)`$ is avoided throughout the group. Thus

```math
|Z|\le p^{-1}\ln(2^{b+1}R/\alpha)\le K. \qquad (3)
```

### From a group to a tree

Fix a reference incidence in the group. Partition $`V(L)`$ into two sides. Put $`S\setminus T`$ inside and $`T\setminus S`$ outside. Assign the overlap to agree with the reference on its selected positive ports, putting a repeated port inside. Other choices are arbitrary. Each side contains at least $`ps/12`$ vertices of $U$, by the reference weight and the number of its selected ports missing inside. Every edge of $C$ across the partition touches $Z$. Indeed vertices in the overlap have no neighbors in $`S\cup T`$ under $C$. The cut costs at most $`\Delta K`$.

This holds for **every** $U$ of size at least $K$. To build the tree recurse on a current part $W$ starting with all vertices. Stop at singletons. Let $d$ count edges of $C$ leaving $W$ and take $U$ to be the vertices of $W$ incident to them. When $`|U|\lt K`$ split off any singleton, paying at most $`d+\Delta\le\Delta K`$ per child. Otherwise split by the preceding partition. Both children are nonempty. With $`\rho=p/12`$, each child loses at least $`\rho|U|\ge\rho d/\Delta`$ old boundary edges to the other child and gains at most $`\Delta K`$ new ones. Its boundary is at most

```math
(1-\rho/\Delta)d+\Delta K.
```

Starting at zero keeps every boundary at most $`\Delta^2K/\rho`$. This proves (1) without assuming any particular gate layout or invoking a graph decomposition theorem.

## A read-once pair and a matching upper bound

Take **any** one-miss seed $`h(X)=H(X,\neg G(X))`$ from the sprint with $`G(0)=0`$, binary count $B_h$ and width $w$. Let $`A=H(X,0)`$ and $`D=H(X,1)`$. To make the lower test nonvacuous assume $`A\ne h`$. The upper bound only needs that the seed high matrices have covers of size $w$. The specified prime tables of the sprint imply this by using a rectangle for each prime and the rows or columns containing it.

Take fresh raw bits $`u,v,s,r,c`$ disjoint from the graph and seed. Make each of $u,v$ feed only its indicated gate in

```math
U=u(sP),\qquad V=vs,\qquad J=VQ,\qquad W=V(Q\lor r).
```

Use one NOT on $`G(X)\lor J`$. With $z$ its output use the continuation

```math
U H(X,z)\ \lor\ W\big(z\lor rG(X)\lor J(r\lor U\lor c)\big). \qquad (4)
```

The two single wires can feed many consumers below these gates. The second reaches both the guard and the continuation. The exact answer is

```math
U h(X)\lor Vr\lor J(U\lor c). \qquad (5)
```

With $J$ low the second branch is $Vr$, since $`W=Vr`$ then and either $z$ or $G$ is true. With $J$ high that branch supplies $`r\lor U\lor c`$ and absorbs the first. This proves total monotonicity. When $L$ has an edge, both arms of $W$ matter. Take a conflict with $`V=c=1,r=U=0`$ and a conflict-free word with $`V=r=1,U=0`$. For the seeds with $`A\ne h`$, both pair members matter on the full cube.

**Before the tie.** The first branch of the high producer always omits $v$, so every seed proof has exactly its old acceptance. At seed gates all contexts merely duplicate old contexts. All proofs of $U$ in that branch are interchangeable. In the second branch every proof through $`rG`$ or the term containing $J$ is rejected, as is a proof of $W$ using $Q$. Only the $Vr$ option with the one at $z$ passes there. Give the occupancy, conflict, routing and second-branch nodes rows of width at most one. At $W$ there is just one nonempty row, and at the OR involving $z$ the other alternatives have empty rows. Uses inside the rejected alternatives add only zero columns. Give the first product and the output OR columns of width at most one. The first product has a row child. Private copies of $G$ in the positive continuation can be used to keep seed nodes separate. Constants and raw leaves can use rows. Thus there is no new miss or increase of width, including for an essential AND above the seed's missed product. The total binary count $B$ is $`O(B_h+m+|E(L)|+1)`$.

**After the tie.** Set $`u=v=t`$, still using $U,V,J,W$ for their tied values. Both $t$ and $s$ are now globally mandatory. For the supplied continuation the two cofactors are

```math
A_*=UA\lor VrG\lor J(r\lor U\lor c),\qquad
D_*=UD\lor W. \qquad (6)
```

For any exact one-NOT redesign of (5) use two tests.

* Set $`t=s=1,r=c=0`$ at each independent orientation and vary $X$. Count the fraction $`\alpha`$ of orientations where $`A'`$ fails anywhere to compute $h$. The answer there is $h$ and every true subset requires the whole occupancy because there is no conflict. The supplied $`A_*`$ fails on every orientation.
* For edge $ij$ set just $`t,s,o_i,o_j`$ to one. Take $`m\ge3`$. The answer is zero and $`D_*=1`$. Let $C$ consist of the edges where $`D'`$ **still gives one**. This forces high guard on each edge test. The two tests require no markers, so $`b=0`$ in (1).

Thus for every redesign with $`\alpha\gt0`$,

```math
\mathrm{cw}(C)\le O_\Delta\left(1+\log_2((1+B'w')/\alpha)\right). \qquad (7)
```

Only these evaluations are used. All other values, all gates and the guard may change.

### Realizing any chosen set of retained edges

Fix any spanning subgraph $C$ and let $R_0$ contain the remaining edges. Use

```math
J_C=VQ_C,\qquad J_R=VQ_{R_0},\qquad W_C=V(Q_C\lor r).
```

Take $`z=\neg(G(X)\lor J_C)`$ and output

```math
UH(X,z)\lor W_C\big(z\lor rG(X)\lor J_C(r\lor U\lor c)\big)\lor J_R(r\lor U\lor c). \qquad (8)
```

Build each occurrence of $P$ by a private tree of occupancy factors following an optimal carving tree for $C$. Use separate copies for the positive branches as needed and avoid sharing the seed's internal nodes with the switches. Formula (5) with $`J_C`$ and the extra last term gives precisely the old function. The new zero cofactor agrees with $`A_*`$ **on all words**, by (6) and $`J=J_C\lor J_R`$. The new high cofactor is

```math
UD\lor W_C\lor J_R(r\lor U\lor c).
```

It agrees with $`D_*`$ when $`J_R=0`$ or $`J_C=1`$, stays below $`D_*`$ everywhere, and retains exactly the requested edges in the test. No positive implementation of $h$ was used.

### Counting covers in the actual new syntax

Put $`k=\mathrm{cw}(C)`$. The new per-matrix cover bound and total binary count satisfy

```math
w'=O\big(w+(|E(L)|+1)2^k\big),\qquad
B'=O(B_h+m+|E(L)|+1). \qquad (9)
```

* In the first branch a proof passes precisely when the seed proof passes and the positive ports of the occupancy proof form an independent set of $C$. At seed nodes restrict exterior columns to successful occupancy choices and pull back the old covers. At a subtree of the occupancy tree, split the candidate interior proofs by the choice of positive port at each inside endpoint of a crossing edge of $C$. Ignore any internally conflicting proofs. There are at most $`2^k`$ classes. In each class, absence of all other conflicts and success of the seed depend only on the exterior. Each class thus gives an all-one rectangle. At the product with the flags and at the branch root a single rectangle suffices when only one context is present.
* The middle branch has the same trivial acceptance behavior as the second branch before tying, with $C$ in place of $L$. All its proofs containing $`J_C`$ or $`rG`$ are rejected.
* In the last branch fix the chosen edge of $`R_0`$ in the conflict proof. Its endpoints add two positive ports to the exterior of any occupancy subtree. In the previous count one must additionally disallow internal neighbors in $C$ of those two ports. For the fixed edge this is a restriction on interior rows and the same bound applies. Sum over the at most $`|E(L)|`$ choices. Within the edge OR tree itself there are at most that many subproofs at a gate, each giving one rectangle. Above the occupancy tree and within the three-way OR one can again fix the edge, then the subtree has at most one context per fixed edge. The branches in this description use disjoint internal gates. Raw labels and constants have at most one proof.

This proves (9) even though a conflict outside $C$ can combine with an occupancy proof to produce a conflict inside $C$. It also prices the new guard and all copies of auxiliary gates. At $`C=\varnothing`$ the last branch always passes and its matrices need at most one rectangle. The bound then improves to $`O(w)`$.

### Interpretation

For families with bounded degree, $`N=B+w+1`$ and prescribed retained subgraphs $C$, the following are equivalent.

1. There exist polynomial-size redesigns retaining all specified edge tests, with $`2^{o(N)}`$ rectangles per matrix and $`\alpha\ge 2^{-o(N)}`$.
2. $`\mathrm{cw}(C)=o(N)`$.

Necessity uses (7) and monotonicity of carving width under edge deletion. Sufficiency uses (8)–(9) and even retains the entire zero cofactor. With polynomial covers and inverse-polynomial $`\alpha`$ the exact threshold is $`O(\log N)`$ instead. Taking $C$ empty gives **unconditional stability for (4)**.

For a concrete obstruction choose the [two-path graphs](https://github.com/amcnamara/research-complexity/blob/91f4257d4dbf29a4b5ed9284020b743333d289f8/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/price.md), of degree at most four, with at least $`m/20`$ crossings in every cut having both sides of size at least $`m/3`$. Every binary tree contains such a cut by descending through heavier children. Fix $`B_h+w=O(m)`$, so $`N=\Theta(m)`$. Even correcting any $`m/40`$ edge tests leaves $`\mathrm{cw}(C)\ge m/40`$. With polynomial size and subexponential covers, either the high cofactor must correct more than that many tests or the low cofactor must compute the whole seed on all but a $`2^{-\Omega(m)}`$ fraction of orientations. This rules out arbitrary guards and arbitrary producer changes subject only to retaining these two kinds of disagreement at the stated rates. It does not rule out unrestricted redesign. In fact (8) supplies it here.
