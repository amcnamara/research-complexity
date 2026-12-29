# Comparing the periods on the same five sheets

For independent signed slot changes on arbitrary based knot plats, take the preferred $1/15$ fillings. Each line below includes equality of the filled $S_5$ top tuples. Each period is in **half-twists**. Ring comparisons are oriented, componentwise and natural for all pullbacks through five sheets. In each row the successful positive even moduli are exactly the multiples of the entry.

| Additional requirement | Least modulus |
|---|---:|
| First Betti numbers in characteristics two, three and five | 60 |
| Ordinary rings in characteristics three and five | 60 |
| **Ordinary rings in all three characteristics** | **120** |
| Ordinary rings in all three and the integral class of each pointed connected five-cover in $`H_3(BA_4;\mathbb Z)`$ | 360 |
| Ordinary rings in all three and the integral class of its base action in $`H_3(BA_5;\mathbb Z)`$ | 1,800 |
| Ordinary rings in all three with their degree-one Bockstein maps | 1,800 |

[The upper proof](upper.md) and [the square obstruction](obstruction.md) settle the first three rows. The strengthened restriction comparison on degree one gives the same least ordinary ring period. Separately, the [particular reflected printer](printer.md) has least positive even **parameter** $60$ for this ordinary ring requirement. Neither number measures the number of twists needed to preserve the base action class in integral homology.

## What survives passage to the nonregular cover?

