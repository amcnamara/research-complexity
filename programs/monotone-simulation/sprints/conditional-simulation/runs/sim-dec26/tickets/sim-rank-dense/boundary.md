# What a second round of degree tests can identify

The earlier [count based on common neighbors](https://github.com/amcnamara/research-complexity/blob/ece20ba8850bb4984c5a028081451f21ff71c476/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-paired/escape.md) lies in (9). On [the present graphs](graph.md) even a fresh outside pair has $`h+4r`$ common neighbors. Every new matching edge therefore passes its threshold of $`h-2`$. The preceding proof handles every cutoff simultaneously in the sense of a common pool with bounded certificates.

There is nevertheless a small positive rank on the two new planted promises when a test can use **the degrees of the neighbors** and combine counts from other vertices. Here is an explicit example with its full price. It applies both before and after [the union repair](unions.md), under arbitrary relabelling, with arbitrary permissible partial advances and either zero or one internal core deletion.

## Two populations of known size

Use $`H=5d`$, $`s=h-H`$ and all the graph notation of (4). Let $`M=s+H+4(d+1)+2d`$. Form positive bits

```math
\begin{aligned}
A_i &= [d_i\ge s+6d+5],\\[0pt]
L_i &= \left[\sum_{z\ne i}A_z\ge M\right],\\[0pt]
B_i &= A_i\land\left[\sum_{z\ne i}x_{iz}L_z\ge4d\right],\\[0pt]
Q_i &= A_i\land\left[\sum_{z\ne i}B_z\ge M-H\right].
\end{aligned}
\qquad (14)
```

We claim $`A_i`$ marks exactly the universal vertices, the core, the stage helpers and the two matching sides. For degrees below, remove the universal vertices first.

* A main or companion vertex has at least $`H-2+2(d+1)+1`$ neighbors. Even if a remainder vertex loses an edge, it has at least $`H-2+2d`$ neighbors since both stage sets together supply at least $`2d`$ of its color. Both bounds are at least $`6d+5`$ for $`d\ge10`$.
* A stage helper has at least $`4(d+1)-(d+2)`$ neighbors in the other stage parts and at least $`4d`$ unreserved triple neighbors. A matching vertex has at least $`H+2(d+1)`$ neighbors.
* Triple helpers have at most $`4(d+1)+2d`$ neighbors. In the repaired graph a reserved helper has at most $`d+2d`$. The banks have degree at most $`2d`$. Remaining vertices are isolated.

The universal vertices pass directly. Thus exactly $M$ vertices are marked, and $`L_i`$ is the complementary bit on the promise. In particular this use of the omission threshold is exact.

Among the marked vertices only the core sees fewer than $`4d`$ low vertices. It can see at most $`3d`$ through the triples. Each stage helper sees the unreserved triples on both sides, each matching vertex sees at least $H$ bank vertices and a universal vertex sees all the triple helpers. Thus $`B_i`$ marks exactly the $`M-H`$ high vertices outside the core. The second omission threshold in (14) now gives $`Q_i=[i\in C]`$ on the promise.

## A paid two-level rank and its failure

Use the single positive bit

```math
R_*(x)=\left[\sum_{i\lt j}x_{ij}Q_i Q_j\ge\binom H2\right].
\qquad (15)
```

It is nondecreasing on **all** inputs. On the promise it is precisely the answer, since the designated core is the only possible residual clique of size $H$. As a two-level rank, it uses a true raw guard of name zero at one and a true guard of name $n$ at zero. The one positive bit certifies the rank-one cut everywhere. This test computes masks using rows other than the two at a given edge. These particular witnesses therefore need the restriction on summands in (9).

For a count on $k$ inputs charge $`2k^2`$ binary gates by counting prefixes. Four counts on $`v-1`$ bits per vertex suffice for (14), plus $`v(v-1)`$ edge masks and $`2v`$ final conjunctions. Equation (15) costs at most $`2n+2n^2`$ more. This is $`O(n^2)`$ positive size with shared gates and no ordinary source, using the comparison as the scalar answer on the promise.

**First failure.** Take just an $h$-clique and isolated vertices. Every degree is at most $`h-1\lt s+6d+5`$, so $`R_*=0`$. The only name is $n$, exceeding the weight on a yes. This breaks the directional requirement on the cube. The paid example is a limitation of these two plantings for a richer model. It supplies no sublinear rank for native HALF-CLIQUE on unrestricted inputs.

[The finite test](boundary.py) evaluates the positive thresholds themselves, including at the off-promise example. It uses [the same graph fixtures](fixture.py) with additional partial histories and deletions anywhere in the core.
