# A nonzero sum over all graphs after deleting large wide supports

COUNT · [realization](../../../../../../OBLIGATIONS.md) · [quotient lemma](quotient.md) · [replay](patches.py) · [arithmetic in Lean](Visits.lean) · candidate hand proof

## Result

Use ordinary first-order logic with two reusable names, equality, adjacency $E$ and one marked vertex $F$, on simple undirected graphs of maximum degree three. Every labelled graph on $`[n]`$ contributes once. For a fixed sentence let $`b(G)`$ be the number of singleton marks that succeed on that same graph. Write $`P_n(z)=\sum_G z^{b(G)}`$. Reject zero and odd sizes for exact balance.

There is an ordinary rank-four sentence with the following property. In the signed sum below delete precisely those supports having a connected component on **at least seven eighths of the size** and of treewidth greater than $w$. Write $`D(n,w)`$ for the correct middle coefficient minus the resulting answer. For all sufficiently large primes $p$,

```math
 n=16p,\qquad w\ge w_0,\qquad
 120+72(2w+3)^2\lt p
 \quad\Longrightarrow\quad
 v_p(D(n,w))=13. \qquad (1)
```

Here $w$ is an integer, $`v_p`$ measures divisibility by $p$, and $`w_0`$ is absolute. This includes every sufficiently large fixed cutoff and even $`w=\lfloor n^{1/3}\rfloor`$ eventually. The sum being tested includes **all** graphs, all label choices, every completion and every other component, with no tags on the answer. There is no condition on the short cycles or symmetry in the deletion rule.

