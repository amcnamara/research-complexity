# Independent calls inside the physical disagreement

This realizes every [call in the conversion](conversion.md#calls) by constants and distinct raw wires. Write $n$ for the original port count. Use the prescribed family at a sufficiently large order with $`P'=\Theta(n\log_2^2 n)`$ ports. Every variable setting is in the reviewed disagreement $`Z`$ **at that order**, with feasibility giving a coherent row and infeasibility giving a negative in the original closure. The host and charge have not been chosen to suit a matrix. All extra linear equations below describe which fixed local affine lists to use on the host. They are not extra gates or inputs for the observer.

The tested masks have one connected direction space with linearly many disjoint short dependencies, no initial pair rule, one fixed detector value along a path, rare transversals and large projected lists after local tests. Independence of the active mask of the call is exactly independence of the corresponding physical switches. A single bit valid just on **independent** masks of this kind, in the appropriate interval, can therefore be used in the conversion. The entire template, including its auxiliary constants, can vary from call to call.

## A putative contradiction with one removable parity

Write the base requirements followed by the $m$ new rows as

```math
 F(z,a)=t,
```

where $z$ is the length-$`n`$ permission vector. For a target call omit $a$ and use $`F=(Az,H_m z)`$. For an auxiliary call take $B$ consisting of independent rows spanning the row space of $A$, and use $`F=(z+B^{\mathsf T}a,H_m z)`$ with first right side zero. Thus when $z$ is fixed there is at most one possible $a$ meeting this first requirement. Before the $H$ rows there are only $`O(n)`$ incidences and terminals. Discard empty homogeneous rows of $A$ if needed.

Use $`N=\Theta(P')`$ carriers and $N$ controls in each of two sets $I,J$. Each control has a free scalar $`y_i`$. Write $`w=\sum_I y_i`$ and $`u=\sum_J y_i`$. Each carrier uses scalar $u$. Include the scalars $z,a$ as independent parameters. For each row $j$ of $F$ include two scalars, a free $`h_j`$ and a determined $`r_j`$. Finally include one more scalar $p$.

```math
 r_j=F_j(z,a)+h_j+w t_j,\qquad
 p=\sum_i z_i+\sum_i a_i+\sum_j h_j+w+u .
```

For **each** scalar $b$ in this list of controls, carriers, data, helpers, row pairs and $p$, add two fresh independent parameters $c,e$ and use the [six positions](six.md)

```math
 (c,e,c+e,c+b,e+b,c+e+b).
```

This describes the homogeneous space. Translate the last three entries at every row-result block $`r_j`$ by $`t_j`$. The sums $u,w$ themselves need no separate block. Every closed permission requires zero. As before every open one permits both values.

* Close all six positions at each control, each $`h_j`$ and each $`r_j`$.
* For each $`z_i`$ close the first three, open entries four and five, and open the sixth by the actual permission $`x_i`$. For each $a$ position and for $p$ close the first three and open the last three.
* At a carrier open the three opposite positions of **any** transversal from [the tail construction](six.md#adversarial-transversals-and-two-fixed-signs). For the call use no fourth carrier openings. For the chain these can follow one per carrier in any order.

The full restrictions force $`w=u=h_j=0`$, all private parameters zero, $`r_j=t_j`$ and $`z_i=0`$ outside the enabled set. Thus they test exactly the desired call. In the homogeneous case, directions supported on the open positions correspond bijectively to $`z\in V_S\cap\ker H_m`$, since $a$ is unique if used and $p$ is determined. The same holds on the entire subsequent tail. The call is therefore at an actual independently open position of a **linear-length path of its sign** whenever its correctness is invoked. Subsets down to the empty opening set are independent too. No necessity premise on unrelated sets is being used.

There is no pair on either side, by the private parameters and the fact each scalar varies. Use $c,e$ at each block as information positions, plus $`c+b`$ at each free scalar block. The formula for $p$ connects all free scalar blocks in this systematic graph, including all controls. Every result uses its own $`h_j`$ and every carrier uses the controls in $J$. Within each block the first sum connects its private bits and the last coordinates attach to them. Thus there is just one Cartesian factor. Each block supports a weight-four direction, including at the genuine data positions.

The tested words open linearly many positions and miss the fixed control fraction, so at their ranks they have exponentially small uniform frequency. At every such word, even after opening the extra carrier positions, all projections of arity through $`N-1`$ and repeated single-list propagation leave both values at the original three carrier openings per block. In fact shrink $z,a,h$ to zero and the translated result blocks to zero. In any one projection set $`w=1`$ via a missing $I$ block, making all translated results zero. Choose $u$ freely via a missing $J$ block. This supports the carrier lists as in [the earlier example](six.md#support-propagation-through-linear-arity-fails-on-the-whole-tail), with fourth openings restored to zero. The $p$ block now has $`p=1+u`$, so its three open positions each keep both values too. This proves survival of the entire smaller family, including every exterior zero used here. On a terminal relaxing all six positions of one $I$ block, take $`w=1,u=0`$ via that block and the same zero data. This works on **both** signs. The [bin argument](six.md#exponential-lists-after-propagation-also-on-negatives) gives at least $`2^{\Omega(N(g/B_0)^2)}`$ projected points at some union of $g$ out of $`B_0=O(g\log P')`$ bins, for growing $g$ and $`B_0\ge g`$. No lower bound follows just from overflow.

## Sampling on the routes

Reuse the [installed local space](../l3-observation-height/installation.md#a-subspace-and-its-dual-on-the-routes) through `128979c9f3766ebd265e26e2909f9d77a3f79d3b`. The routed graph has $`R=\Theta(P')`$ representatives, edge expansion at least one, degree at most $`2^{40}`$, and $`2^{12}`$ bits per routed edge. A binary space $C$ on these edge coordinates has local equations on incident bits, dimension greater than $`3R`$, and every nonzero word touches more than $`R/2`$ representatives. Its orthogonal space consists of sums of local equation combinations. Write $`\rho_v`$ for restriction to incidence bits at representative $v$.

Take information coordinates $D$ for $C$, including the independent receiver units used below. Indeed a set independent modulo $`C^\perp`$ gives independent coordinate functionals on $C$ and extends to such a basis. Write $E$ for the inverse of projection from $C$ to $D$. Use disjoint ordered subsets of $D$ for $n$ input coordinates and $`n+4g`$ output coordinates. By $`E_{\rm in}`$ and $`E_{\rm out}`$ mean extension from these coordinates with zero on the other information positions.

Draw independent binary matrices $`M_v`$ with independent fair entries, one square matrix on the incident coordinates at each representative. Define

```math
 H=\sum_v (\rho_v E_{\rm out})^{\mathsf T} M_v (\rho_v E_{\rm in}) .
```

For nonzero vectors $x,y$, the two codewords from $x$ and $y$ have intersecting sets of touched representatives. At such a representative their restrictions are nonzero. At least one independent matrix entry has coefficient one in $`y^{\mathsf T}Hx`$. Thus every such scalar is fair. For fixed nonzero $y$, the parity cancellation argument in [the conversion](conversion.md#calls) proves exact uniformity of the row combination $`y^{\mathsf T}H`$. The same draw supplies all prefixes.

Only local constraints are needed. For $`X=E_{\rm in} z`$ enforce the equations of $C$ and its prescribed information values. At each representative take the local output $`M_v\rho_v X`$. Sum the two endpoint contributions on each edge to obtain a word $b$. At the information positions introduce a free word $f$ and impose

```math
 b+\iota_D f\in C^\perp ,
```

where $`\iota_D`$ extends by zero. Equating to a sum of local row combinations implements this membership. Pairing against $E$ of every information word shows $`f=E^{\mathsf T}b`$ uniquely, so the desired output positions are exactly $Hz$. This incurs no dense routing and requires no additional computation by the proposed decision bit. Take new physical labels for all uses, independent of the base copy.

## Placement and charge of the substitution

Here are details ensuring the terminal and information positions line up. On the **representative graph**, retain one independent receiver unit per marked receiver as in the [parent placement](../l3-dependent-switches/routing.md#equal-numbers-of-marks-per-part) at `ffaa5b465627671d3302e976da40e021897242e5`. There are $`\Omega(R)`$ such marks since at most $`2^{52}`$ incident bits occur at a representative. Consecutive marks of a depth-first traversal of a spanning tree can be used for six-position blocks, or for pairs of these blocks. Start with control sets, then carriers, then data and row pairs, with the $p$ block last. Each position is assigned a distinct retained unit. Reserve a fixed positive fraction for each needed type, with $N$ a sufficiently small fixed multiple of $R$ rounded down. Leave unused marks for output positions beyond $m$ if necessary.

Realize the sparse part of $F$ by a simple graph of size $`O(n)`$ and degree at most three. Split sums and copy uses by binary trees with terminals at the input and output, inserting equality vertices to remove parallel edges. Include a separate terminal for each $z,a$ and each sparse output, even for an unused or zero value. Use the [second placement proof](../l3-review-band/placement.md#second-check-without-the-minor-theorem) through `eaf79faedb8adf3edb909bf08cb5a9e0538ff0e5` on the representative graph. For clarity, collapsing parallel edges leaves fixed positive expansion at least $`2^{-40}`$. With maximum degree $`\Delta\le2^{40}`$, use the Laplacian walk $`I-L/(2\Delta)`$ in that proof. The energy estimate has factor $`2\Delta`$ in place of six, hence still gives mixing in $`O(\log R)`$ steps. The collision count uses the **guest** degree three. The same conditional-walk argument therefore places this guest with distinct vertices, no nonincident walk at a vertex, and at most three paths through any used edge when $`n\le cR/\log^2 R`$ for sufficiently small fixed $c$. This is why the larger order suffices. At a vertex away from guest sites, paths meeting there must also be pairwise incident as guest edges.

Match each type of sparse terminal to **some** distinct group starts of that type, then name the associated blocks according to the routed terminals. This is single-commodity routing per type because block names need not be specified in advance. More precisely, add a source with unit arcs to the terminals and a sink with unit arcs from eligible starts. Use both orientations of every representative edge with capacity one. For any side $U$ containing the source, counting only its representatives, the demand in $U$ minus the available starts there is at most $`\min(|U|,R-|U|)`$. This uses distinct sites in each list and total availability at least demand. Expansion covers this deficit. Integral augmenting paths therefore route all demands. Cancel opposed uses and cycles. This uses one channel per edge per type. At a group start the selected independent unit for the $z$ block also serves as the corresponding information coordinate in the **separate** sampler copy. For each new output use the first unit of its own row pair, so it needs no further matching. The other sparse terminals have their own block starts. These choices precede the matrix draws.

Transmit the running parities $w,u,p$ and the scalar values and private bits within blocks along the traversal. At most $`2^{40}+1`$ visits occur per representative. The sum for $p$ is accumulated as its summands are generated. All formulas for $r$ use homogeneous extra contributions, with the fixed coefficients $`t_j`$ multiplying $w$. The affine shift of the last three positions of a result block is a **base** right side. Per representative fewer than $`2^{52}+1`$ positions occur in any one incidence vector. Local matrix equations require one variable or equation index per row or column, not per coefficient. A constant number of such vectors and of traversal registers per visit, base variables, sparse terminals and copy equations fit below $`2^{70}`$ indices of each kind. Each representative edge requires fewer than $`2^{24}`$ bit channels, allowing the constant number of $`2^{12}`$-bit vectors, traversal, sparse and matching routes. The [base routing](../l3-observation-height/installation.md#obtaining-uniform-local-capacity-without-changing-the-host) has at most $`2^{40}+1`$ representative routes through a socket. Even allowing a hundred local indices per channel visit, disjoint banks of $`2^{90}`$ labels per role suffice in the fixed $`2^{32784}`$ alphabet.

Use the [private copying and equation trees](../l3-observation-height/installation.md#on-the-actual-tuple-vertices), on the existing socket cycles and split link trees. Insert each displayed position as an extra contribution to its marked base receiver. Keep the one physical permission at its own leaf, and use equality and parity on the other indicated trees. Zero is used for dummy incidences. As in the [dependent realization](../l3-dependent-switches/connected.md#realization-with-dependent-directions), independence modulo the base free space gives precisely the claimed affine projection. No auxiliary choice changes a permission port. Feasibility gives a row. Inconsistency of the affine subsystem gives a sum with zero edge coefficients and odd total right side. Slopes thus agree across edges, and the differences between the right sides and the given singleton charge have even sum. Realize those differences by edge offsets on a spanning tree for the common covering tables.

Zeroing all extra contributions leaves the base regional solvability argument intact for every right side. Use the [one rigid core-edge translation](../l3-dependent-switches/connected.md#inside-the-actual-disagreement-set) at the parent revision. This gives $`F_+=1,F_-=0`$ on every mask. The translation preserves the charge, both closures and all opening differences. The detector sees the same fixed nonpermission data along a path. Each variable permission changes **one** raw port. Therefore a test on the required window of physical weights can be used by mere wire substitution, with a fixed weight offset per call. The sign of an input to an auxiliary call is handled by gate dualization in the conversion. No physical input complement has been supplied for free.
