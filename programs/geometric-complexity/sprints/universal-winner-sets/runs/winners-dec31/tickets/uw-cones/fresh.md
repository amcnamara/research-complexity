# What survives choosing both sides afresh for every comparison?

Use the [single-list projection and identity (3)](cones.md#3-getting-a-full-identity-without-assuming-one-at-the-limit). On the interior of the [apex normal cone](mixing.md#2-a-criterion-for-merging-supports) $N$, both projected winning faces agree. Take $L$ distinct vertices winning uniquely on open subsets there. Prices can be chosen once, one in each subset, with all the following properties for the **original** physical inequalities of both lifts.

* For each inequality there are at most $L-1$ directed comparisons on which it can pay the whole loss. This includes any choice of optimal dual certificate at the first price and maximizing lifted point at the second, chosen **after seeing both prices**. Both may change even when the same test recurs.
* At most $`(a+b)(L-1)`$ unordered pairs can have any such single payment in either direction on either side. There is a subfamily of size at least $`L/(2(a+b))`$ within which **every** pair forces at least two distinct paying rows in both directions on both lifts. The opposite directions have disjoint payers, even with fresh choices.
* For arbitrary fresh choices made on **all** comparisons, at least $`\log_2 L`$ physical rows actually pay on each lift. If $s$ is a nonnegative integer, at most $`4(1+\max(a,b))^s`$ prices have at most $s$ distinct rows paying across their comparisons in some direction on some lift. There is no condition on the consistency of bases or preimages between comparisons.

## One row gives a forest

Let $`q_i`$ be the distinct projected vertices. Choose $`z_i`$ in their respective open winning regions inside $N$, and use $`w_i=u+\epsilon_i P^\top z_i`$ with sufficiently small positive steps as in [the projection argument](cones.md). All prices expose exactly $S$. On **either** original body the loss at $`w_i`$ of **any** optimizer at $`w_j`$ is

```math
 D_{ij}=\epsilon_i z_i\cdot(q_i-q_j).
```

Indeed both optimizers belong to the same first face on that body and their projections are the indicated vertices. The loss is positive for distinct indices. For a physical row, a payment is the product of its dual multiplier at $i$ and its slack at the other point at $j$. Payments are nonnegative and sum to $`D_{ij}`$. All dual choices at $i$ and all lifted choices at $j$ can be combined, without changing the total. This last fact is essential.

Choose the $`z_i`$ to make the products of losses on the two alternating matchings unequal on every simple bipartite cycle using off-diagonal positions. Each row scale $`\epsilon_i`$ cancels. The forbidden equality is a polynomial identity test in the independent prices. At any row $i$ of the cycle with successive columns $j,k$, the forms with vectors $`q_i-q_j`$ and $`q_i-q_k`$ are nonproportional. Three distinct vertices cannot be collinear. Holding the other rows fixed with positive factors, the equality rules out only a proper hyperplane of $`z_i`$. Finitely many such nonzero polynomials cannot cover the product of the open regions by their zero sets.

Fix one physical row. Put an edge from $i$ to $j$ whenever there exists a choice on which just this row pays $`D_{ij}`$. At a source, a positive multiplier forces the physical inequality tight on **all** optimizers there. Hence the source and destination index sets are disjoint. In particular the bipartite graph has at most $L$ vertices in use.

Take any realizing choices for the edges. Two edges out of $i$ use the same multiplier on this row. Otherwise the larger multiplier combined with the other edge's point would pay more than its total loss. Reversing the roles shows that two edges into $j$ use the same slack. Consequently on these edges the array $`D_{ij}`$ is a product of a function of $i$ and a function of $j$. The alternating products on a cycle would coincide by multiplication. The graph is therefore a forest, proving the first claim. This proof uses only attainment of the individual payments. It assumes no boundedness of the fibers or the dual solution sets.

Take the union of these forests over the $a+b$ rows, ignoring orientation. Any nonempty induced subgraph on $t$ vertices has at most $`(a+b)(t-1)`$ edges. This gives the second claim by the average degree bound. Indeed some vertex has degree below $`2(a+b)`$, so induction on deletion of that vertex gives a coloring with at most $`2(a+b)`$ colors. Take a largest color class. Here $`a+b\gt0`$ since the projected positive body contains a translate of the full-dimensional pyramid.

## Aggregation with no agreement between visits

After making arbitrary choices for each directed comparison, fix one lift. Let $`A_i`$ collect its rows paying somewhere from $i$, and $`B_i`$ those paying somewhere into $i$. Complementary slackness gives $`A_i\cap B_i=\varnothing`$. For $`i\ne j`$, $`A_i\cap B_j\ne\varnothing`$ by the positive loss. Thus the $`A_i`$ are distinct and so are the $`B_i`$. If just $t$ rows ever pay on this lift, $`L\le 2^t`$. At most $`(1+\max(a,b))^s`$ of the $`A_i`$ have size at most $s$, by listing the sorted indices with zero padding to length $s$. The same holds for the other direction, on both lifts, as claimed.

In particular if $`\log_2 L=\Omega_C(n^2/\log n)`$ and $`a+b\le n^C`$, all but an exponentially small fraction of the prices force $`\Omega_C(n^2/\log^2 n)`$ distinct actual payers in each direction on each lift **in aggregate across opponents**. This follows by taking $s$ below half the ratio of the two logarithms. It does not assert this many simultaneous payments on one pair with fresh choices.

## Boundary of the argument

The forest size is sharp for a single row already for projected negative bodies. In coordinates with at least $L$ singles, let the negative body be the simplex on $L$ different single-coordinate units at height zero. A price with height coefficient $-1$ and nonpositive single coefficients, zero at just one of these units, wins there strictly inside $N$. The positive body can be the pyramid plus that simplex. On the negative simplex the nonnegativity bound of one barycentric coordinate can alone pay every incoming loss at that vertex, giving a star of size $L-1$. This is an illustration of the projected statement only.

More generally, for any projected negative body take two free disjoint copies of its vertex labels as row and column indices of the loss table. The cycle identity is precisely the necessary part of [Hadwin, Harrison and Ward, Theorem 5, condition (5)](https://doi.org/10.1090/S0002-9939-06-08094-4) for a rank-one completion. Compare the [earlier cycle products](../../../../../price-of-reuse/runs/reuse-dec31/tickets/pr-cycle/cycles.md) at `fb22f9049a358b676da1bd8c88b88b99e9ec7176` for a dominated product on selected entries. Here individual realizing choices can change on every entry. Pinning the factors by crossing those choices and using generic actual losses yields the forest. With two payers the split can change, so this argument supplies no rank-one identity for either. The new obligation for an extension of this proof is to bound incidences of a **set** of payers, allowing both the split and its realization to vary. No optimality or priority claim for the two-row guarantee. The local academic graph returned no resolved citation lists at the DOI. I checked Theorem 5 in the [article text](https://www.researchgate.net/publication/261932522_Rank-One_Completions_of_Partial_Matrices_and_Completely_Rank-Nonincreasing_Linear_Functionals).

[Fresh.lean](Fresh.lean) proves endpoint pinning and the cycle identity from four crossed inequalities with separate edge representatives. Printed axioms use only `propext`, `Classical.choice` and `Quot.sound`. Genericity, the geometric realization and forest counting are hand proofs. [fresh.py](fresh.py) checks 2,310 unequal product comparisons on seven vertices, 50,625 scalar tuples and 81 rank-one controls with integer arithmetic.

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-cones
python3 -B "$d/fresh.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Fresh.lean"
)
```
