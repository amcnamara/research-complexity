# A single price near hidden families of opposite copies

PARABOLA · [slack](../../../../../../OBLIGATIONS.md) · author candidate. First take the **whole real cone** $`\mathcal T_m`$ of nonnegative combinations of the signed three-literal losses in the [local table](transfer.md). Then allow the whole cone $`\mathcal C_m`$ of all lengths. The local result below includes changes of maximizing faces and strict deficits in both cases. It is two-sided. What remains is one table on as many bits as there are independent groups. Even the cost of a residual table on a linear fraction of the bits could be cubic.

## Statement

Write $`X_i=2x_i-1`$ and use the basis $`1,X_i,X_iX_j`$ for $`i\lt j`$. The norm is the sum of absolute coefficients in this basis. For a fixed choice of signs $`\tau_i=\pm1`$ put $`Y_i=\tau_i X_i`$. Then
```math
 4g\left((3+Y_i+Y_j+Y_k)/2\right)
                    =1+Y_iY_j+Y_iY_k+Y_jY_k .                      \qquad (1)
```
Use $`m\ge6`$, $`3\le h\le m-2`$, $`2\le l\le\lceil\log_2(2m)\rceil^2`$ and **any fixed** $`0\lt\gamma\le1/(2m^2)`$. Take any undirected simple bipartite graph on the labels with at most $h$ components, including isolates, at least two nontrivial components, and diameter at most $l$ in each. Edges have real weights $`d_{ij}\gt0`$, zero elsewhere. Define an anchor and its constant coefficient by
```math
 A=\sum_{\{i,j\}} d_{ij}\sum_{k\ne i,j}
                    (1+Y_iY_j+Y_iY_k+Y_jY_k),\qquad
 c_0=(m-2)\sum_{i\lt j}d_{ij}.
```
Require $`d_{ij}\ge\gamma c_0`$ on edges. Thus every edge requests opposite signed copies, tested against **all** third labels. Within the component count this includes all perfect matchings with equal weights, arbitrary placements of complete bipartite groups, unequal multiplicities on the two sides, and isolated labels. Take the union over every such graph, orientation and weighting. The description of a row supplies **only its polynomial**.

