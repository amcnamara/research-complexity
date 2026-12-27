# Testing the graph criterion

The [equivalence](proof.md) uses maximum matching size minus binary biadjacency rank, denoted here by $b$. For a graph with $m$ edges and girth $g$, the question is whether $`bg/m`$ is bounded by a universal constant. By the [degree reduction](networks.md#consequence-for-regular-graphs) this is unchanged as a boundedness question if larger degrees are permitted. In the general rectangular case first restrict to the rows and columns of a maximum matching. That only reduces the rank, keeps the matching and can only increase the girth.

## A directed formulation

Equivalently, consider orientations of simple graphs on $s$ vertices with **undirected** girth at least $l$ and with in-degree and out-degree each at most two. Give each vertex a bit. It must equal the sum modulo two of the bits on a chosen subset of its in-neighbors, fixed before seeing the assignment. The question is whether the vector space of valid assignments always has dimension $`O(s/l)`$. This is the binary linear guessing number formulation with a maximum over those choices.

Indeed a square subcubic biadjacency with a perfect matching can be written $`I+B`$ with diagonal cleared in $B$. Interpret each off-diagonal one as an arc from the column to the row. A pair of opposite arcs would give a four-cycle. For $`g\gt4`$ we have an orientation as above, and every undirected cycle in it lifts to a cycle of at most twice its length by using diagonal edges where needed. Thus $`l\ge g/2`$. The nullity is precisely the deficit and $`s\le m`$. Bounded girth costs only a constant in the estimate.

Conversely keep just the chosen arcs and split each vertex into two matched copies, placing arcs across the two sides. This yields $`I+B`$ with at most $`3s`$ ones. Every cycle contracts to a nonempty closed trail of distinct undirected edges because there is at most one arc per undirected edge. Hence $`g\ge l`$. [Gadouleau and Riis, Theorem 3](https://arxiv.org/pdf/1010.2619#page=31) gives large linear guessing number at prescribed **directed** girth with growing degree. The girth definition is on [page 7](https://arxiv.org/pdf/1010.2619#page=7). It does not supply the two bounds needed here.

## A failed cycle count

Take a square cubic bipartite graph. Choose independently a uniform vector $x$ in the left kernel and $y$ in the right kernel of its biadjacency. Select the edges $ij$ with $`x_i y_j=1`$. Each degree is even by the two equations. Thus the nonempty components are vertex-disjoint cycles. The expected selected length is at most $`m/4`$ since each coordinate is either identically zero or balanced. If the expected cycle count were always at least $`b/4`$, girth would give $`bg\le m`$.

Here is a counterexample to that **averaging step**. On six points take all 15 pairs as one side and all 15 partitions into three pairs as the other. Join a pair to the partitions containing it. Both degrees are three. Two pairs determine at most one partition, and three pairwise disjoint pairs give just one partition, excluding cycles of length four or six. Eight-cycles occur in the enumeration below.

Both kernel dimensions are five. The exhaustive distribution of the 1,024 ordered choices is

| Number of cycles | Total selected length | Count |
| ---: | ---: | ---: |
| 0 | 0 | 73 |
| 1 | 8 | 270 |
| 1 | 12 | 420 |
| 1 | 16 | 180 |
| 2 | 16 | 45 |
| 2 | 20 | 36 |

The expected length is $`45/4`$, but the expected cycle count is $`1032/1024\lt5/4`$. This example still has $`bg/m=8/9`$. It leaves both the constant-one inequality and a bound with an unspecified constant open.

## A family on strings over four letters

Use $`R=\mathbb F_4[t]/(t^L)`$, $`L\ge2`$. For $`a\in\mathbb F_4`$ define

```math
u_a=(1,a)^{\mathsf T},\qquad v_a=(a,1),\qquad
S_a=I+t u_a v_a.
```

Use as vertices on each side the orbit of $`(1,0)^{\mathsf T}`$ in $`R^2`$ under these four maps. Join $z$ to $`S_a z`$ on the opposite side for every $a$. Each map is an involution since $`v_a u_a=0`$. Every orbit point reduces modulo $t$ to $`(1,0)^{\mathsf T}`$, so the four neighbors have distinct first coefficients of $t$ in their first entry. This proves simplicity and degree four. Regularity gives a perfect matching.

**Growing girth.** For any cycle of length $r$ the labels of consecutive edges, cyclically, are different. Form the product $W$ of its matrices in traversal order over the untruncated polynomial ring. Its determinant is one. The coefficient of $`t^r`$ in its trace is the cyclic product of the adjacent factors $`v_a u_b=a+b`$, all nonzero. Therefore $`\det(W-I)=\mathrm{tr}(W)`$ is a nonzero polynomial of degree $r$. The cycle fixes its starting vector modulo $`t^L`$. Complete a polynomial lift of this vector to a matrix with second column $`(0,1)^{\mathsf T}`$, whose determinant is a unit modulo $t$. Left multiplication by $`W-I`$ makes its first column divisible by $`t^L`$ and second column divisible by $t$. Thus $`r\ge L+1`$. Also the product of any two distinct maps is congruent to $I$ modulo $t$. Repeated squaring makes it the identity modulo $`t^L`$ after $`\lceil\log_2 L\rceil`$ squarings. Alternating two colors gives a nonbacktracking closed walk, so $`g\le 2^{1+\lceil\log_2 L\rceil}`$.

**Finite test.** I chose these maps because they generate long reduced walks but have a cancellation on linear functions. The sum of the four matrices is zero in characteristic two since $`\sum_a a=\sum_a a^2=0`$. That alone does not give the required asymptotic rank loss. The test uses the adjacency on the whole orbit, with binary entries, counting the points on just one side in $s$.

| $L$ | $s$ | $g$ | $b$ | $`bg/(4s)`$ |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 4 | 4 | 3 | 0.750000 |
| 3 | 32 | 6 | 12 | 0.562500 |
| 4 | 64 | 8 | 22 | 0.687500 |
| 5 | 1,024 | 10 | 188 | 0.458984 |
| 6 | 4,096 | 12 | 716 | 0.524414 |
| 7 | 65,536 | 14 | 8,484 | 0.453094 |

The ratio through this range shows no increasing trend. This is finite evidence only. The girth proof applies at all lengths and does not assert the observed exact formula.

## Replay

[graphs.py](graphs.py) uses bit-vector rank from [networks.py](networks.py). It enumerates the 15-bit vectors on each side of the first graph and then each pair of kernel words. For the string graphs it generates the orbit, checks the involutions, computes binary rank and tests girth by breadth-first search on the two sides with their shared index set. The last string length is slower and uses more memory. Omit `--large` to stop at length six.

```sh
python3 -B programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-dense/graphs.py --large
```