This gives a specific failure of dropping a whole range of terms in the [rank-three sieve](https://github.com/amcnamara/research-complexity/blob/89212843e0a9841a2b66a3abf2ad777ecc45bd9f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count/supports.md). It leaves open cancellation against *smaller* wide components if those are also deleted, or evaluating the terms by grouping them differently. In particular the theorem gives no lower bound on unary time. The decision problem for this example is easy.

## Which sieve

Let $`W_0(x)=F(x)`$ and recursively use $`W_{j+1}(x)=\exists y(E(x,y)\land W_j(y))`$, alternating names. Use

```math
 \theta=\exists x\,(W_2(x)\land W_3(x)).
```

It asks for a closed walk of length five at the mark. A nonsimple such walk splits cyclically into a triangle and a backtrack. Thus a successful mark lies on a pentagon or within distance one of a triangle. For $`L\subseteq E(G)`$ let $`b_G(L)`$ count vertices passing this last test with the triangle or pentagon required to use only edges in $L$, and the possible step to the triangle in **all** of $G$. This is also the direct length-five return flag with selected simple cycles and unrestricted splicing of immediate returns. Fix this extension on incomplete flags throughout.

```math
 \Delta_G(A;z)=\sum_{L\subseteq A}(-1)^{|A|-|L|}z^{b_G(L)},
 \qquad P_n(z)=\sum_G\sum_{A\subseteq E(G)}\Delta_G(A;z). \qquad (2)
```

For fixed $L$, summing over its supersets cancels unless $`L=E(G)`$. Any edge of $A$ in no triangle or pentagon of $A$ can be toggled in $L$ without changing its score. Hence only unions of triangles and pentagons contribute. The graph $`([n],A)`$ is the support. No assumption on the width of $G$ was used. This particular sentence has no need for six-cycle flags.

For every even $`n\ge12`$ realize $`n/2`$ as a sum of threes and fours by starting at six, seven or eight and adding threes. Take the corresponding triangles and four-cliques, plus $`n/2`$ isolates. Exactly the live vertices succeed. A finite check and parity decide the spectrum.

## Why only fourteen orbits matter

Work at $`n=16p`$ under (1). A deleted term has a unique large component $C$, of size $`16p-s`$ where $`0\le s\le2p`$. For a given unlabelled $C$, summing first over its placements gives a factor

```math
 \frac{(16p)!}{s!\,|\mathrm{Aut}(C)|}. \qquad (3)
```

It multiplies an integer, the sum of the middle contributions for that fixed placement, over all supports on the other labels and all simple subcubic supergraphs of the resulting support. Relabelling gives the same sum for each placement. Extra edges incident to $C$ are allowed whenever degree permits.

The $p$-part of $`|\mathrm{Aut}(C)|`$ is at most $p$. A vertex stabilizer has order prime to $p$ by the fixed-vertex argument in the [quotient lemma](quotient.md#1-shifts-in-the-quotient) and Cauchy's theorem. Its orbit has size below $`p^2`$. The numerator of (3) has valuation 16. Thus after division by $`p^{13}`$ only $`s=2p`$ and $`p\mid |\mathrm{Aut}(C)|`$ can survive modulo $p$.

The quotient lemma now forces $C$ to be a cubic graph made from $2p$ triple pentagons over a simple connected cubic site graph. In particular no completion can touch its vertices. Put $`T_C(z)=\Delta_C(E(C);z)`$. For this placement the integer multiplier in (3) is exactly

```math
 [z^{8p}]\,T_C(z) P_{2p}(z). \qquad (4)
```

Indeed the support on the remaining labels is unrestricted, so its signed sum on each remaining graph is its true monomial. To compute $`P_{2p}`$ modulo $p$, act independently by a $p$-cycle on each of two blocks of $p$ labels. Nonfixed orbits vanish. A fixed graph has no cross edge, since one would force all of them. Within each block it is empty or a single step cycle, with $`(p-1)/2`$ nonzero undirected steps. None has a successful root. Hence

```math
 P_{2p}(z)\equiv\big((p+1)/2\big)^2\equiv 1/4\pmod p. \qquad (5)
```

This calculation takes the full graph class on the leftover labels into account.

## The signed contribution at one symmetric component

Each of the $6p$ designated pentagons has two edges from arms to a seam that occur in no other pentagon. There are no triangles. For a subset of faces let its value be $z$ raised to the number of vertices they cover. Expand this function on Boolean face indicators as a multilinear polynomial, by ordinary subset inversion. Substitute for each indicator the product of its five edge indicators and reduce powers of each Boolean variable to one. Only the term using every face can use every edge, by the private edges. Conversely all the faces together use every edge. Since (2) extracts exactly that top edge coefficient,

```math
 T_C(z)=\sum_{U\subseteq\mathcal F}(-1)^{|U|}
    z^{14p-\ell(U)}, \qquad (6)
```

where $U$ lists **omitted** faces and $`\ell`$ counts uncovered vertices. Private vertices are unnecessary. Indeed every vertex lies on at least two faces.

At a site with $j$ omissions, the number of uncovered arms and centres is $`\binom j2+\mathbf1_{j=3}`$. A seam loses both its vertices exactly when both incidences are omitted. For the shift of order $p$, only invariant omissions contribute modulo $p$, and each face orbit has odd size $p$. Use three bits on each of the two site orbits. With bits $`a,b,c`$ and $`d,e,f`$ equal to one for omission, write $`R(j)=\binom j2+\mathbf1_{j=3}`$. The two possibilities from the quotient lemma give

```math
 \frac{\ell}{p}=R(a+b+c)+R(d+e+f)+
 \begin{cases}
 2(ad+be+cf)&\text{three matchings between orbits},\\[0pt]
 2(ab+cd+ef)&\text{one matching and two internal cycles}.
 \end{cases}
```

In the second line the two incidences of an internal cycle edge come from its forward and backward incidence orbits. The target is $`\ell/p=6`$. Summing $`(-1)^{a+b+c+d+e+f}`$ on these assignments gives respectively

```math
 [z^{8p}]T_C(z)\equiv c_C=
 \begin{cases}9&\text{three matchings},\\[0pt]3&\text{one matching}.\end{cases} \pmod p \qquad (7)
```

Both sums have 64 inputs. [Visits.lean](Visits.lean) checks them by kernel reduction. Different generators of a subgroup give the same orbits. All subgroups of order $p$ here are Sylow subgroups and conjugate, so the case is well-defined.

## Summing over every site graph and bijection

By (3)–(7), the residue of $`D(16p,w)/p^{13}`$ is

```math
 \frac{(16p)!/p^{16}}{(2p)!/p^2}\cdot\frac14\cdot S,\qquad
 S=\sum_{[C]} c_C\,\frac{p}{|\mathrm{Aut}(C)|} \pmod p, \qquad (8)
```

where the sum ranges over the surviving wide isomorphism classes of order $14p$. Each fraction is reduced by its common power of $p$ before taking residues. The prefactor is a unit.

On a fixed set of $2p$ site labels fix a permutation $`\sigma`$ consisting of two $p$-cycles. Let $`N_3,N_1`$ count the two sorts of **decorated** site graphs fixed by $`\sigma`$ whose resulting $C$ has treewidth greater than $w$. The bijections are part of the structure. The graph recovery lemma makes this the same automorphism problem as on $C$. For each unlabelled class, if $`s_C`$ is its number of Sylow $p$-subgroups, there are $`s_C(p-1)`$ automorphisms conjugate to $`\sigma`$ in the site symmetric group. Each allows $`2p^2`$ labellings intertwining it with $`\sigma`$, by rotations and interchange of its two cycles. Divide by $`|\mathrm{Aut}(C)|`$ to forget isomorphisms of that class. As $`s_C\equiv1\bmod p`$, this gives

```math
 \frac{9N_3+3N_1}{p}\equiv 2(p-1)S\pmod p. \qquad (9)
```

This counts labelled site graphs invariant under **one fixed permutation**, without separately rooting a patch. In particular, there is no independent factorial for the arms.

Write the orbits as two copies of the residues. In the three-matching case first order the three distinct shifts. Translation of one orbit and common rescaling normalize the first two to $`0,1`$. The third is $`a\notin\{0,1\}`$. In the one-matching case translate its shift to zero. Orient each internal step, then scale both orbits to make the first step one. The second step is $`a\ne0`$. These relabellings normalize the group generated by $`\sigma`$ and preserve invariance and width. In both cases all allowed parameters give connected simple graphs, since a nonzero step generates the residues. Every edge orbit allows two choices of the arm bijection, independently propagated by the shift. The three edge orbits give eight choices. These choices need no distinguished order of the two arms.

Let $`k_3,k_1`$ count normalized choices of parameter and bijections whose resulting graph has treewidth **at most** $w$. Undoing the choices of translation and scale and then the six orders or four orientations gives

```math
 N_3=\frac{p(p-1)}6\big(8(p-2)-k_3\big),\qquad
 N_1=\frac{p(p-1)}4\big(8(p-1)-k_1\big). \qquad (10)
```

This treatment permits the width to depend on the bijections.

To bound the two exceptions, contract the zero matching. The site graph is itself a minor of $C$, so $C$ has a minor on residues with steps $`1,a`$. If all $`i+ja`$ for $`0\le i,j\le w+1`$ are distinct, this minor contains a square grid of side $`w+2`$ as a subgraph. Its treewidth exceeds $w$. Indeed in a tree decomposition, for each union of a row and a column, all bags meeting this connected cross form a subtree. The subtrees intersect pairwise and therefore have a common node, by taking a deepest top node after rooting the tree. A bag hitting every cross must have at least $`w+2`$ vertices, since a smaller set misses a row and a column. Treewidth is monotone under deletion and contraction by restricting bags and unifying the two intersecting bag subtrees of a contracted edge.

A collision gives $`i'+j'a=0`$ modulo $p$ with both differences of absolute value at most $`w+1`$ and $`j'\ne0`$. As $`p\gt 2w+3`$, each such pair gives at most one $a$. Thus $`0\le k_3,k_1\le8(2w+3)^2`$. Substituting (10) into (9) yields

```math
 8S\equiv -6(16+k_3)-3(8+k_1)\pmod p. \qquad (11)
```

The magnitude on the right is positive and at most $`120+72(2w+3)^2`$, strictly below $p$. Equations (8) and (11) prove (1). There is no need to decide which of the exceptional parameters actually have small width.

## Status and replay

Run from the repository root.

```sh
d=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-four
python3 -B "$d/patches.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 --stdin) < "$d/Visits.lean"
```

* [The script](patches.py) recovers every short cycle, site and bijection on all 576 choices over the complete four-vertex and complete bipartite three-by-three graphs. It computes (7) independently by set union on 123 normalized examples at five primes through 29. The small primes illustrate the fixed-face sum, outside the range asserted in (1).
* Lean 4.19.0 with `Std` verifies `Four.rigid` from the visit inequalities with `propext`, `Classical.choice` and `Quot.sound`. The two flag sums use no axioms, and `Four.noCancellation` checks the final numerical exclusion with `propext` and `Quot.sound`. The graph classification, orbit counts, divisibility and interpretation as the middle coefficient are hand deductions. There is no claim of independent verification.
* Equation (2) is a particular signed representation. No promised graph, connectivity, symmetry, approximation or input other than unary size enters the exact count. For direct evaluation there are at most $`n^{O(n)}`$ labelled simple subcubic graphs for $`n\ge2`$ by listing at most $`3n/2`$ edges. Each graph contributes at most $`3^{3n/2}`$ nested pairs of edge subsets. Summing signs in any bin takes $`O(n\log(n+2))`$ bits per integer even before cancellation. The obstacle in this representation is aggregating supports, independently of the cost of integer arithmetic. Equations (8)–(11) certify nonvanishing without evaluating the full integer.
