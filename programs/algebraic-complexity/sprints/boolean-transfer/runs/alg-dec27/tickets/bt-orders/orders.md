# One rejected graph and one fractional input for many orders

FACE · `alg-dec27/bt-orders` · [branch proof](branches.md) · [sharing odd stars](shared.md) · candidate hand argument

**Claim.** Let $n$ be even, $`N=\binom n2`$, and choose $r$ edge orders before seeing the graph. Intersect their [polynomial greedy lifts](../bt-even/forest.md) using a common boxed input $z$ and separate witnesses. If $`\log(2r)=o(n)`$, the ordinary margin tends to zero. In particular **no polynomial number of orders gives an absolute positive margin** for this system. Any fixed positive margin needs $`\exp(\Omega(n))`$ orders, equivalently $`\exp(\Omega(\sqrt N))`$ in input length.

The statement still holds after adjoining symmetric reachability with individual target flows, and even if **each order at each prefix** is granted an exact joint graph and spanning forest law with the prescribed input and forest marginals. This last condition is an additional oracle. No efficient description of it is assumed. The witnesses for different orders need not agree on which forest or odd factor they use.

Write $`D=n/\log(2r)`$. More quantitatively, for $D$ sufficiently large, the respective upper bounds on the worst ordinary margin are

```math
O((\log D)^{-1/2})\quad\text{for the polynomial lift},\qquad
O((\log D)^{-1/4})\quad\text{with the prefix oracle}.
```

Every yes row is a simple graph all of whose components have even order. Every other graph is rejected. Given the **whole list** of orders we construct a single reject $y$ and a single $z$ feasible for every order. No input bits are held out of the cube. A bound on this particular intersection gives no lower bound on the ordinary shifted nonnegative rank with unrestricted factors.

## Making a branch usable with high probability

Use the [branch](branches.md) with integer parameter $`k\ge4`$, $`d=1`$ or $`d=k`$ respectively, and $`M=2^{kd}`$. It has $`m=4M-3`$ logical edges needing prescribed completion rounds, namely $M$ spokes and $`M-1`$ fixed edges, gaps and chords each. The reservoir tree and attachment need no ordering. There are $`R=2+2dk`$ rounds with no restriction inside a round. Replace each logical edge in round $j$ by a path with

```math
L_j=8(64m^2)^{j-1}
```

edges, with a private pendant at every internal vertex. Its fixed carrier holds the input bit and fractional input, while the last leg in any particular order pays the bypass deficit. This distinction lets the input stay fixed when the last leg changes.

Allocate a fixed set of host vertices for the private vertices of a branch. Label those vertices by a uniformly random bijection. For **any** fixed total order on host edges, take two prescribed paths in strictly increasing rounds $`i\lt j`$. For one edge on the first path, take a matching of at least $`L_j/4`$ edges internal to the second path, avoiding both its original endpoints. All these edges and the one tested are vertex-disjoint. Their images have exchangeable ranks, since the private labeling can permute the disjoint pairs. In particular the tested edge has probability at most $`4/L_j`$ of following the entire second path. This proof does not require any distribution on the host order or independence between adjacent edges.

A union bound over the $L_i$ edges of the first path bounds the probability its completion comes later by $`4L_i/L_j\le1/(16m^2)`$. A further union bound over the at most $`m^2`$ pairs shows that the branch is good, meaning all its completions respect the rounds, with probability at least $`15/16`$. The comparison includes arbitrary star-first and reversed orders. Attachment edges at the common external vertex play no part in the random comparison.

## A fixed input in the intersection

Build two disjoint sides, each with a central vertex and $T$ branches, for even $`T\ge2`$. All private labelings are independent on disjoint preallocated sets. The reference graph is the union of the binary reference branches including the attachment edges. In each branch the main part is odd and connected, the attachment adds one private vertex to it, and its even reservoir is separate. Hence each side has an odd component containing the center. Pair off spare vertices with one unit edge per pair. All undesignated edges have reference and input value zero.

For a fixed side and order, the probability that fewer than half the branches are good is at most

```math
2^T(1/16)^{T/2}=2^{-T}.
```

Thus whenever $`2r\lt2^T`$ we can fix the labeling so that **each** order on **each** side has at least $`T/2`$ good branches. Good sets need not intersect between orders.

Put $`\lambda=2/T`$. On every branch set

```math
z=(1-\lambda)y+\lambda z^* ,
```

where $`z^*`$ is its active input. This fixes the same $z$ for all orders, including on the branches that are unusable in a particular order.

