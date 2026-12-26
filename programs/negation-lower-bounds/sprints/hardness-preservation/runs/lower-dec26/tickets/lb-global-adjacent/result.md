# Adjacent degrees and the cost of common components

**GLOBAL · candidate for [global](../../../../../../OBLIGATIONS.md).** The unrestricted polynomial bound is open. The simultaneous pin conditions can all hold through logarithmically many pins at an actual gate cutoff proportional to the number of edge inputs, even on polynomially separable pairs. At arbitrarily high polynomial cutoffs a stronger version of the test is equivalent to the original question. For lower graphs of bounded component order the remaining cost can be isolated exactly. It is the price of adjoining many identical components to both sides of a comparison that by itself takes polynomially many positive gates. A [single pair per scale](#one-auxiliary-pair-at-each-scale) suffices to test a concrete subfamily.

## Model and conclusions

Fix $`r\ge1`$ and $`C\gt0`$. The lower graph $A$ has all degrees in $`\{r,r+1\}`$. The upper graph $B$ has $d$ more edges on the same $n$ vertices, with $`0\le d\le C\log_2 N`$, $`N=\binom n2`$, and contains no copy of $A$. Use one binary AND and OR circuit accepting **every** labelling of $A$ and rejecting **every** labelling of $B$, unrestricted elsewhere. Count gates once, allowing free wires, constants, inputs and fan-out, arbitrary depth, sharing and nonuniform redesign for the pair. Polynomial price means a common exponent at each fixed choice of the parameters. The [ordinary fixed-template premise](https://github.com/amcnamara/research-complexity/blob/b15465a734400869584c53d8e7ca4b4048d11c89/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/star.md#the-equal-weight-case-already-contains-one-test-against-all-alternatives) permits NOT in a separate recognition bound. The uses of it here follow already from the degree hypotheses after the elementary cases, as shown below.

### Where the price is polynomial

Let $a,b$ be the numbers of vertices of degree at least $`r+1`$ in $A,B$ respectively. Minimum degree and high-count thresholds handle minimum degree below $r$ in $B$ or $`b\lt a`$. Otherwise put $`g=b-a`$ and let $E$ be the total degree excess above $`r+1`$ in $B$. [The two degree lists (1)–(6)](height.md) give

```math
g+E=2d,\qquad
P(A,B)\le n^{O_r(1)}\left(1+\binom bg\right)^2 2^{2(r+2)d}.
```

Guessing the high set by positive permissions leaves total degree slack $`2d`$ at the edge stage. Omitting a present edge requires slack at both endpoints. Thus at most $`(r+2)d`$ edges can be omitted once the list is fixed. Two residue tables recover both signs at the required words. The price is polynomial for bounded $g$, for $`b=O(\log n)`$, or by a separate count when only $`O(\log n)`$ edges join two high vertices of $A$. This covers either regular lower degree. A growing number of promotions among linearly many eligible high targets is the difficult case. The reverse count (6) can still pay for choosing $d$ missing edges from a set of size quadratic in $d$.

### Where local tests stop

Start with [the anchored conditions (20)–(21)](https://github.com/amcnamara/research-complexity/blob/934548d010ba43b48457859966305c9cad52d0c5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-lift/pins.md#states-and-conclusion), with the nonnegative surplus as in the model above. A state pairs some vertices at common physical labels. A gain maps a nonedge to an edge. A promotion maps a vertex of degree $r$ to a high one. Keep a single collection containing the empty state, closed under restriction, admitting a bijection of all free vertices whose individual extensions stay in the collection. Require edge preservation, fewer than $d$ pinned gains, no high to low match and anchored price greater than $s$ at every state.

In each direction with two places free, count possible gain positions witnessed by retained extensions. The binomial coefficient choosing the outstanding number of gains from those positions must exceed $H$. With one place free impose also [the new promotion condition (4)](height.md#a-stronger-condition-on-the-common-collection-of-pins), requiring the analogous number of choices of outstanding promoted targets to exceed $J$. At fixed pin bound and polynomial cutoffs, deleting the empty state gives a polynomial circuit by sharing all earlier replies on the unchanged physical input.

For **every** fixed $r,C$ the following budgets are attained together on infinitely many pairs, for some constants $`\alpha,\beta,\gamma\gt0`$.

```math
k=\lfloor\alpha\log_2 n\rfloor,\qquad
s=\lfloor\beta N\rfloor,\qquad
H=J=\lfloor n^{\gamma\log_2 n}\rfloor .
```

| Evidence | What survives | Independent price information |
|---|---|---|
| [Connected examples (7)–(8)](footprint.md) for $`r\ge2`$ | Both sides connected, two degree levels on both, linear choices in both directions | Polynomial separator by isolating a cyclic part. A longer forward strategy implies an exponential orbit for a gate table. |
| [Odd components (9)–(10)](pairs.md) for $`r=1`$ | Both lower degrees linear in number, upper degree at most eight | Polynomial separator by a subset table on the vertices on four-cycles. |
| [Six stars (15)–(19)](stars.md) | Bounded components, both sides adjacent, quadratic source choices, positive fractional counts after reservations | Odd multiplicities block a full integral packing. Polynomial price unresolved. |
| [Three short paths (23)–(28)](five.md) | The same abundance with only three component types on both sides | Even fractional counts of full placements can fail by logarithmic order. Polynomial price unresolved. |

In each row a small set of inspected input bits allows relabellings ordering those bits even with the pins fixed. This gives the price cutoff above. Reading all inputs ends this particular argument. In [the gate comparison (20)–(22)](gates.md), a forward game through $k$ pins forces at least $`\binom n{\lfloor k/2\rfloor+1}`$ distinct relabellings of one actual gate's table on the promise, for $`6\le k\le n/4`$. For each fixed integer $`j\ge3`$ in (21), even after merging equal tables, one backwards traversal must contain $`\Omega_j(k)`$ gates with at least $`\binom nj`$ translates each. This extends [SYNTH's two-way transfer](https://github.com/amcnamara/research-complexity/blob/4d8bad3df2c8e5c096185c9f2b75cb20eac9f25e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-invariants/transfer.md) to inequalities under forward preservation and positive gates. Charging all translates needs closure. The connected polynomial controls preclude that charge for arbitrary redesign.

### The full polynomial quantifier

[Normalization (11)–(14)](normalize.md) preserves every compatible anchored price up to additive polynomial overhead. Fix any $`c\gt0`$, $`0\lt\theta,\eta\lt1`$. To prove the bound for all fixed logarithmic constants it suffices to treat exact surplus $`\lfloor c\log_2\binom v2\rfloor`$ at order $v$, with $`E\le\eta d`$ and both low counts of order $`v^\theta`$. Equivalently, on this class rule out simultaneous collections for some fixed $`k\ge2`$ and $`s=H=J=\lceil v^p\rceil`$ at some fixed $`p\ge1`$, even when additionally requiring linearly many target positions and $`\Omega(v^{2\theta})`$ source pairs with the explicit constants there.

If the bound fails, the construction produces collections at every such fixed budget eventually along a sequence. The construction preserves the unknown original price by substitution. Abundant positions can arise elsewhere. Conversely a polynomial upper bound precludes the required price at the empty state for a sufficiently large $p$. The unconditional examples give no such superpolynomial sequence.

## What cancellation would have to preserve

[The walk argument (29)–(32)](walks.md) gives a further restriction with no upper degree assumption. At any fixed radius $j$, either a polynomial positive test separates, or a bijection matches all but at most

```math
2d\left((r+2)^{j+1}-(r+1)^{j+1}\right)
```

vertices to identical induced rooted balls of radius $j$. Sum the largest $`r+2`$ incoming counts at each level. The extra place detects a strictly larger neighbourhood and controls how much high target degrees can contribute. There is also a growing-depth statement for walk trees.

If all lower components have order at most a constant $b_0$, cancel equal components. Except when a polynomial test already separates, at most $`O_{r,b_0}(d)`$ vertices remain on each side. The residual pair has no containment and costs polynomial size in the original order by a subset recurrence. Equation (32) shows that the **entire bounded-component case** is equivalent to bounding the cost after adding the same large multiplicity of every allowed bounded connected type to both sides. Cancellation of components is valid for containment. A circuit still has to work on unknown labellings of their union with the residual pair.

A concrete test already remains on paths of orders two, three and five. Let $T$ be the target surplus in fives. Write the source excesses in twos and threes as $`T+3u`$ and $`T-2u`$. Here $`u\ne0`$. With full local validity at touched components, the exact maximum number of pins for the extension game is $`\max(0,T-4|u|+1)`$. Dropping local validity costs at most five more pins. Thus an upper bound on $`T-4|u|`$ gives a polynomial separator. [The remaining list (27)](five.md#a-list-sufficient-for-the-whole-three-type-class) uses only logarithmically many pairs per scale. On this class, for all fixed logarithmic constants, polynomial price is equivalent to [producing both bit signs of the maximum matching size](five.md#the-remaining-circuit-question-is-one-statistic-on-ordinary-paths) on those ordinary path unions in any known interval of logarithmic edge-count width. The same regime holds for their products with any fixed clique.

## One auxiliary pair at each scale

The [short path reductions (33)–(38)](ports.md) give a common sufficient test for (27) and a necessary one for the assigned upper bound at each fixed $`r\ge2`$. Use disjoint unions of paths $`P_i`$ of orders $`i=1,2,3`$, now allowing isolated vertices. Let $`\mu`$ count components with an edge. It equals the maximum matching size on this promise. Ask only for increasing thresholds of $`\mu`$ on any known logarithmic band of edge counts, with a common polynomial price for each fixed width constant.

Equation (33) uses two positive maps of the paths of orders two, three and five, so that a difference of either sign in their matching size can be tested by this one direction of comparison. Equations (35)–(38) give an equivalence between the auxiliary test and the price of concrete adjacent-degree pairs made of linked trees with five-cycles at the leaves. A triple may have logarithmically many possible shapes after the substitution. The proof balances all the shape counts with a positive residue table using the small total difference between the two histograms.

**One pair suffices per scale.** Fix any integer $`h\ge1`$, independent of the tree height in (35). At integer scale $`z\ge1`$ put $`M=2^{hz}`$. The auxiliary test is equivalent to polynomial price, measured in graph order, for the single sequence

```math
\begin{aligned}
 A_z&=(M+z-1)P_1\sqcup(M+z+2)P_2\sqcup M P_3,\\[0pt]
 B_z&=M P_1\sqcup M P_2\sqcup(M+z+1)P_3 . \qquad (39)
\end{aligned}
```

Both orders are $`6M+3z+3`$. The respective edge counts are $`3M+z+2`$ and $`3M+2z+2`$, and the respective values of $`\mu`$ are $`2M+z+2`$ and $`2M+z+1`$. This strict drop precludes containment. Thus one auxiliary threshold on a band of width $z$ separates. Increasing the fixed $h$ makes the logarithmic width constant as small as desired.

For the converse use [the count equations (34)](ports.md#the-only-auxiliary-pairs-needed). Compare two triples of multiplicities $`a_i,b_i`$ at order $`n\ge2`$. We need only drops $`1\le k=\mu(A)-\mu(B)\le d`$ with edge surplus $`d=O(\log n)`$. Negative surplus and larger drops are handled by edge and nonisolated vertex thresholds respectively.

1. Adjoin $`k-1`$ pairs of isolated vertices below and the same number of single edges above. This leaves a drop of one and surplus $`d'=d+k-1`$.
2. Set $`z=d'+\lceil\log_2 n\rceil+1`$. Adjoin $`z-d'`$ copies of an isolate and an edge below and a three above. Joining the isolate to one endpoint increases the surplus by one per copy and preserves the drop.
3. Add common copies to raise the upper isolate count $`b_1`$, the upper single-edge component count $`b_2+k-1`$ and the lower three count $`a_3`$ each to $M$. They fit since each is at most $`n+k\le2n`$ and $`M\ge2n`$. The drop of one and surplus $z$ now force exactly (39) by (34).

The new order is polynomial in $n$ at fixed $h$ and width constant. Feed the original edge bits to the old positions and set the other inputs to the **lower** added pattern with all cross edges absent. Every lower labelling yields an exact copy of $`A_z`$. The added pattern embeds in the upper one, so every upper labelling yields a subgraph of a copy of $`B_z`$ and is rejected by positivity. The polynomially many comparisons suffice for every threshold by the union of intersections preceding (34). This proves the equivalence. Direct enumeration of triples through order 40 checks the three padding steps for all 9,800 comparisons with $`1\le k\le d`$ at $`h=1`$.

Two boundary cases of the auxiliary comparison illustrate the role of the large common counts.

* If $`b_3=O(\log n)`$, independently assign each possible edge to one of its ends uniformly. Count the vertices assigned at least one present edge. This positive count is at least $`\mu`$, and equals it on a fixed upper copy with probability $`4^{-b_3}`$ by assigning both edges of every three to its centre. By a union bound over at most $`n!`$ upper copies a polynomial list of assignments attains equality at least once on every upper copy. AND their lower thresholds at $`\mu(A)`$.
* If $`a_2`$ is bounded, enumerate all matchings $W$ of at most $`a_2`$ possible edges. Count present edges in $W$ plus present unordered pairs of incident edges with neither in $W$. On each three the contribution is exactly one since at most one of its edges belongs to $W$. On each single edge it is at most one. OR the thresholds at $`\mu(A)`$ over the polynomial list. Every lower labelling has a choice covering all its single-edge components.

Neither bound controls (39). A polynomial bound there would handle (27) and (35), leaving general (32) and unbounded components. A superpolynomial price in (39) would refute the assigned upper bound at every fixed $`r\ge2`$. The reduction back to adjacent degrees does not cover $`r=1`$, and no failure on (27) follows from a failure on (39). No lower bound on the number of NOT gates for the sprint targets follows from this ticket.

## Ordinary recognition in this scope

For the uses of signed ordinary recognition it suffices to recognize $A$ and $B$, or their complements with both input signs available. The fixed lower template is covered by [Luks, sections 2–3](https://ix.cs.uoregon.edu/~luks/iso.pdf#page=1). After the two initial degree tests, the number $m$ of incidences at vertices of $B$ above degree $`r+1`$ satisfies

```math
m\le(r+2)E\le2(r+2)d=O_{r,C}(\log n).
```

The first inequality counts each such vertex once against the excess before charging its degree. This suffices even for the reverse comparisons of (5)–(6). Here is the circuit size accounting.

* Split each of those vertices into one marked vertex per incident edge, keeping each edge on its respective ends. Remember a partition of the marked vertices by old vertex. The split graph has bounded degree. Check the relevant counts on the candidate input first with ordinary gates. Isomorphism of the originals is exactly colour-preserving isomorphism of the split graphs respecting that partition. Identifying the parts recovers all original edges, including edges split at both ends.
* On the two split graphs the ordinary bounded-degree bound supplies a colour-preserving isomorphism if one exists, before imposing the partition. Indeed a polynomial number of individualized comparisons suffices by successively fixing matching vertices. Colours reduce to bounded degree by giving each existing vertex three private leaves and one pendant path of length at least two encoding its colour. Existing vertices have degree at least four and all added vertices have degree at most two. A polynomial palette costs polynomial size. The ordinary computation can be unrolled with a common polynomial bound.
* The possible restrictions of these maps to the $m$ marked vertices form a coset of the induced automorphism group of the fixed split template. Its generators can be hardwired, since at most $`\log_2(m!)`$ generators suffice by successive doubling. Partition-respecting bijections of the marked vertices form a second coset, or are absent if the part sizes disagree. After one size-preserving alignment use permutations within parts and exchanges of equal-size parts. These descriptions have polynomial length. On this domain [Babai's coset intersection bound, abstract and section 1](https://people.cs.uchicago.edu/~laci/papers/int.pdf#page=1) costs $`\exp(O(\sqrt m\log(m+2)))`$ up to polynomial overhead, already sufficient. The [quasipolynomial bound, Theorem 1.1.1 and Corollary 1.1.2](https://people.cs.uchicago.edu/~laci/17groups/version2.1.pdf#page=5) also suffices. Empty incidence sets require no comparison.

This supplies a common ordinary polynomial price for the templates used in the nontrivial cases, for each fixed $r,C$. It grants no free signed signals inside a positive separator. In particular it does not remove the outer list cost in (2).

## Evidence and comparison

Starting revision `60620c92e968add6754940fbaba6e477b9458f35`. See the linked notes for proofs and their checks. The two residue passes build on [the feasible-word construction](https://github.com/amcnamara/research-complexity/blob/788a3d092ac571551c5224139986550532d5276c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/cards.md#identifying-a-feasible-word-using-both-signs). The graph controls use the Cai–Fürer–Immerman construction and a variant of the clique replacement reviewed by Austrin and Risse. The star idea has antecedents in the bin-packing literature. The orbit argument uses earlier symmetry results and the published transfer above. The local walk tree interpretation is classical. The price bounds, controls, threshold and reductions are proposed deductions. Independent review and priority remain open.

On 26 December 2026 the comparison used program and historical records, semantic matches, local scholarly search and public sources. Search terms included orbit separation, bounded valence, bijective games, circuit symmetry, packing, matching and tree unfolding. Coverage included the 10 November 2026 S2AG CS snapshot with citing years from 2020 and abstracts from 2018, July 2026 Crossref to arXiv links and arXiv metadata through 25 December. Citation and reference checks used preprint and publication identifiers where available, including Grohe–Neuen–Schweitzer, Austrin–Risse, Anderson–Dawar, Dawar–Wilsenach, Dell–Grohe–Rattan, Babai and Cavalar et al. Older papers, edition links, citation lists and vector coverage were incomplete. The journal DOI for the symmetric arithmetic circuits paper did not resolve locally. The coset bound above uses the author's updated draft.

Eight Python files test finite instances. Nine Lean files check 33 local declarations at trust zero, with printed assumptions contained in `propext`, `Classical.choice` and `Quot.sound`. The full graph constructions, asymptotic estimates, gate counts, applications of cited theorems and reductions are hand proofs. The local toolchain is Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Replay from the repository root with these commands.

```sh
set -e
ticket="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-adjacent"
node graph/github_math.cjs "$ticket"/*.md
for file in "$ticket"/*.py
do
  python3 -B "$file"
done
(
  cd ../math
  for file in "$ticket"/*.lean
  do
    ~/.elan/bin/lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$file"
  done
)
```

The finite check of (39) can be replayed separately with Python 3. It takes every pair of multiplicity triples in the indicated range, even without the restriction on the logarithmic constant.

```python
checked = 0
for n in range(2, 41):
    triples = [(n - 2*j - 3*l, j, l) for l in range(n//3 + 1)
               for j in range((n - 3*l)//2 + 1)]
    for i, j, l in triples:
        for x, y, w in triples:
            d = y + 2*w - j - 2*l
            k = j + l - y - w
            if not 1 <= k <= d:
                continue
            t, u = k - 1, (n - 1).bit_length() + 1
            z = d + t + u
            M = 2**z
            a, b, c = M - x, M - y - t, M - l
            assert min(a, b, c) >= 0
            assert (i + 2*t + u + a, j + u + b, l + c) == (M + z - 1, M + z + 2, M)
            assert (x + a, y + t + b, w + u + c) == (M, M, M + z + 1)
            checked += 1
assert checked == 9800
```
