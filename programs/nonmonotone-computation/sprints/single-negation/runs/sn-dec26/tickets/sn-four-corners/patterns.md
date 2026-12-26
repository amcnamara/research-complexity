# How many independent pairings survive the crosses?

For a finite nonempty bipartite graph $E$ on $L$ left and $R$ right vertices, place an independent input block at each vertex and use all and only the indicated pairs. Let $t$ be the edge count. For one increasing nonconstant ballot $h$ on two blocks define

```math
T_E h=\bigvee_{(i,j)\in E}h(x_i,y_j),\qquad
r=\text{maximum size of an induced matching in }E,\qquad
q=\lceil\log_2(r+1)\rceil.
```

Two edges are **apart** if neither cross is present in $E$. This rules out even a shared endpoint. An induced matching is a set of pairwise apart edges. Always compute this condition in the original graph, even when only some edges have been marked. Use the [same exact DAG costs as for four pairings](corners.md). Distinguish the fixed pattern from the variable inputs. No graph algorithm or uniform construction of advice is presumed.

**The comparison.** For every $h$ and $E$,

```math
S_0(h)\le S_{q-1}(T_E h),\qquad S_1(h)\le S_q(T_E h).            \qquad (5)
```

At the next step, for **every** increasing nonconstant $f$ on $m$ bits with $`S_1(f)\le s`$, one symmetric $h$ on $2m$ bits works simultaneously for all patterns. For every fixed $E$ it satisfies

```math
S_{q-1}(T_E h)\ge S_0(h)\ge S_0(f),\qquad
S_q(T_E h)\le O_E(m+s+1).                                       \qquad (6)
```

The resulting cases depend on the cross edges.

* If two apart edges exist, a one-NOT source for $`T_E h`$ gives $h$ positively at no increase in total cost. This includes two independent copies. It also applies to any pattern containing them as an induced matching.
* If there are no two apart edges, **every** fixed pattern has the full difficulty of the last NOT at the one-to-zero comparison. This includes a three-edge path and the complete four corners. The construction also works for growing patterns in this case at cost linear in the number of edges times the seed cost and length.
* For every fixed pattern, polynomial extraction of $h$ positively from a $q$-NOT source is equivalent to universal polynomial removal of the last NOT. Use the second half of (5) in one direction and (6) in the other. The parameters for the two costs include the raw input length. An exact minimum of $r+1$ attained NOT words is possible at polynomial size, as shown below.

## Restricting an arbitrary redesigned circuit

Select $`2^{q-1}\le r`$ edges of an induced matching. Set every block outside the selected endpoints to zero. No edge can touch two different selected edges. A term with just one selected endpoint is bounded above by the selected term at that endpoint by monotonicity, and a term with no selected endpoints is zero. The restriction is exactly the disjunction of independent copies of $h$. This argument permits every value of the selected inputs. No promise on any crossed value is required.

