# Charging all the bits of the source row

The [marked bound](proof.md) used only three choices per address. In the same [full zero-error model](subspace.md) with arbitrary binary selectors, affine slots, a fixed decoder and $`M\ge3`$, one can count the **whole** row. Write $`b(H)`$ for the maximum matching deficit over the bipartite graphs obtained by subdividing some edges of a subgraph of the host once, as in that bound. Write $`t_l(H)`$ for the minimum number of host edges meeting all cycles shorter than $l$.

**Candidate bounds.** With $n$ source edges and $N$ host edges,

```math
N\ge \frac{2}{7}nM^3,\qquad
n\log_2 M\le C_\rho\left(\frac{N}{l}+b(H)+t_l(H)\right)
\quad (3\le l\le g\ \text{or}\ 3\le l\le \log_2 N). \qquad (1)
```

Here $l$ is integral, $g$ is the host girth and only the second inequality uses source expansion at least $`\rho\gt0`$. Taking $`l=g`$ costs no deletions. In particular $`M^3=\Omega(g)`$ already implies the desired physical bound by the first inequality. A saving even over $`ng\log_2 M`$ by an unbounded factor requires $`b(H)=\Omega_\rho(n\log_2 M)`$.

For the [typical prescribed hosts](hosts.md), with the same probability and optional conditioning, **simultaneously for all alphabets and all reductions**,

```math
n\log_2 M=O_\rho(N/\log N). \qquad (2)
```

Indeed use exactly the bounds there on $`N/l+b(H)+t_l(H)`$. This controls even a source exponent that grows with the number of letters. Alice can send the row and Bob can answer with a defective vertex. This gives a rectangle tree with at most $`2M^n(1+2n/3)`$ nodes by binary branching through legal rows and then answers. The logarithm of a lower bound imported from the source minimum is therefore $`O_\rho(N/\log N)`$ in (2). This limits the comparison using separate maps. It gives no upper bound for the host minimum.

## A count of active triples

