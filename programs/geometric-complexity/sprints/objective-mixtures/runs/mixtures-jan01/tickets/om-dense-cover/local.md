# A small set of labels must expose changes throughout the edge space

DENSE · [faces](../../../../../../OBLIGATIONS.md) · author theorem. Use [the direct triple prices](order.md#1-prices-and-contacts). This strengthens the [simultaneous direction test](../om-dense-triples/spaces.md) by restricting **which** directions matter. It uses the [cubic dichotomy](cells.md) at `b7b337514f2f8791a749fa90eebc3f0a92d84481`. No hypothesis of a pure subdivision is imposed on $R$ here.

Let $`p=\binom N2`$ and assume

```math
                        \mathrm{xc}(R),H(R)\le C N^2\log N.            \qquad (1)
```

A price-cell vertex means a vertex of a closed optimizer cell on the hull of physical triple prices. A nonpure one is new. Count an edge direction of $R$ at a new vertex $y$ only if

1. the edge lies in the maximizing face at $y$, and two triples of positive mass in a representation of $y$ evaluate with opposite strict signs on the direction,
2. the same edge lies in a maximizing face at a legal price with every physical pair frequency **positive and pairwise distinct**.

The first requirement makes this a genuine change of slope. Transfer a small mass between the two triples in either direction. The one-sided slopes of the support are different, since the two endpoints have different derivatives there. They need not be the only tied points.

**Theorem.** If $M$ linear spaces cover the directions counted this way, then some space has codimension at most

```math
               O_C\big(N^{5/3}\log^{1/3}N\ \ln(2MN)\big)               \qquad (2)
```

in the full edge space. In fact it suffices to count edges for which, in a minimum-size representation of $y$, opposite evaluations occur on two distinct nontight patterns of one and the same repeated labeling. The labeling can depend on the edge and $y$.

Three consequences illustrate the restriction.

* If all new vertices are on segments between two pure triples, then on **one segment involving at most six labels** the span of the counted directions has dimension $`p-O_C(N^{5/3}\log^{4/3}N)`$. The span may include arbitrarily many distinct changes of slope at different positions of the same segment. If each segment has polynomially many breakpoints, a single maximizing face at a breakpoint must already have at least this dimension, with constants also depending on the polynomial.
* Without the segment restriction, either some new vertex uses at least $`\Omega_C(N^{1/3}/\log^{4/3} N)`$ physical labels, or on a set of at most that order of labels the counted directions span at least $`p/2`$ dimensions.
* Regardless of the support sizes, a fixed fractional dimension shortfall on every maximizing face at a new vertex requires $`\exp(\Omega_C(N^{1/3}/\log^{1/3}N))`$ such vertices, with the constant depending also on the fractional shortfall.

These are implications of (1). They neither price the reuse of those directions nor exclude arbitrary redesign.

## 1. A face of prices from repeated signs

Use three disjoint banks of $n$ free bits each and choose an orientation of each bit. Both signs of each bank bit must be present among physical labels. Extra labels may be constants or signed copies of any bits. Call a triple a bank triple when it has one label in each bank and its three signs are the chosen orientations or their simultaneous reversal. Write $A$ for the list of all tight triples of the labeling, including opposite constant pairs.

The hull of the prices of $A$ and the bank triples is an exposed face of the physical price hull. Indeed test all words in which two of the banks, in their chosen orientations, are fixed to opposite constants. Include all choices of the two banks, both orders of the constants, and every assignment elsewhere. The **sum** of their monochromatic losses is a nonnegative linear reading. Its zero triples include both lists.

Conversely, any nontight triple can be made monochromatic on some assignment. If it misses two banks keep its satisfying values and prescribe the missing banks. If it meets only two banks, one of them has just one label in the triple. Set that whole bank consistently with a satisfying assignment, the missing bank oppositely, and leave the other bank free. This works also with an additional constant in the triple. If it meets all three and its signs disagree relative to the chosen orientations, fix two with opposite signs to opposite bank values so their labels agree, then choose the third bit to match. This proves the face assertion.

On this face project linearly by taking, between each pair of bits in different banks, the sum of the corresponding physical edge entries times the product of the two signs relative to the chosen orientations. Each tight atom projects to zero. Each bank atom projects to its **ordinary three-edge indicator** on the three bit indices. Therefore the sum of the projected entries divided by three is the mass of bank atoms in every representation. If positive, normalize by this mass and denote the resulting price by $`\pi y`$. In contrast to a disjoint restriction, the same physical labels can appear in both kinds of atoms here.

## 2. Reading the conditioned cells

Let $`\mu`$ be a generic law of positive mass on the entire tight list. Its maximizing face $F$ agrees on every tight reading. For each of the $`3n`$ bits retain one physical label with the chosen sign. Restrict $F$ to the edge coordinates on these representatives, forming an actual projected body $S$.

For $`q,w\in F`$ the difference $`E=w-q`$ vanishes on each tight triple. Hence at every bank atom its reading agrees with its reading on the selected representative triple. Indeed the [opposite-copy identity](erasure.md#3-a-small-space-of-invisible-changes) restricted to the signed labels of the bank bits gives on distinct bits

```math
                        E_{ij}=s_i s_j T_{ab}-g/2 .
```

Here $`s_i`$ is the sign in the chosen orientation. This ignores extra labels and holds with unequal copy counts. The three sign products are all positive on every permitted representative of the pattern. In particular on the face of section 1, comparing **points of $F$** gives exactly the projected comparison times the bank mass.

We have $`\mathrm{xc}(S)\le\mathrm{xc}(R)`$ and $`H(S)\le H(R)`$. For the first use a free equation exposing $F$ and project. For the second take any labeling and any finite list of usable laws with a common winner on the representative labels. Substitute their literals or constants into the original bit assignment so the chosen representatives carry precisely the new labels. Leave other free bits fixed. Every old tight triple remains tight. Use a common preimage in $F$ and mix a sufficiently small positive fraction of each new law separately into $`\mu`$. The preimage still wins against $F$ and all other vertices have a strict initial deficit. Every tested pattern is retained. This uses the full contact count, including arbitrary changes of the labeling.

Now restrict the prices on $S$ to the tripartite hull, with one chosen representative in each bank. If the cells there have only original tripartite vertices, then

```math
                    \max\{\mathrm{xc}(S),H(S)\}\ge c n^3              \qquad (3)
```

for a universal $`c\gt0`$ at all sufficiently large $n$. This is precisely [sections 2–6 of the pure-cell proof](cells.md#2-a-discrepancy-on-eight-triples) starting with the designated banks. Its zero-discrepancy case uses only distinct free labels on the remaining banks. Its positive case uses only tripartite prices throughout, including every added background. A nontripartite physical price is never needed for interpolation in that proof.

Choose $`n=\lceil C_1 N^{2/3}\log^{1/3}N\rceil`$ with $`C_1`$ sufficiently large depending on $C$. By (1) and (3) there is a **nonpure** vertex $b$ of a tripartite cell of $S$. Choose a vertex $q$ of $F$ over the defining projected vertex. Intersect its global cell with the exposed price face from section 1, giving $K$. Its vertices are global cell vertices. As in [the normalized projection argument](segments.md#1-projection-from-an-exposed-face), the conditioned cell is the hull of the projections $`\pi y`$ of vertices of $K$ with positive bank mass. One inclusion follows by comparing inside $F$. For the other, mix any price in that conditioned cell on the chosen representatives into $`\mu`$ at a sufficiently small positive fraction, then decompose in $K$ and weight its terms by their bank masses.

Consequently there is a global cell vertex $y$ with $`\pi y=b`$. It cannot be pure. **Every** decomposition of $y$ uses only the tight and bank lists, with at least two distinct bank patterns. If all new vertices use at most two atoms, any two-atom representation of this $y$ uses only bank atoms, with no tight atom. Its physical representatives need not be the ones used in the definition of $S$.

## 3. An actual crossing edge with both contacts

Let $`F'`$ be the face of $F$ maximizing at the representative reading of $b$. It contains $q$. The comparison identity in section 2 gives equality with $q$ at $y$ for **all** points of $`F'`$. Hence they all win there on $R$. The face $`F'`$ is also the maximizing face of $R$ when a sufficiently small positive part of $y$ is mixed into $`\mu`$.

Fix a decomposition of $y$ with the fewest positive atoms. At least one pair of winners on $`F'`$ must differ on a bank atom of that decomposition. Otherwise all their comparisons with $q$ vanish separately on each supported projected triple, by the same identity. Moving some projected mass between two distinct supported bit triples, in both directions, then keeps $q$ optimal on $F$ for sufficiently small steps. All losing vertices have a strict deficit. This contradicts extremality of $b$ in its cell.

The vertex graph of $`F'`$ is connected, so some edge of that face changes the indicated reading. It is an edge of $R$. Its direction vanishes on all tight triples and on $y$, so its readings have both strict signs on the supported bank atoms. The argument gives an edge for any specified representation. The edge may depend on that choice.
For the simultaneous choice below all physical labels are on the $`3n`$ bits with at least two copies of each sign. Then the positive tight law has every physical edge present. Its frequencies can be made pairwise distinct by genericity. Given one edge and any different edge, the first has at least two possible third labels giving a tight atom, and at most one can introduce the second edge. The strict ordering persists at the small mixture exposing $`F'`$. This proves both required contacts for the same edge. In the segment case the two-atom representation is unique and the first contact is a breakpoint between its endpoints.

## 4. The simultaneous bound

Let $`m=3n`$ and $`L=\lceil2m\ln(64MN^3)\rceil`$. Suppose the claimed cover has every space of codimension at least $`2NL+1`$. Before choosing any labeling use the [simultaneous pivot estimate](fiber.md#2-a-placement-that-also-meets-the-frequency-constraints) at `f961d0115314dbc7ec023047331db658a7375bcd` on these fixed spaces. Only the signed class sizes and the trivial intersection condition are needed. To spell out the application, take each physical label independently uniformly among $`2m`$ signed classes. For large $N$,

```math
                         N/(2m)\ge10^5\ln(32N).
```

The class count estimate there gives at least two copies of every sign except on an event of probability below $`1/4`$. For each space drop at most one annihilating equation to retain only coefficient sums zero. The estimate uses $L$ separate pivot rows with at least $L$ earlier pivots per row. The probability of failed spanning or nontrivial remaining form, with all signs present, summed over the spaces, is at most

```math
                      M(Nm+m^2)e^{-L/(2m)}\lt1/4 .
```

No first measurement or quotient by a measurement is taken here. This gives one placement with at least two copies per sign such that every space intersects the annihilator of the full tight list trivially. Split its bits into the three banks, choose any orientations and take the generic tight law. Sections 2 and 3 give a counted nonzero direction in that very annihilator. This contradicts the cover. Substituting $m$ and $L$ proves (2).

## 5. Deductions and scope

For the segment assertion take the span separately for each of at most $`N^6`$ pairs of physical triples. The edge proof always produces a genuine breakpoint on that very segment. If there are only polynomially many breakpoints per segment, use the space of differences of winners at each breakpoint instead. A segment is itself a price face, so each interior breakpoint is a global cell vertex.

For the label count take an integer $u$ and suppose every new vertex uses at most $u$ physical labels. This support is intrinsic to the price, by its singleton readings. Group the directions by label sets and take one space per set, using at most $`(N+1)^u`$ spaces. For $`u=\lfloor c_1 N^{1/3}/\log^{4/3}N\rfloor`$ with small enough $`c_1\gt0`$ depending on $C$, (2) gives a space of dimension at least $`p/2`$. Finally apply (2) with one difference space per maximizing face of a new vertex to obtain the third consequence.

The argument needs actual changes of slope, not just edges of high-dimensional fibers over the projection. It still gives no rule charging a large span along one segment to extra inequalities above the counting order. The [two-level switching control](switch.md) illustrates this type of gap on a different family of prices, without satisfying the present hypothesis on contacts.
