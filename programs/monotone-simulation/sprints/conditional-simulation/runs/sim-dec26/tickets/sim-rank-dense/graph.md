# Matching degrees and codegrees on the native lengths

Let $`n=\binom v2`$ be the number of labelled edges, $`h=\lceil v/2\rceil`$, $`u=v-h`$. The answer is one exactly when an $h$-clique is present. Write $`d_i`$ for vertex degree, $`x_{ij}`$ for the central edge bit and $`c_{ij}=|N(i)\cap N(j)|`$ for the number of common neighbors. We use all four coordinates of the pair

```math
(d_i,d_j,x_{ij},c_{ij}).
```

Deleting $`\{a,b'\}`$ can reduce $`c_{az}`$ at **every** other neighbor $z$ of $b'$, and likewise with endpoints exchanged. The construction leaves some real losses of this kind. It arranges for gains at exactly the same coordinate thresholds, including the degree and edge conditions.

## The vertices

Use an integer $`1\le d\le\lfloor u/32\rfloor`$ with $`d\ge10`$. In the theorem take the largest such $d$. Put $`H=5d`$ and $`s=h-H`$. Insert $s$ universal vertices. The residual graph on $`v-s=u+H`$ vertices contains two vertex-disjoint subgraphs described below and some isolated vertices. There are no residual edges between the two subgraphs. All degrees and codegrees below include the universal vertices unless qualified.

### A core with two sides

Make a clique $C$ of size $H$, comprising five classes of size $d$. The main and companion classes on side $i$ are $`A_i,U_i`$ for $`i=0,1`$. Split the fifth class into $`R_0,R_1`$, as equally as possible, with $`|R_0|=\lfloor d/2\rfloor`$.

Give side $i$ the following helper labels.

* A set $`X_i`$ of $`2(d+1)`$ labels, two for each stage $`0\le j\le d`$. Denote them by $`x^i_j,y^i_j`$, both of color $`j\bmod 2`$. These lower-case symbols with superscripts denote vertices.
* A set $`Z_i`$ of $`3d`$ labels ordered in $d$ successive triples.

Make the helper graph complete multipartite with five independent parts. Four parts are the two colors of each of the two $`X_i`$. The fifth is $`Z_0\cup Z_1`$. Each helper of $`X_i`$ is joined to **every** vertex of $`A_{1-i}\cup U_{1-i}`$ and to the remainder class of its color. These are fixed edges. The other core to helper edges are exactly the following, specified by a level $`r\in\{0,\ldots,d\}`$ at each vertex.

| Vertex on side $i$ | Neighbors in $`X_i`$ | Neighbors in $`Z_i`$ |
| --- | --- | --- |
| Main $`A_i`$ | Both labels at stages below $r$ and $`x^i_r`$ | First $r$ triples |
| Companion $`U_i`$ | Both labels at stages below $r$ and $`y^i_r`$ | First $r$ triples |

There are no further edges in this subgraph. In particular, a main advance from $r$ to $`r+1`$ adds $`y^i_r,x^i_{r+1}`$ and the next triple as neighbors. A companion advance adds $`x^i_r,y^i_{r+1}`$ and the same triple. Each advance costs five distinct edges at that vertex. The two new neighbors in $`X_i`$ have opposite colors.

A helper misses at least five vertices of $C$ throughout, by the remainder split. A clique with a helper can use at most five helpers. To rule out equality at $H$ we need the stronger observation that a clique using a helper of $`Z_0\cup Z_1`$ sees at most $`2d`$ core vertices. Without such a helper the clique uses at most four helpers. Hence every clique using a helper has size at most $`\max(2d+5,H-5+4)\lt H`$.

### An outside subgraph with high codegrees

Take independent sets $P,Q$ of $d$ vertices each. Put a common bank of $`H+4d`$ vertices in order and two private banks of $`2(d+1)`$ vertices apiece. All banks together form one independent set. Join each vertex of $P$ to all of the first private bank, each of $Q$ to all of the second. At level $r$, join each to the first $`H+4r`$ common vertices.

Number $P,Q$ separately by slots modulo $d$. For block $`0\le r\lt d`$, match slot $j$ in $P$ to slot $`j+r`$ in $Q$. These perfect matchings are disjoint. A matching advance inserts one edge of the current matching and advances both endpoints from $r$ to $`r+1`$, for nine added edges in all. This subgraph is tripartite, so its clique number is at most three even after all insertions.

The first subgraph uses $`H+4(d+1)+6d=15d+4`$ vertices. The second uses $`2d+H+4d+4(d+1)=15d+4`$. Thus $`30d+8\le u+H`$ suffices. The only possible $h$-clique is $C$ with the universal vertices, even after arbitrary partial advances of the prescribed kinds. Deleting any internal core edge produces a no.

## Four coordinates at a step

