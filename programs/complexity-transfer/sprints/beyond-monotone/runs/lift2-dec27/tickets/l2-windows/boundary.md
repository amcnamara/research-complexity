# Hamming windows from local boundary dimensions

**SUPPORT · circuit · hand proof.** A common exponent works even in the middle of the cube when the columns can be grouped as below. Both rank and nullity of the full matrix can be linear. The small parameters are the **rank or corank of the interaction of the groups** and the number of vectors on one boundary. I give the dependence on these parameters, a limit on the masking step and the gap for arbitrary columns. The distinct [lower bound for simultaneous responses](omissions.md) is compatible with this upper bound.

## Statement

There are $n$ input bits, one per column of a binary matrix, and a target $`\tau`$. The predicate asks whether the enabled columns span $`\tau`$. Work nonuniformly, with arbitrary depth, counting each physical binary AND or OR once, free constants, wires and fan-out. Require agreement only on weights $`a,\ldots,a+g`$ with $`0\le a\le a+g\le n`$. Put $`d=g+1`$. The construction uses no NOTs. Discard constant predicates at the outset.

Partition the columns into nonempty groups. In the ambient vector space let $`V_i`$ be the span of group $i$. Choose any boundary space satisfying

```math
V_i\cap\left(\langle\tau\rangle+\sum_{j\ne i} V_j\right)
\ \subseteq\ D_i\ \subseteq\ V_i .
```

Write $`b_i=\dim D_i`$, $`b=\max_i b_i`$, $`B=\sum_i b_i\le n`$, $`L=\sum_i 2^{b_i}`$ and $`R=\dim\sum_i D_i`$. For the enabled set $X$ define

```math
U_i=\langle A_{X_i}\rangle\cap D_i,\qquad
\delta_i=|X_i|-\dim U_i ,
```

where $`X_i`$ is the part of $X$ in group $i$ and $`A_{X_i}`$ is its list of columns. Charge $T$ gates for local monotone circuits giving all membership bits of all $`U_i`$ in $`D_i`$ and all threshold bits of each $`\delta_i`$. Put

```math
r=\min\{R,\ B-R+1,\ a+g,\ n-a\},\qquad
J=\left\lceil e(r+1)2^b\log(2L)\right\rceil .
```

Here and below the logarithm in sampling bounds is natural. The cost on this window is at most

```math
T+(n+L)^{O(1)}
\sum_{j=0}^{\min(g,J)}\binom{J}{j}. \qquad (1)
```

The exponent outside the sum is absolute. In particular, for classes with a common polynomial bound on $T$, if $`2^b(r+1)=n^{o(1)}`$ uniformly, then for **every** fixed $d$ the cost is at most $`C_d n^c`$ with **one** exponent $c$. The constants may depend on the class bounds. Indeed $`L\le n2^b`$, and for each fixed $d$ the sum is eventually at most $n$, absorbing the remaining orders in $`C_d`$. More generally for $`b=O(\log n)`$ and $`2^b(r+1)\le n^{\alpha+o(1)}`$ the exponent is at most $`O(1)+(\alpha+o(1))(d-1)`$ at each fixed $d$.

## The rank count

Let $`\mathcal D=\bigoplus_i D_i`$ be the external direct sum. The map $`M:\mathcal D\to\sum_i D_i`$ adds the components in the ambient space. The predicate is precisely

```math
(\bigoplus_i U_i)\cap(t+K)\ne\varnothing,\qquad
K=\ker M,\quad Mt=\tau . \qquad (2)
```

In any solution, the contribution of group $i$ belongs to its boundary by the defining inclusion. Conversely, each such local contribution can be made using its own enabled columns. A solution exists with all columns enabled, ensuring that $t$ exists. In this description only the affine condition couples the groups.

Write $`\rho=\sum_i\dim U_i`$ and $`\delta=\sum_i\delta_i`$. They are increasing and satisfy $`\rho+\delta=|X|`$. Indeed, for the quotient $`\pi_i`$ by $`D_i`$,

```math
\delta_i=
\bigl(|X_i|-\mathrm{rk} A_{X_i}\bigr)
+\mathrm{rk}(\pi_i A_{X_i}). \qquad (3)
```

