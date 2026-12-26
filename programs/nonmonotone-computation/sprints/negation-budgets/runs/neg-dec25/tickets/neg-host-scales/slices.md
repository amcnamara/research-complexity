# Reusing every vertex across a growing range of scales

**A positive test for extraction.** Fix an integer $`r\ge1`$ and set $`\eta=2^{-r}`$. For every sufficiently large integer $p$ there is one logspace-generated simple bipartite graph of bounded degree on $`K4^p`$ vertices per shore, for a constant $K$ depending only on $r$. For each integer

```math
0\le f\lt W,\qquad W=\Theta_r(p^{1-\eta}),
```

it contains a spanning disjoint union of $`4^f`$ identical hard matching graphs. Each has $`K4^{p-f}`$ vertices per shore. At a chosen scale, each actual edge gets one independent bit, with no repeated reads. Other edges are set low. The copies have specified perfect matchings. The same graph, numbering and input order work across all scales. Skipping alternate dyadic sizes costs at most a factor two in choosing a scale.

For either PM or EVEN each copy requires $`2^{\Omega_r(4^{p-f})}`$ gates in the exact monotone model. In fact it has the separation property of [CF](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Hardness.lean#L35-L44) with bound $`2^{2\cdot4^{p-f}}`$. The graph of a copy can depend on the ambient length and selected scale. Its copies **within** that scale are identical. This is enough for the finite AND transfer.

The [old counting obstruction](https://github.com/amcnamara/research-complexity/blob/11e739389fd41dc6bd529553d76822ec671cf823/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-connected/result.md#scope-and-next-decision) concerns one fixed partition into indivisible blocks. Here a different partition can use all the same rows. The smaller and larger partitions need not refine one another. The cost of implementing all the moves below is included in the row count.

## Simultaneously available expanders

Take $J$ coordinates. Coordinate $j$ is the torus of side $`2^{a_j}`$ with $`4^{a_j}`$ points. All $`a_j`$ are positive integers. Use an auxiliary set $A$ of $`16^J`$ labels, also viewed by a fixed bijection as a square torus of side $`4^J`$. A vertex consists of a data tuple $x$ and one label $`u\in A`$. Thus

```math
p=\sum_j a_j+2J.
```

A label has $J$ letters, each with a flag and one of the eight directed Gabber–Galil moves on the corresponding data torus. The eight moves are the [four unit affine shears and their inverses](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/GabberGalil.lean#L95-L108). An idle flag makes that coordinate's action the identity. Let $`\sigma_u`$ be the simultaneous coordinate action and let $`\bar u`$ reverse every move, retaining the flags. Then $`\sigma_{\bar u}=\sigma_u^{-1}`$.

Fix a set $F$ of at most $r$ coordinates and their values. This defines a slice. Its data set $V$ consists of the remaining coordinates. A label is allowed if **all** its flags in $F$ are idle. Define a rotation on $`V\times A`$ by

```math
G_F(x,u)=
\begin{cases}
(\sigma_u x,\bar u)&\text{if allowed},\\[0pt]
(x,\bar u)&\text{otherwise}.
\end{cases}
```

It is involutive since reversing the label preserves permission. The following two estimates explain why the reduction to constant degree costs only the label set we already counted.

1. For a uniform label, permission has probability $`\rho=2^{-|F|}`$. Conditional on it the other letters are independent and retain their original laws. The walk on $V$ is $`(1-\rho)I+\rho\bigotimes_{j\notin F}(I+H_j)/2`$, where $`H_j`$ is the normalized unit-shear walk. On constants in each factor the lazy walk has eigenvalue one. On their orthogonal complement its eigenvalues are in $[0,47/48]$ by [the pinned two-sided estimate](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/GabberGalil.lean#L358-L385). Tensoring orthonormal eigenbases, every nonconstant product mode has at least one such factor. Consequently the absolute nontrivial spectral radius is at most $`1-\delta`$ for $`\delta=2^{-r}/48`$. There is no division by $J$.
2. Let $H$ be the eight-move torus graph on the label set $A$. Use the zig-zag product with one step in $H$, the rotation $`G_F`$, and one more step in $H$. It has the desired vertex set $`V\times A`$ and degree 64 counting labels. The [CF zig-zag bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/Zigzag.lean#L191-L211) gives absolute nontrivial spectral radius at most $`1-\delta/576`$ since $H$ has gap at least $1/24$. Each choice of the two directed moves acts by a permutation, including the middle involution.

Take $`k=27648\cdot2^r`$, so $`(1-\delta/576)^k\le e^{-1}\lt1/2`$. The $`64^k`$ walk words give a fixed permutation alphabet. Its neighbors expand by a factor of three on sets of at most a ninth of the slice, in both directions. Indeed for size $s$ in a slice of size $v$ and neighborhood size $b$, Tanner's bound gives $`sv\le b(s+(v-s)/4)\le bv/3`$. Reversal has the same neighbor relation. These are exactly the two [`Expands` conditions](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Pigeons.lean#L43-L48).

## One ambient edge list

The ambient graph never enumerates the possible choices of $F$. Each of the $k$ steps consists of a label move, a middle rotation and a second label move. For that rotation offer both $`(x,u)\mapsto(\sigma_u x,\bar u)`$ and $`(x,u)\mapsto(x,\bar u)`$ on the full data tuple. The two label moves each have eight choices. All $`128^k`$ resulting maps are permutations. In a slice, follow the first option exactly on allowed labels and the second otherwise. For each starting point this gives an ambient word whose endpoint is correct, even though the choice of ambient word can depend on the point. Frozen data are unchanged and never queried for the decision.

Apply the [CF blow-up](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Pigeons.lean#L54-L62) to the ambient words. Concretely label each shore by a bit, a point and one of $t$ clones. An edge joins equal bit-point labels, or joins bit zero at a point to bit one at any word image, or the reverse. All pairs of clones are allowed. Discard duplicate edges. This has $K=2t$, contains the diagonal and has maximum degree $`C=t(1+128^k)`$. A selected slice contains the blow-up of its powered zig-zag words, using precisely the indicated points. Select exactly those edges. Extra internal edges of the ambient graph can always be fixed low.

The [uniform blow-up theorem](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/BlowUp.lean#L102-L129) for the **smaller**, fixed word alphabet gives common $t$ and threshold for all these slice graphs. It supplies separation of perfect matchings from surplus subgraphs. Both PM and EVEN accept a perfect matching. A surplus subgraph has a union of components with shore counts differing by one, so it fails both predicates. Giving a gate graph one input node per real edge costs at most $CKv$ nodes plus a constant for absent pairs. Thus an exact monotone Boolean test of gate size $s$ for either predicate requires $`s+CKv+2\gt2^{2v}`$ once $v$ passes that threshold. Equivalently use [the previous slot argument](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/prefix.md#the-block-and-its-specified-matching) with the actual edge list.

No bit representing an edge is assigned to several lifts. For fixed $F$ the decision about each step ignores the frozen values, so all slices are isomorphic with the same edge order after deleting frozen fields. Their vertex sets partition the ambient set. This proves independence of different copies for PM and separately for EVEN.

## Choosing the coordinates

Put $`R=2^r`$ and take the largest power of two $B$ with $`4r B^R\le p`$. For large $p$ this is at least two. Use $r$ mixed-radix digits, numbered starting at one, with bases and place values

```math
d_i=B^{2^{r-i}},\qquad v_i=\prod_{j\lt i}d_j,\qquad
W=\prod_i d_i=B^{R-1}.
```

For every digit $i$ introduce one coordinate of weight $`hv_i`$ for each $`1\le h\lt d_i`$. Introduce a final coordinate for the unused budget, so $`J=1+\sum_i(d_i-1)`$. The digit coordinates have total weight below $`rB^R/2`$, since $`v_i d_i^2=B^R`$. The label cost $`2J\le2+2r B^{R/2}`$ leaves room for a positive final weight. Give it exactly the balance to reach $p$. It will never be frozen.

To obtain $`4^f`$ components, write $f$ in these bases. For each nonzero digit freeze the coordinate of that place and digit value. The frozen weights sum to $f$ and at most $r$ coordinates freeze. Therefore there are exactly $`4^f`$ slices of $`v=4^{p-f}`$ points apiece, all eventually above the common threshold since $W=o(p)$. Maximality of $B$ gives $`W=\Theta_r(p^{1-1/R})`$.

**Space and cost.** Data, label, digit list and a constant number of vertex addresses fit in $`O_r(p)`$ bits. The coordinate boundaries can be recomputed from the digit bases. Use binary arithmetic modulo powers of two. To emit the simple graph, scan pairs of candidate vertices and test the finite word list, retaining each adjacent pair once. The exponent $k$, clone count and degree bound are fixed before $p$. They are very large. This is a logspace existence argument. No routing paths in a separate network are free resources. The auxiliary $`16^J`$ labels multiply the point count, and every endpoint pair of the constant-length words is an actual ambient edge, counted in $C$. The later degree reduction must pay for these ports.

## Verification and prior comparison

[Reingold, Vadhan and Wigderson, sections 3–4](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/SALIL/EXPANDERS/ANNALS/RVW01.pdf) give the zig-zag operation and its expansion analysis. The constants here use CF's specific spectral inequality linked above. The [matching construction](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/audit.md#sources-and-versions) and CF's separating blow-up are prior inputs. Here a **single union of words with two options at each middle move** accommodates many different products with the same label cost. For a fixed set of frozen coordinates both options are interpreted vertex by vertex to select the desired subgraph. No priority claim.

[Slices.lean](Slices.lean) checks `Masked.expansion` and `Masked.uniform_hard` against CF revision `377e003c2f0a2316cacab66131eab604dc40ad76`. Given the two spectral bounds and permutation labels on the auxiliary graph, it proves bijectivity of the zig-zag words, expansion on both shores and separation with one common clone count and threshold. The tensor calculation, concrete rotation, ambient word inclusion, digit arithmetic and logspace generation above are hand proofs. Both declarations print only `propext`, `Classical.choice` and `Quot.sound`.

To replay, prepare the pinned scratch tree as in [the previous build](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md). With elan on PATH, start in this ticket directory, set `scratch` to that absolute path and run

```sh
file="$PWD/Slices.lean"
export ELAN_HOME="$scratch/elan"
export LAKE_CACHE_DIR="$scratch/lakecache"
export LEAN_NUM_THREADS=3 MATHLIB_CACHE_DIR="$scratch/mathcache"
cd "$scratch/frontier"
lake build CslibFrontier.Foundations.Combinatorics.Expander.Zigzag CslibFrontier.Foundations.Combinatorics.Expander.Tensor
lake env lean "$file"
```

The two additional CF targets built locally and the command passed under Lean 4.38.0-rc2.
