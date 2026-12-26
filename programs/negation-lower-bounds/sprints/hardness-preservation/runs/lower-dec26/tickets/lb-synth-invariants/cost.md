# Two prices for imposing symmetry

Use the [notation and comparison theorem](transfer.md) on $`\Omega`$, or take any relabelling-closed promise for the simulations. A symmetric wiring means that every vertex permutation lifts to an isomorphism of the rooted circuit with relabelled inputs. A computed function is invariant when it is fixed as a function. Averaging after evaluation gives an invariant real number for **every** labelled function, without supplying any lifts.

## Copying whole circuits

Strip unused gates from one rooted positive circuit $C$. Let $H$ be the subgroup of permutations extending to rooted isomorphisms of the wiring, respecting gates, constants and input names after relabelling. Include all choices of extension. Take unordered children, the most permissive binary convention. The number of distinct labelled copies up to these isomorphisms is exactly
```math
h=[\mathfrak S_V:H]=V!/|H|. \qquad (5)
```
Each copy has the same multiplicity. With $p$ binary gates per copy, one copy per coset, shared edge inputs and one symmetric threshold give a symmetric test $`[\bar F\ge a]`$ for the output $F$ using at most $`hp+N+3`$ nodes. Use threshold $`\lceil ha\rceil`$ on the $h$ outputs, with constants at the ends. Indeed relabelling permutes the copy classes and any isomorphisms between corresponding copies suffice. The trivial input or constant output cases can be handled directly. A binary positive implementation costs at most $`hp+2h^2`$ internal gates by prefix counts of at least each possible number of ones, with **no guarantee of symmetric binary wiring**.

### Exact worst symmetry available to a rooted binary circuit

Suppose $m$ vertex names occur on used edge inputs, $`m\ge2`$. Write $`\nu_2`$ for the exponent of two and $`(V)_m=V!/(V-m)!`$. Then
```math
h\ \ge\ \frac{(V)_m}{2^{\nu_2(m!)}}. \qquad (6)
```
This minimum over wirings using $m$ names is attained for every $m$.

* Forget the vertex labels. The automorphism group of a rooted binary DAG with every gate reachable from the root along child edges is a 2-group. Unfold all paths from the root. The action on the resulting rooted tree is faithful since a moved gate moves a path ending there. Repeated parallel child edges can first be collapsed, retaining multiplicities as decorations. By induction the tree automorphism group has order a power of two, with at most one child swap at each branching. Gate and edge decorations only restrict it.
* In this group take the subgroup respecting the equality classes of repeated edge labels, with constants distinguished. Its induced action on edge classes is a 2-group, so the image of $H$ there is a 2-group as well. On the $m$ used vertices the kernel of the edge action fixes each used edge setwise. Any vertex incident to two used edges is fixed, hence so are its neighbours. Only independent swaps on isolated edge components remain. Thus the projection of $H$ to used vertices is a 2-group inside $`\mathfrak S_m`$. The unused vertices contribute at most $`(V-m)!`$, proving (6).
* For even $m$ use an OR over $`m/2`$ disjoint edges. Partition these leaves into perfect binary trees of sizes the powers of two in the binary expansion of $`m/2`$, then join the trees by any binary OR tree. Each edge permits an endpoint swap and each internal node of the perfect subtrees a swap. For odd $m$ use a star on $`m-1`$ leaves and the same tree rule on its edges, counting only the tree swaps. For $d$ leaves the tree construction realizes a subgroup of order $`2^{d-\mathrm{popcount}(d)}`$ by the recursive swap count. Thus in both cases the exponent including available endpoint swaps is $`m-\mathrm{popcount}(m)=\nu_2(m!)`$, by summing $`\lfloor m/2^j\rfloor`$ for $`j\ge1`$. All unused vertices are free.

