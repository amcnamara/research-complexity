# What a large-mass substitution must retain

This is a converse for the two uses of the host in [the routing construction](routing.md). It also covers arbitrary nonlinear monotone functions of disjoint groups of vertices, with a demand qualification stated below. It uses the **same law** as [the star proof](stars.md), not a new choice after seeing a circuit.

Take a $d$-regular member of that family in which every vertex set with both sides of size at least two has more than $d$ boundary edges. Here $`P=2^dv`$ and $`m=dv/2`$. Write $`O_*(\cdot)`$ for constants depending only on $d$ and expansion. Use base-two logarithms in this note.

A substitution partitions the original vertices into groups $`W_u`$, possibly empty, one per host vertex. Each entire output table at $u$ is an arbitrary monotone function of the input tables in $`W_u`$. Let $`Y(x)`$ be the set of **global host address vectors** whose rows are contained in the image of raw source row $x$. Assume the following.

* A fraction at least $`q\gt0`$ of the $`2^m`$ source rows have nonempty $`Y(x)`$.
* On a family of supports of mass at least $`p\gt0`$, the image of every corresponding column contains no host row, for **all** odd demands. This weaker image condition follows if the image is a legal negative.

For a substitution equivariant under translations of addresses one can instead take $p$ equal to the **actual mass of columns with no host row in the image**. In fact translating the edge addresses acts transitively on odd demands of any spanning connected support by incidence. For [the incidence maps](routing.md) equivariance follows because for any source shift $x$ there exists a host shift $y$ with $`By=Ax`$. The substitution on any word shifted by $x$ is its original output shifted by $y$. In general the all-demands hypothesis in this note cannot simply be omitted.

Put $`t=\log(1/p)+\log(1/q)`$. Then one of the following holds.

1. A single group contains all but at most $`1+O_*(t)`$ vertices.
2. All but $`O_*(t)`$ source vertices are singleton groups. Every source row has $`|Y(x)|\le 2^{O_*(t)}`$. Every fixed host row belongs to $`Y(x)`$ for at most $`2^{O_*(t)}`$ different $x$.

The bounds are simultaneous over the actual rows, including exceptionally chosen first rows. No linearity of the local tables is used.

## A high-mass mask family has nearly full rank

Let $M$ be the span of the support indicators in the family and $`b=m-\dim M`$. Then $`b=O_*(\log(1/p))`$. To see this, row-reduce its defining equations and choose $b$ pivot edges. Orient each to one endpoint. Greedily keep a subset of endpoints at pairwise distance greater than $`2R`$, keeping one associated pivot at each. This selects at least $`b/(dB_{2R})`$ pivots with independent selection events, in the notation of the star proof.

Generate the uniform nonempty retained set at each such endpoint by the following mixture when it is selected. With probability $`2/(2^d-1)`$, retain all its edges except that the distinguished pivot has an independent fair bit. Otherwise choose uniformly among the remaining nonempty patterns. This is the same distribution. Reveal all choices except the reserved fair bits. For any one such reserved bit the other endpoint cannot be selected, and the bit affects only its pivot. The defining equations allow at most one setting of **all** the reserved bits. Each chosen pivot has probability at least $`\eta=2^{-B_R}\,2/(2^d-1)`$ to be reserved, independently. Averaging over their number gives

```math
p\ \le\ \Pr[D\in M]\ \le\ (1-\eta/2)^{b/(dB_{2R})}.
```

## What a live host tuple must determine

Write $`C_u=\delta(W_u)`$ for the crossing edges of a group. Its signature on $x$ is the vector of parities $`\sum_{e\in C_u}D_e x_e`$ for masks $D$ of the family. Its rank is $`k_u=\dim(M|_{C_u})`$.

A host tuple at $u$ that occurs in a contained host row determines the entire signature at $u$. Indeed take any two source rows $`x,x'`$ whose local images contain that tuple, with a contained host row using it on $x$. Use the source tuples of $`x'`$ on $`W_u`$ and of $x$ elsewhere. The resulting word still maps to a word containing the host row by locality. If the signatures differ for $D$, set the demands to the selected local parities on that spliced word. The total is odd, since the only uncancelled contributions are precisely the differences on $`C_u`$. The spliced word is below this column, contradicting the image hypothesis. This argument allows different witnesses on different positive rows.

Consequently only $`2^d`$ distinct signatures per group can occur among rows with nonempty $`Y(x)`$. For uniform $x$ the signature is uniform on $`2^{k_u}`$ values. The corresponding membership tests $`f_u`$ for the allowed sets depend only on $`x|_{C_u}`$, so each independent bit enters at most two tests. We obtain

```math
q^2\ \le\ \left(\mathbb E\prod_u f_u\right)^2
\ \le\ \prod_u\mathbb E f_u^2
\ \le\ 2^{-\sum_u(k_u-d)_+}.
```

For the middle inequality integrate out one bit at a time. At most two factors involve it, and Cauchy–Schwarz replaces each by its conditional root mean square. A lone factor can be paired with the constant one. Iterating leaves the displayed product of norms.