Now fix one order. On each side select **exactly** $`T/2`$ good branches, and take the following convex combination.

* Pick one selected branch uniformly to use its active state. It supplies a single incident bit at the center.
* Use the passive state at input $y$ for the other selected branches. Each supplies zero at the center. Each selected branch is thus active with probability $\lambda$ and has precisely the required input mean.
* For every unselected branch use the passive state at the mixture $`(1-\lambda)y+\lambda z^*`$. Its input mean is the same as on selected branches, regardless of its completion order.

The branch proof gives odd stars everywhere privately and the central star has exactly one selected edge in each outcome. All connecting edges are bridges of the positive-input graph. Consequently local forest samples combine without cycles, and their prefix restrictions can be sampled independently for the different branches **at that prefix**, then joined by the available bridges. They span the sampled graphs. Flows have only private bypass demands. An alternate simple path of length less than one cannot use an unused edge or go out through a bridge and return. Thus the local potentials also extend, using truncated distances. All lifted constraints are convex, so the combination proves feasibility. This proves the claim about a common input, with the independent witnesses chosen after fixing the order but with no change to the graph or its fractional edge values.

The entire ordinary Hamming loss is

```math
d_y(z)=2T\lambda\frac{2-1/2^k}{k}
       =\frac{8-4/2^k}{k}.
```

Both positive contributions, added spokes and missing gap mass, have been counted. There is no need to apportion one error budget per order.

## Size and rates

With $`S=2k`$ reservoir vertices, the private size of a branch is

```math
b=2M+S+2\sum_{e=1}^m (L_{j(e)}-1),
```

where $j(e)$ is its round. Thus $`\log b=O((kd)^2)`$. Take the least even $T$ with $`2^T\gt 2r`$, so $`T=O(\log(2r))`$. For $d=1$ one can take $k$ a sufficiently small positive constant times $`\sqrt{\log D}`$, rounded down. For $d=k$ use $`(\log D)^{1/4}`$ in its place. Then $`2+2Tb\le n`$ for all sufficiently large $D$, and the surplus is even. This proves the two rates. Equivalently, for any desired constant pick $k$ once to beat it. The fixed branch size then permits a linear number of branches in $n$, hence even $`\exp(c_k n)`$ orders for a sufficiently small $`c_k\gt0`$.

The common input box costs $2N$ inequalities. With free equations each extra copy of the polynomial formulation uses at most

```math
2N+8N+2nN+n^2+5\binom N2
```

inequalities for the $`p,h`$ bounds, star parity flows, incoming weights and budgets, then bypass flows and potentials. The two remaining per-edge bounds are the comparisons of $p$ to $h$ and $h$ to $z$, since parity flow already forces nonnegative $p$. The total number of inequalities and variables is $`O(rN^2)`$. If the desired margin is large enough to require exponentially many copies, this observation prices the explicit construction only. It is no statement about the minimum extension complexity of the output after arbitrary redesign.

## Additional symmetric reachability check

Also impose the [older reachability formulation](../bt-face/boundary.md#a-full-ordinary-separator-at-an-explicit-positive-margin) with symmetry and a separate flow for each ordered root and target with capacities $z$. Summing these flows gives the older aggregate budget. This independent block depends only on $z$ and can be added just once. It takes at most $`4n^2+2nN+3n(n-1)N`$ more inequalities for parity, edge differences and directed flows with joint capacity on opposite arcs per target. Symmetry uses equations.

Within one side call the odd component of $y$ the main component. The fixed edges and fan chords already connect the logical vertices at unit capacity. Removing every gap carrier leaves both pieces attached to endpoints. The spoke carriers were placed next to the reservoir, so the rest of each spoke path stays attached to the main component. Thus the main component has a unit spanning tree. Each reservoir has a unit tree. Put $`\rho=1/(TS)`$.

* For a main root use the whole main component and a uniform single vertex from all its side's reservoirs. Its row is an even mixture with marginal $\rho$ across to every reservoir vertex.
* For a reservoir root use its own whole reservoir and an even random subset of the main component with marginal $\rho$ there. For example mix the empty set with a uniform subset omitting one main vertex. Give zero elsewhere. Use exactly their own pair for the spare vertices.

These marginals are symmetric. At a carried spoke the input is $`\lambda\beta=2/(TMk)\le\rho`$, so the edge-difference inequalities hold, including for roots in the other reservoirs. Each reservoir has total spoke capacity $`M\lambda\beta=2/(Tk)\ge\rho`$ to the main component, enough per target. The unit trees route the remaining portions. Thus this control does not restore a constant margin.
