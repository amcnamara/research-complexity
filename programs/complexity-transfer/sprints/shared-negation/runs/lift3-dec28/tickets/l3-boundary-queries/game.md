# One positive distribution against two independently chosen gate cuts

**Candidate strengthening of [the one-bit obstruction](residual.md).** The [positive distribution test](../../reports/2026-12-29-013129-game.md) at `4a9e1c986fc8867fb1ffb30b66a26de69ce10d5c` allows a different pair of positive circuits at every transcript. A cut of the original signed circuit might no longer describe either of them. We can allow **two separate cuts per pair**, even after implementing each positive test afresh. One law on the remaining positives works for all these choices. It also tolerates preselected monotone filters for **either** sign, with no charge for their final bits.

Use the [fixed graph, closures, pair and physical gate budget](residual.md#promise-and-budget), including the three lower premises. Write $X=U\cap Z$ and $Y=V\cap Z$. An admissible pair of increasing Boolean tests $A,B$ has $B\le A$ everywhere and $A=B$ on $Y$. A hit means $A=1,B=0$. In fact the proof uses only the impossibility of a hit on $Y$. Randomness below chooses test inputs. Every implementation is deterministic and must always give the required answer.

## Quantified consequence

For constants $c,\epsilon\gt0$ and every sufficiently large order there is a distribution $\mu$ on $X$ and a fixed set of raw vertices as follows. For **every** admissible pair with arbitrary implementations and **any independently chosen** partitions of their physical operations, each balanced between $4/9$ and $5/9$ on these vertices, write $D_A,D_B$ for the respective tuples of distinct physical crossing values in **both** directions. Include every raw bypass and shared gate crossing a partition. The circuits can share a DAG and have different cuts of it. A shared source in both tuples takes its one actual value.

At each cut one may omit the output channels of fixed monotone tests on raw ports which either accept every $X$ or reject every $Y$. Their number and individual monotone binary sizes may be as large as $2^{\epsilon P}$. A polynomial in $P$ with **any fixed degree** suffices for this allowance. The omission is analytic. The physical price still counts the implementation once. All other uses of their internal gates remain in the cut. Likewise the constant regional answers and selected weight flags can be left out. For every joint record $r$,

```math
            \Pr_\mu[\mathrm{hit},\ (D_A,D_B)=r]\le 2^{-cP}.           \qquad (1)
```

Consequently a pair hitting mass $\delta\gt0$ has joint min-entropy on hits at least $cP+\log_2\delta$. This holds for every choice of the two cuts. For $\delta\ge2^{-cP/2}$, **one member** has Shannon entropy at least $cP/4$ on hits at every balanced cut. Otherwise choose one low-entropy cut for each, contradicting subadditivity. The same conclusion applies after independent redesign of the two members preserving their functions. The joint min-entropy conclusion is stronger than just the number of names of gates. The separate entropy conclusion uses Shannon entropy.

In particular the game restricted to pairs each admitting two cuts with $2^{o(P)}$ joint records has value at most $2^{-\Omega(P)}$. Indeed sum (1) over possible records. This applies to any specified uniform sublinear bound on their log range. Even separate descriptions as in [the counter test](conversion.md#forward-information-and-actual-replies-together) at both cuts suffice, without a common encoder. The law itself is independent of these bounds.

## The three connected pieces

Use three disjoint induced expanding sets with $T=\lfloor\rho n/3\rfloor$ owners as in [the physical installation](residual.md#installing-the-square-after-the-partition). Each has a reserved root anchor. Use the first two as separate hard pieces with unit bits $u,t$, permissions $z,z'$ and predicates $J_1,J_2$ at unit one. Use the third as the tree distributing the same $t$ to $m=T-1$ terminal anchors. Roles can be chosen during the following fixed placement, before any partition or circuit.

In the cubic core connect one request endpoint per root by a tree on $O(\ell)$ vertices, using two shortest connections and trimming. With the three requests attached, its three leaves are the guest roots. Attach the long pinned path of [the square proof](residual.md#installing-the-square-after-the-partition) to that tree by the same depth-first search outside $O(\ell)$ reserved vertices and a shortest connection. If the attachment lies on a leg of the three-leaf tree, make its leaf the unit $u$ and the other leaves the two copies of $t$. If it lies at the branching vertex, choose any leaf for $u$. Use equality except for $u+t=w$ at the attachment, duplicating $t$ there if needed. Here $w$ comes from the long path whose far end is pinned to one. All relations fit the existing incidences. In particular the branch can take an extra core edge only if one of its three tree edges is a request.

This time use **all eight** active raw ports at each terminal, corresponding to the tree input one and any of the eight request patterns. These $8m$ ports carry the balance weights. A candidate comparison joins two distinct terminals by a simple path in the unreserved core between one request of each. At each end choose two active ports with opposite bits on this request, ordered zero then one. The other two requests are free at their core ends. A chosen terminal has the zero tuple and just the active tuple selected by its label. Unchosen terminals allow either tree bit with all requests zero. A layout consists of comparisons with disjoint terminal pairs and vertex-disjoint core paths. Alternative requests can end on a comparison path. Their bits remain independent of its equality relation.

For labels $x,y$ on the paths, one at each end, the required bit throughout the layout is

```math
                        J_1(z)\lor(J_2(z')\land [x=y]).              \qquad (2)
```

Indeed $u=1$ forces $t=0$, allowing all-zero choices on the second hard piece and the terminals. At $t=1$ the second piece has to succeed and all comparisons have to agree. Failure gives common covering tables by affine inconsistency. All inputs lie in $Z$, by omitting an internal equality on the long path for the free-boundary tests and using the failed response at the pinned end. All regional answers agree, and for fixed permissions and layout the physical weight is independent of both labels. These arguments are exactly the [full sign and response checks](residual.md#full-signs-and-the-regional-checks), including the singleton charge. At a failure of $J_1$ and a success of $J_2$, matched labels give $X$ and all mismatches give $Y$.

## Many common crossings for any fixed pair of cuts

Color each of the $8m$ terminal ports by its two sides in the two partitions. There are four cells. A largest cell contains at least $2m$ ports. Its bitwise opposite has size differing by at most $8m/9$, since each marginal is within $4m/9$ of $4m$. Thus both have at least $10m/9$ ports. Each cell has at least $m/63$ anchors with two ports in that cell by the upper estimate $m+7a$ for $a$ such anchors. Choose disjoint linear subsets of qualifying anchors from the two cells, ignoring $O(\ell)$ anchors touching reserved core vertices.

At each selected anchor choose any two such ports. They differ on a request. The corresponding core endpoints give two disjoint linear sets. By [core expansion and vertex capacity](residual.md#installing-the-square-after-the-partition), linearly many vertex-disjoint paths join these sets. At least half have length at most a fixed constant $b$, since their total number of vertices is at most $v$. Keep these. The endpoint cells are the **same two opposite colors for every path**, so the orientation is consistent across the selected comparisons in both partitions. This calculation works for each pair of cuts separately.

## A law fixed before the cuts

Include in a fixed catalogue every candidate of length at most $b$ with all permitted choices of active endpoint pairs. Fix one orientation per candidate, for example by anchor index. Its order will not matter since the matched bits are equal. There are at most $CP$ candidates for fixed $C$ by bounded degree. Make candidates conflict on any common anchor or core path vertex. Maximum conflict degree is a constant $B_0$ since a bounded-length path through a specified vertex has only constantly many possibilities.

Independently select each candidate with a fixed small probability $p$. Retain selected candidates with no selected neighbor. If more than $\eta P$ were initially selected return the empty layout. Here $\eta\gt0$ is a sufficiently small fixed constant chosen below. Take $Cp\lt\eta(\ln 2)/2$. The overflow probability is exponentially small by applying Markov's inequality to two raised to the number selected, whose expectation is at most $\exp(CpP)$.

For each fixed pair of cuts there are $\Omega(P)$ good candidates by the preceding section. Greedily keep a subset with disjoint closed conflict neighborhoods, losing a factor at most $1+B_0^2$. Before the overflow rule their retention events are independent, each with probability at least $\alpha=p(1-p)^{B_0}$. For $N$ such events and number retained $S$, the expectation of $2^{-S}$ is at most $\exp(-\alpha N/2)$. Thus the chance that $S\le\alpha N/2$ is at most $\exp(-(1-\ln2)\alpha N/2)$. Except with probability $2^{-\Omega(P)}$ there are at least $\beta P$ retained common crossings for a fixed $\beta\gt0$. We need this probability estimate for each pair under one law, without claiming that a single layout suits all cuts.

## Two distributions for suppressing free checks

Take $\gamma\gt0$ small enough that both hard predicates require at least $2^{\gamma P}$ monotone binary gates by [the three premises](residual.md#defeating-positive-sound-filtering-before-fixing-the-exterior). Choose $\eta$ so small that

```math
       \sum_{j\le\eta P}\binom{\lceil CP\rceil}{j}4^j
            \le 2^{\gamma P/8} .                                    \qquad (3)
```

This counts every layout with both labels, including all crosses. It holds eventually by $\binom nj\le(en/j)^j$. Shrinking $\eta$ only affects fixed constants in the preceding sampling rule.

There exists a law on failures of $J_1$ such that any monotone circuit of size at most $2^{\gamma P/3}$ accepting all successes rejects with probability at most $2^{-\gamma P/4}$. Start with all failures. Whenever some such circuit rejects at least that fraction of the remaining set, remove those failures. Emptying the set would require at most $`O(P\,2^{\gamma P/4})`$ removals since there are at most $2^P$ words. ANDing the corresponding circuits would compute $J_1$ below its lower bound. The uniform distribution on the nonempty remainder works. Dually on successes of $J_2$ there is a law where any monotone circuit of this size rejecting all failures accepts with probability at most $2^{-\gamma P/4}$. Use OR in the removal argument.

Draw the two permissions independently from these laws. For a fixed $z'$ AND one positive-sound check over all entries in (3), leaving $z$ variable. For $J_1(z)=1$ every entry is positive, so this AND accepts every success. For a fixed failed $z$ OR one negative-sound check over those entries, leaving $z'$ variable. For $J_2(z')=0$ every entry is negative, so the OR rejects every failure. Both substitutions are by constants and uncomplemented wires. Take, for example, $\epsilon=\gamma/32$. The joined sizes fit $2^{\gamma P/3}$ even including the reductions. Independence and a union bound over the allowed bank at both cuts show that except with probability $2^{-\Omega(P)}$ every such check for these circuits is constant as required on **all** the entries. Each omitted output must have the stated global one-sided guarantee. A common positive-sound circuit can have nonconstant intermediate crossings. Those remain in the record whenever used.

The final law $\mu$ uses these permissions and the random layout independently, then independent fair matched bits on its paths. No answer-dependent data enter the implementations. If no free checks are omitted one can use any fixed failure and success, with no lifting or degree premise.

## Proof of the record bound

Fix the pair and partitions. Condition on good permissions and a good layout, and on the matched bits away from the chosen common crossings. Leave at least $\beta P$ independent fair bits. Within this cube take two distinct hits having identical joint records. Use the first match on terminals of one chosen cell and the second match on terminals of its opposite. This **same** input is a cross for both partitions, with the sides possibly reversed in one. Indeed only the two chosen ports vary per terminal and they belong to the same cell. Every other raw value agrees. Omitted outputs and the individual regional predicates stay constant on the cross.

By induction along each physical DAG, each output equals one of its two hit values. This remains true if gates are shared or the answer is on different sides in the two partitions. We would have $A=1,B=0$ on $Y$. Therefore each joint record occurs on at most one hit inside this cube. Its conditional mass is at most $2^{-\beta P}$. Average over the conditioning and add the two exponentially small failure probabilities. This proves (1) for a smaller fixed $c$. At no step do we add physical communication costs across different partitions.

For the [adaptive raw probes](conversion.md#forward-information-and-actual-replies-together) append their sets of varying positions and values to the record on hits. The positions can now be the actual port indices among $P$ since the layout is random. For $q=o(P)$ probes the log range of this addition is $o(P)$ by the same subset count. Repeated probes need only one entry. Message-carrying addresses or times stay charged. For a menu of $2^{o(P)}$ possible cuts on either side one may also union bound over menu choices. This does not allow choosing among unboundedly many unrecorded partitions after seeing a sample.

## Consequences for one-bit decisions

For a correct signed circuit with $k$ NOTs take the actual word $T$ and answer $G$. The [two fixed-word comparisons](../../reports/2026-12-29-013129-game.md#two-tests-and-one-law) at each index $i$ give

```math
        A_i=[2T+G\ge 2i+1],\qquad B_i=[2T+G\ge 2i+2].
```

Each has a positive implementation of size at most the original physical size by cutting to the proposed complements and folding the producers. The hits partition $X$. Some pair has mass at least $2^{-k}$. For $k=O(\ell)$ one of its two positive functions has linear Shannon communication on hits at **every** balanced partition in **every** implementation. This applies to a signed residual circuit or the restriction of any full decision. No auxiliary output is required of it. The test functions here are derived for analysis. The two positive circuits are not charged as extra physical copies. One may even replace these tests by any $2^{o(P)}$ admissible pairs covering $X$ and obtain the same conclusion for some member.

By [the graph separator calculation](conversion.md#physical-width-even-with-all-nots-removed), this forces linear treewidth of a positive member with unified raw inputs, even after the allowed free replies. The same splitting into components of weight at most one thirty-sixth of the total suffices. By [the range calculation](conversion.md#scaling-at-one-exponent) the following class exclusions now apply separately to the two members of every proposed cover pair, even if there is **no joint cut** of their shared implementation.

* If each member can use some balanced cut described by $O(2^k)$ nonnegative counts of sum $O(P)$ and $o(P)$ other bits and probes, then $k\ge\ell-O(1)$ for covers by $2^k$ pairs.
* With sum $P\ell^{O(1)}$ the same argument forces $k\ge\ell-\log_2 L-O(1)$. This rules out both $k\le\ell-L/2+O(1)$ and $k\le\ell-L+O(1)$ in the class. These are restrictions at every fixed polynomial degree, including eight, on all orders and on subsequences. No constants depend on the requested saving.

A new implementation may avoid all these descriptions. For instance a bank of raw bits carrying a linear label has the necessary entropy and costs no NOT. [The known cheap controls](conversion.md#try-the-cheapest-decisions-first) and the full width-seven circuit must be allowed. The law proves no comparable upper bound on the **unrestricted** game value. The missing implication is low communication for both members of every high-mass pair at the relevant budget, or another way of exploiting the forced high communication.

[Game.lean](Game.lean) checks the opposite cells, terminal count, two-arm truth condition and injection on hits with independent cut orientations. [game.py](game.py) tests 30,979,088 cell profiles, 36,864 terminal configurations, 331,776 agreement matrices with 442,368 hits and 37,448 isolated-subset draws on finite cycles, plus a removal control. The sampling law, physical realization, exponential-size estimates and cover implications are hand deductions.
