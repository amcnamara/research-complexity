# Local choices when the global difference space is zero

This is the combinatorial input to the [host construction](host.md). All equations are binary. We give details because the experiment needs one true witness, simultaneous local survival under many successive restrictions, and no single-edge discrepancy. Just starting with an unsatisfiable bounded-width example would leave these conditions to prove.

## A regular incidence list

For all large $n$ there is a list of $dn$ checks on $n$ variables, for the fixed even constant $d=128$. Each check sums five occurrences to zero. Each variable appears $5d$ times. Order the occurrences of each variable cyclically, matching the first with the second, the third with the fourth, and so on. Join checks by these matched pairs to give a degree-five multigraph $`J_0`$, allowing loops. Use the following three properties for a fixed $`\alpha\gt0`$.

1. Only the zero vector satisfies every check.
2. The sum of any $s$ distinct checks with $`1\le s\le\alpha n`$ has more than $2s$ variables of odd multiplicity.
3. A cut of $`J_0`$ of size $`b\le\sqrt n`$ has a side with at most $b$ checks.

### Existence

The bijection of the $5dn$ named occurrences with the check positions is uniform. For a given set of $s$ checks, if the number of different variables is greater than $7s/2$, then more than $2s$ occur just once. For $`r=\lfloor7s/2\rfloor`$ the probability of any failure of this sufficient condition at size $s$ is at most

```math
\binom{dn}{s}\binom nr (r/n)^{5s}
\ \le\ (C_0\sqrt{s/n})^s.
```

Indeed sampling the required positions without replacement only reduces the probability of staying inside the chosen set. Use $`\binom ab\le(ea/b)^b`$, with $`3s\le r\le 7s/2`$. Take $`\alpha`$ small enough that the base is below $1/2$. Summing to $`\sqrt n`$ using the vanishing base there, then the geometric tail, gives $o(1)$.

For a nonempty support of size $t$ put $z=t/n$. If all sums vanish, the $5dt$ selected occurrences meet at most $5dt/2$ checks. For $`z\le1/100`$ the union probability at size $t$ is at most

```math
\binom nt\binom{dn}{5dt/2}(5z/2)^{5dt}
\ \le\ \left[\frac e z(5ez/2)^{5d/2}\right]^t .
```

This sums to $o(1)$ by the same split. For larger $z$, first color positions independently with probability $z$ and then condition on exactly $5dt$ successes. This gives the right law with conditioning cost at most $5dn+1$ because the mean is a binomial mode. A given check is even before conditioning with probability $`(1+(1-2z)^5)/2\le0.952`$. The bound $`2^n(5dn+1)0.952^{dn}`$ tends to zero.

The induced matching of check positions is uniform. A cut already has at least as many edges as there are odd variables on its side, so property 2 handles sides of order at most $`\alpha n`$. For a side of size $s$ between $`\alpha n`$ and $dn/2$ write $N=5dn$, $a=5s$, $x=a/N$. The probability of exactly $`j\le\sqrt n`$ crossings for this side equals

```math
\binom aj\binom{N-a}j j!
\frac{(a-j-1)!!(N-a-j-1)!!}{(N-1)!!}
```

for legal parity, and zero otherwise. Its binary logarithm for legal parity is $`-N H_2(x)/2+O((j+1)\log N)`$, using $`(2i-1)!!=(2i)!/(2^i i!)`$ and the factorial estimate. Here $`H_2`$ is the binary entropy. The choices of side cost at most $`dn H_2(x)`$ bits. The remaining negative linear term dominates uniformly because $`x\ge\alpha/d`$. Summing over $s,j$ proves property 3. Hence all three properties hold together. This argument only selects deterministic lists.

## Independent marks that remain locally free

Mark a set $I$ of $`\Omega(n)`$ variables with no check touching two different marked variables. Greedy selection suffices since one variable meets at most $20d$ others. Keep at least a fixed positive fraction unmarked if necessary. Assign the marks **any** bits. They will be treated as constants, even at positions outside the currently tested region.

Put $`k=\lfloor\alpha n/2\rfloor`$. There is a nonempty family of partial assignments on every domain of at most $k$ unmarked variables, closed under restriction and allowing extension of **every** member to any larger such domain. These assignments satisfy all checks fully read, with the chosen mark bits. Indeed after moving the marks to the right, a sum of $`1\le s\le2k`$ checks still has more than $s$ nonzero coefficients. At most $s$ different marks could have been removed.

