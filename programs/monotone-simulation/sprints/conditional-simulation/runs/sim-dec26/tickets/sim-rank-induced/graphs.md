# A fixed weight schedule with dense common neighborhoods

For $`v`$ labelled vertices let $`n=\binom v2`$ and $`h=\lceil v/2\rceil`$. Use

```math
d=24\left\lfloor\frac{v}{24\cdot2048}\right\rfloor,\quad
H=66d,\quad s=h-H,\quad r_0=d/4,\quad r_1=d/3 .
```

Assume $`d\ge24`$. Take positive integers $b,T$ with $`bT\le d/16`$. Split the vertices into a clique $S$ of size $s$, a set $A$ of $`704d`$ active labels, and at least $`386d`$ isolated labels. Join $S$ to all of $A$. All degrees and induced edge counts below are **residual**, in $A$, unless explicitly called full. Thus a vertex of $A$ has full degree $s$ plus its residual degree. The isolated labels allow [other realizations of individual observations](comparisons.md) even when an observed label is in $S$.

There is a synchronization at every $`r_0\le r\le r_1+1`$. For each $`r\le r_1`$ perform $T$ steps, then complete that block to reach the next synchronization. Set

```math
W=W_r=d+1+2r,\quad D=D_r=86d+3+17r,\quad
c=c_r=H-2+8W .
\qquad (1)
```

In this range $`D\le93d`$ and $`c\le81d`$. The two components in $A$ are disjoint throughout.

## Core and helpers

Make a clique $C$ of size $H$. Its main vertices are $`a^i_p`$, one for each side $`i=0,1`$ and slot $`0\le p\lt d`$. The remaining vertices form four groups of size $`16d`$ each, numbered from zero.

* For each side $i$ and group $g$ make two ordered lists $`L_{ig},R_{ig}`$, each of $`2d`$ helpers. Make each list a clique. Join the two lists on side zero for $g$ completely to the two lists on side one for $g$. There are no other edges among these $`32d`$ prefix helpers.
* Give each side nine further lists $`Z_{ij}`$ of $d$ helpers, $`0\le j\lt9`$. These $`18d`$ cyclic helpers form an independent set joined to all prefix helpers. Their group is $`j\bmod4`$.
* Each helper sees all remainder vertices except its own group. Each main vertex sees every **opposite** prefix helper. At level $r$, slot $p$ also sees in every own group the prefixes of lengths $`L_p=d-p+r`$ and $`R_p=1+p+r`$, respectively. In each own cyclic list it sees slots $`p,\ldots,p+r-1`$ modulo $d$. This specifies all main to helper edges.

At synchronization $r$ all levels are $r$. A main degree is $`H-1+16d+4W+9r=D`$. Give separate independent sets of $`120d`$ support labels to the remainder, prefix and cyclic vertices. Each supported vertex takes edges to an initial segment of its support. Bring every remainder degree to $`116d`$ permanently, and all helper degrees to $D$ at each synchronization. Initially a remainder vertex has fewer than $`H+50d`$ neighbors before support. A prefix helper has at most $`48d+2d+2d+4d+18d=74d`$, a cyclic helper at most $`48d+32d+d=81d`$.

A main advance increases one level by one. This gives eight new prefix neighbors and nine new cyclic neighbors. Each helper is used at most once in the block, by the distinct prefix lengths and the cyclic permutation $`p\mapsto p+r`$. Raise each newly used helper to $`D+17`$ by adding sixteen support edges. At completion advance every remaining slot and fill all other helper degrees to $`D+17`$. All changes are additions.

## Outside component

Use independent sets $P,Q$ with $d$ slots each. At synchronization $r$, connect $`P_p`$ to $`Q_{p+j}`$ for $`0\le j\lt r`$ modulo $d$. Give each side its own private bank of $`12d-3`$ vertices. Use a common bank of $`c_{r_1+1}`$ vertices in order. Each level $r$ endpoint sees its entire private bank and the first $c$ common vertices. Its degree is $`r+12d-3+c=D`$. One advance in slot $p$ adds $`P_pQ_{p+r}`$ and connects both endpoints to the next sixteen common vertices. It costs 33 edges.

