# Coupling opposite rules without choosing the edge values

**WINDOW · circuit · candidate.** Use the [fixed ordered split comparison](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md#one-fixed-comparison) throughout. Preserve the graph at each sufficiently large order $v$, all labels, split trees, request order, matching and the first-core singleton. Write $`P=16v`$, $`\ell=\log_2P`$, $`L=\log_2\ell`$. Accept the full upward closure $U$ of coherent rows. Reject the full downward closure $V$ of common two-entry parity columns to the extent specified below. Count binary AND, OR and unary NOT once per physical gate including input complements. Depth, fan-out, constants, inputs and wires are free. The circuits are nonuniform, deterministic and exact on their stated promises. No input describing a partition, a polarity or a separator is provided.

## What is achieved

Consider bounded-degree binary edge systems with $`O(P)`$ sites and coordinates, allowing parallel edges. At each vertex $v$ of degree $d$ let $A$ be the local affine hull of the enabled strings, with direction space $D$ and dimension $j$. Each string membership has a positive test. In the physical system these are bounded truth tables. We can also use positive preprocessing, charging it separately. Reject an empty hull unconditionally. For nonempty hulls put
```math
 e^+=(d-1-j)_+,\qquad e^-=(j-1)_+,\qquad m=\sum_v\min(e^+_v,e^-_v).
```
Only $`j=2`$ contributes to $m$ in four coordinates. The local signs may differ even along a single edge.

Fix **any** partition into pieces, and nonnegative integer allowances $`b_i`$, in the wiring. The pieces can be disconnected. Regard the cut edges of each piece as distinct terminal coordinates on its side. A polarity will be chosen *on the input* for each piece. In a piece make one node per internal edge and one per terminal, plus a ground node. For sign $+$ use all unit and pair vectors in the local spaces $D$ as links. A unit links its coordinate to ground and a pair joins its coordinates. For sign $-$ do the same with $`D^\perp`$. For each sign put
```math
 t_i^\pm=\#\{\text{ungrounded components containing a terminal or incident to a site with }e^\pm\gt0\},\qquad
 c_i^\pm=\sum_{v\in i} e_v^\pm+t_i^\pm .
```
The circuit decides existence of a common assignment in the local affine hulls whenever
```math
                  \min(c_i^+,c_i^-)\le b_i\quad\text{for each piece }i.                 \qquad (1)
```
It accepts all feasible inputs even when (1) fails. The raw gate count including the global combination is $`O(P^3)`$ plus the positive preprocessing, with at most
```math
           \left\lceil\log_2\left(1+2\sum_i(b_i+1)\right)\right\rceil
```
NOTs. Allowances may always be truncated to the maximum possible costs. The number of distinct crossing edges does **not** appear here. A shared selector recovers both choices and both signed interfaces without learning an equation at every high-dimensional site or a line at every low-dimensional site.

For the physical system feasibility is necessary on $U$ and impossible on $V$ by [affine cancellation](https://github.com/amcnamara/research-complexity/blob/e19221cea2f5b9a84a12e56f9555f32cd008740c/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md#what-the-raw-ports-certify). With $`\sum_i(b_i+1)=O(P/w)`$, $`1\le w\le\ell`$, use the single residual bit $G$ in $`F_-\lor(F_+\land G)`$. This accepts all $U$, rejects all $`V\setminus Z`$ for $`Z=\{(F_-,F_+)=(0,1)\}`$, and rejects all residual negatives satisfying (1). Empty lists are also covered. The total cost is $`O(P^{7/2})`$ gates and $`\ell-\log_2 w+O(1)`$ NOTs, including the reviewed pair. This reaches the midpoint at $`w=\Theta(\sqrt{\ell})`$ and the upper endpoint at $`w=\Theta(\ell)`$ on this class, with $`o(P^8/L)`$ size. The condition (1) is stronger than just bounding $m$.

## Two local counts with one selector

Extend [the earlier count and positive component tests](https://github.com/amcnamara/research-complexity/blob/19bde25d69ca3e17ee773ff0bf6461c13b6c589d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-hidden-slopes/deficit.md#certify-all-components-that-can-be-set-aside) separately in each piece. Use the ordinary input for $+$ and work temporarily on absent strings for $-$. The latter gives increasing membership in $`D^\perp`$ by requiring all enabled strings to agree under the functional. Legality with a specified common value is also increasing in these temporary variables. Both calculations have increasing membership for their chosen local subspaces $S$. Test $`h_{v,B}=[\{x:\sum_{j\in B}x_j=0\}\subseteq S_v]`$ for nonempty sets of incident coordinates $B$.

With reachability denoted by $`\sim`$, start every nonground node at one and repeat
```math
 s'_a=[a\sim\mathrm{ground}]\ \lor\space
 \left([a\text{ is internal}]\land
 \bigwedge_{v\ni a}\bigvee_{B\ni a}
       \left(h_{v,B}\land\bigwedge_{j\in B}s_j\right)\right).
```
The sequence is decreasing and stabilizes in linearly many rounds. Off ground, every nonexceptional incidence has the unique true hyperplane choice with this coordinate in its support. The full space would ground the coordinate. The choice propagates loss along the entire component, since every pair in the support is a link, and no other link is possible there. Exceptions (positive local excess) have no such choice. Thus a component survives exactly if it is grounded or touches neither a terminal nor an exception. Order the coordinates and mark $a$ if $`s_a=1`$ or a smaller coordinate is connected to it. The unmarked nodes are exactly one representative per counted component.

Add these positive marks to the unary cuts of $`\min(d-1,\dim S_v)`$. Relative to the known maximum, the deficiency is $`c_i^\pm`$. Hence the ranks
```math
         R_i^\pm=\max(0,b_i+1-c_i^\pm)
```
are increasing in the respective input conventions. In the actual positive network use $`R_i^+`$ and $`b_i+1-R_i^-`$. The latter cuts are the reversed complementary cuts by De Morgan duality. Add all ranks and the reviewed pair's bin index when needed. Use the [binary selector](https://github.com/amcnamara/research-complexity/blob/1f42985a23d9f3b842688c7f2759ab1c7040c197/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md) once. Recover the exact indices down a tree of sums. Given parent index $h$, child cuts at $a,b$ with $`a+b=h`$ hold simultaneously only at the true child values. OR the qualifying conjunctions into the child flags. Each flag has a complement by OR of alternatives.

At $`R_i^\pm\gt0`$ the underlying count is exact. Omitting a unary bit and testing against the count gives the opposite bit. Thus all exception indicators, dimensions at exceptions and representatives have both signs. Recover the exceptional spaces by enumerating subspaces of their known dimension and requiring inclusion. At an exceptional primal site recover the whole affine hull by the analogous test over affine spaces. At a dual site every legal slope has just one contribution, recoverable from the two legality tests. For each node exactly one of survival and connectivity to a particular unmarked representative holds. Each alternative therefore has both signs. At a terminal or exceptional incidence survival means connection to ground.

## The primal interface

Let $y$ list the boundary bits of the piece. Add arbitrary points of the local hulls in the global coordinates of the piece, then add $y$ on the terminals. The sum must be zero for a solution. It suffices that it lie in the span of the short vectors, since each can be added at its originating vertex. This span imposes precisely even parity on every ungrounded component, by pairing ones along paths and sending the remaining ones to ground.

At nonexceptional sites the local space of directions is full or a hyperplane and all its directions are generated by short vectors. Hence its contribution on each ungrounded component is fixed. For components touching neither exception nor terminal test this parity by [the local nonreachability recurrence](https://github.com/amcnamara/research-complexity/blob/19bde25d69ca3e17ee773ff0bf6461c13b6c589d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-hidden-slopes/deficit.md#check-the-components-set-aside). The recurrence uses only internal nodes at all starts requiring it. At every start take the OR of reachability to ground, reachability to a representative, and the even parity answer there. AND all these tests into one **positive** condition. This calculation need not provide its complement.

For each remaining representative impose one equation. The sum of the $y$ bits in its component plus the contributions of all exceptional points there must equal the sum of the fixed contributions. Signed component membership allows both parities of each fixed contribution to be tested by enumerating the local points. Only one is possible. Use the same unknown point at a site in **all** its equations, with membership enforced by the decoded affine equations. The resulting matrix and right sides have both signs. When the positive condition holds this describes the exact boundary relation by existential equations.

## The dual interface

For $`z\in D_v^\perp`$ let $`p_v(z)=z\cdot a`$ for any local point $a$. This is well defined and linear. A dual equation on boundary bits arises from agreeing slopes internally, and terminal slopes $`\lambda`$, with right side the sum of the contributions. **All** such equations characterize feasibility of $y$. Indeed the sum of local points plus the terminal vector must lie in the sum of the embedded direction spaces. Separation from that sum gives precisely a functional annihilating every direction space and violating such an equation.

Label each short link by its contribution. Use the [two-sheet path construction](https://github.com/amcnamara/research-complexity/blob/19bde25d69ca3e17ee773ff0bf6461c13b6c589d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-hidden-slopes/dual.md#give-each-short-generator-its-contribution) in the temporary convention. An odd closed walk yields a contradiction at zero terminal slope. Its absence is a positive condition in physical variables after dualization. Assume there is no such walk. Every connected pair now has a unique path sum. At each exceptional incidence and terminal let $`p_a`$ be the path sum to ground if connected there, and to its representative otherwise. The two path values are complementary possibilities, with signed terminal identification as above.

Take variables $z$ for exceptional incidences with their contribution bits, and variables $`\lambda`$ at every terminal. Form the homogeneous system $`D_* u=0`$ in this combined vector $u$. Require the local slope and contribution pairs to be in the decoded graphs of $`p_v`$. For each counted component impose even total on the exceptional incidences and terminal variables in it, counting both when they coincide. Define the linear functional
```math
       a\cdot u=\sum_{\mathrm{exceptions}\ v}p_v(z_v)
                 +\sum_{\mathrm{exceptional\ incidences}\ i} p_i z_i
                 +\sum_{\mathrm{terminals}\ i}p_i\lambda_i .
```
Every solution gives a dual equation $`\lambda\cdot y=a\cdot u`$. Add short vectors along the paths from each chosen occurrence to its terminal representative or ground. This leaves exactly the prescribed boundary and agreement internally. Conversely retain the exceptional part and terminal slopes of any agreeing equation. Every other slope is generated by short vectors. Thus the displayed component conditions hold. The original correction and the path correction have equal boundary on all physical coordinates. Their difference has even degree also at ground and decomposes into closed walks of total contribution zero. This proves equality of the two systems of equations, including the right sides.

Let $E$ insert $y$ in the terminal entries of $u$ and zeros elsewhere. The universal condition just proved is equivalent to **one existential linear system**
```math
                  D_*^{\mathsf T}\mu=a+Ey.                          \qquad (2)
```
This is the row-space description of the annihilator of the kernel. It imposes no promise about $y$. The signed coefficients are obtained by dualizing the temporary positive network after the cuts. Dualizing a complementary pair returns both signs in reverse order. Feed complemented exact index flags at this step. If an odd walk exists the positive condition already rejects, so ambiguity in unused coefficients is harmless.

## Join and price

Select the primal system when its index is active and otherwise the dual system if active. All choices have both signs from the indices. If any piece has neither index active take the default one, with empty lists still rejected. Gate the positive conditions of the selected pieces by the same flags. Use the **same unknown bit** at the two ends of every cut edge. Combine the selected equations including (2) in one system of linear size with fixed padding. Inactive equations are zero. Solve with two rails using $`O(P^3)`$ binary gates, including pivot selection and broadcasting. A selected positive condition may reject irrespective of this answer. Otherwise the system is feasible exactly when the original instance is.

With $n_i$ the piece size including terminals, the closures, component iterations, signed tables, parity tests, ranks and omissions cost $`O(\sum n_i^3)=O(P^3)`$. All ranks have total range $`O(P)`$. Combining and decoding two tables of lengths $a,b$ costs $`O((a+1)(b+1))`$, and over a binary tree the products of lengths charge each pair of unary slots only at their first join. The additional routing is at most quadratic. A padded selector for $R$ total possibilities has $`4(2^{\lceil\log_2 R\rceil}-1)`$ gates including its NOTs. Independent selectors could pay two logarithms per piece plus the pair budget. Independent copies per total rank would multiply the cubic estimate by $R$. The implementation above stores each table once in gates and wires, recovers every index from the same selector, and includes the shared solve, output and two final gates. Including the reviewed pair adds $`O(P^{7/2})`$ gates and $`O(P/\ell)`$ rank values.

## A linear cut on the actual host

Use the [completed graph](https://github.com/amcnamara/research-complexity/blob/541af4c54e9304889177e286acea3a6a7deac39b/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#complete-to-the-prescribed-order-and-fix-the-charge). Take the core as one piece and the guest including the filler as the other. At every core vertex impose parity of all four edges, with the given singleton demand. At every vertex of the connected main guest graph use the line of zero and all ones. Keep all filler sites at zero. The number of requests from that guest component is even by the degree sum. Thus its single common bit, even when one, cannot supply odd total to the core. This affine failure belongs to $V$ by the [offset proof](https://github.com/amcnamara/research-complexity/blob/19bde25d69ca3e17ee773ff0bf6461c13b6c589d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-hidden-slopes/detector.md#the-comparison-and-the-words). The defect can be put outside each tested region by using zero requests and solving on the core tree. A response at the demand site would give an assignment. Hence the word lies in $Z$.

Both old pure sums are linear. All core incidences are in one primal component. The main guest incidences are in one dual component, and all filler incidences are grounded in the dual. Each chosen sign has cost one, with a linear number of actual crossing edges in one connected computation. There can also be $`O(P/w)`$ arbitrary changes of nonempty lists at unknown positions in the two pieces, provided failure is retained for the rejection claim. Each change alters a bounded number of links, components counted at their endpoints and local contributions. A change of ground connectivity can separate only a bounded number of components by deletion of boundedly many links. The cost remains $`O(1+P/w)`$. This illustrates why an estimate in the number of actual crossing edges would be insufficient.
