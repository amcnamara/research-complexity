# Which address changes have to use a cycle?

Use the full model of [the comparison](girth.md). Let $G$ be a connected simple cubic source with $n$ edges, $H$ a simple cubic host of girth $g$, and $`M\ge3`$. The source and target charge sums are odd. On a target edge $h$ the bit is $`b_{h,\sigma_h(x)}(Y)`$ with a binary selector and two arbitrary Boolean functions of the source tables. Write $`K_i`$ for all host edges whose selector can change by changing just the source address at $i$. The fixed decoder sends host vertex $w$ to $`\pi(w)`$ in $G$. Soundness requires every host defect to decode correctly on every input pair. The host need not be connected.

## Literals give a cycle for every coordinate

Suppose $G$ is three-edge-connected and each Bob slot is a constant or a possibly complemented cell. Then **each** $`K_i`$ contains a cycle, even for global selectors. In particular

```math
\sum_{i\in E(G)} |K_i|\ge ng.
```

Assume $`K_i`$ is a forest. Fix any two rows differing only at $i$. Toggle Bob from all zeros to a table constant along each edge's addresses, equal to one on a source cycle and zero elsewhere. For a fixed row, a target vertex defect is an affine Boolean function of Bob. The corresponding source defect is nonconstant affine. The first can only be zero or equal to the second, since it vanishes on the zero hyperplane of the second. Hence the toggle changes no host defect. The host edges toggled in each row form an even subgraph. The symmetric difference for the two rows is even and lies in $`K_i`$, hence is empty.

Consequently every selector that changed had both slots of the same type, where type means the underlying source edge, or constant. Indeed every source edge belongs to a cycle, and given two distinct edges there is a cycle containing the first and avoiding the second. Delete both edges, join the ends of the first by a simple path and put the first edge back. Thus the cycle response distinguishes all types. This proves the required invariance under all changes at $i$.

Choose an endpoint $v$ of $i$. There is a source word with exactly that defect. Root a spanning tree at $v$, use zeros off the tree, and set each parent edge from the leaves up. Odd charge forces the last defect. Use constant tables for this word. In any chosen row at least one host vertex $w$ is defective and decodes to $v$. In that row its defect as a function of Bob equals the whole source defect at $v$. Three slots must therefore read precisely the three incident source cells, one per edge. Keeping the other addresses fixed, those three edge types persist. The host defect remains nonconstant, so it still equals the source defect as a function of all Bob cells. The one slot pair responsible for $i$ would have to read every one of its $M$ distinct cells, impossible with two choices. This proves the prediction in the assignment.

The same proof works if an individual slot is a constant plus the XOR of an odd number of cells on **one** source edge. Distinct types still prevent cancellation, and equality forces the selected expressions to be literals. For $`M=2`$ the identity on the same charged graph has $`|K_i|=1`$.

## Affine slots give a different invariant

Now allow arbitrary affine functions of all cells over $`\mathbb F_2`$. We need only connectedness of $G$ in the rest of this note. Let $T$ be a tree of source edges, with vertex set $U$ and at least one edge. Restrict every off-tree address to a fixed value and every off-tree table to a constant. Choose those constants from a word with one defect in $U$. All outside equations stay satisfied. On $U$ this leaves the tree with adjusted charges $`c_v`$ of odd total. Write

```math
D_v(x,Y)=c_v+\sum_{i\in\delta_T(v)}Y_{i,x_i},\qquad
D_S(x,Y)=\sum_{v\in S}D_v(x,Y).
```

At every fixed row the $`D_v`$ are independent **as affine functions**, including the constant coefficient. A subset sum has linear support the selected cells on the tree boundary, so can vanish only for an empty or full subset. The full sum equals one. More precisely, the map from a subset $S$ to its boundary and its charge parity is injective, since complementary sets have opposite charge parity. Call the indicator of $S$ its mask.

Assume each $`K_i`$ for $`i\in E(T)`$ is a forest. These forests may overlap. After restriction let $`\Delta_h=b_{h,0}+b_{h,1}`$. Ignore edges with constant selector or zero difference by including their values in the fixed part.

**Claim.** On each remaining edge $h$ its selected value can be written as

```math
b_h(Y)+\tau_h(x)D_{S_h}(x,Y).
```

Here $`\tau_h`$ is the selector or its complement, and $`\Delta_h=D_{S_h}(x,Y)`$ whenever $`\tau_h(x)=1`$. For each edge of the cut $`\delta_T(S_h)`$ the active rows must specify one prescribed address. For every coordinate $i$ at which the restricted selector can change,

```math
|S_h|\le |K_i|.
```

To prove this, take any adjacent rows $`x,x'`$ changing $h$ by varying just $i$. In the forest of switching edges cut $h$ from its component, and let $A$ be either of the two resulting vertex sets in that component. Sum the change of host defects over $A$. Each internal edge cancels and only $h$ changes across its boundary. At each of the two rows a host defect over $v$ is either zero or $`D_v`$, with outside labels always zero. Thus for some subsets of the decoded labels of $A$,

```math
\Delta_h=D_P(x,Y)+D_Q(x',Y).
```

Sum the linear coefficients of each source edge's cells modulo two, keeping also the constant coefficient. This gives the boundary and charge parity of $`P\mathbin{\triangle}Q`$. Hence $`S_h=P\mathbin{\triangle}Q`$ is independent of the witness pair and side. Either side has at most $`|K_i|`$ vertices, giving the bound.

There are at most two cells of any source edge in $`\Delta_h`$. If there are two on edge $j$, **every** selector change between adjacent rows must be on $j$ between those two particular values. The row graph remains connected after deleting those transitions, since one can go through a third address. This contradicts a nonconstant selector. Therefore $`\Delta_h`$ has exactly one cell on each cut edge and no other cells.

