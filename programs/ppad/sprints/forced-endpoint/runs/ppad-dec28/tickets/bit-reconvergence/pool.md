# Exact signed mass after shared binary gates on parity

**Candidate theorem.** Return to the [locality-two family](diamonds.md). With one pool shared by all terms, the optimum real literal mass drops by a factor of two per three AND/OR gates, with a correction for the last two gates. Allowing each term to pick its own pool changes this price exponentially. The optimum below allows **every** wiring of the specified size, including reconvergence, arbitrary depth, redundant inputs and both signs of every gate.

## Statement and relevance

Use the full cube of $n\ge 1$ independent bits, either parity indicator, and at most $r$ binary AND gates with constants, negations and fan-out free. OR is included by complementation. Each atom is one conjunction of any literals on the inputs and any of the gate outputs, possibly empty. Require exact equality on every row. The cost $`M_n(r)`$ minimizes the sum of absolute real coefficients over the shared DAG and the linear combination. The top products and addition are not counted in $r$. All intermediate values are evaluated on the same input. Complementing one input interchanges the two targets at equal cost.

This is exactly the price on the printed family. Substitute the printed constants, literals and duplicate columns for one direction. Use the exposed input bits for the other. Any representation valid on the full forced-bit promise restricts to this family at its lengths. Extra off-promise behaviour is immaterial.

Write $`r=3q+j`$ with $`j\in\{0,1,2\}`$, and put $`\beta(r)=2^{-q}(3/4)^{[j=2]}`$. Then

```math
M_n(r)=
\begin{cases}
1 & n=1\ \text{or}\ r\ge 3n-4,\\[0pt]
2^{n-1}\beta(r) & \text{otherwise}.
\end{cases} \qquad (1)
```

With **separate budgets** of $b$ XOR-type gates and $r$ AND-type gates, the answer is $`M_n(r+3b)`$. A binary gate of either type may have its inputs or output negated. These cover all nondegenerate binary gates.

For example, on $n=2p+1$ inputs with $r=2p$ and $p\ge1$, allowing a different pool for every product gives exactly $`2^p`$ by the [individual atom bound and pairing construction](diamonds.md). A common pool costs $`2^{2p}\beta(2p)`$, larger by a factor $`\Theta(2^{p/3})`$. This comparison charges a common aggregate gate budget once, whereas the alternative resets the budget for each product. Each implementation can optimize all of its permitted choices.

The price is still one after only $3n-4$ shared gates for $n\ge2$. No mass lower bound here excludes a polynomial separator. For instance on two inputs the first AND-type gate leaves the optimum at two and the second can bring it to one. An averaged accounting rate over triples cannot be imposed at every individual insertion.

## Attainment

A binary XOR uses three AND-type gates. Compress one pair to its parity repeatedly, reducing the number of independent bits by one each time and preserving total parity. At $3n-4$ gates one can reach two bits and test their inequality by the conjunction of two clauses, one excluding each equal pair. The opposite parity uses equality. Evaluation at an accepting input bounds every mass below by one.

Below that threshold use $q$ compressions. When $j=0,1$, take the $`2^{n-q-1}`$ accepting minterms. When $j=2$, at least three bits remain. On a chosen pair enable inequality as one product, retaining equality as two singleton products. For each assignment of the other bits use the required pair parity. The two cases occur equally often, so the cost is $`3\cdot2^{n-q-3}`$. These are disjoint representations with unit coefficients.

To handle the mixed budget, replacing each XOR by three AND-type gates gives the lower comparison. Conversely spend available direct XORs first on the same compressions. If $b\ge n-1$ they suffice alone. Otherwise each direct XOR saves three AND-type gates and the construction fits the separate budgets, including at saturation.

## Lower bound by induction on the input count

The only case to prove is $n\ge2$ and $r\lt 3n-4$. The function $\beta$ is nonincreasing and satisfies

```math
\beta(s+3)=\tfrac12\beta(s),\qquad
\beta(s+t)\le\beta(s)\beta(t).
```

For the second inequality reduce both indices modulo three. The nonzero cases compare $3/4$ with $1$, $1/2$ with $3/4$ and $1/2$ with $9/16$.

**Normalize the pool.** Bypass constants, unary gates and repeated parents. When a primary input feeds a gate $g$ and also its child $h$, rewrite $h$ as a function of that primary input and the other parent of $g$. One setting of the primary input forces $h$, so this is a constant, literal or AND-type function on those two wires. The original $g$ remains available. In a fixed topological order the replacement removes the edge from $g$ to $h$ in favour of an earlier parent. Repeating terminates by decreasing gate count or, at equal count, the sum of predecessor indices. Every old wire is still available up to sign or constant. In particular the argument respects products observing intermediate outputs.