For $`\mathcal K=\mathcal T`$ or $`\mathcal C`$ let $F$ consist of zero and every $`P\in\mathcal K_m`$ with
```math
                       \|P-A\|_1\le\gamma c_0/128                    \qquad (2)
```
for at least one of these anchors. The perturbation may change any coefficients, including singles, subject to (2) and membership. In particular we take every sufficiently small positive step toward every mixture in $`\mathcal K_m`$, with simultaneous changes of the tight law. Then
```math
                  L(\mathcal K_h)\le L(F)
                    \le L(\mathcal K_h)+O(m^2\log^2(2m)).             \qquad (3)
```
The same inequalities with the same order of error hold for $`B_F`$ on the real section when $m$ has the size in [transfer (2)](transfer.md#the-local-price). There is no factor for the number of placements, different coefficient decompositions or residual support regions. In particular, for triples take the residual body to be a point and pay the $`4\binom h3`$ generators, one per triple and sign choice modulo reversal. This is an unconditional joint cost
```math
                     O(m^2\log^2(2m)+h^3).                          \qquad (4)
```
For $`h\le m^{1-\epsilon}`$ with fixed $`\epsilon\gt0`$ it beats $`m^3/\log^c m`$ for every fixed $c$. For all lengths an unconditional bound replaces $`h^3`$ by $`2^h`$ using one column per word and a zero column. This gives the same obstruction for $`h\le 2\log_2 m`$. For lengths through a fixed $`k\ge3`$ the proof also gives $`O(m^2\log^2(2m)+h^k)`$ because restriction never increases length, by [the repeated-literal expansion](../cc-parabola-overlap/section.md#the-cone-of-readings).

## Why a hidden grouping is visible

The zeros of $A$ are exactly the assignments $`Y_i=-Y_j`$ on all edges. In fact if $`Y_i=Y_j`$ on an edge, a third label of the same sign gives a summand $`4d_{ij}`$. If no such label exists, all remaining labels have the other sign. Use an edge of another component and a third remaining label. Consequently off the specified words there is a loss of at least four times the smallest edge weight.

Write $`P=c+\sum_i b_iX_i+\sum_{i\lt j}a_{ij}X_iX_j`$. Put $`D_i=\sum_{j\ne i}d_{ij}`$. In $A$ the absolute pair coefficient is
```math
              (m-4)d_{ij}+D_i+D_j .
```
The edge itself contributes $`m-2`$ copies, and every other incident edge at either end contributes one. The sign is $`\tau_i\tau_j`$ whenever the coefficient is nonzero. Read
```math
 S_i=\sum_{j\ne i}|a_{ij}|,\qquad
 \widehat D_i=\frac{S_i-2c/(m-2)}{2m-6},\qquad
 \widehat d_{ij}=\frac{|a_{ij}|-\widehat D_i-\widehat D_j}{m-4}.         \qquad (5)
```
For $`P=A`$ these are the true degrees and weights. If $`\xi=\|P-A\|_1`$ then
```math
 \sum_i|\widehat D_i-D_i|
   \le\frac{(2+2m/(m-2))\xi}{2m-6}\le\frac{5\xi}{m},\qquad
 \sum_{i\lt j}|\widehat d_{ij}-d_{ij}|
   \le\frac{\xi+(m-1)5\xi/m}{m-4}\le\frac{18\xi}{m}.
```
Thus nonedges have $`\widehat d_{ij}\le\gamma c/4`$ and edges have $`\widehat d_{ij}\ge\gamma c/2`$, since $`|c-c_0|\le\xi\le\gamma c_0/128`$. At a nonisolated label the signs of all incident pair coefficients are reliable, with magnitudes at least $`\gamma c/2`$ even for other labels outside its component. Hence one such row recovers all $`\tau_i`$ up to common negation.

Keep $`\widehat d_{ij}`$ only on declared edges and rebuild $`\widehat A`$ by the same formula with the recovered signs. Each unit edge contributes norm $`4(m-2)`$, so
```math
               \|P-\widehat A\|_1\le(1+72)\xi\le\gamma c .            \qquad (6)
```
If two descriptions satisfy (2), the same recovered graph, word set and quotient readings work for both. The original edge weights need never be chosen.

## Paying for the comparisons

We give the hypotheses of [transfer (4)](transfer.md#composing-one-residual-witness-with-comparisons), including the tests on arbitrary real inputs at a contact. At exact signals require $`c\ge0`$ and $`\|P\|_1\le m^2c`$. This holds on nonnegative quadratics because each coefficient is an average against a sign and hence has magnitude at most $c$. At $`c=0`$ the guards force zero. All computations are homogeneous, so the rest of the verification can take $`c\gt0`$.

A flag uses levels $`0,c`$. Minimum, maximum and subtraction from $c$ implement conjunction, disjunction and complement. Use
```math
                     \min(c,(4\widehat d_{ij}/\gamma-c)_+)
```
for an edge and impose that each flag $u$ has $`\min(u,c-u)=0`$. Hence even away from (2) a selected edge has weight at least $`\gamma c/2`$. For a scalar bounded in magnitude by $`Mc`$, selection by $u$ takes the difference of the two nonnegative parts clipped at $`Mu`$. Every intermediate bound $M$ needed here is finite by homogeneity and the norm guard. For example the sum of absolute coefficients of the input matrix is at most $`m^2c`$, and (5) bounds each individual weight estimate by $`4m^2c`$. These operations each use a constant number of scalar comparisons and guards.

Choose the first nonisolated label by successive disjunctions of edge flags and prefix differences. Require that one exists. Read its row by selection, require the preceding magnitude bound off its diagonal, and select the signs by clipping each positive part scaled by $`2/\gamma`$ at $c$. Use positive sign for the label itself. These are valid signs even on arbitrary inputs passing the tests. Read the weights on selected edges, reconstruct $`\widehat A`$ in $`O(m^2)`$ operations by the degree formula, and require (6).

The remaining group information can also be checked cheaply.

* Start at each label with its own index times $c$ and parity $`+1`$ encoded by a flag. In each of $l$ rounds replace this index by the least previous index at the label or a neighbor, copying parity for staying and reversing parity for a neighbor. Use the first minimum in a fixed order. A missing neighbor may have key $`(m+1)c`$. Between scaled integer indices $`a,b`$ the flag for $`a\lt b`$ is $`\min(c,(b-a)_+)`$. Thus a running minimum with its parity costs $`O(m^2)`$ per round.
* Require equal resulting indices and opposite parities on every selected edge. Equalities conditional on a flag are checked by selection. A reached label lies in the original component, so these tests ensure exactly one index there, necessarily its least label because staying is permitted. On (2) this occurs within $l$ rounds by the diameter bound and bipartiteness. Require at most $h$ root labels and at least two nonisolated roots. A root is precisely a label returning its own index.
* Use root order to number the surviving coordinates. The numbers are prefix counts at roots. Copy them by equality flags for the returned indices. If $`r_i`$ is the returned index and $`\pi_i`$ the parity as a sign, substitute
```math
                        X_i=\tau_i\tau_{r_i}\pi_i Z_{r_i}
```
where $`Z_{r_i}`$ denotes its renumbered independent sign. The parity at the least label is positive on a passing graph, since a return to that label along edges has even length. This represents precisely all words with opposite signed copies and no other restrictions. Pad unused coordinates to $h$.

To obtain the substituted coefficients, sign each coefficient and add it into the corresponding root or root pair. For the pairs send the upper triangular matrix, zero elsewhere, first along rows then along columns. Fold diagonal terms into the constant and add opposite orders. At either pass every key is an integer times $c$ and each scalar has magnitude at most $`m^2c`$, including aggregated entries by the norm bound. Use the [sorting and reverse prefix calculation](transport.md#the-remaining-terms) directly, with keys $`jc`$, interval thickness $c$ and transfer cap $`32m^2N(A-B)_+`$ for a comparison of keys $`A,B`$ among $N$ comparators. Apply to positive and negative parts. The proof there uses only a bound on the total in a column and the fixed gap of the occupied keys from the added half-integers. This costs $`O(m^2\log^2(2m))`$ for the entire matrix. No scale subdivision is needed here.

Call the result $U$. When $P$ is in the prescribed family, substitution keeps it in $`\mathcal C_h`$ by the literal expansion. It keeps $`\mathcal T`$ as well. In (1) repeated signs on the same axis either force zero by disagreement, give a constant, or leave the indicator of agreement of two signed bits up to a factor four. Such an indicator is the sum of two monochromatic triple indicators using opposite choices for the third bit on a spare axis. The four triple patterns on any three axes sum to one.

Now take **any** $P$ passing the guards at the exact signals, and suppose $U$ is nonnegative. On the substituted words this gives the required nonnegativity of $P$. On the remaining words the proof for $A$ applies to the reconstructed $`\widehat A`$ with minimum edge weight $`\gamma c/2`$. By (6) their losses are at least $`2\gamma c-\gamma c=\gamma c`$. This proves the second transfer hypothesis, without assuming a mixture decomposition on this outer test. The number of comparisons and guards together is $`O(m^2(l+\log^2(2m)))`$. Transfer (4) therefore supplies the upper half of (3) with the stated cost, including a physical lift for one body and the list for **all** its vertices. At every coincident reading one and the same list and row vector can be used.

## Reverse test and the two controls

Use one allowed graph with exactly $h$ components. For example take two disjoint stars with $`m-h`$ edges in total and isolate the remaining labels. Unit weights meet the margin. Fix the signs and denote the signed substitution above by $`\rho`$. Let $I$ insert a polynomial on $h$ bits by using just the root labels, one per component. For any $`Q\in\mathcal K_h`$ of norm at most one, use
```math
                        P=A+\eta I(Q),\qquad
                   0\lt\eta\le\gamma c_0/128 .
```
These are real members of $F$, and $`P(\rho(z))=\eta Q(z)`$ including every residual zero. In any serving body for $F$, take the face at $A$ and use a common sufficiently small $`\eta`$ on this ball so all other vertices lose strictly. Take the adjoint image under $`I^*`$ of that face, keeping a preimage vertex for each image vertex. Restrict to the substituted words and $`\ast`$ and divide the row factors by $`\eta`$. As in [the section comparison](transfer.md#the-local-price), this preserves the full joint table on the smaller ball. Homogeneity yields the lower half of (3).

More precisely, restrict the family for all lengths further by requiring that the recovered $U$ be on the [two-control face](transfer.md#a-full-direct-test-inside-the-same-section), with $`h=3s+2`$ and the two control positions fixed in root order. The same proof gives
```math
                  B(12s)\le L(F_{\rm controls})
                       \le B(12s)+O(m^2\log^2(2m)).
```
For the upper bound simply take the terminal table on that face. For the lower bound let $Q$ run over the entire face in the preceding display. In particular even these neighborhoods contain the full smaller direct test, with no exposed-winner hypothesis on the residual lift. This is why an additive comparison alone for $`h=\Theta(m)`$ cannot decide the requested lower bound.

## What this changes for triple tests

Compare at `a0cf4324ddd0f9e74149bddf253087e84081bb5b`.

* In [projection, sections 2–5](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense-triples/projection.md) the uniform law on tight triples of a perfect matching is precisely the normalized matching case of $A$, when viewing the monochromatic triple readings. In that construction a face of a cheap projection has exponentially many necessary changes, yet one corner serves every positive-representative triple, forcing cubic width. Here all placements and the whole neighborhood (2) are served in parallel. The terminal body can change on **every** residual mixture. The lower comparison requires one entire residual table and the upper comparison uses it only once. We infer no common corner. The comparison concerns the section readings, without replacing the full fixed-core objectives in that earlier construction by a new objective family.
* In [trees, sections 4–6](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover/trees.md), the quadratic bound on usable patterns at one winning point requires a partial matching of opposite pairs. Three copies per sign restore a cubic count on that particular body. Here opposite copies may form complete bipartite groups of any multiplicities, including three per sign. The result is for neighborhoods with the weight and diameter conditions above. It does not cover the arbitrary tight backgrounds in the counting result. It charges the products needed for strict losses as well as the added body.

[groups.py](groups.py) checks the coefficient inversion against explicit signed atoms on 24 weighted anchors with matchings, copies, isolates and paths. Among 208 nonzero perturbed readings of varying literal lengths, it checks 60,672 strictly positive losses outside the groups and the exact reindexed values of 970 ties and 1,334 strict losses inside. It also checks coincident triple descriptions and 3,840 two-control values at mask size two. The checks are rational. They exercise the coefficient identities, with the comparisons evaluated on their declared branches. The size, general proof and body construction are by hand, with the separate [Lean comparison checks](transport.md#verification-and-attribution). The constants, including $`\gamma`$, are fixed per size. Neither precision nor uniform generation of a body is asserted.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola-section
python3 -B "$d/groups.py"
```