Write $`a_j`$ for the prescribed cell on cut edge $j$. At a transition both rows agree with these prescriptions except possibly on the changed coordinate. If that coordinate is in the cut, at least one of the two values there is prescribed. Thus every transition touches the box of rows matching the full cut. The complement of this box, when nonempty, is connected by single-coordinate moves. Each set $`x_j\ne a_j`$ is connected and any two such sets intersect. The selector is constant off the box. Use this constant as baseline, complementing the selector if necessary. For an empty cut use either baseline. This proves the claim.

## The baseline and an expansion bound

At a host vertex $w$ let $`A_w(x)`$ be the singleton mask of its decoded vertex when its defect function is nonzero at row $x$, empty otherwise. The host charge plus the fixed affine parts of its incident edges has a fixed mask $`B_w`$. Indeed it is a sum of tree defects at every row by the claim, and aggregation of coefficients recovers the same mask at every row. Its boundary is empty, since a fixed affine expression cannot follow a variable address across two distinct cells. Thus $`B_w`$ is empty or $U$. The mask identity is

```math
B_w+\sum_{h\ni w}\tau_h(x) S_h=A_w(x). \qquad (1)
```

Use addition modulo two on indicators. Some $`B_w=U`$, since the sum of fixed affine parts including charges over the host is one. At such a vertex (1) implies $`|U|\le1+3\max_h|S_h|`$, using zero for the maximum if necessary.

For any integer $`1\le b\le g`$ call source edges with $`|K_i|\lt b`$ light. In each light component apply the result to a spanning tree. Components of size one satisfy the same bound automatically. Each light component has at most $`1+3(b-1)`$ vertices.

In particular, if $G$ has edge expansion at least $`\rho\gt0`$ on sets of size at most half the order $t$, take $`b=\min(g,\lfloor t/6\rfloor)`$ for $`t\ge6`$. All light components have size at most half the order, so there are at least $`\rho t/2`$ nonlight edges by summing their boundaries. Thus

```math
\sum_i |K_i|\ge \frac{\rho t}{2}\min(g,\lfloor t/6\rfloor)
=\Omega_{\rho}(n\min(g,n)).
```

At logarithmic girth relative to $n$ this is $`\Omega_{\rho}(ng)`$. For unbounded dependence per selector it is not a size bound.

## Bounded dependence forces large size even without expansion

Suppose each selector reads at most $a$ source addresses. For the intermediate bound on total dependence it suffices to bound the degree in the row basis below by $a$. Suppose the **union** of the $`K_i`$ on $T$ is a forest. Define

```math
L_{a+1}=0,\qquad L_d=(d+1)(3L_{d+1}+1)\quad(d=a,\ldots,1).
```

We show $`|U|\le 3L_1+1`$. Expand row functions over $`\mathbb F_2`$ in the product basis using the constant and $`[x_i=j]`$ for every nonzero address $j$ at each coordinate. This is a basis by evaluation at zero followed by each nonzero value, then taking products. The degree of a monomial is the number of used coordinates. All nonconstant $`\tau_h`$ have degree from one to $a$. Each of their maximum-degree monomials contains the entire boundary $`\delta_T(S_h)`$ in its set of coordinates. In fact $`\tau_h`$ factors as the product of its prescribed cut tests times a nonzero function of the remaining variables. Even the zero-address test has a nonzero linear part, equal to the sum of all nonzero-address indicators. The highest terms of a product in disjoint variables cannot cancel.

Prove downwards in $d$ that degree at least $d$ implies $`|S_h|\le L_d`$. Take the coefficient of one monomial of degree $`d\ge1`$ in (1), with coordinate set $D$. At each vertex the answer coefficient is supported on at most its **one fixed decoded label**. Lower-degree edges and the fixed baseline disappear. Each higher-degree contribution has support at most $`L_{d+1}`$ by induction. For every exact-degree contributing edge its mask is a union of components of $`T-D`$, by the boundary property.

On a component of size greater than $`3L_{d+1}+1`$, the exact-degree masks that contain it must have even incidence at each host vertex. Otherwise they contribute the entire component, which the answer and at most three higher-degree contributions cannot cover. These edges are in a forest, so none exist. There are $`d+1`$ components. For each edge of degree $d$, choosing any one of its leading monomials therefore bounds its mask size by $`L_d`$. This proves the induction. The full baseline vertex in (1) proves the tree bound.

Finally let $`r=3L_1+1`$. In a rooted spanning tree of the source, while at least $r$ edges remain, take a deepest vertex with at least $r$ edges in its descendant subtree, and remove those edges and all strict descendants. Each branch contributes at most $r$ edges by depth choice. The removed connected tree has between $r$ and $`3r`$ edges and leaves a connected remainder. For $`t\ge2r`$ this yields at least $`t/(6r)`$ edge-disjoint trees. On each, the union of the selector sets contains a cycle, hence costs at least $g$. It follows that

```math
a|E(H)|\ge\sum_i|K_i|\ge gt/(6r).
```

The left inequality uses the number of addresses read by each selector. This proves $`|E(H)|=\Omega_a(ng)`$ for fixed positive $a$. With $`a=0`$ even a one-edge tree is impossible. The use of the fixed decoder in the coefficient argument is essential. An answer chosen anew at each row could contribute many different labels to a single coefficient.

[Layer.lean](Layer.lean) verifies exclusion on a large component and the cardinality step under the displayed support hypotheses, allowing any family of at most $`d+1`$ covering parts. It uses the leaf property of a forest. The row basis, derivation of the masks and assembly of the induction are hand arguments.
