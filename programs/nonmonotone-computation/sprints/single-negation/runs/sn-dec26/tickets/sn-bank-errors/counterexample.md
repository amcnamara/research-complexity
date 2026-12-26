# A bank retaining one high error on every edge

**The proposed bound fails.** There are arbitrarily large connected simple graphs $L$ with $m$ vertices, maximum degree three and $`\mathrm{cw}(L)\ge m/80`$. Use the bank of [the assigned comparison (11)–(12)](https://github.com/amcnamara/research-complexity/blob/2cd15270232809382058eff4122183ca420b9e77/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-read-once/bank.md#setup-and-relation-to-the-two-earlier-reductions) with [edge reports](https://github.com/amcnamara/research-complexity/blob/2cd15270232809382058eff4122183ca420b9e77/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-read-once/reports.md#port-words-and-the-two-tests). We take $`C=L`$ and specify one inconsistent pair across each edge. Our exact redesign has

```math
\alpha=1,\qquad n=3,\qquad |T|=1,\qquad
B_*\le216m+40,\qquad w_*=1. \qquad (1)
```

It keeps the entire low cofactor of the supplied circuit. On isolated conflict tests, all pairs outside the selection have an exact high cofactor. The quantifier is existence of prescriptions defeating a proposed uniform necessity. The actual port labels in the prescription matter.

## The graph

Take two spanning paths on the same $r$ names whose simple union $J$ has at least $`r/20`$ crossing edges at each cut with both sides of size at least $`r/3`$. Use [the two-path construction](https://github.com/amcnamara/research-complexity/blob/91f4257d4dbf29a4b5ed9284020b743333d289f8/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/price.md) for all sufficiently large $r$. Briefly, a uniform order at a fixed balanced weight has at most $`2^{1+rH_2(1/20)}`$ bit strings with at most $`r/20`$ transitions, out of at least $`2^{rH_2(1/3)}/(r+1)`$ possibilities by the binomial mode bound. Here $`H_2`$ is binary entropy. The difference of the two entropy values in decreasing order exceeds $`1/2`$. Two independent orders and a union bound over at most $`2^r`$ cuts suffice. Dropping duplicate edges preserves the crossings of each path.

Make two layers, with the first path on vertices $`(0,j)`$, the second on $`(1,j)`$. Join the two occurrences of each name $j$ by a vertical matching edge. This is $L$, with $`m=2r`$. We use binary trees on the vertices as leaves, minimizing the maximum number of graph edges leaving a descendant leaf set.

In any such tree for $L$ keep the layer-zero leaves, suppressing unary nodes. Some cut of this pruned tree has between $`r/3`$ and $`2r/3`$ names on one side, by descending through the heavier child. Use a corresponding cut of the original tree. Route each edge of $J$ between its layer-zero endpoints either along the first path's edge or via two vertical edges and the second path's edge. No edge of $L$ is used more than twice, since each name has at most two neighbors along the second path. Each crossing of the pruned cut uses a crossing of the original cut. Thus the latter has at least $`r/40=m/80`$ crossings.

## Ports and the prescribed errors

At vertex $v$ there is a separate raw input for each bit assignment to its incident edges. Selecting a port reports those bits. Occupancy $P$ asks for at least one port per vertex. Inconsistency $Q$ is the OR of products of two distinct ports reporting opposite bits on some edge, including disagreements at a single vertex. A uniform consistent orientation comes from independent uniform edge bits and selects exactly one port per vertex. The **vertical bit** of a port is its report on the matching edge at its vertex.

Choose the following pairs, one for each edge.

* On each vertical edge choose any two ports at opposite endpoints disagreeing on that edge.
* On each path edge choose opposite-endpoint ports that disagree on that edge and **both report zero on their own vertical edges**.

Such choices exist because each incident bit can be set independently within a port word. Write $S$ for the OR of the chosen products and $U$ for the OR of all other inconsistent products. Thus $`Q=S\lor U`$. Multiple conflicts can set both. The proof also works for any subcollection of all the eligible products described by the two bullets, including the whole collection. This larger selection retains every opposite-endpoint disagreement on the matching and a quarter of the opposite-endpoint disagreements on each path edge.

## Replacing occupancy on the consistent inputs

For each name $j$ and each layer $`i\in\{0,1\}`$ make a list of options

```math
D_{ij}=\{\text{ports at }(i,j)\text{ with vertical bit }0\} \cup \{\text{ports at }(1-i,j)\text{ with vertical bit }1\}.
```

Build a positive circuit $`R_i`$ choosing one port from each list in the order of path $i$. Forbid a consecutive choice when **both** vertical bits are zero and the ports disagree on their common path edge. For a first option $p$ the state is its raw bit. At each later position the state for $q$ is the AND of the port $q$ and the OR of all compatible preceding states. OR the final states. This shared recurrence enumerates all and only the allowed choices on unfolding, by induction on the prefix. Put $`R=R_0R_1`$.

Two facts are needed.

1. **If $`Q=0`$, then $`R=P`$.** At each matched pair all present reports on the vertical edge agree. If that bit is zero the two lists require the ports of their own layers. If one, the requirements are exchanged. If neither vertex is present both tests fail there. With $P$ true, agreeing reports on all path edges also ensure compatibility at every transition.
2. **Every proof of $R$ avoids $S$ on its support.** Opposite endpoints disagreeing on a vertical edge are options of the same list, so both cannot occur. Two eligible path ports would have to be consecutive options in the group for their own layer, which forbids this disagreement. These statements hold for the two independent proofs combined, with arbitrary internal reuse.

The second property is stronger than the first. In particular $R$ is allowed to accept some inputs with $`Q=1,P=0`$.

## Exact circuit and both cofactors

Use the three-data version of [seed (19)](https://github.com/amcnamara/research-complexity/blob/2cd15270232809382058eff4122183ca420b9e77/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-read-once/bank.md#replication-and-a-tight-control-for-the-marker-term). For $`X=(x_0,x_1,y)`$ put

```math
\begin{aligned}
A(X)&=y(x_0\lor x_1),& D(X)&=x_0\lor y,\\[0pt]
H(X,z)&=A(X)\lor zD(X),& K(X,z)&=A(X)\lor zx_0,\\[0pt]
h(X)&=H(X,\neg y)=x_0\lor yx_1,& K(X,1)&=h(X).
\end{aligned} \qquad (2)
```

The seed has all inputs essential. It has a single passing high proof, through $`zx_0`$. All gates can use rows of width one and there are zero misses, allowed by the source promise. It therefore also meets the two-selector entrance condition, vacuous for a missed prime here. In that source each pair member feeds just its selector. Pure high proofs of either selector mode have the seed acceptance, and mixed proofs force the whole bank into the guard and fail. The two modes give at most two nonempty row types per node, including at suppliers. Thus there is no extra missed product or exponential source cost.

For the bank $`a=(a_0,a_1,a_y)`$ let $`M=a_0a_1a_y`$, and use componentwise operations in $`Y=X\lor a`$. The exact target and the supplied cofactors are

```math
F=t(PM\lor Q)h(X\lor Qa),\qquad
(A_*,D_*)=t(PM\lor Q)(A,D)(X\lor Qa). \qquad (3)
```

This is a total increasing output. Use one NOT and the following continuation, allowing distinct positive copies of the data work in each branch.

```math
z=\neg\big(y\lor(t S a_y)\big),\qquad
H'=t\big(M R H(X,z)\lor S H(Y,z)\lor U K(Y,z)\big). \qquad (4)
```

Let $`A',D'`$ result from setting $z$ to zero and one. Then on **all** words

```math
H'=F,\qquad A'=A_*,\qquad
D'=\begin{cases}D_*&\text{if }Q=0\text{ or }S=1,\\[0pt]
F&\text{if }Q=1,\ S=0.\end{cases} \qquad (5)
```

For $`t=0`$ all answers vanish. With $`t=1,Q=0`$, property 1 and (2) give (5). With $`Q=1`$, the $`MR`$ term is absorbed at either frozen value of $z$. Indeed it requires $M$, making $Y$ all ones and both $H$ and $K$ there one. When $`S=1`$, the $H$ branch dominates $K$ and the guard is the last coordinate of $Y$. When $`S=0`$, the $K$ branch gives $`h(Y)`$ at high cofactor, and if $y$ forces the low cofactor then $`A(Y)=h(Y)`$ as well. This proves the identities, including overlapping conflicts.

On every consistent orientation, $`t=M=1`$ and $`X=(1,0,0)`$ witness $`F=1,A'=0`$. At each prescribed pair alone take $`t=1,X=0,a=(0,0,1)`$. Then $`Q=S=1`$, $`h(Y)=0`$ and $`D(Y)=1`$. This is a high false positive at the same singleton $`T=\{y\}`$ throughout. On any other isolated conflicting pair $`S=0`$, and the high cofactor is exact for **all** bank inputs. Both settings of the NOT are needed on the exhibited words.

## Gate and matrix prices

At most eight ports occur at each vertex, and each list also has at most eight options. Each vertex supplies at most 28 within-vertex conflict pairs and each edge at most 32 opposite-endpoint pairs. The total is at most $`28m+32(3m/2)=76m`$. Enumerate the distinct pairs **once**, splitting the AND gates between two OR trees for $S$ and $U$. This costs at most $`152m`$ binary gates. Each new position of either path after the first uses at most eight states, each costing at most seven ORs and one AND. Including the final ORs, the two paths cost at most $`128(r-1)+14\le64m`$. The remaining costs are one gate for $R$, two for $M$, three for the guard with $S$ reused, two private copies of $Y$ at three gates each, two copies of $H$ at five each, four for $K$, and seven for the products and collection in (4). This proves the binary budget in (1). There is just one additional unary NOT.

For the default matrices freeze the NOT at one and retain all proof choices. A gate sees every subproof and every single-hole context, even on repeated visits. Outside of raw leaves and the frozen wire, keep the three branches disjoint. The guard's use of $S$ disappears on freezing. On a complete proof the port support in the three branches is respectively as follows.

| Chosen branch | Port support | Acceptance |
|---|---|---|
| $`MRH(X,1)`$ | A proof of $R$, avoiding $S$ by property 2 | No raw $y$ |
| $`SH(Y,1)`$ | Exactly one selected pair | Neither $y$ nor $`a_y`$ |
| $`UK(Y,1)`$ | Exactly one other pair, so $S$ is false | No raw $y$ |

Every proof includes $t$. In the last row a distinct pair cannot be contained in a two-element support. The data and bank bits are disjoint from all ports. Thus **within each branch acceptance just forbids a fixed set of raw labels**. At every internal node of that branch the passing entries are the product of the subproofs avoiding that set and the contexts avoiding that set outside the hole. This works even at a reused path state with many different continuations. A collecting OR or the top product has one context in this syntax. Each shared leaf has at most one proof. Guard-only nodes have no high contexts. These checks cover every physical matrix and prove $`w_*=1`$.

Together with $`\mathrm{cw}(C)\ge m/80`$, (1) contradicts the proposed $`O_\Delta(1+|T|+\log_2((1+B_*w_*)/\alpha))=O(\log m)`$ bound.

## The missing vertices occur in actual accepted splices

Take all horizontal reports zero. Use the two consistent orientations with all matching bits respectively zero and one. In the first branch of (4) use the passing seed proof through $`zx_0`$, all bank markers and the required $t$. Cut at $`R_0`$. Crossing the first interior with the second exterior gives both port words at every layer-zero vertex, differing just in the vertical bit, and **nothing at any layer-one vertex**. The opposite splice exchanges the layers. Each splice has $`U=1,S=0`$ and passes in the same rectangle. The target is true there by the conflict term with full bank. This realizes the [local swap at the end of the earlier comparison](https://github.com/amcnamara/research-complexity/blob/2cd15270232809382058eff4122183ca420b9e77/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-read-once/reports.md#the-bank-and-the-marked-exterior) simultaneously across the matching. The switch argument's forced occupancy at all splices is unavailable.

## Verification

[Route.lean](Route.lean) checks the matching-pair calculation, assignment of potential conflicts to lists, the two seed forms, absorption at fixed cofactors, low preservation, exact output and the isolated test. Its global calculation takes $`Q=0\Rightarrow R=P`$ as a hypothesis. The path induction, proof-support argument, sizing, scope of the matrices and graph construction are hand proofs.

[check.py](check.py) constructs the actual binary DAG on two paths of length one and the two matching edges. It evaluates every input at the true, low and high settings. For each tagged high proof it visits every gate occurrence with its exterior, then checks that the passing entries have the cardinality of the product of their two projections. It also checks both crossed supports above and all 56 isolated conflicts. There are 177 binary gates and one NOT. Each selection has 8,388,608 input words and 198 physical high matrices including leaves.

| Selected pairs | Tagged high proofs | Passing proofs | Total matrix entries | Largest cover needed |
|---:|---:|---:|---:|---:|
| 4 | 1,352 | 516 | 46,086 | 1 |
| 20 | 1,384 | 452 | 41,846 | 1 |

The finite instance checks the circuit and the behavior of the swap. Linear carving width holds by the unbounded construction.