Apply [Cruz, Lemma 1 and Theorem 2, p. 2](https://eccc.weizmann.ac.il/report/2026/361/download/#page=2). At each of $q-1$ halvings, a NOT can be removed at a cost of at most one binary gate. Indeed, cut out the first NOT on $G$, with blocks $v,w$ denoting the two equal halves computing $u(v),u(w)$. If a rejecting $v$ has $`G(v,0)=1`$, fix $v$ there and use zero at the severed wire. Otherwise $`G(v,0)\le u(v)`$. Fix $w=0$, insert one at the wire and OR the result with $`G(v,0)`$. The extra OR ensures the correct answer even when later NOTs survive. If no NOT is left, fix the other half to zero. Total cost never rises. This proves (5).

## A common rank for overlapping edges

Use exactly [the construction (2)](corners.md#a-source-with-a-single-shared-guard) from $f$, with $b$ binary gates and one NOT, adding an unused NOT if needed. Now $`N=m(L+R)`$ raw bits suffice. On each edge $e=(i,j)$ let $`P_e=x_i\land y_j`$, $`J_e=x_i\lor y_j`$. Define

```math
U=\bigvee_{e\in E} A(J_e),\quad
D=\{e:G(P_e)=1\},\quad C=\{e:B(P_e)=1\},\quad
d=\rho(D),\quad v=\rho(D\cup C),
```

where $`\rho(S)`$ is the maximum size of an induced matching of $E$ all of whose edges lie in $S$. In particular $`\rho(\varnothing)=0`$. All marks are positive signals. Write $`T=T_E h`$. Then

```math
T=U\lor [v\gt d].                                                \qquad (7)
```

If $`v\gt d`$, a larger matching must include some $`e\in C\setminus D`$, so $`f(P_e)=1`$. Conversely suppose $T=1$ and $U=0$. Some accepting meet $`P_e`$ has $`B(P_e)=1`$ and $`G(P_e)=0`$ since $`A(P_e)\le A(J_e)=0`$. The edge $e$ is apart from **every** edge $`a\in D`$. Otherwise a crossed join would dominate both $`P_e`$ and $`P_a`$. It would have $f$ and $G$ true, hence also $A$ true, contradicting $U=0$. Thus $e$ can be added to any maximum matching counted by $d$. This proves (7). When $r=1$ the only rank test on $D$ is whether some guard is high.

**Gate bound.** Let $I$ count the nonempty induced matchings of $E$. The following budget pays for $U$ and the entire pair of threshold lists for $d,v$,

```math
P_0=t(2m+2b+2)+2rI.
```

Pay $2m+2b$ per edge for the meet and join and the two cofactor runs, including the high mark. Also pay for $t$ unions of two marks and $t-1$ OR gates for $U$. To test rank at least $k$, OR the conjunctions on the $k$-edge induced matchings. Each matching contributes at most $r$ binary gates including its place in the OR. Use constants for thresholds outside the range. The two lists are positive, and $`I\le\sum_{k=1}^r\binom{t}{k}`$. This is polynomial for fixed $r$. No uniform polynomial in growing $r,t$ is asserted.

Use $`z=2^q`$ leaves for the values of $d$ from $0$ to $z-1$. At a level of the bisection tree, AND each active-node flag with the threshold at its split and OR those wires. Negate this result once. The two signs update both children of every node by AND with its flag. Starting with flag one, exactly one node per level is active. This costs at most four binary gates per internal node. At a final leaf $i$ test $`v\ge i+1`$ AND its flag. OR these terms and $U$. Including all NOTs the budget

```math
P_\ast=P_0+6z+q                                                  \qquad (8)
```

suffices. Only $d$ determines the $q$ bits supplied to the NOTs. There are at most $r+1$ attained words. This proves (6) and charges all selection gates.

## Exact answer at a fixed gate cap

For price $P$, use [Fathi, equation (6), Lemmas 7–8 and Theorem 9, pp. 8–10](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=9). The width $`w_P(T)`$ is the smallest $w$ for which a rank $`R_0`$ in $`[0,w]`$ has every threshold of $`2R_0+T`$ computable positively with at most $P$ gates **per threshold**. Such a rank is increasing by the even thresholds. If

```math
P_\ast\le P\lt S_0(f),
```

the construction has

```math
w_P(T)=r,\qquad
\min_{\text{size at most }P}\#\text{ attained NOT-input words}=r+1,
\qquad
\min_{\text{size at most }P}\#\text{ NOTs}=q.                      \qquad (9)
```

For the upper width take $`R_0=d`$. An odd cut is

```math
[2d+T\ge2j+1]=[d\ge j+1]\lor
    \big([d\ge j]\land(U\lor[v\ge j+1])\big).
```

Only three additional binary gates are needed. The circuit upper bounds follow from (8).

For the lower width, keep **all** $r$ edges of a maximum induced matching as in (5) and identify the two blocks on each of those edges. This yields the disjoint OR of $r$ copies of $f$ by wires and constants. Start all blocks low. After $i$ rounds leave the first $i$ blocks rejecting with current rank at least $i$ and all remaining blocks zero. Vary the next block. Every accepting value reaches cut $2i+1$ by monotonicity of the rank. Some rejecting value also reaches that cut or it would compute $f$ positively within $P$. Freeze such a value. Since the whole output is then zero, its rank is at least $i+1$. This proves width at least $r$ for every rank of the stated price.

Finally, order the attained words of inputs to NOTs lexicographically, first in topological order most significant. Indexing from zero gives a rank with width at most the number of words minus one. For each word freeze the gate outputs to its complements. To test its odd cut start at the frozen result and sweep backward, OR with the frozen guard at a zero digit and AND at a one digit. The first disagreement has a correct prefix and decides the comparison. For the even cut start with one. The removed NOTs pay for these binary gates. Thus any redesign within $P$ gates supplies such a rank, proving (9). Here the induced matching size controls the transcript count even when the number of ballot occurrences is much larger.

**Beyond pairs.** The same argument works with a fixed number $k$ of parts and a pattern of $k$-tuples, one vertex per part. Use the maximum number of selected tuples such that no pattern tuple meets two of them, including the selected tuples themselves in this test. A surviving term after setting the other vertices low is dominated by a selected term or is zero. For the reverse use $A$ on the join of all $k$ blocks OR $f$ on the meet of all $k$ blocks in each tuple. A tuple touching two others has join above both meets, which proves exactly the enlargement step of (7). Replace $2m$ in $`P_0`$ by $`2m(k-1)`$ and count one independent block per vertex. The additional parts and this last observation are hand arguments.