Also $`|C_u|-k_u`$ is the dimension of the part of $`M^\perp`$ supported entirely on $`C_u`$. Pick $b$ coordinates on which restriction is injective on $`M^\perp`$. Each of these coordinates belongs to at most two cuts. Hence $`\sum_u(|C_u|-k_u)\le 2b`$ and

```math
\sum_u (|C_u|-d)_+\ \le\ 2b+2\log(1/q).
```

If a group has more than half the vertices, its complement has size $`O_*(t)`$ by expansion and this inequality whenever that complement has at least two vertices. When it has one vertex, the cut has size exactly $d$ and need not pay any excess. If no group is larger than half, every nonsingleton nonempty group has at least $`d+1`$ boundary edges, and thus length at most $`(d+1)(|C_u|-d)/\alpha`$ by expansion. At most $`O_*(t)`$ vertices can be in these groups.

Among singleton groups all but at most $`2b`$ have full rank $d$. At full rank a live host tuple determines the exact source star. When $`q=1`$, all $`2^d`$ source stars must occur and each gets just one live tuple. For general $q$, include among the exceptions every full-rank group missing even one signature on the live rows. The product bound above, using the improved probability $`1-2^{-d}`$ at these groups, shows that there are at most $`2\log(1/q)/[-\log(1-2^{-d})]`$ of them. Thus outside $`O_*(t)`$ vertices, every source star on a successful row fixes one host tuple and conversely. A host labeling is determined by its vertex tuples. This proves both counting bounds in case 2.

## Consequences for the cost of a comparison

**A large group already carries the test.** If one group has all but $`1+O_*(t)`$ source vertices, only $`2+O_*(t)`$ output vertices can have nonconstant tables. List all subsets of the at most $`2^d(2+O_*(t))`$ variable output positions which, together with the fixed ports, contain a host row. OR over these subsets of the AND of their bits. This uses $`2^{O_*(1+t)}`$ gates after the substitution. It rejects the whole claimed family and accepts at least fraction $q$ of rows. A collection of at most $`\lceil(m+1)/q\rceil`$ input translations suffices to cover all rows, by the expected number of missed rows under independent translations. Each translated copy still rejects all the demands on the same supports. Pay the full substitution in each copy and the binary ORs. Thus the host separator can be dispensed with at polynomial overhead when $`p,q`$ are inverse-polynomial in $N$. The cost of computing the large group's table remains essential.

**Two small-group uses cannot fit.** Suppose a first substitution accepts all rows in the sense of the image condition, and a second, possibly chosen after saving an arbitrary first row, sends at least a fraction $q$ of rows to images containing some host row **also contained in that saved image**. This is what makes clamping to the saved word work. Suppose their support masses are $`p_1,p_2`$. If neither has a group larger than half, then

```math
q\,2^m\ \le\ 2^{O_*(\log(1/p_1)+\log(1/p_2)+\log(1/q))}.
```

Indeed the saved image contains at most the first counting bound's number of host rows. For each of them apply the second counting bound to the other substitution. Its fraction of live rows is at least $q$. This remains valid for nonlinear substitutions and a nonuniform choice of the first row. In particular for some $`c_*\gt0`$,

```math
p_1p_2q\le 2^{-c_*m}.
```

If $r$ second substitutions cover all rows under one saved word, one covers at least $`1/r`$. When a common support family is claimed on the second side, this gives $`\min(p_1,p_2)\le\sqrt{r}\,2^{-c_*m/2}`$. For [the incidence construction](routing.md) use $`q=2^{-h}`$ for the single clamped copy. Thus constant-power mass and an affordable rank loss in that construction, with both largest groups at most half, force $`\log N=\Omega_*(v)`$ for fixed powers. This limitation concerns obtaining mass by **either branch** of that construction. A producer known in advance to take a particular branch need not supply both placements.

## Hosts meeting the graph conditions

Start with a simple cubic Hamiltonian expander on $n$ vertices of expansion $`\beta\gt0`$. Such starting graphs exist for large even orders by the cycle plus matching estimate in [GLOBAL](../l2-global/span.md) at `467830140a56f863779f8974894887f7a23b3aee`. Replace each vertex by two independent twins and each base edge by all four cross edges. This gives a simple six-regular graph with $`v=2n`$, $`m=3v`$ and $`P=64v`$. Removing one vertex preserves connectivity by following the base cycle through surviving representatives.

For a set of at most half the new vertices let $a$ count full twin pairs and $b'$ split pairs. Each base edge incident to a split pair gives two crossing edges. These contribute at least $`3b'`$. Every base edge leaving the $a$ full pairs contributes at least two crossing edges, giving another lower bound $`2\beta a`$. Taking the maximum gives constant expansion. With no split pairs a nontrivial cut has at least eight edges because a Hamiltonian cycle crosses at least twice. With at least two split pairs, already two of them touch at least five distinct base edges, giving at least ten crossing edges. With one split pair, its incident edges contribute six. If both sides have size at least two there must also be a full pair and an empty pair. The base cycle minus the split vertex connects them, giving another crossing edge. Thus every cut except a singleton side has more than six edges.

These examples are used for a lower bound on a specified method. The positive routing examples need not be these graphs. A failure of these substitutions on the star law leaves open arbitrary preprocessing, joint functions of overlapping groups, and test constructions independent of a clamped host copy.
