# Boundary tests for the simultaneous transfer

Use [the notation of (3)–(11)](transport.md). The transfer is a conditional inequality about sizes. The examples here have ordinary small lifts on the projected dictionary at **all** prices.

## A false tie on the unit sphere

Use one selector, one copy and a path $`0,1,2`$, rooted at zero. At the reference menu a label at the middle vertex with incident first bits $`(0,1)`$ is unmarked. Call its index $j$. Both neighboring leaves would also fail, since the root requires bit one and the other leaf requires zero. In particular no projected winner contains $j$. Take another middle label $l$ with incident first bits $`(0,0)`$, which is marked.

Use $`B=\{0\}`$, $C=T$ in (4). At $`z=e_j`$ the true support is still two, since previous losers improve by at most one. At the correct switch in (8) take $`x=p_*`$, $`\lambda=1`$, $`a=e_j+e_l`$, no penalties. This is feasible and reaches the same support after removing the fixed switch contribution. The negative projected face is a single point by (5)–(7). The new positive point differs from it by two labels in the same clique, impossible in $P$. This is a failure of whole projected ties for that particular pair at radius one. A different pair can pass the test.

## Many optimizing points on a small exact pair

For any fixed bounded-degree tree $G$, the full projected primary target $P$ has a lift of size $`O_\Delta(d)`$. To see it in one slot, take a distribution on the local labels at each vertex. Match the entire triple marginal at the ends of each edge. This is the hull of consistent full assignments. Root the tree. Sample a root label from the given distribution and recursively sample a child label conditional on the value of its parent edge. Values with zero marginal are never needed. The matching conditions give the prescribed child marginals by induction. The resulting finite mixture is supported on consistent assignments. Conversely every full assignment satisfies the constraints.

Allow each coordinate to decrease independently down to zero. This gives exactly the independent-set hull by extension of partial assignments and the fact that subsets are permitted. Equivalently use the argument for the clipping identity in [the first note](occupied.md#paying-for-the-optional-losing-label), now on all coordinates. Multiply every unit-mass right hand side in a slot by a nonnegative weight, summing the $N$ weights to one. A zero weight makes all local masses and all their clipped outputs zero. This describes $P$ with $d$ local nonnegativities, $2d$ clipping inequalities and $N$ weight nonnegativities. All these data are rational with constant-size entries.

Take the exact projected pair

```math
 A=[0,1]^d,\qquad S=P+A .
```

The negative cost is $2d$, the positive cost at most $5d+N$, with a single decomposition and lift per point across **every** price. At every menu $w$ the whole negative winning face has $`2^{d/2}`$ vertices. Every one of them becomes the unique negative optimum in an arbitrarily small perturbation in retained coordinates. Assign signs independently to all unmarked entries with equal sufficiently small magnitude. Thus any list meeting the winners throughout even one open such neighborhood needs at least $`2^{d/2}`$ points. The same cube works for all menus. For balanced layouts $`d=\Theta(D)`$. These are genuine projected faces and every optimizing sum is kept, even at prices where the two terms move differently.

For example in the single-edge layout, at every unmarked index $j$, the identical assignment at the other end is marked. At $`w+\epsilon e_j`$ with $`0\lt\epsilon\lt1`$, all target winners now contain $j$, and all negative winners have coordinate one there. At $`w-\epsilon e_j`$ no target winner contains it and the negative winners have coordinate zero. The sum face accordingly moves from coordinate two to zero and keeps all other ties prescribed by addition. In a single slot the positive face actually has many points at both prices, since all other zero cube readings remain free. With constant-size paths repeated in a balanced layout this example still costs only linear size in $D$.

This example also realizes the ambient **projected** tests using the same negative cube. Embed $A$ in the retained coordinates, and use $`R_0+A`$ where $`R_0`$ has the following outputs before addition. Take arbitrary penalty coordinates $`\xi`$ in their unit box and arbitrary unused coordinates in their unit box. Require the retained vector $y$ to lie in the unit box and satisfy $`|y_i-p_i|\le\sum_j \xi_j`$ for one $`p\in P`$. At zero penalty the projected image is precisely $P$ and the entire embedded cube ties at $u$. At any word with at least one penalty a witness $p=0$ suffices, so $`C_n\subseteq R_0`$. Whenever $`L\gt\lVert w+z\rVert_1`$ a positive penalty loses strictly by comparison with $p$ and zero penalty. This gives all projected ties, even for arbitrary cross prices by choosing a large enough penalty. Its ambient singles can still be spurious. No bound for the exact sum in the original $D$ coordinates is asserted.

**Why the cube alone fails on a hard layout.** For any $G$ with this same cube on $P$, expose a menu then maximize the sum of all coordinates. The cube now has a unique winner, while full occupation is forced on the target. Thus the positive lift must realize a translate of the entire fully occupied face. On the nested layout of [expanded-probes](../expanded-probes/parity.md#a-single-price-with-many-surviving-negative-vertices) at `578aa0872bdc7be8192688ebf1387a80a2811c2f` this gives, by their subsequent restrictions, an ordinary lift of the inner stable-set hull. Their published-input local rank can be chosen above any prescribed polynomial budget by choosing the stated routing parameter. Even on the harder layout the cube has all the initial contact counts above. A test that uses the **particular** remaining directions after further restriction is stronger than merely demanding those counts. The transport result charges the actual residual pair.

## Reproducible checks

Run `python3 -B checks.py` in this directory. For local degrees one, two and three all pairs of distinct truth tables give minimum distances four, 32 and 256. On a single edge, a three-vertex path and a triangle, all 8, 64 and 256 menus give 128, 6,144 and 196,608 matching images of full or partial winning words under the permutations, respectively. The radius-one conflict is checked on the path. The single edge gives 128 changes of sign in the half-unit perturbation tests. The fractional test uses mixtures in fifths from the product of two local table lists. It checks 102,400 witness repairs, including 89,600 with inconsistent rounded tables and 64,896 with nonzero correction. It checks specific feasible transport choices. The universal quantifier over lift witnesses uses the proof.

Run [Transport.lean](Transport.lean) from the repository root with `t` set to this directory.

```sh
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j1 --trust=0 -DwarningAsError=true "../$t/Transport.lean")
```

With Lean 4.19.0 the two bit identities use no axioms. The coordinate repair, strict comparison summed over a finite price vector, and vanishing of the correction and penalty list only `propext`, `Classical.choice` and `Quot.sound`. The inequalities supplying the margin and norm premises, the global constructions, dimension and budget arguments are human proofs.
