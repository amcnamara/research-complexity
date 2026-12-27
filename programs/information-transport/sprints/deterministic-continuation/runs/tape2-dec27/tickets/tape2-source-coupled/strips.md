# A locally sparse graph made of increasing matchings

The physical constraint for the two layouts is order. An input row must go to one check in each layout. We need many checks per layout, cheap motion between successive checks, and no small collection of rows of high density at **both** ends. Independent arbitrary shuffles could make the head motion prohibitive. The following graph uses just one increasing injection per pair of blocks. No randomness is needed when using it.

## Statement

Use binary logs. Let $q$ be an integer tending to infinity and $`Q=2^q`$. Put

```math
\begin{aligned}
&m=\lfloor\log_2 q\rfloor,\qquad J=2^m,\qquad R=J^2,\qquad h=\lfloor6q/m\rfloor,\\[0pt]
&L=R^h,\qquad L'=(R+J)^h,\qquad
a=\lfloor 19m/20\rfloor,\qquad W=2^{2q+26}.
\end{aligned}
```

Here $L$ is a number of sites. In particular $`L\le Q^{12}`$ and $`L'/L=(1+1/J)^h=1+o(1)`$. Let $b$ be the smallest nonnegative integer with $`m\,2^{2b}\ge q^2`$, so $`q/\sqrt m\le2^b\lt2q/\sqrt m`$ eventually.

**Claim.** For all sufficiently large $q$ and any integer $`1\le K\le Q`$ there is a bipartite graph with $K$ ordered blocks per side. Each left block has $L$ vertices, each right block $L'$ vertices. Between every left and right block use an increasing injection from all left sites into the right sites. If $E$ is **any** set of edges and $`V(E)`$ its incident vertices on both sides, then

```math
|E|\le W\quad\Longrightarrow\quad
|E|\le 20\,2^b |V(E)| . \qquad (1)
```

In particular every nonempty such set has a used vertex incident to at most $`40\,2^b=o(q)`$ of its edges. There is no restriction to connected sets, one row per vertex, or separately selectable subchanges.

## Graph at each depth

Start with the complete bipartite graph on the block labels, $K$ on each side. At each of $h$ steps every left vertex gets $R$ children, every right vertex $R+J$ children. Replace each edge $uv$ by the matching

```math
(u,i)\longleftrightarrow(v,i+s_{uv}),\qquad
0\le i\lt R,\qquad 0\le s_{uv}\lt J .
```

Here $u$ is on the left. Use a separate shift for each **edge at this depth**. There is no wrap. Extra right children allow the shifts to preserve order. By induction, in lexicographic order of digits this gives an increasing injection for each initial block pair. Descendants of **any** one edge at an earlier depth still form a matching. All graphs are simple.

## A numerical bound that survives one step

The following auxiliary labels are for the proof only. At each vertex of each nonfinal depth allow an arbitrary integer cost $t$ from $0$ to $a$ for each child, subject to

```math
\#\{\text{children of cost }t\}\le 2^t\qquad (0\le t\lt a).
```

There is no bound at $a$. Initialize every edge with integer $r=q$. If an edge of value $r$ has a child edge with endpoint costs $t,u'$, assign that edge

```math
r'=\max\{b,\ r+1-a+\min(a,t+u')\}. \qquad (2)
```

At every depth require the following property for **all** permitted cost assignments on the preceding levels. For any vertex subset $S$ of size at most $2W$ and integer $k$, the number of edges inside $S$ with $`r\le k`$ is at most $`2^k|S|`$. The initial graph has the property since $`K\le Q`$. Only $`b\le k\le q+h`$ need testing, as (2) increases by at most one and no value is below $b$.

Suppose the property holds and choose the next shifts independently uniformly from $`\{0,\ldots,J-1\}`$. Fix a nonempty parent set $S$ of size $v$ at most $2W$, a threshold $k$ in the indicated range, past costs on the paths leading to $S$ and child costs at $S$. Call a parent edge inside $S$ eligible if **some** child edge has $`r'\le k`$. It suffices to bound the number of eligible parent edges by $`2^k v`$ in all these tests.

Indeed for a child set of size at most $2W$ let $`z_x`$ count its members at parent $x$. Each eligible edge $xy$ contributes at most $`\min(z_x,z_y)`$ low-valued edges because the children are matched. Sum the parent bounds over the sets $`\{x:z_x\ge j\}`$ for positive integers $j$. This gives exactly the required upper bound $`2^k\sum_x z_x`$.