This uses **one column per bit**. Both terms increase weakly when one column is supplied. Reusing an input at many gates costs no new labels. If one bit supplies two independent directions on a boundary, the residual count can decrease. Formula (3) establishes monotonicity, and $T$ accounts for actually computing the local thresholds. We give explicit examples below.

The following argument works for any fixed nonempty affine set of codimension $R$ in $`\mathcal D`$ excluding zero. A true instance has a witness $`u=(u_i)`$ with at most $`\min(R,\rho)`$ nonzero blocks. Map the individual local vectors to the quotient by the direction space $K$. Pick a basis from their images to represent the target coset, then add used vectors in each block. Only one resulting vector per block must survive.

For the moment take $`r=\min(R,a+g)`$. For each integer $`0\le p\le B`$ we will accept every true instance at $`\rho=p`$ with such a witness of at most $r$ nonzero blocks, rejecting **every** false one at $`\rho\le p+g`$. Denote the output by $`Q_p`$. Use

```math
\bigvee_{p=0}^{B}\left([\delta\ge a-p]\wedge Q_p\right). \qquad (4)
```

On a promised true input take $`p=\rho`$. For a promised false input any passing threshold implies $`\rho\le p+g`$. All thresholds on sums of bounded integer counts can be built by listing unary threshold bits and counting the ones with a binary AND/OR table of partial thresholds. This works even for heavily shared and correlated inputs.

## Fixed lists of linear tests

A mask $j$ specifies one form $`\lambda_{ji}\in D_i^*`$ per block. It intersects each current subspace with the kernel of that form. We use $`B+1`$ lists of $J$ masks each. For every vector $u$ of support at most $r$ blocks there must be **one list** with the following property. For every block $i$ and every nonzero form $`\ell\in D_i^*`$ with $`\ell(u_i)=0`$, some mask on the list uses $`\lambda_{ji}=\ell`$ and kills none of $u$, meaning $`\lambda_{jk}(u_k)=0`$ for all $k$.

Choose each block independently. With probability $`1/(r+1)`$ use a uniform form including zero, and otherwise use zero. For fixed $u,i,\ell$ the desired event has probability at least $`1/(e(r+1)2^b)`$ by requiring all other occupied blocks to skip sampling. For $r=0$ the latter requirement is vacuous. Each list succeeds for that $u$ with probability at least $1/2$, by a union bound over at most $L$ requests. Independent lists fail some $u$ with probability at most $`2^B 2^{-(B+1)}`$. Fix successful lists. This is an existence proof and charges all their uses.

Whenever a direction $z$ is missing from a current subspace containing $`u_i`$, choose a form zero on the **whole current subspace** and one on $z$. Such a form exists by basis extension. The list for $u$ supplies it without changing $u$. The same list works for arbitrary nested intersections.

## Gates for the narrower intervals

Fix a list. Index a state by a subset $I$ of its masks, $`|I|\le g`$, and an integer $`0\le p\le B`$. The remaining width difference is $`h=g-|I|`$. Put

```math
S_i=U_i\cap\bigcap_{j\in I}\ker\lambda_{ji},\qquad
\rho_I=\sum_i\dim S_i .
```

These membership bits are wires or constants. For the state output $`A_{I,p}`$ require the following.

* Accept at $`\rho_I=p`$ if (2) holds on the $`S_i`$ with a witness $u$ protected by this list.
* Reject at $`\rho_I\le p+h`$ if (2) fails on the $`S_i`$. No witness assumption is made here.

Use a polynomial-size ordinary binary circuit for (2) on the membership bits. For example take the list of all images of local vectors in the quotient by $K$, with unavailable vectors set to zero, and compare the ranks before and after adjoining the fixed target coset. Elementary row operations with a first available pivot in each successive column use polynomially many Boolean gates by scanning the rows and conditionally swapping and adding. Duplicate each gate for its two signs using De Morgan, swapping outputs at NOT. The resulting positive output $P$ is monotone in two input bits per literal, one for membership and one for nonmembership, and correct on complementary pairs. It remains correct as a lower test if the second bits underestimate the complements, and as an upper test if they overestimate them.

Use the exact memberships and the following positive substitutes $`N_{i,z}`$ for nonmembership. Set $`N_{i,0}=0`$. For $z$ already excluded by a public kernel in $I$ use one. For the other nonzero $z$, at $h=0$ use