**Eliminate three gates when possible.** If a primary input feeds at least three gates, either restriction removes those gates. If it feeds two and one has a child, set the input to force that parent constant. Its child becomes unary or constant, and is distinct from both first gates by normalization. Again at least three gates disappear. Every atom restricts to a single atom or zero, and parity restricts to a parity indicator on $n-1$ bits. The induction hypothesis applies since $`r-3\lt3(n-1)-4`$. It gives $`2^{n-2}\beta(r-3)=2^{n-1}\beta(r)`$. Unused budget causes no problem.

We may therefore assume that each input used twice feeds only terminal gates and that all other inputs have at most one gate use. Count uses in the pool, ignoring the top products throughout. Call inputs used twice shared and inputs used once private.

## The residual graph

Draw an undirected edge for each gate on two distinct shared inputs. All such gates are terminal. The multigraph has maximum degree two. Each cycle is an isolated component of the whole pool, since both uses of every vertex are spent on its incident cycle edges. A cycle of length two consists of two parallel gates. Remove all cycles temporarily. Let $a$ count double edges, $c$ count longer cycles, and $s$ count gates outside the cycles. Thus $`2a+3c+s\le r`$. Atoms factor across these components, since a product can only test existing wires.

**Signed sums on paths.** Give each input the sign $`(-1)^x`$. An edge test permits all four pairs, just one, or all but one. A contradiction gives zero. Unary tests are allowed anywhere. Summing from one end along a path never increases the bound one on the absolute signed sum. Indeed, a suffix with values $u,v$ at its first bit has

```math
\max(\lvert u\rvert,\lvert v\rvert,\lvert u-v\rvert)\le 1 .
```

This holds for the final unary indicator. Passing an edge replaces the pair by the two row sums with column values $u,-v$. For a singleton relation one row is zero. For three entries one row is $u-v$ and the other is $u$ or $-v$. The full relation repeats $u-v$. These all preserve the bound, as does setting a row to zero for a unary restriction. Summing the first bit takes the difference. This also covers isolated vertices. A cycle has absolute signed sum at most two by fixing one bit and using the resulting path twice.

**Outside the cycles.** For every atom $H$ on those remaining inputs, with $L$ the unnormalized alternating sum, we claim

```math
\lvert L(H)\rvert\le 2^{\lfloor s/3\rfloor}. \qquad (2)
```

Let $\ell$ count distinct gates with a private primary parent. Choose one such parent $x$ per gate. Process these gates in **reverse** topological order. Complement literals as needed, affecting only an overall sign, to write the gate as $`g=x\land y`$. If a top test pins $x$, sum just that branch, replacing $g$ everywhere by a constant or $y$. Otherwise, with all other input values held fixed and $F(z)$ the residual product with every use of $g$ replaced by $z$, summing out $x$ gives

```math
F(0)-F(y)=y\bigl(F(0)-F(1)\bigr).
```

Thus replace $g$ by a fresh independent bit with alternating sign, and add $y$ as a top literal. All uses receive the same new bit. A sibling mask can be another gate's output, still available because of the processing order. No earlier chosen input acquires a second use. Such an input occurred only in its own gate. A substitution can duplicate that gate's output, but cannot expose its private parent separately.

If both parents of a processed gate were private, at most one independent bit from this pair need remain. In the fresh-bit branch the sibling is pinned by its mask. In the directly pinned branch only the sibling may remain. Summing a pinned variable adds just a sign. Contradictions give zero. Thus the transformed alternating sum is still for one conjunction with at most $s-\ell$ gates, along with free constants and signs. By the [individual atom bound](diamonds.md) its magnitude is at most $`2^{\lfloor(s-\ell)/2\rfloor}`$.

There is a second bound on **this same sum**. Apart from the original shared and unused input bits, there are at most $\ell$ remaining bits, at most one per processed gate. Fix those bits temporarily. All original shared inputs were terminal-only. After substitution any gate depending on such an input still supplies only a terminal test. If a processed gate touched a shared input it was itself terminal, so substituting that input can only give a unary test. Consequently the other factors involving shared inputs reduce to unary tests and the original path edges. Unused input bits also have only unary tests. Each fixed assignment contributes at most one in magnitude by the path bound. Summing gives $`2^\ell`$. The smaller exponent is at most $`\lfloor s/3\rfloor`$, proving (2).