Use the [alignment calculation](../../reports/2026-12-29-160405-alignment.md#comparing-two-solid-tori) at `7fecca1d2b57e85230341ed154f57f7536a72b3e`. Here is the dependency and how it changes upstairs. For a connected action $`\rho`$ on $Y$, put $`\gamma=(B\rho)_*[Y]`$. Fix sheet one and write $H$ for its stabilizer $`A_4\subset A_5`$. The connected five-cover $W$ is pulled back from $`BH\to BA_5`$. Its classifying map to $BH$ records the restricted action on the subgroup for that sheet. The integral pushforward of $[W]$ is

```math
\widetilde{\gamma}=\mathrm{tr}^{A_5}_{H}\gamma,\qquad
(B\iota)_*\widetilde{\gamma}=5\gamma ,
```

where $`\iota`$ is inclusion. This follows by summing lifts of fundamental chains in the pullback square. It needs no normality of $H$. A different distinguished sheet gives the corresponding conjugate subgroup. Transfer is injective on the two- and three-primary parts. It kills the five-primary part since positive-degree homology of $BH$ is annihilated by $12$, by transfer to the trivial group.

For clarity, the alignment input compares the two glued solid tori on the base. If the absolute slope determinant is $N$ and the core image has order $f$, then $`f\mid N`$. For $`N\gt0`$ the local class factors through $`C_N\to C_f`$, and vanishes there exactly when $`f^2\mid N`$. Indeed the glued lens space gives a generator in degree three of $`BC_N`$. Dually the map on degree-four integral cohomology sends the square of a character generator to $`(N/f)^2`$ times a generator up to a unit. The zero-determinant case factors through an infinite cyclic group. For a prime-order subgroup of $`A_5`$ the local class survives inclusion if nonzero. The rotation representation, complexified and restricted to that subgroup, has weights $`0,a,-a`$ with $a$ a unit modulo the prime. Its second Chern class hence restricts to a generator in degree four. See the [alignment proof of necessity](../../reports/2026-12-29-160405-alignment.md#why-each-extra-factor-is-needed) for the cyclic duality argument.

With $`30\mid d`$ for the signed full twists, the knot torus has image order at most two and determinant divisible by four. Only the crossing circles contribute. Image orders there are $1,2,3,5$. Requiring all base classes to agree therefore costs $`\mathrm{lcm}(30,4,9,25)=900`$ full twists. Requiring the pointed cover classes costs only $`\mathrm{lcm}(30,4,9)=180`$. Necessity follows by the three separate slots below. These are respectively $1800$ and $360$ half-twists. The ordinary ring comparisons at both moduli already follow from $`120\mid360`$.

## Actual slots and cancellation

Use [the adjustable six-plat](../framed-period/sharp.md) at `99227fa4c09bfe7ecdf8caad4b58339b8cbc9523`. With $`C=(2,3,4,5,3,4)`$ its word is

```math
K(d_0,p_0,q_0)=C\,R_1^{-1}R_2^{d_0}R_1\,R_1^{p_0}R_2^{q_0}\,C^{-1} .
```

Start with $K(30,3,5)$ and top tuple $`(21435,21543,34125)`$. The three slot products have orders two, three and five, respectively. Change **one** exponent in that order. In the table every case has Betti numbers $`(2,2,1)`$ over the three fields. An entry in the class columns gives the order of the difference, with a dash for equality. The square column gives the rank of $`x\mapsto x^2`$ over the binary field. The last column gives the rank of the connecting map modulo three defined below.

| Exponents | Base difference | Cover difference | Square | Modulo-three obstruction |
|---|---:|---:|---:|---:|
| $`(30,3,5)`$ | — | — | 1 | 1 |
| $`(90,3,5)`$ | 2 | 2 | 1 | 2 |
| $`(150,3,5)`$ | — | — | 1 | 2 |
| $`(30,63,5)`$ | 3 | 3 | 2 | 0 |
| $`(30,123,5)`$ | 3 | 3 | 1 | 1 |
| $`(30,3,65)`$ | 5 | — | 1 | 1 |
| $`(30,3,125)`$ | 5 | — | 1 | 1 |

The class columns follow by the integral argument. The Betti and rank columns come from [the lifted relator replay](witness.py). In particular, the move from $3$ to $63$ changes the binary square even though the lifted circle lengths are all odd, so restriction on binary degree one agrees. The move from $3$ to $123$ changes the integral class even upstairs while preserving the ordinary rings. The first slot at $150$ shows that equality of both integral classes on this action and its cover does not ensure identical lifting modulo nine.

## A separate comparison with coefficient lifting

For a prime $p$, let $`\delta_p:H^1(-;\mathbb F_p)\to H^2(-;\mathbb F_p)`$ be the connecting map from

```math
0\longrightarrow\mathbb Z/p\longrightarrow\mathbb Z/p^2
\longrightarrow\mathbb Z/p\longrightarrow0
```

with the first map multiplication by $p$ on representatives. It measures the failure of degree-one classes to lift. For $p=2$ it is the square. For $p=3,5$, demanding the ring with this additional map at that prime has least half-twist modulus $60p$.

**Upper bound.** Suppose $`30p\mid d`$ on all circles, with $p$ odd here. In the local cancellation argument of [the ring proof](upper.md#triples-and-all-pullbacks), evaluate $`x\smile\delta_p y`$ for two common degree-one classes extended to the union of both fillings. Naturality of the connecting map allows the same subtraction of local pairs. On the knot pairs and on every circle cycle of length different from $p$, the order is divisible by $`p^2`$ or infinite. Thus every local character lifts. On a cycle of length $p$, both characters restrict to zero, by the meridian-cycle calculation in the upper proof. All local terms vanish. The perfect pairing of degrees one and two now identifies $`\delta_p`$ itself under the same natural comparison.

**Lower bound with no class difference on either space.** Prepend $`V R_1^e V^{-1}`$ to $K(30,3,5)$ with $`V=(2,3,4,4,-3,-2)`$. Use the same top tuple, comparing $e=0$ with $e=-240$. The prefix preserves the strand permutation. At entry to the slot both permutation labels are $21435$ and the strands have opposite directions. Indeed the second label passes under the cancelling middle pair and then through the square on commuting involutions, returning past the pair. Thus the circle has trivial permutation and zero linking number. The integral classes agree by the local calculation. All three ordinary rings agree by the slot theorem.

Nevertheless the ranks of $`(\delta_3,\delta_5)`$ change from $`(1,1)`$ to $`(2,0)`$. Here is a reproducible certificate. As in [the binary witness](obstruction.md#the-relation-matrices), use three upper generators in order, the last now called $b$, and gauge away the edges starting at sheets one and three of the first generator, sheet three of the second and sheet one of the last. They connect $`1,2`$, $`3,4`$, $`3,5`$ and $`1,3`$. Let $F$ be the resulting integer relation matrix with 20 rows and 11 columns. The first three relators are lower pair products and the fourth is the preferred filling. The two writhes are $38$ and $278$.

For each prime take the following rows and columns as a square minor, numbering from one.

| Prime | Rows | Columns | Free columns |
|---|---|---|---|
| 3 | $`1,2,3,4,5,6,7,16,20`$ | $`1,2,3,4,6,7,8,9,11`$ | $`5,10`$ |
| 5 | $`1,2,3,4,5,6,7,8,16,20`$ | $`1,2,3,4,5,6,7,8,9,11`$ | $10$ |

Each minor is invertible modulo $p$ and its size equals the rank of $F$ modulo $p$. For each free coordinate choose a column $z$ with that free coordinate one and the other free coordinates zero, solving the selected rows modulo $`p^2`$. The columns reduce to a basis of $`H^1(-;\mathbb F_p)`$. The obstruction is represented by the residual column $`Fz/p\bmod p`$. Its selected entries are zero. Changing a lift adds an element of the image of $F$ modulo $p$. That image restricts injectively to the selected rows, so it intersects the residual span trivially. Thus the residual rank is the obstruction rank.

* At three, the free column five has residual entries two at row eight and one at rows 13, 18 and 19 in both diagrams. The free column ten gives zero in the first and two at rows 18 and 19 in the second.
* At five, the free column ten has residual entries two at rows 18 and 19 in the first and zero in the second. All unspecified entries vanish.

[operations.py](operations.py) includes the explicit columns and checks the minors, supports and ranks. It cross-checks by eliminating unit pivots in the ungauged relation matrix modulo $`p^2`$ and counting the independent remaining rows after division by $p$. This latter method also gives the last column of the alignment table.

Any universal period already has the form $60c$ by the action condition. If $`p\nmid c`$, integer combinations of this period and the sufficient $60p$ realize a change by $-240$. Signed changes are allowed, and comparisons compose on the fixed tuples. The example therefore forces $`60p`$. Including binary products gives $`\mathrm{lcm}(120,180,300)=1800`$ simultaneously. This matches the numerical base-class period for a different reason, as the last example illustrates.

## Sources, checks and remaining review

[Gilmer, AGT 7 (2007), Theorem 2.7 and Proposition 2.8](https://msp.org/agt/2007/7-4/agt-v7-n4-p04-p.pdf#page=4) gives odd ring and exponent-quotient invariance under weak congruence. [Gilmer, 0711.2673v1, Theorem 2 and Proposition 3](https://arxiv.org/pdf/0711.2673v1#page=2) gives even triple equality only after reducing from $d$ to $d/2$, with inputs over $`\mathbb Z/d`$. At four this misses binary classes that do not lift. Here we compare all inputs by cancellation on the paired lifts and test obstructions on actual filled knot covers. The elementary lens-space example in that paper alone would not settle this question.

For context see [Cochran, Gerges and Orr, v1, Theorem 3.1](https://arxiv.org/pdf/math/9809163v1#page=14) and [Massuyeau, Theorem 3.10](https://www.numdam.org/item/10.5802/wbln.38.pdf#page=29) on surgery equivalence, linking and triples with a first homology identification. [Kayali, v2, Theorems A and B](https://arxiv.org/pdf/2604.13999v2#page=2) computes triple forms using Heegaard diagrams. Our decision concerns the simultaneous modulus of a particular based operation on all the indicated covers. Standard inputs for duality, lifting, cyclic cohomology and transfer are in [Hatcher, Algebraic Topology, Theorems 3.30 and 3.43, Examples 3.41 and 3E.2, §3.G](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf).

I searched program and historical text, semantic results and the offline academic graph, and checked public primary statements. The index used arXiv 316 with changes through December 29, 2026, November 10, 2026 S2AG CS with both endpoints retained and citing year at least 2020, and July 2026 Crossref-to-arXiv links. I checked both citation directions under the preprint and publication identifiers of both Gilmer papers and the three surgery and triple-form comparisons. The indexed editions included math/0612282v6, 0711.2673v1, math/9809163v1, 2301.12428v3 and 2604.13999v2. The December 29 OpenAlex updates on the two Gilmer publication identifiers returned nine and one incoming records respectively. Outgoing updates were unavailable and the Semantic Scholar retry on 0711.2673 was throttled. Non-CS citations and journal revisions are incompletely covered. Priority is open.

For the alignment and additional comparisons run these from the repository root with Python 3.12 or later.

```sh
d=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/ring-period
python3 -B "$d/witness.py"
python3 -B "$d/operations.py"
```

The [Lean replay](obstruction.md#verification) verifies the principal binary witness arithmetic. The printer and odd-prime refinements have Python evidence. The topological arguments here await independent review. The most important review test is to vary signs and basings at the crossing circle and check the restrictions on each lifted cycle before invoking duality. No higher sheet bound or general lower bound for arbitrary geometric constructions follows.