```math
N_{i,z}=\left[\sum_{k\ne i}\dim S_k+
\dim\bigl((S_i+\langle z\rangle)/\langle z\rangle\bigr)\ge p\right].
```

The tested count equals $`\rho_I-{\bf1}_{z\in S_i}`$. Its specified presentation is monotone. Take OR over each fiber to compute membership in the projected subspace. For any subspace, dimension at least $s$ means at least $`2^s`$ members, counting zero.

For $`h\gt0`$ let

```math
D_{j,-i}=\sum_{k\ne i} [\exists v\in S_k:\lambda_{jk}(v)=1] .
```

This counts the entire loss outside block $i$ upon applying $j$, since each form has rank at most one. Use

```math
N_{i,z}=
\bigvee_{\substack{j\notin I\\\lambda_{ji}(z)=1}}
\ \bigvee_{t'=0}^{p}
\left([D_{j,-i}\ge t']\wedge A_{I\cup\{j\},p-t'}\right).
\qquad (5)
```

An empty disjunction is zero. In all cases use

```math
A_{I,p}=[\rho_I\ge p]\wedge P\bigl(({\bf1}_{z\in S_i})_{i,z},(N_{i,z})_{i,z}\bigr).
```

For acceptance at equality, a missing $z$ has its correct second bit at $h=0$. At positive $h$ use the list for the witness and the form annihilating all of $`S_i`$ chosen above. The mask supplying this form is unused, as $z$ has survived all used masks. Take $`t'=D_{j,-i}`$. The dimension sum after masking is exactly $`p-t'`$, and the same witness survives. The child accepts by induction. Thus all needed negative literals are supplied. Extra ones cannot hurt acceptance.

For rejection the outer threshold handles $`\rho_I\lt p`$. When $h=0$ only equality remains. Otherwise if $`z\in S_i`$ and a guard in (5) passes, the loss is at least $`t'+1`$ because the form is one on $z$. The child sum is at most $`p-t'+h-1`$. The smaller subspaces still fail (2), so that child rejects. Hence no false negative literal is supplied on a false instance in range. This proves the two requirements by induction, also if a list runs out of masks.

Take the OR over lists at $`I=\varnothing`$ for each $`Q_p`$. The same state serves every occurrence in (5) with the same indices. Intersection commutes, so the order of previous requests requires no extra states. Each state costs a polynomial in $`n+L`$, including the guards, rank tests, ordinary circuit in two signs, binary trees for all finite ANDs and ORs and addressing all its children. Indeed $`B\le n`$ and $J$ is polynomial in $`n+L`$. The list and $p$ indices give only polynomial factors. There is one shared copy of the local circuits. This proves (1) in the first orientation.

## Complementary orientation

Use coordinates on each $`D_i`$ and the associated binary dot product. Set $`Y=\overline X`$. The failure of (2) is equivalent to

```math
(\bigoplus_i U_i^\perp)\cap
\{\lambda\in K^\perp:\lambda\cdot t=1\}\ne\varnothing .
```

Indeed $t$ is then outside $`K+\bigoplus_i U_i`$, exactly when a linear functional separates it. This fixed affine set has codimension $`B-R+1`$ as $`t\notin K`$. Its input subspaces increase with $Y$. The companion counts are

```math
\rho'=B-\rho,\qquad
\delta'=n-B-\delta,\qquad \rho'+\delta'=|Y| .
```

They are nonnegative because $`U_i=D_i`$ at full input and (3) is increasing. To test $`v\in U_i^\perp`$ on $Y$, dualize the OR of memberships indexed by $`u\cdot v=1`$. To test $`\delta'\ge s`$ dualize $`[\delta\ge n-B-s+1]`$. Dualizing a positive circuit swaps AND and OR and exchanges the constants, computing the complement on the complemented arguments. All the swapped local gates still share their sources. Use the previous construction on the complementary window from $`n-a-g`$ through $`n-a`$, then dualize the entire result back. This gives the choice $`r=\min(B-R+1,n-a)`$ with the same price. Choose the cheaper orientation once for the window.

## A limit on that choice of masks

