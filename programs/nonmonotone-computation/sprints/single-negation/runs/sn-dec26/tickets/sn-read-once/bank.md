# Which markers matter in the earlier pair lift?

The cut estimate [(1)](cuts.md#a-cut-bound-for-every-redesign) charges the labels that have to survive a splice. This note gives both a lower test using only a subset of these labels and a compatible upper construction that uses them to change the producer. The marker term can be linear even when the producer admits width one.

## Setup and relation to the two earlier reductions

Use the same occupancy $P$, conflict $Q$ and bounded-degree graph $L$ as in [the switch](cuts.md). For a total increasing seed $`h(X)=H(X,\neg G(X))`$ on $n$ inputs use a fresh $n$-bit bank $a$, with $`M=\bigwedge_i a_i`$. Let $`G(\mathbf1)=1`$. The tied target with a mandatory bit $t$ is

```math
F=t(PM\lor Q)\,h(X\lor Qa). \qquad (11)
```

The historical [simultaneous identification (21)](https://github.com/amcnamara/research-complexity/blob/89c7b5c21b038e656f417e72c55e2bb2dc55deec/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/pairs.md) gives this function without $t$. The [single-pair selectors (3)–(4)](https://github.com/amcnamara/research-complexity/blob/d4687ded166fb4ac22dbffe3cad2b37fc140ddb2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/modes.md) give exactly (11). Before tying, put $`b=PMu`$, $`c=Qv`$ and $`S=b\lor c`$. The guard is $`G(X\lor ca)`$. In the positive continuation supply each raw $`X_i`$ by $`bX_i\lor c(X_i\lor a_i)`$, each one by $S$, each zero by zero and the NOT output by its AND with $S$. Each pair member has one outgoing wire, with $v$ reaching the guard. After tying $`u=v=t`$, the **actual guard** is $`G(X\lor tQa)`$, and at either fixed NOT value $z$ the continuation equals

```math
t(PM\lor Q)\,H(X\lor Qa,z). \qquad (12)
```

These identities follow by considering $S$ low or high.

For eligibility of this single-pair source, the earlier sufficient condition is that the sole missed prime, if present, has only OR paths above its hole in **every** representative. Pure supplies project to the original labels in either mode. A mixed proof supplies the entire bank and forces $c$, hence fails. Old primes have at most two mode copies. At an AND the two child queries have siblings, so their products lift separately by common mode. A missed prime having only OR paths above it has a single combined column. This is where an exterior AND can instead give two failures. The [marked-exterior candidate, (5)–(10)](https://github.com/amcnamara/research-complexity/blob/853d4be6a49018576e1a5166b0de816763069373/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-exterior/proof.md#moving-the-exterior-to-its-own-inputs) first makes a new seed with the required OR paths. It duplicates data and adds probes before any use of the bank. The bounds below use the actual seed **entering** (11). The marker condition proved here is not presumed to hold for that new seed.

## A test on any set of bank coordinates

For an arbitrary one-NOT redesign of (11), let $`\alpha`$ be the fraction of independent orientations of $L$ where the zero cofactor fails on at least one $X$ with $`t=M=1`$. For $`T\subseteq[n]`$ let $`C_T`$ consist of the edges $ij$ on which the one cofactor fails to compute $`h(a)`$ somewhere on $`a\subseteq T`$ when $`X=0,t=1`$ and the only ports on are $`o_i,o_j`$. If $`\alpha\gt0`$ then

```math
\mathrm{cw}(C_T)\le O_\Delta\left(1+|T|+\log_2\frac{1+B'w'}{\alpha}\right)
\quad\text{for every }T. \qquad (13)
```

Indeed each orientation witness requires occupancy and the whole bank on every true subset. A conflict test on which the one cofactor errs must be a false positive. Its guard is high even if we turn on all of $T$. Only the $`|T|`$ specified markers have to survive the splice. The bit $t$ is globally mandatory. This gives (13) by (1).

In particular on graphs of linear carving width a cheap redesign with subexponential covers and $`\alpha\ge 2^{-o(m)}`$ must have a correct one cofactor somewhere on the edge tests for **each** $`|T|=o(m)`$. Here cheap means $`\log(1+B'w')=o(m)`$ in the graph vertex count $m$. The edge may depend on $T$, but on that edge the restriction computes the entire $T$-face of the seed. If $`T=[n]`$ qualifies, this extracts the whole seed. With a positive circuit for each face separately there is no automatic extraction on their union.

## Moving bank labels to zero ports

Here is a sufficient condition on the whole seed proof system. For a set of assigned edges $`J\subseteq E(L)`$, give each edge $e$ a disjoint block $`T_e\subseteq[n]`$. For every passing complete proof of the high cofactor of $h$, with raw support $Y$, require

```math
G\big(Y\cup([n]\setminus T_e)\big)=0\qquad(e\in J). \qquad (14)
```

The sets need only exist. No recognition algorithm is required. Put $`C=L\setminus J`$, deleting edges only, and write $`M_T=\bigwedge_{i\in T}a_i`$. Form the following positive version of the occupancy test.

```math
P_*=
 M_{[n]\setminus\bigcup_{e\in J} T_e}
 \land\bigwedge_{v\in V(L)}
 \left(o_v\lor\left(d_v\land\bigwedge_{e\in J:\ v\in e} M_{T_e}\right)\right). \qquad (15)
```

Use a binary tree attaining the carving width of $C$ to join the vertex factors. The two occurrences of a block product can be private copies. **Keep the guard from (12)** and take the continuation

```math
t\big(P_* H(X,z)\lor Q H(X\lor a,z)\big). \qquad (16)
```

When $Q$ is low, $`P_*=PM`$. In any successful choice, for each edge at least one endpoint must use its zero port, so all markers are present. Conversely full markers permit any occupancy choice. When $Q$ is high the second branch dominates the first by positivity of the continuation. Thus (16) agrees with (12) for **both** values of $z$ on every input. No positive circuit for $h$ is used.

Let $w$ bound individual default rectangle covers of the seed. For the new implementation,

```math
B'=O(B_h+m+|E(L)|+n),\qquad
w'=O\left(w+2^{\mathrm{cw}(C)}+|J|\right). \qquad (17)
```

In the second branch, all proofs force $Q$ and no marker comes from the selector. Collapsing the disjunctions supplying each datum recovers exactly the projected seed support. Pull back the old covers. A choice of routing leaf or of a proof of $Q$ has no further effect.

In the first branch, a proof of (15) chooses one port per vertex. The set of absent markers is exactly the union of the blocks of assigned edges reporting a conflict in that choice. Let $`Q_J`$ test those conflicts. The first branch passes precisely when the seed proof passes and the port choice satisfies

```math
\neg Q_C\ \lor\ Q_J. \qquad (18)
```

A rejected seed proof stays rejected by positivity. For a passing seed proof, if there is no conflict the bank adds no labels in the guard. An assigned conflict leaves a whole block absent, so (14) suffices even if other conflicts occur. If only unassigned edges conflict the whole bank is present and the guard is high. This proves (18).

Restrict seed contexts to successful port choices. In the occupancy tree, absence of a conflict of $C$ costs at most $`2^{\mathrm{cw}(C)}`$ rectangles at any subtree by the boundary argument for [(9)](cuts.md#counting-covers-in-the-actual-new-syntax). Presence of any one assigned conflict takes a single rectangle, testing its endpoints on their respective sides of the cut. Take the union over $J$. Interior nodes within a conjunction of markers and a zero port have a single proof. Build separate copies of the continuation in the two branches, with disjoint private gates also for the guard. The outer products and OR can use single contexts. Only raw labels, constants and the frozen NOT leaf need be shared. This accounts for all gates and proves (17).

With all edges assigned, (18) is constant true, giving $`w'=O(w)`$. With no edges assigned this is an unconditional redesign at the cost of the original graph's carving width. In particular, sublinear carving width in the supplied parameter gives subexponential covers even when (14) is unavailable for a single edge.

## Replication and a tight control for the marker term

For any seed one can arrange (14) by replacing **each** raw datum by an AND over $d$ disjoint copies of that coordinate. Make the same substitution in the guard. Index a layer by a fixed copy number across all data. Every projected proof with support $Y$ has precisely $Y$ in every layer. Even if we add everything outside one layer, the intersection of the layers remains $Y$. Thus one layer per assigned edge suffices. All old proof matrices survive up to renaming the unique proofs at the supplies. New AND trees can use rows of width one, as can their leaves. If an old leaf changes to rows, this can only waive a product test. The paths above any old miss are unchanged. The cost for a base seed of size $`B_0`$ on $`n_0`$ labels and $`d\ge1`$ layers is $`O(B_0+d n_0+m+|E(L)|)`$ for both the source and the redesign. Each essential datum gives $d$ essential copies. Identifying the layers recovers the seed function, but this would be a **further** identification. This construction gives no comparable bound for an unreplicated seed.

For a linear-size example choose a graph with an edge and use data $`X=(x_0,x_1,(y_e)_{e\in E(L)})`$. Take

```math
G=\bigwedge_e y_e,\qquad
H(X,z)=z(x_0\lor G)\lor G(x_0\lor x_1),\qquad
h=x_0\lor G x_1. \qquad (19)
```

All data are essential. The seed high cofactor passes just the proof through $`z x_0`$, so all matrices have at most one prime row and there are zero misses. This still holds with shared $G$ since both of its positive uses are always rejected. Use one bank position, the one for $`y_e`$, per assigned edge $e$. These blocks satisfy (14). Assigning all edges gives width **one** after the tie. Each fixed branch has at most one class of passing proofs of the seed, and within the choice of supplier for a label the two options are interchangeable. The occupancy restriction (18) is vacuous. All internal gates are private to their branches.

For the very same redesign $`\alpha=1`$ since on every independent orientation $`X=\{x_0\}`$ has true answer and false zero cofactor at $`t=M=1`$. With $T$ all the positions for the $`y_e`$, every edge test at $`a=T`$ has false answer and true one cofactor. Thus $`C_T=L`$. On the degree-four graphs with linear carving width from [the switch](cuts.md#interpretation) we have $`B'=O(m)`$ and $`|T|=\Theta(m)`$. The marker term in (1) and (13) cannot be dropped or replaced by a sublinear function of the number of markers.

### Cost of keeping the selector proofs

On the same examples the inherited high producer of (12) has a matrix needing $`2^{\Omega(m)}`$ rectangles. Choose any binary tree joining the occupancy factors in $P$. A balanced subtree has linearly many edges crossing its vertex cut. Greedily extract an induced matching of size $`\ell=\Omega(m)`$ among these edges. After each choice delete candidate edges touching either endpoint or a neighbor of either endpoint. This loses at most $`2(\Delta+1)\Delta`$ edges per choice.

Use the high proof for $`z x_0`$ in (19), and use the first selector in **both** supplies. Keep the $P$ visit in the supply for $z$ fixed at all zero ports. In the $`x_0`$ visit, cut at the balanced subtree. For any two subsets $`I,J\subseteq[\ell]`$ select positive ports only for the inside endpoints indexed by $I$ and the outside endpoints indexed by $J$. All other choices use zero ports. The bank is full, the data supply just $`x_0`$, and $t$ is present. Thus the guard is high exactly when $`I\cap J\ne\varnothing`$. Sharing of the selectors allows these independent visits under the default rules.

A rectangle can cover at most one of the $`2^\ell`$ passing pairs $`(I,[\ell]\setminus I)`$ because for any two distinct sets at least one cross pair intersects. This proves the lower bound on the inherited matrix. The change from that cost to width one uses no change to the guard or either cofactor. In particular even an exponential cost on this inherited producer does not imply the obstruction in (7).

## Verification of the marker construction

[Bank.lean](Bank.lean) checks $`P_*=PM`$ in the absence of conflicts, the two-cofactor identity given monotonicity and that equality, the exact marker set in a proof and the criterion (18) given positivity, $`G(\mathbf1)=1`$ and (14). Its labels can refer to any single conflict, including directed reports. The deduction of the circuit counts and matrix bounds is by hand.

[bank.py](bank.py) checks all 64 sets of assigned edges of the complete four-vertex graph. It tests 12,582,912 cases of the continuation identity after factoring out $t$, using every monotone pair of cofactor values at $X$ and $`X\lor a`$. It checks 4,096 proof choices in (19), including port choices with both kinds of conflict, and separately 16,384 evaluations of the actual selectors and guard for a three-edge bank. There are 23,616 passing layer extensions in the three-coordinate test and 256 incompatible ones in the matching test of size eight. These finite checks do not establish asymptotic optimality.