All parents with $`r\le k-1`$ together cost at most $`2^{k-1}v`$. For any other eligible edge the witnessing pair of costs must satisfy $`t+u'\lt a`$ and

```math
r\le k-1+a-t-u'.
```

For fixed such costs, at most $`2^{k-1+a-t-u'}v`$ parent edges pass this last test. On each, at most $`2^{t+u'}`$ pairs of children have these costs. Each pair can be matched by at most one possible shift. Thus the expected **number of additional eligible parents**, summing over cost pairs as an upper bound, is at most

```math
\lambda=(a+1)^2 2^{a-m} T,\qquad T=2^{k-1}v .
```

For fixed lists the additional eligibility indicators are independent across parent edges, even ones sharing a vertex. No independence among witnesses on the same edge is used. By a union over subsets of $T$ distinct successes their upper tail at $T$ is at most $`\lambda^T/T!\le(e\lambda/T)^T`$. Since $`m-a\ge m/20`$, this is at most $`2^{-mT/40}`$ for all sufficiently large $m$. The exponent has magnitude at least $`v q\sqrt m/80`$.

The test choices for a fixed $v$ have log count $O(vq)$, with a uniform constant.

* The number of parent vertices is at most $`K(L+L')\le3Q^{13}`$. Giving the set by a list costs $O(vq)$ bits.
* To determine all old values on edges inside this set, it is enough to give the sequence of costs on **one path per vertex**. The graph and the ancestral edge paths are already fixed. This costs at most $`v h\lceil\log_2(a+1)\rceil=o(vq)`$ bits. Only extendible histories need be counted, so the preceding property applies. No history outside these paths has to be enumerated.
* At a parent fewer than $`2^a`$ children can have cost below $a$. Listing their indices and costs takes $`O(m2^a)=o(q)`$ bits per parent. Include the threshold with $O(m)$ bits.

The failure probabilities sum to less than one, by a geometric sum over all $v\ge1$. Therefore there is a choice of shifts preserving the property for all child sets and assignments. Induct on depth. In particular the assignments may be chosen **after** seeing the entire graph.

## Why a small dense set cannot survive

Take a nonempty $E$ of $M\le W$ final edges, and write $`v_*=|V(E)|`$. At a vertex $x$ of any depth let $`w_x`$ count the selected final edges with the corresponding endpoint descending from $x$. For positive child count give child $y$ of $x$ cost

```math
\min\{a,\lceil\log_2(w_x/w_y)\rceil\} .
```

Use $a$ on all zero-count children. These are legal costs since each child of cost $`t\lt a`$ accounts for at least a $`2^{-t}`$ fraction of its parent's count. On either endpoint path of a selected edge the costs sum to at most $`\log_2 M+h`$ by telescoping. This accounts even for very unequal distributions among the children.

At each depth at most $`2^b v_*`$ selected final edges have an ancestor at the floor $b$. To see this, count the **distinct** used final vertices below each vertex of that depth, then use the same minimum-count summation as in the induction, this time on descendant matchings down to the final level. Every tested set has at most $`v_*\le 2W`$ vertices. This argument avoids charging a single low-valued ancestor once for each of a large number of descendants without also charging their endpoints.

At a step of a selected path we have

```math
r'\le r+1-a+t+u'+a\,{\bf1}_{r'=b}.
```

Sum over depths and edges. The left after telescoping is a sum of nonnegative final values. Thus

```math
0\le M(q+3h-ah+2\log_2 M)+ah\,2^b v_* . \qquad (3)
```

Now $`ah/q\to5.7`$, $`h/q\to0`$ and $`2\log_2 M\le4q+52`$. Eventually the coefficient of $M$ is at most $`-q/2`$ and $`ah\le6q`$. This even gives $`M\le12\,2^b v_*`$, proving (1) with room. The small set can be chosen adversarially, including as a function of all the shifts.

## Finite selection

All dimensions and inequalities in the graph definition and (1) are integral or use explicit integer rounding. One can find a table by enumerating the finite lists of shifts and testing (1) directly, with a failure outcome when no table works. One never needs to search over real probability distributions or to evaluate an asymptotic condition. For the proof above a successful table exists for every sufficiently large length. This is an existence argument with potentially expensive deterministic selection. The cost and timing of installing it are part of the machine construction.