On domain $D$ use the equations obtained by summing at most $k$ checks with remaining left support inside $D$. Include the empty sum. They form a linear space of equations including the right sides. Adding two involves at most $2k$ checks after cancellation and still has support in $D$, so it uses at most $k$ by the strict support estimate. There is no inconsistent zero-left equation. Thus solutions exist. For $`D\subseteq D'`$ the equations in the larger space with support in $D$ are exactly the smaller space. Elimination of coordinates outside $D$ proves the required onto projection. Equivalently every obstruction to extending a specified restriction would be a sum of equations on $D'$ supported inside $D$ and violated there.

In particular one can set a single mark to one, all others to zero. No actual solution extends it. All these local tests do. This also works after requiring **any subset of the other marks** to be zero. We will reserve one mark per list for this use throughout.

## A graph of binary edge labels

Build a simple subcubic graph as follows. A variable has a cycle with one vertex per occurrence. At an occurrence the two cycle incidences and its check incidence carry the same bit. Implement a check by three trivalent parity vertices in a path. The two end vertices take two occurrence wires each, the middle vertex one. All three sums are zero. An internal wire is forced to the sum on its pair of occurrences. The middle sum is then the original check. Use separate occurrences even if a variable is repeated within a check. Each edge may be subdivided with any number of equality vertices.

Write $`L_u`$ for the resulting space of admitted incidence vectors at each vertex, extended by zero on all nonparticipating positions. A family of members agreeing on every edge must be zero, by property 1 and the determinations just described. Even a family disagreeing on **exactly one** edge is impossible. A mismatch on a variable cycle contradicts equality around it. Otherwise every variable is constant on its cycle. Summing the three check equations through subdivisions would give exactly one violated check. This contradicts the even total count $5d$ of each variable.

For a partial assignment use the same wire rules, computing the two internal sums from their pairs. To supply an arbitrary set of $j$ physical sites one needs at most $5j$ variables by requesting the entire associated check when needed. Take the union of these fixed requests, so enlarging the domain only enlarges the requests. Project the partial families above to these sites. The families extend and restrict, since one can retain a choice of preimage and extend that choice. They obey local equations and agree on every jointly observed edge. A mark bit is visible at any of its occurrence vertices and along its whole cycle. These statements apply when $`5j\le k`$.

## A second selection of edges

Select the incidence wires and internal wires of all checks and just the matched alternating edges of each variable cycle, including all subdivisions of selected edges. Write $`D_0`$ for this graph. Its incidence vector at every vertex annihilates $`L_u`$. At a copy it uses two positions, at a parity vertex three. The following nonempty coset of edge assignments $p$ on the **entire** subcubic graph $R$ will be useful.

```math
\sum_{e\ni u,\ e\in D_0} p_e=\deg_R(u)\pmod2 .
\qquad (1)
```

For example put one on every occurrence-to-check wire and every internal check wire, zero on all variable cycles, and carry each bit through all subdivisions. Then each check vertex has three selected ones. At occurrences just the selected spoke contributes one.

### Projection of the coset

Suppose at most $r$ edge bits are inspected, $`5r\le\sqrt n`$ and $`40r\le k`$. A difference given by the partial strategies, with its needed variables recorded, lies on those bits in the projection of the translation space of (1). In particular this holds on the incidences of any $b$ sites with $r=4b$ and the indicated slack. Here the starting partial choice can be taken just on the variables needed for the inspected bits, at most $5r$. This includes any restriction of a larger strategy.

To prove this, the unselected coordinates are free. A prescription on the inspected selected edges extends to an even subgraph of $`D_0`$ exactly when it sums to zero on every cut contained in those edges. Indeed the required parities on uninspected edges must have even total in each component they form, which suffices by a spanning tree there.

Take such a cut. Map each check to its middle vertex. Each matched pair gives a walk between those two centers using the corresponding arms, through the two occurrence vertices. These walks use any physical edge at most five times. Consequently at most $5r$ pairs cross between center sides. Select the side with at most $5r$ centers by property 3. Extend the partial strategy to include all variables of these checks, costing at most another $25r$ variables. Fill the remaining variables arbitrarily and evaluate all wires by the indicated sums. This produces even incidence in $`D_0`$ at every vertex except possibly middle vertices of unchecked equations. There are no such exceptions on the chosen side. Hence the inspected cut sums to zero. Different cuts can use different extensions, since the inspected bits were fixed throughout. This proves the projection statement.
