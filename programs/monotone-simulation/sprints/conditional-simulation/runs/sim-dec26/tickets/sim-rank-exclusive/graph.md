# Aligning common and exclusive neighbors

Work on $`n=\binom v2`$ labelled edge bits with the HALF-CLIQUE threshold $`h=\lceil v/2\rceil`$. Put

```math
d=\lfloor v/512\rfloor,\qquad H=24d,\qquad s=h-H,\qquad d\ge 12.
```

Join $s$ universal vertices to everybody. There are at least $`280d`$ remaining vertices. Two disjoint components below use $`220d`$ of these, and the rest are isolated after removing the universal vertices. Degrees include the universal vertices unless called residual. All graphs are simple.

## The core component

Make a clique $C$ of size $H$. The main vertices on each side $`i=0,1`$ are $`a^i_p`$ for slots $`0\le p\lt d`$. Split the remaining $`22d`$ vertices of $C$ evenly into two classes, one for each of the types left and right.

* Give each side $i$ ordered lists $`L_i,R_i`$ of $`2d`$ helpers each, and three more lists $`Z_i^1,Z_i^2,Z_i^3`$ of $d$ helpers each. Write $L,R,Z$ for the unions within each letter. Join $L$ completely to $`R\cup Z`$, with no other edges among helpers.
* Each remainder vertex sees every helper of its type ($L$ or $R$). Each main vertex sees both entire lists $`L_{1-i},R_{1-i}`$. A main vertex $`a^i_p`$ at level $r$ additionally sees the first $`d-p+r`$ entries of $`L_i`$, the first $`1+p+r`$ entries of $`R_i`$, and the entries at slots $`p,p+1,\ldots,p+r-1`$ modulo $d$ in each of its three cyclic lists $`Z_i^l`$. There are no other core to helper edges.
* The three sets $L,R,Z$ have separate independent supports of $`36d`$ vertices each. A helper can take edges to a prefix of its own support in fixed order. There are no further edges in this component.

At synchronization $r$, $`0\le r\le d`$, all main vertices have level $r$, hence degree

```math
D_r=h-1+4d+(d+1+2r)+3r=h+5d+5r .
\qquad (1)
```

Every remainder vertex has degree $`D_* = h-1+4d`$. At every synchronization set every helper degree to $`D_r`$. Initially a left helper has at most $`10d+11d+2d=23d`$ residual neighbors without support. Right and cyclic helpers have no more. The starting target is $`29d`$ in residual degree and the last is $`34d`$.

A main advance adds the next left and right neighbors, called the two boundaries, and one entry of each cyclic list. At any block $r$ each helper occurs in at most one advance. This follows from the distinct prefix lengths on each list and the permutation $`p\mapsto p+r`$ modulo $d$. Upon use bring each boundary to degree $`D_r+4`$ and each newly used cyclic helper to $`D_r+5`$, including the edge of the advance. These require respectively three and four further support edges. When completing the block do the remaining advances and bring **all** helpers to $`D_{r+1}`$. Every support change adds edges only.

## The outside component

Let $P,Q$ be independent sets with $d$ slots each. At synchronization $r$ join slots $p$ of $P$ to slots $`p+l`$ of $Q$ modulo $d$ for $`0\le l\lt r`$. Give each side a private bank of $`3d`$ vertices. Use one ordered common bank of $`H+6d`$ vertices. The banks form an independent set. Each level $r$ vertex in $P,Q$ sees its entire private bank and the first $`H+2d+4r`$ common positions. A shift $r$ advance in slot $p$ inserts the matching edge $`P_p Q_{p+r}`$ and advances both endpoints. It costs nine edges. At synchronization $r$ each endpoint has degree $`s+3d+H+2d+4r+r=D_r`$.

Give the banks together a further independent support of $`36d`$ vertices, each bank vertex taking a prefix of this support. There are no other edges here. Set the initial prefixes as follows.