A positive binary circuit with different orbit means on a game-equivalent pair uses $`m\gt k`$ names. Otherwise extend from empty to all used names, preserving all the inputs in the [game proof](transfer.md#proof-by-transporting-separate-summands). For the native linear $k$, (6) is $`2^{\Omega(V\log V)}`$, since $`(V)_m\ge(V)_{k+1}`$ and $`2^{\nu_2(m!)}\le2^V`$. This is a factorial scale for the copying procedure. It is **not** a lower bound on arbitrary redesign.

An invariant nonconstant Boolean function on the entire graph cube depends on all edge coordinates by transitivity. Thus $`m=V`$, (6) is at least the odd part of $`V!`$ and full symmetric rooted binary wiring is impossible for $`V\ge3`$. Even a single symmetric threshold at the top of many copies changes the model.

## Rebuilding from the functions of individual gates

There is a different exact orbit cost with **unbounded** AND and OR. Given any positive AND/OR circuit, allow repeated wires. For each internal gate $g$ form one node per distinct translate of its function on $`\Omega`$, keeping the identity of $g$ as part of the node. Use all $N$ input nodes and the two constants, regardless of promise coincidences. For each original child wire $`g\leftarrow u`$, put in **all** translates of that wire, identifying nodes as just specified and using the actual translated coordinate at an input. Collapse duplicate wires. The graph is acyclic by original gate order and permutations now act on nodes and wires.

For any one node of type $g$, each permutation giving that node supplies a full decomposition into child bits. On the promise, each decomposition computes the same bit. Taking the union of their wires still computes that bit for AND, and likewise for OR, by idempotence and associativity. This proves correctness inductively. Identifying internal nodes is an existence argument about truth tables on the promise. There is no efficient test of equivalence assumed.

Thus the orbit sizes for the indicated action are exactly $`o_g`$ on internal types. There are
```math
N+2+\sum_{g\ \mathrm{internal}}o_g
```
nodes before adding a readout or trimming. The wires cost at most $`\sum_{g\leftarrow u}o_g t_u`$, with $`t_u=o_u`$ internally, $N$ at an edge input and one at a constant. In fact the contribution of an individual wire before union is the orbit size of its ordered pair of endpoints. For an invariant output on the promise its unique node is fixed. For a general output, threshold over its distinct translates, since their multiplicities are equal. At a raw edge output use the whole input orbit. This costs one extra symmetric threshold and one wire per output translate. Outside the promise no agreement with the original circuit is needed.

Conversely, under every wiring action the orbit of a gate contains representatives of all translates of its function. Consequently for an invariant bit on the promise, counting the full input orbit $N$ in both measures, the minimum possible maximum orbit in an unbounded positive symmetric design equals the minimum possible maximum **functional** orbit in any unbounded positive design. Here one may specify the group action witnessing symmetry and measure its orbits. Polynomial size is preserved when the starting gate count and all these orbit sizes are polynomial. Binarizing the ANDs and ORs costs at most the wire bound and can destroy this orbit control. The [direct threshold argument](transfer.md) also handles signed coefficients and avoids requiring any symmetry of the original wiring.

### Why to keep the promise and allow blocks

Even a small **functional** orbit at every raw binary gate on the full cube is a strong restriction. Suppose all such gates have even supports of size $`s\le V/4`$, with $`V\ge 8`$ and input supports including their endpoints. Then every gate depends only on edges internal to its own support. Inductively, any essential edge must first be internal to the union of the two child supports. If one endpoint is outside the parent support, cycle that endpoint with two fresh names outside all three supports. This even permutation fixes the parent support and would take an essential edge to an inessential one. This is impossible on the full cube, where dependence is witnessed by a one-bit change. Thus even the invariant OR of all edges requires large intermediate functional orbits in binary form. In unbounded form it has a single internal gate. That one-bit argument is unavailable on a fixed layer.

## Price for the adverse control

Take the two graphs in [NATIVE's second example](https://github.com/amcnamara/research-complexity/blob/f3691831e66719323ca2eb97ddf28b868ff70fe5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/contrast.md#an-invariant-of-one-layer-that-separates-game-equivalent-graphs) as given. Its invariant polynomial positive binary cut has output orbit one and separates them on every relabelling. The price of symmetric redesign **just to separate this pair** in unbounded AND/OR and ordinary counting thresholds is $`2^{\Theta(V)}`$ in gates.

The lower bound follows from (2) and (1) with $`s=\lfloor k/2\rfloor`$, since semantic translates must occur among the gates. For the upper bound take the OR over all $`2n`$-vertex subsets of the AND of their internal edges and the requirements that each chosen vertex have degree greater than $`512n`$. Here $`V=2048n`$ and the degree condition selects exactly the option vertices. This tests the supplied transversal distinction. Vertex permutations act on subsets, stars and inputs. Even replacing the degree thresholds by subset ORs of ANDs keeps both gates and wires at $`2^{O(V)}`$. This is a separator on the pair. It makes no assertion of computing the specific control function on all graphs. The cost for copying its binary implementation in (6) is larger.

## Finite checks

Run `python3 -B orbits.py` here. [The script](orbits.py) counts the labelled copies of the attaining wirings for all $`2\le m\le V\le7`$ (21 instances). It separately merges translated decompositions of a triangle test with a sequential binary OR, restricted to all 70 labellings of a six-cycle or two disjoint triangles. The output orbit has size one before adding an asymmetric readout. The maximum internal orbit has size 180. There are 626 nodes with widened fan-in after merging. The extra readout has orbit size 15 and the script checks its average at every promised input against all 720 permutations. These small checks concern the simulation and cost formulas. They do not instantiate the asymptotic native game.