The test in (5) cannot generally require just that the form preserve $`u_i`$ and hit $z$. For example, with independent $`e_1,e_2,e_3`$ take $`S_i=\langle e_1,e_2\rangle`$, $`u_i=e_1`$, $`z=e_3`$. A form zero on $`e_1`$ and one on both other basis vectors loses a dimension already on $`S_i`$. The child equality needed for acceptance can fail.

Here is a cost even if one allows more general local restrictions than kernels. Assume one list has to work for **all** requests for a protected vector as above. In a block of dimension $`b\ge2`$ allow each mask to use any fixed monotone map $`F(S)\subseteq S`$ on subspaces. Suppose a request at a missing direction $z$ uses a monotone integer guard count $`G(S)`$ for this block, exact for the loss $`\dim S-\dim F(S)`$ at the accepting subspace, and at least one **below** that loss whenever $`z\in S`$. Other blocks can be held fixed. The mask must retain the designated witness component. This includes (5), with guard contribution zero in the requested block.

Fix a nonzero component $u$ and demand success for each hyperplane $H$ containing $u$, taking $`S=H`$ and one $`z\notin H`$. As the full space $D$ contains $z$, monotonicity gives

```math
b-1-\dim F(H)=G(H)\le G(D)\le b-\dim F(D)-1.
```

Thus $`F(H)=F(D)`$, and one fixed mask can serve only pairs with $`0\ne u\in F(D)\subseteq H`$. For $`j=\dim F(D)`$ this covers at most $`(2^j-1)(2^{b-j}-1)`$ pairs. Each served $u$ needs $`2^{b-1}-1`$ hyperplanes. A list of $J$ masks therefore protects at most $`4J`$ nonzero vectors in that block. In $s$ specified blocks of this size, covering **all** choices of nonzero components by $P_0$ lists requires

```math
P_0(4J)^s\ge (2^b-1)^s .
```

In particular, with $`b=\Theta(\log n)`$, diverging $s$ and polynomially many lists, this guarantee needs polynomial list length. For hyperplane kernels alone, each hyperplane containing a fixed nonzero $u$ already needs its own nonzero form. This is a restriction on universal protection and the strict guard argument. A proof allowed to change witnesses, use information about attainable subspaces or tolerate some incorrect literals might do better. This count gives no minimum size for an arbitrary circuit.

## Actual local prices

**Single columns and tails.** Take the full span for each one-column block. A zero column contributes one residual bit and no dimension. A nonzero column contributes its enable bit to the dimension. If there are $B$ nonzero columns and rank $R$, (1) applies with $`b=1`$ and constant local cost per bit. This specializes the [short positive witness construction](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md) and its dual. In particular all matrices at subpolynomial distance from either tail have a common exponent for fixed widths. At distance $`n^{\alpha+o(1)}`$ one obtains $`O(1)+(\alpha+o(1))g`$ in the exponent. For adjacent layers the extra factor from the sum is at most $`1+O((r+1)\log(2n))`$, including in the middle. At $g=0$ the sum is one.

**Graphic groups with arbitrary binary identifications.** Take a connected graph per group with at least one edge, one binary incidence column per edge. Choose $`b_i+1`$ terminals. Within the even subspace on vertices take $`D_i`$ to be the even vectors supported on the terminals. Map each $`D_i`$ injectively into a common core, using arbitrary binary maps across groups. Embed a complementary space for each group in its own private coordinates. Let the target belong to the core. This fits the boundary inclusion, as contributions outside a boundary have nonzero private coordinates.

For each group compute connectivity on enabled edges by the usual recurrence allowing successive intermediate vertices. Include paths of length zero. Every connected component spans its even vectors, by summing paths between paired vertices. Thus a terminal vector is attainable precisely if its support can be paired along enabled connections. A monotone table for even subsets pairs the first remaining terminal with any other in the subset and uses the previously computed answer on the rest. It costs $`O((b_i+1)2^{b_i+1})`$ gates given connectivity.

