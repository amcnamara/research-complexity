# When an edge has many possible conflict tests

This is a direct comparison with the edge labels used in the [historical check](https://github.com/amcnamara/research-complexity/blob/487f76adf6a6fb9d90fecf3d851e7018315adca3/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-pairs/review.md#independent-check-with-edge-labels) and the [marked exterior](https://github.com/amcnamara/research-complexity/blob/853d4be6a49018576e1a5166b0de816763069373/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-exterior/cost.md). We obtain an exponent for the whole graph and a matching threshold even for sparse errors on the [switch](cuts.md). The [bank](bank.md) allows a splice that the switch forbids. The claims for sparse errors are kept separate.

## Port words and the two tests

Use a simple graph $L$ on $`m\ge3`$ vertices of degree at most a fixed $`\Delta\ge1`$. Give each vertex one raw port per word of bits on its incident edges. Let $P$ require a port at every vertex. Let $Q$ detect two ports reporting different bits on an edge, including disagreement at a single vertex. Use an OR of two-port products, counting each unordered pair only once. A full edge word $`\sigma\in\{0,1\}^{E(L)}`$ gives one port per vertex by restriction, an **orientation**. Use the uniform distribution on these words. Tests and positive wiring cost $`O_\Delta(m)`$ gates.

Replace $P,Q$ in either [(4)](cuts.md#a-read-once-pair-and-a-matching-upper-bound) or [(11)](bank.md#setup-and-relation-to-the-two-earlier-reductions) with these tests. The pre-tie arguments only use the selectors forcing the appropriate event while the opposite supply is absent or the whole bank is forced. They apply with the same width and miss conditions, including the condition on bare representatives for the two-mode source. The tied formulas (5) and (12) still hold.

Fix any redesign with notation $`A',D',G',B',w',R`$ as in [the cut bound](cuts.md#a-cut-bound-for-every-redesign). Consider a fraction $`\alpha`$ of orientations, namely those on which $`A'`$ fails to compute the entire seed. Take one true input missed there, with a passing proof of $`D'`$ enabled on it. Use the following restrictions.

* For the switch set $`t=s=1,r=c=0`$ and vary the data. Every witness support has exactly the prescribed occupied ports. Moreover **every passing splice** has to occupy every vertex. Indeed it uses no $r$ or $c$, so (5) implies $U$, even when $Q$ holds. The bits $t,s$ are globally mandatory. Use $`b=0`$.
* For the bank set $`t=M=1`$ and vary the data. Every witness support requires all prescribed ports and the whole bank because it has no conflict. Choose $`T\subseteq[n]`$ and use its $`b=|T|`$ markers. Every passing splice has to supply $t$. A splice with a conflict can be true without occupancy.

A conflict test uses just the two conflicting ports, the globally mandatory bits and the indicated markers, with all other inputs off. For (20) a test is **retained** if $`G'`$ is high on it. An error of $`D'`$ on that test or on any subset suffices. For the switch the original $`D_*`$ makes every such error. Two ports cannot give occupancy and $`r=c=0`$.

## Exact bit count for complete sets of tests

For each relevant orientation $`\sigma`$ include an edge $e$ in $`C_\sigma`$ if both of its selected endpoint ports have the following property. Pair that port with any port reporting the opposite bit on $e$. All these tests must be retained. For the switch it suffices to require the tests **at opposite endpoints**. Write $`k_\sigma=\mathrm{cw}(C_\sigma)`$ with all vertices kept. Then

```math
2^{-|E(L)|}\sum_{\substack{\sigma\ \mathrm{missed\ by}\ A'\\ k_\sigma\gt\Delta}}2^{k_\sigma}
\le 2^b R\le 2^b B'w'. \qquad (20)
```

Choose **one leaf occurrence** per prescribed vertex in each witness proof. Keep only the paths to these leaves and suppress nodes with a single surviving child. This gives a binary tree on the vertices. Some cut has at least $`k_\sigma`$ crossing edges of $`C_\sigma`$. If $`k_\sigma\gt\Delta`$, this descendant subtree is internal and its root corresponds to a physical binary gate occurrence of the actual proof. Cut that occurrence. There may be many additional port visits on either side. No disjointness of the raw supports is used.

Group by physical gate, covering rectangle and inside subset of the $b$ markers as in (1). Every splice within the group passes and retains all the markers. In each group choose a reference of **maximum** $`k_\sigma`$. For each crossing edge counted at that reference, it supplies a report at $u$ inside and at $v$ outside. Every other member agrees with this bit.

1. In the bank case take any report on the edge in the member. If inside, compare against the reference exterior, and if outside, against the reference interior. Disagreement in either splice forces high guard. This uses the same-vertex tests.
2. In the switch case, an inside report at $u$ in the member or an outside report at $v$ is already enough by comparison with the opposite endpoint in the reference. Otherwise the member supplies $u$ outside and omits $v$ outside. Splice the reference interior with that exterior. Occupancy forces the reference to supply $v$ inside too. Its comparison with $u$ outside now gives agreement by an opposite-endpoint test.

Thus a group with reference width $k$ contains at most $`2^{|E(L)|-k}`$ orientations. Each contributes at most $`2^{k-|E(L)|}`$ to the sum. There are at most $`2^bR`$ groups. This proves (20), even when different orientations have unrelated trees and retained subgraphs. The count uses the independent edge bits and both splices. The earlier one-way antichain count for a balanced cut can save a factor in the bank cost. It need not apply to cuts in a tree pruned to chosen occurrences.

In particular if just a fraction $`\beta`$ of all orientations are missed and have $`k_\sigma\ge k\gt\Delta`$, then $`B'w'\ge\beta 2^{k-b}`$. For a common graph $C$ of fully retained edges on the switch, the upper (8)–(9) has exponent $`\mathrm{cw}(C)`$ too. Use $`Q_C`$ for disagreements on edges of $C$ and use the remaining disagreements for $`Q_{R_0}`$. At an occupancy cut one bit per crossing edge of $C$ now suffices. A fixed extra pair of reports outside the tree imposes fixed checks on either side. An OR within one vertex has at most $`2^\Delta`$ proofs. Up to seed and polynomial factors the exponent agrees when $`\alpha=1`$.

## One retained pair per edge suffices on the switch

Now allow an arbitrary set of retained two-port errors of $`D'`$. Only count pairs at opposite endpoints. Make $C$ the spanning graph of edges with **at least one** such pair. If $`\alpha\gt0`$ on the switch, then

```math
\mathrm{cw}(C)\le O_\Delta\left(1+\log_2\frac{1+B'w'}{\alpha}\right). \qquad (21)
```

This does not follow directly from (20). Even a large graph can have no edge with a complete set of tests. Choose just one retained pair on each edge of $C$. At each nonisolated vertex designate the local port from one of these incident pairs, and remember the corresponding neighbor. Different vertices can choose different edges.

**Finding a large rectangle group.** Let $`p=2^{-\Delta}`$ and $`D=\Delta+1`$. A vertex has its designated port with probability at least $p$. Reports at nonadjacent vertices are independent. For any set $U$ of $s$ nonisolated vertices take an independent subset in $L$ of size at least $`s/D`$ by greedy deletion. With $Y$ the total number of designated ports seen in $U$,

```math
\Pr[Y\lt ps/(4D)]\le e^{-ps/(4D)}.
```

Indeed the mean of $`2^{-Y}`$ is at most $`(1-p/2)^{s/D}`$ by that subset, giving the bound as in (2).

Take $`K=\left\lceil 100 D^3 p^{-2}\ln(4(R+1)/\alpha)\right\rceil`$. For $`s\ge K`$, at least $`\alpha/2`$ of all orientations are missed and have $`Y\ge ps/(4D)\gt3`$. Weight each witness occurrence by the number of **distinct designated ports of this set** it supplies. Descend as in (1) to a binary occurrence with weight above $`Y/3`$ and at most $`2Y/3`$. Group by physical gate and rectangle. There is a group of mass at least $`\alpha/(2R)`$, with $`R\gt0`$.

**Assigning sides despite reuse.** For each vertex there is a side, interior or exterior, supplying its port in **every** member of the group. Otherwise choose an interior and an exterior both missing the vertex. Their splice passes but fails occupancy. Assign the vertex to such a side, breaking ties freely. Call a vertex deficient if some port never appears among the group orientations. For the set $Z$ of deficient vertices take an independent subset of size at least $`|Z|/D`$ in $L$. Choose a fixed missing port at each vertex in the subset. The group avoids all of them, so

```math
\alpha/(2R)\le(1-p)^{|Z|/D},\qquad
|Z|\le(D/p)\ln(2R/\alpha).
```

Every edge of $C$ with neither endpoint in $Z$ has both endpoints assigned to the same side. Otherwise the two selected ports occur on opposite sides, possibly in different members. Splicing them forces high guard. Thus at most $`\Delta |Z|`$ edges cross.

Fix one reference member. For a vertex that neither belongs to $Z$ nor has a neighbor there, an occurrence of its designated port in the reference must be on its assigned side. Indeed its designated neighbor is assigned to the same side and supplies the opposite port of the retained pair there in some member. An occurrence on the other side would give the forbidden splice. This also rules out repetitions across the cut for these particular ports. At most $`D|Z|\le ps/(24D)`$ vertices are excluded. At least $`Y/3`$ designated vertices in the reference occur inside and at least $`Y/3`$ are absent inside and occur outside. Consequently each assigned side contains at least $`ps/(24D)`$ vertices of $U$.

These partitions suffice for the [boundary recursion after (3)](cuts.md#from-a-group-to-a-tree). Only vertices incident to current boundary edges are used in $U$, so all are nonisolated in $C$. Use $`\rho=p/(24D)`$ and the bound $`\Delta K`$ on new crossings. This proves (21).

**Converse with exactly the requested errors.** Choose any set of two-port tests to retain, also allowing pairs at a single vertex. In (8) use the OR of just the chosen products in place of $`Q_C`$, and the OR of all other products in place of $`Q_{R_0}`$. Their union is $Q$. The output and zero cofactor identities are unchanged. At an isolated two-port test the new high cofactor is true precisely for a chosen pair. Each port product is a pair of different labels, so no other distinct pair can fire there.

At a cut of an occupancy tree for $C$ specify the entire port word at each inside endpoint of a crossing edge. This costs at most $`2^{\Delta\,\mathrm{cw}(C)}`$ classes. Inside the tree each proof uses one port per vertex. Same-vertex conflicts can arise with extra ports from the last branch of (8), where fixing the extra pair again restricts the two sides separately. Charge the extra pair choices as in (9). This gives

```math
B'=O_\Delta(B_h+m+1),\qquad
w'=O_\Delta\left(w+(m+1)2^{\Delta\,\mathrm{cw}(C)}\right). \qquad (22)
```

Hence the sublinear and logarithmic thresholds in [the interpretation of (9)](cuts.md#interpretation) apply to **arbitrary prescribed sets of individual errors**, with the graph defined by just one pair per edge. The converse keeps $`\alpha=1`$ for $`A\ne h`$. There is no restriction on the rest of the truth table of the redesigned cofactors in the lower bound.

## The bank and the marked exterior

Write $`h_T`$ for $h$ with inputs outside $T$ fixed to zero, and $`k=\mathrm{cw}(L)\gt\Delta`$. For the bank, (20) gives the following alternative **for each $T$**.

```math
S_0(h_T)\le B'
\qquad\text{or}\qquad
B'w'\ge 2^{k-|T|}. \qquad (23)
```

Here $`S_0`$ counts binary gates in positive circuits. A correct $`A'`$ on any orientation recovers all of $h$. A correct $`D'`$ on the $T$-face at **any** conflicting pair, including one at the same vertex, recovers $`h_T`$ by setting $`X=0,t=1`$ and using the bank as input. Otherwise every such pair has a false positive at some bank subset of $T$. Thus all the tests for (20) are retained and every orientation is missed. This proves (23). There is no need to recognize which extraction succeeds.

For an upper bound retain the guard and both cofactors as in (16). With no allocated markers, counting boundary bits now gives

```math
B'=O_\Delta(B_h+n+m+1),\qquad w'=O_\Delta(w+2^k). \qquad (24)
```

Thus if no positive restriction succeeds the exponent is pinned up to the marker cost, the seed width and polynomial factors. For instance, suppose $`T=[n]`$, $`n=o(k)`$, $`\log_2(B_h+n+m+w+1)=o(k)`$ and the seed requires larger positive size than every fixed polynomial in $`B_h+n+m+w+1`$ eventually. Then all polynomial-size one-NOT redesigns need at least $`2^{k-o(k)}`$ rectangles on some matrix, and some linear-size redesign uses at most $`2^{k+o(k)}`$ per matrix. The hardness premise here is open. A conditional lower bound for cofactor preservation uses no positive hardness premise. It suffices that $`A\ne h`$, $`D\ne h`$ and the redesign preserves both seed cofactors as routed in (12). Then $`\alpha=1`$ and every full-bank conflict test forces high guard. The same lower estimate follows from (20) with $`b=n`$.

In the [marked-exterior candidate (9)–(10)](https://github.com/amcnamara/research-complexity/blob/853d4be6a49018576e1a5166b0de816763069373/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-exterior/proof.md#restoring-the-child-columns), take $T$ to consist of the two data copies and the two flags. **No probe markers** need be counted. Indeed that construction recovers the original $f$ by

```math
f(x)=C_0(x)\lor h_T(x,x,1,1).
```

Given that identity and the original bound on computing $`C_0`$, (23) yields for $`N=B+w+1`$ and an absolute constant $c$

```math
S_0(f)\le cN^4+B'\qquad\text{or}\qquad
B'w'\ge 2^{k-2(B+1)-2}. \qquad (25)
```

We used at most $`B+1`$ original data labels. This avoids counting $`O(N^2)`$ potential probe positions and uses the full carving width in place of a balanced-cut lower bound. It does not reduce the charged cost of building the probes or establish the stability premise in that candidate. In particular a graph of size comparable to $B$ can still be too small relative to the **new** binary count for a subexponential-cover implication.

The allocation method also extends. Give each assigned edge $uv$ two blocks satisfying (14), one for each direction $`(i,1-i)`$ of disagreement. Put the block for that direction in the product with every port at $u$ reporting $`1-i`$ and every port at $v$ reporting $i$. In a one-port-per-vertex proof the block is missing exactly for that direction of conflict. On an input with no conflict every occupied choice supplies all blocks. This proves the same cofactor identity and (18). The cost of the marker products is linear at fixed degree, and (17) holds with a degree-dependent constant. For example take (19) with two $y$ labels per edge in the conjunction. Assign all edges to obtain width one with $`\alpha=1`$ and every full-bank conflict test retained.

**Why the sparse argument stops.** If only opposite-endpoint tests are required, a reference can supply just the left endpoint inside and just the right outside, both reporting zero. A second member can put the right endpoint inside and the left outside, both reporting one. The two crossed supports now each have two opposed reports at a **single** vertex. Both lose occupancy. This is impossible on the switch. In the bank a conflict with all markers present can already make the answer true. The two required opposite-endpoint comparisons alone do not preclude these splices. This is a failure of the agreement argument under weakened hypotheses, with no assertion about the optimal bank redesign from these incidences alone.

## Local verification

[Reports.lean](Reports.lean) checks agreement under the two sets of hypotheses of (20), the existence of a common supplying side and the two implications for a retained pair in (21). In the last lemma each endpoint's designated report must occur on the chosen side, and both crossed incompatibilities are assumed. The proof forces the choices to agree and excludes every occurrence of the designated port at the first vertex from the wrong side. The leaf pruning, counts and conversion to gates are mathematical arguments.

[reports.py](reports.py) exhausts all groups of incidences on one edge. Each endpoint can appear inside, outside or both, independently. The cut in this test requires the first endpoint inside and the second outside at some member. It checks bit agreement where required, and common sides and placement of the chosen port when both words appear under the sparse condition.

| Conditions | Nonempty groups | Groups with this cut | Of these, groups varying the bit |
|---|---:|---:|---:|
| Occupancy and all opposite-endpoint tests | 100 | 76 | 0 |
| All tests including same-vertex reports | 1,024 | 960 | 0 |
| Occupancy and one directed pair | 116 | 88 | 12 |
| All opposite-endpoint tests alone | 1,026 | 962 | 2 |

The third row explains why (21) uses designated ports instead of counting bits on arbitrary cuts. Further checks give 3,920,132 feasible boundary replies over 729 choices of zero or one retained pair per edge on a triangle, with additional same-vertex tests. The directed allocation test over all port choices on the complete four-vertex graph and all assigned edge sets gives 262,144 cases, including 172,928 with conflicts of both kinds.
