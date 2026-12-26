# One extra degree for independent directed comparisons

**Candidate for the ordering comparison.** The graph ordering papers themselves use two different sets of variables. On a complete graph the static pointwise degree changes by one from five labels onward. Mass has the same leading logarithmic exponent. This is a deduction here using the reviewed upper and lower bounds. No priority or independent verification is claimed.

## Two models

* In $T(G)$ use one independent comparison per unordered pair of the $n$ vertices. Every pair is compared even if it is a nonedge of $G$. A legal cube fixes a cyclic triangle or a vertex beating **all its neighbors**. It may fix arbitrary further comparisons. See [Galesi and Lauria, (2)–(4)](https://www.massimolauria.net/documents/sizedegree.pdf#page=7). For the complete graph this is [Potechin and Zhang, Definition 30](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=18).
* In $D(G)$ use **independent** bits $`X_{uv}`$ for all ordered distinct pairs. Value one means $u$ precedes $v$. Apply the same cube convention to [Mikša and Nordström, JACM 2024, (5.1a)–(5.1d)](https://jakobnordstrom.se/docs/publications/GeneralizedMethodPCdegree_JACM.pdf#page=35). With $`\bar X=1-X`$, the violations are
```math
 X_{ij}X_{jv}\bar X_{iv},\qquad
 X_{uv}X_{vu},\qquad \bar X_{uv}\bar X_{vu},\qquad
 S_v=\prod_{u\in N_G(v)}\bar X_{uv}.
```
Here the first triple uses distinct labels. A twin denotes a complement on a single bit. The reverse comparison in $D$ is another input, even though a satisfying pair would force it to equal the twin.

Take the minimum total absolute coefficient mass of an exact signed sum of legal cubes equal to one on **every** input, over either the reals or the integers. Denote this by $M_T,M_D$ respectively for the two models, fixing the same coefficient domain. Degree is the largest number of distinct fixed input bits in a cube after dropping contradictions, including its violation. Use $d_T,d_D$ for the minimum degree, without any length or mass constraint. The argument is for static identities modulo Boolean evaluation, distinct from the dynamic Polynomial Calculus bounds in those papers.

For $`n\ge3`$, every graph satisfies
```math
 M_T\le M_D\le (2n-1)M_T,\qquad
 d_T\le d_D\le d_T+1. \qquad (1)
```
On the complete graph,
```math
 d_T=n,\qquad
 d_D=\begin{cases} n & n=3,4,\\[0pt] n+1 & n\ge5.\end{cases} \qquad (2)
```

## Transport of the proofs

Substitute complementary bits into $D$ in a fixed direction for each pair. A legal cube maps to zero or a single legal $T$ cube, with no increase in support, mass or degree. For the other direction take $`X_{ij}`$ with $i\lt j$ as the independent coordinates for a $T$ proof. It still sums to one on the larger cube. Repair its designated sources while keeping the other literals. For a pair of bits $x,y$ put
```math
 E(x,y)=xy-(1-x)(1-y)=x+y-1 .
```
Changing $x$ to $1-y$ leaves $E$ to add back, and changing $1-x$ to $y$ leaves $-E$. Each correction keeps the other factors and uses two legal pair violations. Continue only on the changed word. This telescope costs two terms per change and **one** extra degree in total. A neighbor source takes at most $n-1$ changes. For $`i\lt j\lt k`$ one cyclic orientation is already $`X_{ij}X_{jk}\bar X_{ik}`$. The other is $`X_{ik}\bar X_{jk}\bar X_{ij}`$, needing only the change of $`\bar X_{jk}`$ to $`X_{kj}`$. This proves (1), also bounding the support overhead by $2n-1$. The expansion uses no auxiliary bits or assumptions on the inputs. Choosing just one direction per pair and omitting the repairs would leave some terms without a source.

There is sharper accounting on the complete graph for the [reviewed balanced list](../ge-check-two/review.md) at `56464b631f16faf61c752bee85b0ce4d15356ea7`. Write $C(n)$ for its exact support. There are $n$ bare stars. The remaining terms come in opposite triangle pairs with a common guard. Indeed the first mixed step emits both orientations and the recursion attaches the same factors to both. Thus the lifted list uses exactly
```math
 C_D(n)=n^2+2(C(n)-n) \qquad (3)
```
signed units. Each unordered pair costs one star change across all centers. Of the two triangles one yields one term, the other three.

These are distinct cubes. Each final changed word projects back to its original cube. A correction alone fixes both bits of one pair inconsistently. For star corrections the underlying undirected graph is a star. The center and fixed change order recover the step, and the failed pair pattern recovers the sign choice in $E$. Triangle corrections contain an undirected triangle. Replace the unique failed pair by its descending comparison and project all other bits. This recovers the original second-orientation cube, hence its unique list position by the reviewed injectivity. Thus (3) counts support as well as mass, with largest magnitude one. Cost is $`O(C_D(n)n\log n)`$ indexed bits by explicit printing, and polynomial time in that output. The reviewed upper exponent, even its linear term in log scale, survives for this list. The [unrestricted real lower bound](../ge-check-thirteen/review.md) at `3ea46ef2d1480e6d754ac92f6c79df35fd3e2c9f` passes through the first inequality in (1).

## Where equality of degrees fails

First $d_T=n$ on complete graphs. The reviewed construction gives the upper bound. For the lower use [the alternating row argument](../ge-primal/limits.md) at `b032da4373ebd584d814385bc14b73558dd6b86c`. Below $n$ each full star must be bare, with coefficient one by a transitive order. Its highest multilinear monomial uses precisely that vertex's spokes. Every other star misses a spoke, and a triangle needs an edge outside the spokes. No cancellation of that monomial is possible.

Here is the additional obstruction for $D$ when $`n\ge5`$. Use positive squarefree monomials as a basis on the directed cube. Start with expectation under a uniform total order. Add a linear functional $`\Delta`$ specified on positive monomials. **Pair reversal** in the rules below means choosing the other variable, without taking a complement.

1. Below degree $n-1$ the change is zero. At degree $n-1$ use just two kinds of spanning trees, with at most one variable per unordered pair. For each star rooted at $v$ direct all edges away from $v$. Set the change to $-1/n$. For distinct $v,i,j$ start from this star and replace $`v\to j`$ by $`i\to j`$, keeping $`v\to i`$. Set the change to $`-1/(2n)`$. On either tree multiply by $-1$ for each reversed edge. All other monomials have change zero. The second tree has a unique degree $n-2$ vertex since $`n-2\gt2`$, so its reference orientation is unambiguous.
2. At degree $n$ give a directed tree with **one added shortcut** the change it had before adding the shortcut. A shortcut joins the first and last vertices of a directed path of length two, in that path's direction. A tree plus this edge has exactly one undirected cycle, the triangle. Its transitive orientation singles out the shortcut. There is no ambiguity even if the tree contains several directed paths. All remaining changes are zero. In particular every monomial containing both directions of any pair has zero change.

The resulting functional takes one to one. We check all violations multiplied by positive monomials through total degree $n$. Arbitrary extra negatives follow by expansion, and redundant source tests can be dropped.

**Pair and transitivity failures.** Both directions positive vanish. For a negative pair multiplied by a positive test of at most $n-2$ other bits, expansion leaves only the two possible single-direction changes. They cancel by reversal. For transitivity take the positive test times $`X_{ij}X_{jv}`$, and subtract its extension by $`X_{iv}`$. The extended term cannot acquire a tree change at degree $n-1$, since it already contains a triangle. At degree $n$ its change is exactly that of the unextended term by the shortcut rule. Indeed a nonzero extension must have this very triangle as its unique cycle. The order expectation itself vanishes on every such failure.

**Full sources.** For $S_v$ only the all-incoming top monomial changes. Including its expansion sign the adjustment is $-1/n$, canceling the genuine probability. At most one new test can be imposed. A positive outgoing comparison adds nothing on this source by the negative pair check with the other $n-2$ factors. An incoming positive comparison conflicts. For a comparison $`X_{ij}`$ off $v$, write $`H=\prod_{u\notin\{v,i,j\}}\bar X_{uv}`$. Then
```math
 S_v X_{ij}+H X_{ij}X_{jv}\bar X_{iv}=H X_{ij}\bar X_{iv}. \qquad (4)
```
The second summand vanishes by transitivity. The right side is a rooted tree event. It requires $v$ first among all labels and $i$ before $j$ on genuine orders, with probability $1/(2n)$. Its degree $n-1$ monomial is exactly the second tree with some edge directions reversed. The expansion sign cancels the reversal sign. This subtracts $1/(2n)$ as required. The star-only change would have left this test nonzero.

Thus every legal column through degree $n$ vanishes, proving (2) in this range. No boundedness or positivity of the functional is needed here. This is a degree obstruction, separate from the all-degree mass inequality.

## Why the two smallest cases differ

For $n=3$, (4) expresses $`X_{ij}\bar X_{iv}`$ using degree-three failures. The complementary term $`X_{ij}X_{iv}`$ equals the source at $i$ up to two pair corrections of degree at most three. This supplies $`X_{ij}`$ for any ordered pair. Add both directions and subtract $`E(X_{ij},X_{ji})`$ to obtain one.

For $n=4$ the tree with a subdivided spoke is a path. It admits two root choices yielding opposite signs on its central edge. This is a real obstruction to the proposed changes. In fact, choose any directed comparisons $`A=X_{ba}`$, $`B=X_{cd}`$ on disjoint pairs and $`C=X_{bc}`$. Use primes for the reverse bits. Split $AB$ by $C$. Correcting individual directions gives
```math
\begin{aligned}
 AB={}&(1-A')B(1-C')+(1-B')A(1-C)\\[0pt]
 &+BC E(A,A')+B(1-A')E(C,C')+A(1-C)E(B,B').
\end{aligned}
```
The first two terms are (4) rooted at $b$ and $c$. Each correction has degree four. Thus every disjoint directed pair product has a representation by degree-four failures. Summing the four products and subtracting $`(B+B')E(A,A')+E(B,B')`$ gives one. Both small constructions are integral. Projection gives the matching lower bound.

## Verification

[Pairs.lean](Pairs.lean) proves the pair telescope step, (4), the identities for three and four labels and the sign cancellation calculation. Lean 4.19 at trust zero reports only `propext` and `Quot.sound`. [pairs.py](pairs.py) checks 29,085 and 1,121,376 positive refinements at orders five and six respectively, using integer scaling by $2n$. The test would fail on an uncorrected source with an off-center test. It checks (3) on the pinned [generator](../ge-primal/verify.py) at `bd69bae5f5b897701484e3b7e60b639450b4a55f` through ten labels, testing source legality, distinctness, signs, maximum degree and zero exact mean squared residual over the entire directed cube. At ten labels it takes 542 tournament terms to 1164 directed terms. The general moment definition, uniqueness, costs and all-order implications are hand arguments.

```sh
tickets=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets
d="$tickets/ge-synth-ordering"
python3 -B "$d/pairs.py" "$tickets/ge-primal/verify.py"
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Pairs.lean"
```