Use [the internal edges specified below](#placing-the-edges-in-the-bank) in the common bank. No bank edges meet the private banks except their prescribed incident and support edges. Give all banks one further independent support set of $`120d`$ labels. The first $`64d`$ common vertices have degree $`116d`$ permanently. The remaining **included** common vertices and both private banks have degree $D$ at synchronization $r$. For a future common vertex first included at $l$, set its initial degree to $`D_l-2d`$. It acquires the other $`2d`$ edges from the advances in block $`l-1`$. These targets fit, since even the full common bank has size at most $`81d`$ and $`D_{r_0}\ge90d`$. Support lengths for all banks use their degrees including all preinstalled bank edges.

This uses at most $`(66+50+360+2+81+24+120)d=703d`$ active labels. Leave the others isolated within $A$. There are no further edges.

## Choices and earlier histories

In a block use the $r$ central slots $`r\le t\lt 2r`$. Make $b$ fresh choices per step **independently in each** of the two main lists and the matching list. A choice of $t$ advances all three slots

```math
t-r,\qquad t,\qquad t+r .
\qquad (2)
```

Distinct central choices in the same list have disjoint triples. For any remaining central $p$, precisely one spent slot of each triple lies in $`[p-r,p)`$ and one in $`(p,p+r]`$. When $`t\lt p`$ they are $t$ and $`t+r`$, otherwise $`t-r`$ and $t$. All are in range since $`3r\le d`$. This is the [linked choice calculation](https://github.com/amcnamara/research-complexity/blob/33e95e6b328ac6adc353c9a37507778c22e7cc3a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-exclusive/Linked.lean) used here with different lists.

In each step promote $`30b`$ fresh included variable common vertices and $`20b`$ fresh private vertices per side to $`D+17`$. The common promotions include exactly $`24b`$ new internal edges, specified below. Fill the degree increments by support edges. At completion do the remaining matching advances and fill all old variable and private degrees to $`D+17`$. A choice for deletion can temporarily remove the edge between one selected central main on either side. Restore it before continuing.

## Why the direct edge count is independent of slot

Just before step $j$ write $`m=bj`$, starting at zero. At any two remaining central mains on opposite sides the common vertices in $A$ are the other $`H-2`$ core vertices and both sets of own prefixes in all four groups. Their induced edge count is

```math
\begin{aligned}
B_r&=\binom d2+(d+r)(1+r),\\[0pt]
E_r&=\binom{H-2}{2}
 +8\left((50d-2)W+\binom W2-B_r\right)+4W^2,\\[0pt]
E(r,m)&=E_r+24m .
\end{aligned}
\qquad (3)
```

Indeed, in one group on one side the prefixes contribute $`(48d+d-1)W`$ edges to the remainder and the other opposite mains. Their edges to other own mains before advances number $`(d-1)W-\sum_{q=0}^{d-1}|p-q|`$, since the two slopes are opposite. The two list cliques add $`\binom W2-L_pR_p`$. The slot terms cancel exactly,

```math
\sum_{q=0}^{d-1}|p-q|+L_pR_p
=\binom{p+1}{2}+\binom{d-p}{2}+(d-p+r)(1+p+r)
=B_r .
\qquad (4)
```

Every advanced own slot contributes exactly one more edge here. Its left boundary is in the fresh prefix if its slot exceeds $p$, its right boundary if below $p$. That adds $`3m`$ in each of eight contributions. Cross joins add $`4W^2`$. In particular the earlier choices can be adaptive. Using $`W_{r+1}=W+2`$ gives $`E_{r+1}-E_r=800d-16+24W`$.

## Placing the edges in the bank

For every fresh central matching pair the common vertices in $A$ are precisely the first $c$ common bank positions. We make their induced edge count exactly (3).

1. In the initially included variable positions reserve 30 lists of length $`u=d/8`$, with slots modulo $u$. There are enough since $`c_{r_0}-64d\ge14d`$. In block $r$ let $`a=r-r_0`$. For unit $`0\le t\lt bT`$ use the 30 vertices in lists $`i=0,\ldots,29`$ at slots $`t+ia\bmod u`$. Insert the path in increasing list order on the first 25 vertices. Do this in step $j$ for units $`bj\le t\lt b(j+1)`$, promoting all 30 vertices per unit. Within a block no vertices repeat. In different blocks the differences of consecutive slots differ modulo $u$ because $`0\le a\le d/12\lt u`$. Thus no edge repeats. No internal increment exceeds two per block. Each private bank has room for its $`20bT`$ promotions.
2. Forbid a fixed matching of $`16d`$ pairs among the first $`64d`$ bank labels forever. On the first $`c_{r_0}`$ positions preinstall exactly $`E_{r_0}`$ edges avoiding this matching and **all** future paths. There is room. The main observation at synchronization lacks at least $`8W\cdot16d`$ edges between its prefixes and their missed groups. The reserved pairs number at most $`16d+24bT(d/12+1)`$, smaller than this deficit.
3. For each block $r$ preinstall $`E_{r+1}-E_r-24bT`$ edges between the next sixteen positions and the first $`c_r`$. The difference is positive and at most $`16c_r`$ by (1) and (3). Add no edges within the sixteen. Earlier prefixes exclude these positions, so these edges first count at the next synchronization. The path additions then give (3) at every step.

The first $`64d`$ positions see no path changes. Thus their fixed degrees really are possible. Each preinstalled set can use the first available unordered pairs in any fixed order. The construction is independent of the eventual permutation of the labels.

## Clique and weight tests

A clique through a support vertex in the core component uses vertices of only one supported kind besides that support vertex. Remainders number $`64d`$, and there are only $`50d`$ helpers. Without support, a clique using any helper omits at least $`16d`$ core vertices and contains at most $`4d+1`$ helpers, by the list joins and cyclic independence. In the outside component a clique uses at most $`c_{r_1+1}-16d`$ common bank labels by the forbidden matching and at most two other vertices, including the case with support. Thus in $A$ only $C$ can be an $H$-clique. It follows that the old graph has a unique $h$-clique and any internal deletion in $C$ produces a no, even after the advances.

Let $`w_{r_0}`$ be the edge total of the specified starting graph. It is fixed before assigning the labels. The step cost, the synchronization increments and the ordered pairs of weights are

```math
\begin{aligned}
L&=6b\cdot17^2+3b\cdot33+(30b\cdot17-24b)+40b\cdot17=2999b,\\[0pt]
w_{r+1}-w_r&=50d\cdot17+33d+17(c_r-64d+24d-6)-24bT\\[0pt]
&=1461d+272r-24bT,\\[0pt]
&(w_r+Lj,\ w_r+L(j+1)-1),\qquad 0\le j\lt T .
\end{aligned}
\qquad (5)
```

The helper degree increments include the new main edges. The matching advances include the edges to the sixteen future positions. Summing the old variable and private bank increments counts each path edge twice. The costs therefore count every edge once. Since $`16bT\le d`$, the ordered weights increase strictly through block completions.
