# What a circuit-to-identity translation must pay

The [receiving test](https://github.com/amcnamara/research-complexity/blob/0e2df15306039ccddae10ce904bdbea0bc5721cf/programs/README.md#cross-program-challenge) asks for the direction **small circuit implies cheap signed identity**. A counterexample already occurs on one and the same total relation. The [selector](selector.md) is a polynomial-size deterministic witness circuit. Every permitted real identity has superpolynomial support **and** mass, even when it can choose how to allocate weight between witnesses. The estimates for these two resources have separate proofs.

## Models and resulting loss

Use all $`2^N`$ orientations of the $`N=\binom n2`$ labeled edges as in [the construction](selector.md#finding-the-answer). Use exactly the same winner and oriented cycle events. A column $W$ specifies one of those events and any additional comparison literals, in either direction. Suppress repetitions and discard contradictory terms. Require

```math
\sum_W c_W W(x)=1\quad\text{for every }x,\qquad
T=\#\{W:c_W\ne0\},\qquad M=\sum_W |c_W| . \qquad (2)
```

The list is finite. Merge equal columns even across alternative violation labels. The coefficients are arbitrary reals. Neither the degree, coefficient precision nor time to produce the list is bounded. There are **no auxiliary variables**, extension gates or promises on either side. The circuit may of course have internal gates. Their values are not extra coordinates of $W$. This comparison requires exact pointwise equality, with zero error. It even allows a list unrelated to the selector's particular choice at each datum.

Put $`L=\log_2 n`$. The two estimates used below, with no dependence on circuit order, give

```math
\begin{aligned}
\log_2 M&\ge L^2/4-10L^{3/2}\log_2 L,\\[0pt]
\log_2 T&\ge L^2/4-O(L^{3/2}).
\end{aligned}\qquad (3)
```

The first line is the [pinned independent review](https://github.com/amcnamara/research-complexity/blob/499b4c7c01a23efe920cc08283def77f3d4a9c78/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seven/review.md) for $`n\ge 2^{256}`$. The second is an asymptotic specialization of the [earlier supervisor restriction argument](https://github.com/amcnamara/research-complexity/blob/2f928da38e59c1289fb452411836b2be567077dc/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/reports/2026-12-26-052058-hour-one.md#a-large-term-in-each-restriction) using only the reviewed local laws. The earlier report has a sharper remainder under its corresponding row hypothesis. I do not infer the second line by dividing mass by a presumed bound on coefficient magnitude.

For $K$ distinct circuit gates, a translation promising **either** $`T\le BK`$ or $`M\le BK`$ on all inputs would need, on this explicit family,

```math
B\ge 2^{(1/4-o(1))L^2}. \qquad (4)
```

Indeed $`K=\Theta(n^2)`$ for the binary selector and $`K=\Theta(n^3)`$ for the one-hot selector. Even changing $K$ to the $`\Theta(n^5)`$ formula expansion in the latter case subtracts just $`O(L)`$ in the logarithm. In terms of $K$ itself the lower exponent in (4) is $`(1/16-o(1))\log_2^2 K`$ for the binary DAG, $`(1/36-o(1))\log_2^2 K`$ for the one-hot DAG and $`(1/100-o(1))\log_2^2 K`$ for this unfolded forest. Thus no constant or polynomial factor in the input or circuit size suffices. This includes a factor exponential in the number of shared NOTs with a fixed linear exponent, by the logarithmic budget construction.

Conversely the [reviewed signed integer construction](https://github.com/amcnamara/research-complexity/blob/56464b631f16faf61c752bee85b0ce4d15356ea7/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-two/review.md) gives both costs at most $`2^{L^2/2+O(L)}`$ simultaneously. The list may be generated from $n$ alone. This brackets the unrestricted loss on this relation at $`2^{\Theta(L^2)}`$. It does not close the leading-constant gap. Requiring the list to reproduce individual answers of the circuit raises the cost again.

## How the support bound follows on the identical domain

Use the *fixed block* construction in [the review, before averaging](https://github.com/amcnamara/research-complexity/blob/499b4c7c01a23efe920cc08283def77f3d4a9c78/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seven/review.md#placement-and-arbitrary-extensions). Its parameters are

```math
k=\lfloor L/2-4\sqrt L\rfloor,\quad
R=\lceil\sqrt k\rceil,\quad K_0=k+\lfloor k/R\rfloor,\quad
d=K_0+\lceil\log_2(2K_0+1)\rceil,\quad m=2^d.
```

On a given $m$-set $A$ the signed law after deletion of winners has mass one. It kills all refinements of stars and every refined directed triangle whose fixed pairs are covered by at most $`k-1`$ vertices. For the latter fact, before deletion the marginal on comparisons covered by $k$ vertices agrees with a signed law on transitive orders. Intersecting a column with each deleted winner star adds at most one covering vertex. Use these vanishing statements literally. No norm bound on that law is needed for support.

Choose $A$ uniformly at random. Orient all edges across its boundary from $A$ to its complement and put a uniform transitive order on the complement, independent of $A$. Leave every comparison inside $A$ free. For **each** such restriction, (2) on the remaining cube is exact. A star can survive only with center inside $A$. Any surviving triangle lies entirely inside $A$, since a directed cycle cannot cross a unidirectional cut and the exterior is acyclic. The fixed-block law now forces at least one surviving triangle column with internal vertex cover number at least $k$. Otherwise its value on the whole restricted right and left sides of (2) would be one and zero respectively.

Fix an original column, and before sampling take a maximal matching with $q$ edges in the graph of **all** its specified pairs. Here $q$ counts edges only. Its $`2q`$ endpoints $P$ form a vertex cover. Write $`a=|P\cap A|`$. A column of the required kind needs $`a\ge k`$ and has at least $`q-a`$ matched pairs wholly outside. Conditional on $A$, each such pair must have the prescribed orientation. Swapping endpoints within disjoint pairs in a uniform order makes these orientations independent and fair. Thus at exact intersection $`S=P\cap A`$ the joint probability of that intersection and survival is at most

```math
(m/n)^{|S|}\,2^{|S|-q}.
```

Here inclusion of a fixed set uses sampling without replacement. A bound above one for the conditional factor is harmless. Put $`p=m/n`$. For $`8p\le1`$, summing at $`|S|\ge k`$ gives at most

```math
2^{-q}\sum_{S\subseteq P,\ |S|\ge k}(2p)^{|S|}
\le (8p)^k 2^{-q}\sum_{S\subseteq P}4^{-|S|}
= (8p)^k(25/32)^q\le (8p)^k. \qquad (5)
```

A union bound gives $`1\le T(8m/n)^k`$. The pin has $`d\le L/2-\sqrt L`$ and $`k\ge L/2-5\sqrt L`$ for $`L\ge256`$, giving the second line of (3). This uses no independence across terms and never samples a signed weight as a probability. It also works if equality is needed only on winner-free tournaments, using that the fixed-block law is supported there.

## Four changes of premise

1. **Coverage.** Output every star and both directed triangles per triple, with coefficient one. Every input gets value at least one by the selector argument. Both costs are $`n+2\binom n3`$. This is even optimal for support and for absolute mass in the coverage version. The private tournaments in the [gate lower bound](selector.md#gate-output-and-copy-costs) require total coefficient at least one at each point. Every permitted column can hit at most one of those points. But a winner above a directed triangle already gets value at least two. Coverage cannot supply the equality in (2).
2. **Bounded width.** One may prioritize *all* oriented triangles, then all stars. The flag for a triangle is its three literals and a clause of width three negating each earlier triangle. The flag for a star is its own literals and a clause negating each triangle. Stars are mutually exclusive. These are CNFs of clause width at most three and polynomial total length. Binary gate expansion has polynomial size even without sharing. The width of a CNF clause is different from the number of literals in one proof column. The lower bounds allow arbitrary column widths, and a star already requires $`n-1`$ comparisons.
3. **Read restrictions.** The formula implementation of (1) removes repeated inputs *within each flag*, while retaining the identical relation. Different flags may read the same data. Even a single difficult flag can keep both bounded clause width and no repetitions under a restriction, by setting all but two entries of every late column in (1) to one and fixing the cube part to true. The unrestricted lower bounds persist if gates have fan-out at most two. A copying tree of ANDs with constant one restores all consumers with linear cost in the number of original wire uses. Distinguish uses of a primary input from uses of an internal gate.
4. **Extra coordinates.** With one extra bit for each answer and equality required only on the graph of the correct one-hot circuit, the conjunction of its bit and its bare violation gives a list of size $`n+2\binom n3`$ and mass equal to size. If these bits are independently assigned the all-zero setting already defeats this argument. Substituting their Boolean definitions back into the conjunctions requires a price for converting circuit values to sums of cubes.

The verdict concerns a conversion from an efficient witness circuit to a static identity. It does not give a lower bound on unrestricted Boolean circuits, a reverse simulation, an error-tolerant version of (2), or a statement on general proof systems.