For the nullity in (3) process the edges in a fixed order and count the enabled edges whose endpoints were already connected using earlier enabled edges. Each other enabled edge raises rank by one. Use separate connectivity tables for prefixes if necessary. For the quotient rank identify all terminals. The kernel of this identification on even vectors is exactly $`D_i`$. In the quotient graph count vertices connected to at least one earlier vertex in a fixed vertex order. This gives the number of vertices minus the number of components, hence the rank, including with loops or parallel edges. All counts use monotone thresholds. The resulting $T$ is polynomial for $`b=O(\log n)`$. One can replace identifications by arbitrary injective maps of the terminal spaces into a common vector space because only local membership and (3) used the graphical realization.

**Why dimensions help.** Already a triangle with three terminals can present the zero space, each of three lines and the plane. Its three nonzero membership bits jump from one to three when a second independent edge is added. There is no monotone binary encoding distinguishing these five states with at most one new one per rank step. From bottom to top at most two coordinates could change, leaving at most two incomparable intermediate codes. Distinct lines must be distinguished if the same summary is to serve arbitrary target tests. Equation (3) charges one rank step while still supplying every membership bit.

For an example with linear physical rank and nullity take $m$ triangles, each edge subdivided once, each group with the three original terminals. One can also use a chain of diamonds between two terminals in a separate group. A particularly simple way to force large witnesses in **both** orientations is to require two further independent coordinates in the target, supplied by separate two-terminal groups. Use a path of length $m$ for one and $m$ internally disjoint two-edge paths for the other. Any positive input requires the first path. A false input enabling all other groups fully and disabling the second group needs at least $m$ zeros to certify failure because each of its paths must be blocked. Here the triangle groups are assumed able together to supply the core part of the target. The parallel paths give linear nullity and the private coordinates give linear rank. Boundary rank can still be $`O(\log^2 m)`$. The middle-window estimate then has common exponent despite the long physical certificates.