Synchronize at level $r$ at the start of block $r$, with exactly the first $r$ matchings inserted. A fresh vertex is one not yet advanced in this block. Every fresh main, companion and matching endpoint has the same degree

```math
D=h+2(d+1)+5r .
\qquad (4)
```

For core rows count $`h-1`$ clique neighbors, $`2(d+1)`$ opposite helpers, $`2r+1`$ own stage helpers and $`3r`$ triple helpers. Outside, count the $s$ universal vertices, $`H+4r`$ shared bank vertices, $`2(d+1)`$ private vertices and $r$ old matching neighbors. Advancing other vertices cannot change a fresh vertex's degree.

Choose a fresh main endpoint $`a_i\in A_i`$ on each side. Write $`e=\{a_0,a_1\}`$. Advance both, some fresh companions on each side, and some fresh edges of the current matching. For the temporary no also delete $e$. Let

```math
C_r=h+4r .
\qquad (5)
```

The old codegree at $e$ is $`h-2+2(2r+1)=C_r`$. A fresh matching edge has the same codegree, since only the common bank and universal vertices contribute. Even the initial outside value is larger than $`h-2`$. Deleting the edge between two vertices never affects their own common neighbors. After the step both endpoint degrees and the codegree at each of these pairs have therefore only increased or tied. The central bit at $e$ goes from one to zero, while each new matching bit goes from zero to one.

For each side $i$, let $F_i$ consist of the **other** fresh main vertices of $`A_i`$ just before the step. The only possible additional losses are on $`\{a_i,z\}`$ for $`z\in F_i`$. The two relevant changes are as follows, with $p$ any companion advanced on that side.

| Pair | Old tuple | New tuple bounded below coordinatewise by |
| --- | --- | --- |
| $`\{a_i,z\}`$ | $`(D,D,1,D-1)`$ | $`(D,D,1,D-2)`$ |
| $`\{p,z\}`$ | $`(D,D,1,D-2)`$ | $`(D,D,1,D-1)`$ |

Indeed the two old main rows agree away from their mutual edge. The companion differs from a fresh main row outside the clique in just the one stage choice. It gains the missing $`x^i_r`$. The deletion can cost $`a_i`$ one common neighbor with $z$, and neither $p$ nor $z$ is a deleted endpoint. All pairs in the table have distinct roles, even if many share a column $z$.

## All remaining incident pairs

All vertex degrees weakly increase, including those at the two deleted endpoints. For any $`z\ne a_0,a_1`$ the only possible lost common neighbor of $`a_i,z`$ is $`a_{1-i}`$. To have a loss it must be adjacent to $z$ in the old graph. Its only possible neighbors, apart from the two endpoints and $F_i$, are covered below.

* A universal vertex or a core vertex on the opposite side sees both new $`X_i`$ helpers of $`a_i`$. Each remainder vertex sees one of the two colors.
* An already advanced main or any companion on side $i$ sees $`y^i_r`$, even if it is about to advance.
* Every helper sees at least one of the two new $`X_i`$ helpers. They lie in different parts. This includes a helper that is itself one of those two, in which case it sees the other one.

Each indicated neighbor is new to $`a_i`$ and supplies a new common neighbor with $z$. A vertex in the other residual subgraph or an isolated residual vertex could not have lost the opposite endpoint. Finally, neither row of a pair away from the two endpoints loses any edge. These checks exhaust the changes, including pairs whose own edge bit is zero.

## Exact weights and synchronization

Let $E$ be the number of edges of the complete five-partite helper graph, computable as the sum of the products of part sizes over unordered distinct parts. Let $R$ be the number of fixed edges from $`X_0\cup X_1`$ to $`R_0\cup R_1`$, namely $`4\sum_{j=0}^d |R_{j\bmod 2}|`$. Initially

```math
W_0=\binom{s}{2}+s(v-s)+\binom H2+E+R
      +4d(2(d+1)+1)+2d(H+2(d+1)).
\qquad (6)
```

In every step take $b$ fresh matching edges in total and $`2b`$ fresh companions on each side, in addition to the two main advances. Use $t$ steps per block with $`2bt\le d`$. At a block boundary advance all remaining vertices and matching edges to the next level before continuing. Every completion only adds edges. A full block with its completion costs $`4d\cdot5+9d=29d`$ additions. Thus, independently of every choice of labels and eligible advances, the original ordered weight pairs are

```math
\begin{aligned}
W_r &= W_0+29dr,\qquad L=5(2+4b)+9b=10+29b,\\[0pt]
(a_{r,j},c_{r,j})&=(W_r+jL,\ W_r+(j+1)L-1),\\[0pt]
&\hspace{20pt}0\le r\lt d,\quad 0\le j\lt t .
\end{aligned}
\qquad (7)
```

The second weight is that of the temporary deletion. Restoring it gives the next yes, with an additional monotone completion at a block boundary. The weights in the list increase strictly even where a completion leaves a gap.