1. Of the first $`H+2d`$ common positions, $`22d`$ have target degree $`D_*`$ permanently. The other $`4d`$ have target $`D_0`$ initially. Allow $`2d-2`$ of these latter positions for main copies and $`2d+2`$ for boundary copies.
2. Each next group of four common positions first belongs to the full prefix at some synchronization $`l=1,\ldots,d`$. These are further boundary copies with target $`D_l`$ at first inclusion.
3. In either case give a common vertex of first target $F$ exactly $`F-s-2d`$ support edges from the start. At full inclusion it has $`2d`$ neighbors in $`P,Q`$. Give a private vertex $`D_0-s-d`$ initial support edges since it sees one side only.

At each synchronization $r$ all fully included variable copies and both private banks have degree $`D_r`$. Partial promotions described below are by four or five support edges each. Bring all old variable and private positions up to $`D_{r+1}`$ at completion. The next four common positions then attain their first targets from the matching advances. All targets fit in the given supports.

## Cliques and space

The two components together use

```math
(24+8+6+108)d+(2+30+6+36)d=220d
```

residual vertices. Any support vertex excludes the core and sees an independent set. The outside graph without support is tripartite. At most two helpers fit in one clique, and any helper misses at least $`11d`$ core vertices. Thus the only possible $h$-clique consists of $C$ and the universal vertices. It exists before deletion. Removing any single internal edge of $C$ gives a no, even allowing partial advances and support changes.

## Three slots per choice

Use blocks $`\lceil d/4\rceil\le r\le\lfloor d/3\rfloor`$. Start at the first such synchronization. At a block, the central slots are the integers $`I_r=[r,2r)`$. A choice of $`t\in I_r`$ spends all three slots

```math
t-r,\quad t,\quad t+r .
\qquad (2)
```

These triples are disjoint for distinct choices. In one step make $b$ fresh choices on **each** main side and $b$ fresh choices of matching slots, independently across the three lists. Advance every spent slot. One central main on each side will be the possible deleted pair. Restoring this edge always precedes continuation. Use $T$ steps with $`bT\le d/16`$ and complete the block, including slots outside all triples.

For any remaining central $p$, exactly one member of (2) lies in $`[p-r,p)`$ and exactly one in $`(p,p+r]`$. Indeed when $`t\lt p`$ these are $t$ and $`t+r`$. When $`t\gt p`$ they are $`t-r`$ and $t$. All slots lie in $`[0,d)`$ since $`3r\le d`$. This is the reason for the two extra advances. The same counts hold after any history, even when every choice depended on the labels.

For each step promote the following **fresh** bank positions by the amounts indicated, in a fixed order within each kind. Use disjoint positions until synchronization.

| Positions per step | Increment |
| --- | ---: |
| $`6b`$ main copies | 5 |
| $`6b`$ boundary copies | 4 |
| $`2b`$ private vertices on each side | 5 |
| $`3b`$ further private vertices on each side | 4 |

The available counts $`2d-2`$, $`2d+2+4r`$ and $`3d`$ per private side suffice by $`bT\le d/16`$.

## Exact weights

At synchronization $r$ the weight is

```math
\begin{aligned}
W_r={}&\binom{s}{2}+s(v-s)+\binom H2+14d(D_r-s)-40d^2\\[0pt]
&+dr+22d(D_*-s)+(10d+4r)(D_r-s)\\[0pt]
&+4\sum_{l=r+1}^d(D_l-s-2d).
\end{aligned}
\qquad (3)
```

The helper degree sum counts each of the $`40d^2`$ internal helper edges twice. The bank degree sum counts every outside residual edge except the $dr$ matching edges once. Thus $`W_{r+1}-W_r=129d+20r`$. A step adds

```math
12b\cdot4+18b\cdot5+3b\cdot9+6b\cdot5+6b\cdot4+2(2b\cdot5+3b\cdot4)=263b
```

edges. The first two terms include the main advances themselves. For $`0\le j\lt T`$ the ordered weights of the old yes and the temporary no are

```math
(W_r+263bj,\ W_r+263b(j+1)-1).
\qquad (4)
```

They increase strictly and are independent of every label choice. Completion and restoration add edges only.