This last class also admits hard unrestricted examples under an external lower-bound premise. To see the scope precisely, use the [large-alphabet source and its hypotheses](https://github.com/amcnamara/research-complexity/blob/100fb5b6685812f1970da1feb6dd66f2931c09a4/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-support/proof.md#quantitative-inputs-and-scope) of order $`t=\Theta(\log^2 m)`$, rounded to a multiple of six. Its alphabet is a huge **fixed** constant. Use one vector $`c_w e_*+\sum_{e\ni w} e_{e,z_e}`$ per source tuple at $w$ and target $`e_*`$. A matching address assignment sums to that target. A table witness with coefficient one on $`e_*`$ annihilates every allowed negative column, so the asserted separator lower bound applies to unrestricted span. These nonzero vectors use $`O(t)`$ dimensions and there are $`O(t)`$ of them. For all sufficiently large $m$, assign each to a different triangle group as the image of one terminal pair. Map a second independent pair to a fresh coordinate common across triangles. Use repetitions for surplus groups. Enabling just one two-edge path per used triangle with one edge fixed high and the other a source bit, disabling all other triangle edges and enabling both extra groups fully recovers the source predicate. The conditional unrestricted lower bound is $`2^{\Omega(t)}`$, superpolynomial in the physical order. The window upper bound (1) uses no lower-bound premise. The example illustrates the difference in quantifiers, without asserting hardness of any fixed-width window.

## What happens on the four-regular host

Use the [pinned equivalence and cost convention](https://github.com/amcnamara/research-complexity/blob/903493fe28eaaf5d42519021a790070c2471d130/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-parallel/windows.md). The host is a simple four-regular graph of order $v$ with edge expansion at least a fixed $`\alpha\gt0`$, one charge and $`P=16v`$ ports. Its specified total extension has one column $`c_w e_*+\sum_{e\ni w}e_{e,z_e}`$ at tuple $z$ of vertex $w$, with target $`e_*`$. The separation requirement covers every word above a matching assignment and every word below a table witness, with arbitrary behavior elsewhere.

**Unconditional cut test.** Partition the ports into two sets $A,C$ with $`l=|A|\le P/2`$. For the spans $`V_A,V_C`$ of their columns,

```math
q=\dim(V_A\cap V_C)\ \ge\ \frac{\alpha l}{16(21+5\alpha)} . \qquad (6)
```

At a vertex its 16 columns consist of one base vector plus every subset sum of the four independent differences $`e_{e,0}+e_{e,1}`$ on incident edges. The base lies outside their span. Thus $j$ of these points, $`j\gt0`$, have linear rank at least $`1+\lceil\log_2 j\rceil`$ by the size of their affine span. At a split vertex the two local ranks sum to at least six while the joint rank is five. Their spans therefore intersect in at least one nonzero direction. Every such direction has a nonzero edge coordinate, because the base and the differences remain independent even after dropping the charge coordinate. Among $s$ split vertices take greedily at least $`s/5`$ pairwise nonadjacent ones. Their edge supports are disjoint, so $`s\le5q`$.

There are $`l/16-s`$ or more whole vertices on side $A$ and at most $`v/2`$. At least $`\alpha(l/16-s)-4s`$ edges join them to whole vertices on side $C$ by expansion. The difference on each of these edges is in both spans and these differences are independent. Thus $`q\ge\alpha l/16-(\alpha+4)s`$, proving (6).

For **any union of groups** on either side, $`q\le\min(R,B-R)`$. Indeed decompose a common vector using groups of $A$ and again using groups of $C$. In the sum giving zero, each contribution belongs to its boundary. This realizes the common vector in the image of $M$. The map from $K$ given by summing just the $A$ components also surjects onto the intersection, proving the kernel bound.

Consequently if $`\min(R,B-R)=o(P)`$, one group must contain all but $`O_\alpha(\min(R,B-R))`$ ports. Otherwise, when no group exceeds half, a union of size between a quarter and three quarters exists by accumulating groups until a quarter is reached. Apply (6) to its smaller side. With a group exceeding half, apply (6) to its complement. Thus groups of genuinely smaller size cannot give the subpolynomial parameter in (1) through the middle for this extension.

There is another price for the exceptional large group under the [external hardness inputs to the earlier estimate](https://github.com/amcnamara/research-complexity/blob/903493fe28eaaf5d42519021a790070c2471d130/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-parallel/thresholds.md#source-used-for-one-block). If $`B-R`$ is small, enumerate the $`2^{B-R}`$ candidate tuples in $`t+K`$ and AND their local memberships. If $R$ is small, keep a positive table of attainable sums in $`2^R`$ states after each group, extending by all local memberships. Therefore a total monotone circuit costs at most

```math
T+\mathrm{poly}(P+L)2^{\min(R,B-R)} .
```

At zero negations the cited estimate with a multiple of six of order $`v^{1/10}`$ requires $`2^{\Omega_\alpha(v^{1/10})}`$ size. With polynomial $L$ and $`\min(R,B-R)=P^{o(1)}`$, the local cost $T$ must then already be exponential in $`\Omega_\alpha(v^{1/10})`$. Only this cost conclusion here uses that external lower bound. Equation (6) used the actual port columns. A different extension or direct promise separator is free of that particular representation requirement.

**Global comparisons.** Write $`H(n,d)`$ for the worst minimum size over all one-column binary span predicates and windows of at most $d$ weights. If a closed host separator has total size $s$ including $k$ NOTs solely on global Hamming-weight comparisons, the pinned implication is

```math
H(n,d)\le s \quad\text{when}\quad n\le c_\alpha v^{1/20},\quad k(d-1)\lt v+1 .
```

In the other direction use the host extension with $`n=P`$, one monotone circuit per window and shared global thresholds. The cost is

```math
k=\lceil(P+1)/d\rceil-1,\qquad
s\le O(P^2)+(k+1)H(P,d).
```

A bound $`H(n,d)\le C_d n^c`$ at every order with one $c$ allows $d$ to diverge slowly, by taking the largest $`d\le P`$ with $`\max_{i\le d} C_i\le P`$. This gives $`o(P)`$ cuts at a fixed polynomial size on every sufficiently large host. Existence on a polynomially dense expanding family at one fixed size exponent with $`k=o(P)`$ conversely forces that all-orders bound by polynomial rescaling. On an arbitrary unbounded sequence the equivalence uses the analogous bound on one common unbounded subsequence of source orders. Excluding every such sequence needs, for each exponent, some fixed width forcing larger scalar cost eventually. Counting omitted responses alone does not do this. Equation (1) supplies the common exponent only for the stated restricted classes. In particular (6) explains why grouping the host columns directly into small local groups does not settle the equivalence. No comparison with serial negations is needed.