## A common test for the double edges

Here it matters that all products use **the same pool**. On a double edge the two gate predicates each distinguish one corner of the square, up to negation. Call a diagonal available if some product on these two variables and their gates accepts precisely that diagonal.

If neither diagonal is available, ordinary alternating signs give absolute sum at most one on every allowed product. Otherwise an available diagonal requires excluding the other two corners individually. Neither a unary literal nor a singleton can contain that diagonal, so both gates must exclude those other corners. In particular at most one diagonal is available. Give its points absolute weight $1/2$ and the other points weight one, retaining the alternating signs. A product containing both heavier points must be the whole square. Every remaining product has at most one heavy point and at most two light points of the opposite sign. Thus the absolute signed sum is at most one for every product, with total absolute weight at least three and signed total at most one in magnitude.

Take the product of these signed weights over all double edges and use plain alternating signs on all other inputs. This gives a single functional $\mu$. The path and cycle bounds give, for every atom,

```math
\lvert\mu(H)\rvert\le 2^{c+\lfloor s/3\rfloor}.
```

When at least one variable is outside the double edges, the two parities each receive half the absolute weight, by flipping that variable. All contributions on a given parity have the same sign. Applying $\mu$ to the representation and dividing by the atom bound gives

```math
M\ge 2^{n-1}(3/4)^a 2^{-c-\lfloor s/3\rfloor}
\ge 2^{n-1}\beta(r).
```

For the last step use submultiplicativity on $a$ pairs, $c$ triples and the remaining budget $s$.

When only double edges remain, $n=2a$ and $a\ge2$ since the two-input saturation case was excluded. The total signed weight has magnitude at most one, so either parity has absolute weight at least $`(3^a-1)/2`$. This is at least $`2^{2a-1}\beta(2a)`$. For $a=2,3,4$ compare $4,13,40$ with $4,8,24$ respectively. Increasing $a$ by three multiplies the right side by sixteen and the left by more than twenty-seven. This finishes the induction, including the boundary with no spare bit.

## Checks, scope and attribution

* [Mass.lean](Mass.lean) verifies the signed row contraction, endpoint and composition estimates, the private-bit identities, the two-weight estimate under its stated support hypothesis and the exponent inequality. It also proves `GateCharge.liftTest` for the general binary DAG rule of [the first comparison](diamonds.md). On any row type, an integer functional additive on disjoint indicators and bounded in magnitude by $m$ on the initial atoms is bounded by $`m2^s`$ on every atom after $s$ arbitrary binary insertions. Every earlier column remains available. The Lean 4.19.0 axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. The structural reduction of a circuit to the AND-type cases, tensoring the tests and the full theorem are hand arguments.
* [prices.py](prices.py) checks the explicit upper representations on all rows through ten inputs and budgets from zero through $3n$. For both parity targets it directly tests signed lower certificates on all distinct nonredundant helper pools through the following sizes. On two inputs and zero through two gates the pool counts are $`(1,4,6)`$. On three inputs through four gates they are $`(1,12,114,994,8291)`$. On four inputs through four gates they are $`(1,24,468,8756,166346)`$. The test enumerates the atoms and checks a sufficient dual inequality with integer arithmetic. Duplicate wires, constants and complements cannot enlarge the product family. This is a finite author check.
* [Schnorr's 1974 paper](https://doi.org/10.1007/BF02246615), as stated in [Jukna, Theorem 1.29](https://web.vu.lt/mif/s.jukna/boolean/bool-V7.pdf#page=46), concerns the $3(n-1)$ AND/OR gates to compute parity as one wire. [Chen and Kabanets, Section 3.3](https://www2.cs.sfu.ca/~kabanets/papers/linsize-eccc.pdf#page=8) study parity correlation of a circuit output. We charge a whole shared set of helpers and allow a real linear combination of arbitrary literal products above it. An upper bound on one output's correlation alone would not justify the common weighted test. The gate-elimination idea is prior art. The [literature trace](comparison.md) also covers the threshold-of-conjunctions comparison. The local graph did not resolve Schnorr's DOI, and the original German proof was not independently compared. No external theorem is used in (1). Priority is open.

Run `python3 -B prices.py` and `lean +leanprover/lean4:v4.19.0 Mass.lean` here. This answers the shared-pool question left open in [the first comparison](diamonds.md). The [deletion test](sharing.md) addresses the separate issue of which joint costs could underlie unrestricted separator bounds.