The order $`\Omega(nM^3)`$ also follows by writing four clauses per host vertex and applying the [general clause count at c526cdd30](https://github.com/amcnamara/research-complexity/blob/c526cdd30b22cc79a0b7b541b6606d36d121f0f9/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-gadget/flags.md) for $`M\ge4`$. Here is a direct argument with an explicit constant. Use the [affine defect and odd fiber identities](subspace.md#local-calculation). An active vertex over $v$ has as its linear coefficient vector the star choosing one cell on each of the three edges at $v$. Distinct triples give distinct stars.

At a host vertex $w$ there are at most eight selector triples. Some row has to be inactive there, since always being active would require $`M^3\gt8`$ stars. Subtract an inactive selector triple. All active stars now belong to the span of the three incident linear differences. Summing the coordinates over the cells of any one incident source edge gives the value one on every such star. Thus there are at most four active triples at $w$.

Call $w$ high if it realizes at least three active triples, and low otherwise. Any three different stars there are independent, since the same sum of coordinates excludes an odd dependence. At a high vertex the incident differences are therefore a basis for this three-dimensional space, and the inactive selector triple is unique. Applying the map that sums cells separately on every source edge sends each incident difference either to zero or to the entire unaddressed star of $v$ in $`\mathbb F_2^{E(G)}`$, since it sends all three basis stars to that same vector. Call the latter edges odd at $w$.

An odd edge with two high ends joins vertices over the same $v$, since distinct vertices of the simple cubic source have different unaddressed stars. The two inactive values of the shared selector agree. Indeed one can choose a triple at $v$ outside both lists, of combined size at most eight. On every row the activation bit of a high vertex is the parity of changes from its inactive selector triple on its odd edges.

Let $T$ be the number of source vertices times $`M^3`$, and let $a,d$ count high and low vertices respectively. We have $`T\le4a+2d`$ by coverage. Also,

```math
T\le 2d + 4\cdot 3d=14d.
```

To see this, consider any source vertex and triple outside the low lists there. Take any row realizing the triple. The sum of the high activations in that fiber is one. On summing the change parities, high-to-high odd edges cancel. Thus some odd edge from high to low changed at its high end. This forces that end active by uniqueness of the inactive selector pattern, so it accounts for at most four triples. There are at most $`3d`$ such edges over all fibers. The two inequalities give $`a+d\ge 2T/7`$. Both graphs are cubic, proving the first part of (1).

## A uniform path test on many letters

This section gives a reusable form of the path argument. Use an integer $`s\ge3`$ with between $s$ and $`2s`$ available letters on each unfixed edge. The allowed rows $X$ can be a nonempty subset of that product. Use the uniform distribution on $X$ and assume

```math
\Pr[x_I=y]\le q_s^{|I|},\qquad q_s=\min(2/5,s^{-1/2})
\qquad (3)
```

for all patterns on sets $I$ of unfixed edges. We work in the nontrivial case $`N\lt nl\log_2 M`$ and $l$ sufficiently large in terms of expansion. All edges with nonconstant selectors lie in a graph of girth at least $l$. We can delete fewer than $`\rho n/24`$ source edges, including all fixed ones, and prune as in [the subspace proof](subspace.md#counting-physical-edges). As there, the pruned source has more than $`n/3`$ vertices. This order exceeds every fixed polynomial in $l$ for sufficiently large $l$. Indeed $`N\ge2^{\lfloor(l-1)/2\rfloor}`$ by cubic tree growth for $`l\le g`$, or by the other restriction on $l$. Also $`M\le N`$ by the triple bound. Thus $`n\gt N/(l\log_2 N)`$ suffices.

Put $A$ equal to the host edges with nonconstant selectors on $X$. Allow a correcting subspace $V$ as in [equation (2) of the marked proof](proof.md#a-space-of-coefficient-changes). Some cell $j$ among the available letters on the retained source edges has difference column $`D_j`$ on $A$ satisfying

```math
\min_{z\in V}|\mathrm{supp}(D_j+z)|\ge\alpha_\rho l. \qquad (4)
```

Here $`\alpha_\rho\gt0`$ is independent of $s$. We detail the changes to the [path count at 170abf95f](https://github.com/amcnamara/research-complexity/blob/170abf95fa77b2c3801b32300815177af42f5ed6/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-affine/proof.md#the-two-inputs-to-the-count).

Suppose (4) fails and take $`\alpha_\rho\lt1`$. Correct every column simultaneously using a reference row, replacing fixed selectors by repeated copies of the selected slot, as in [the marked proof](proof.md#keeping-enough-address-choices). Set unused letters to zero and freeze off-subgraph tables to a sole-defect word with defect inside. At a surviving vertex the addressed star identity and the odd active count remain in force, including the contribution of frozen cells to each slot constant. Keep the uniform law on $X$, even if off-subgraph addresses are still varying. For each retained letter the corrected support $`B_{e,j}`$ has fewer than $`\alpha_\rho l`$ edges and is a forest. The two-row avoidance test fixes a common off value of each relevant selector by (3). A switch away from it requires **every** cell in its corrected difference to be addressed. In particular there cannot be two letters for the same edge in such a difference on $A$. The selected star parity now follows by subtracting the off values for each cell, using a row avoiding that cell to see the constant part is zero.

Use the earlier stationary walk with $l$ steps. With row $x$ fixed the projected path lies entirely in the union of the $`B_{e,x_e}`$ for edges traversed by the walk. Its length is less than $`\alpha_\rho l^2`$ for distinct walk endpoints. The trivalent continuation rule is unchanged. To force the conflicting lower bound we need anchors that may depend on the addressed cells.

* At a source vertex $v$, for **each** possible tuple of letters on its retained incident edges, construct [the anchor set](https://github.com/amcnamara/research-complexity/blob/170abf95fa77b2c3801b32300815177af42f5ed6/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-affine/proof.md#finding-a-small-set-of-possible-starts) using the union of the corresponding at most three cell supports. This union has size at most $`3l`$. For an interval of $L$ times the current tuple thus gives at most $`K L^2`$ anchors per time, with $`K=2^{16}`$, and all possible tuples together give at most $`(2s)^3 K L^2`$. Use $`r=\lfloor l/40\rfloor`$. Every edge on the actual path that touches a time uses the current letter of a label at that time. Thus the current tuple anchors have the required hitting property, including the two endpoint anchors.
* In [the first count](https://github.com/amcnamara/research-complexity/blob/170abf95fa77b2c3801b32300815177af42f5ed6/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-affine/proof.md#two-counts-for-one-interval), fix the walk and allow **all** tuples to supply the two anchors. Between chosen anchors in the variable subgraph there is at most one simple path of length at most $`8r`$. A switched route with more than $`d_L=\lceil60\log_2(2L)\rceil`$ distinct source edge labels incurs probability at most $`q_s^{d_L}`$ by (3), even if some labels lie off the walk. The union bound is at most

```math
(2s)^6 K^2 L^6 q_s^{d_L}
\le 2^{38} L^6 (2/5)^{d_L-12}
\le 2^{-18} L^{-44}. \qquad (5)
```

* In the second count fix the row first and use **only the current tuple** for each time. Once the vertex at that time is known, these anchors are determined. The label list per anchor remains bounded by $`3d_L4^{d_L}`$ by the same tape proof. Keep $`b_L=\lceil200\log(2L)/(-\log\theta)\rceil`$ for the walk mixing parameter $`\theta`$. In the earlier estimate (6) use $`d_L\le61(2L)`$, $`4^{d_L}\le4(2L)^{120}`$ and the order estimate above. This gives at most $`6K L^4 d_L4^{d_L}\cdot 2(2L)^{-200}\le 2^{-18}L^{-44}`$.

The [interval and dilation argument](https://github.com/amcnamara/research-complexity/blob/170abf95fa77b2c3801b32300815177af42f5ed6/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-affine/proof.md#from-local-control-to-physical-length) now applies verbatim with $l$ steps. Some path has length at least $`a_\rho l^2`$. Choose $`\alpha_\rho=\min(1/2,a_\rho/2)`$, proving (4). The two uses of anchors are deliberately different. Taking the union over tuples in the second count would reintroduce alphabet dependence.

## Forbid one letter at a time

For the second part of (1), keep the original alphabet $`s=M`$. Start by fixing the joint selector pattern on a minimum set of edges meeting the cycles shorter than $l$, on a largest class of rows. Give them repeated copies of the selected slots. With $F$ the set of fixed addresses and $`X\subseteq[M]^n`$ the current row set, put

```math
D=(n-|F|)\log_2 M-\log_2 |X|,\qquad
\lambda_s=\log_2(s q_s)\ge(\log_2 s)/7 .
```

The inequality follows from $`(6/5)^7\gt3`$ and monotonicity of $`s^{6/7}`$, or directly for the square root branch. Initially $F$ is empty and $`D\le t_l(H)`$. Every repair of (3) that fixes a violating pattern saves at least $`\lambda_M`$ bits per address by the definition of $D$. This counts even an address forced to one value by earlier restrictions.

Start with $`V=0`$ and carry a marked space as in [the sharp argument](proof.md). Restore (3) initially. Until $`|F|\ge\rho n/24`$, take a cell as in (4) and simply **forbid** that letter at its address. Retain all rows avoiding it. This costs at most $`-\log_2(1-q_M)\lt1`$ bit of deficiency, even if nothing changes. Leave $F$ unchanged at this step. Project $V$ onto the remaining nonconstant selectors and adjoin the restricted column of this cell. It is now conserved, since the cell is never read. Alternate the repairs of (3) and [the marking repairs](proof.md#a-space-of-coefficient-changes) until both hold again. Only projection repairs for (3) put addresses in $F$.

The same rank accounting applies at the end of each round. Every failed addition loses at least $`\alpha_\rho l`$ physical edges, and the old lost dimensions and final dimension together charge at most $`b(H)`$ independent marks. A cell chosen once has its column in every later projected space and cannot satisfy (4) again. Thus there are at most $`nM`$ rounds even if a forbidden cell was already unread. The repair loops terminate since each step reduces the current dimension or adds a fixed address. At termination, both the number of rounds and the total ranks paid for marking repairs are bounded by $`b(H)+N/(\alpha_\rho l)`$ as in [equation (7)](proof.md#one-round). Nonnegativity of the final deficiency yields

```math
\lambda_M \frac{\rho n}{24}\le \lambda_M|F|
\le t_l(H)+2\left(b(H)+\frac{N}{\alpha_\rho l}\right).
```

This proves (1) in the range of the path test. If $`N\ge nl\log_2 M`$ it holds immediately, and bounded $l$ uses the first part of (1). The new steps are hand arguments. The [projection, rank and loss checks](rounds.md) apply to the same linear updates, with different deficiency accounting here.
