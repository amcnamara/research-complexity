# A single dense graph layer identifies the clique orbit

**Candidate.** On $w$ labeled vertices let $`k=\lceil w/2\rceil`$, $`l=w-k`$, $`Q=\binom w2`$, $`e=\binom k2`$ and $`N=\binom wk`$. For all sufficiently large $w$ the **only** family of exactly $N$ graphs with $e$ edges closed under all vertex permutations is the family of cliques on $k$ vertices with isolates elsewhere.

It follows that an increasing vertex-invariant ballot agreeing with HALF-CLIQUE (HC) in the number accepted at every weight is HC on **every labeled input**. The one layer already forces all HC positives by monotonicity. The other counts forbid extras. The one layer alone permits extras, for instance by also accepting every graph with more than $e$ edges.

## Two independent cycles

By the prime number theorem take a prime $p$ with $`.99k\lt p\le l`$. There are asymptotically $`.01k/\ln k`$ choices. As $`2p\le w\lt3p`$ and $`p\le l\le k\lt2p`$, the factors of $p$ in the binomial coefficient cancel. Act on the family by a pair of independent $p$-cycles on disjoint blocks. All nonsingleton orbits of this group have sizes divisible by $p$. Some member $G$ is therefore fixed by both cycles.

There are no edges between the blocks, since a single such edge would require $`p^2\gt e`$ edges. Each induced graph on a block is vertex transitive. Call two vertices twins if exchanging them preserves the graph. With equality included, this is an equivalence relation by conjugating transpositions. Its classes in a transitive graph have equal size. Within a block the order is prime, so either all vertices are twins or the block is twin-free.

In the latter case there are at least $`\lceil p/2\rceil !`$ different labeled induced graphs on this block alone. Here is the determining set argument, compare [Garijo, González and Márquez, Theorem 5.6](https://arxiv.org/pdf/1401.3686#page=14). Start with one cell and refine by adjacency to every singleton until stable. Each cell so obtained is preserved setwise by every automorphism fixing the vertices chosen so far. Whenever two vertices still share a cell there is a third vertex distinguishing them by adjacency, since their exchange fails. This third vertex cannot already be a singleton. Choose it and split it off, then refine again. Even if all three vertices were in the same cell, the number of cells increases by at least two. Thus at most $`\lfloor(p-1)/2\rfloor`$ chosen vertices suffice to make all cells singletons. The images of the chosen vertices determine an automorphism, proving the labeling bound by orbit-stabilizer.

Eventually this many labelings exceeds $`2^w\ge N`$, a contradiction. So each block is complete or empty. Two complete blocks have too many edges. With two empty blocks the outsiders account for at most $`w(w-2p)\lt e`$ edges. Exactly one block is complete.

## Removing all exceptional vertices

Outside vertices see each block uniformly by the two independent cycles. Thus each block lies in a twin class of the **whole** graph. The class containing the clique is complete and the other independent. Write their sizes as $a,b$ respectively, and $`u=w-a-b`$. They are distinct, with no edges between them. Both sizes are at least $p$, and $`u\le w-2p\lt p/27`$. Consequently the classes are identified intrinsically by their size range and type. Any automorphism must preserve each. There are at least $`w!/(a!b!u!)`$ labeled copies.

We have $`a\le k`$ by counting edges. Put $`\Delta=k-a`$. Every edge outside that complete class touches an exceptional vertex, so
```math
\Delta(k+a-1)\le 2wu,\qquad \Delta\le3u. \qquad (1)
```
If $`u\gt0`$, use $`a!p^\Delta\le k!`$ and $`b!p^u\le(l+\Delta)!\le l!w^\Delta`$. Then
```math
\frac{a!b!u!}{k!l!}
\le (w/p)^\Delta (u/p)^u
\le (27u/p)^u \lt 1. \qquad (2)
```
This gives more than $N$ labeled copies. Thus $`u=0`$, (1) gives $`a=k`$, and the single orbit of $G$ fills the family.

## From global pins to a common ballot

In the [fixed K3 setup and pin inverse](https://github.com/amcnamara/research-complexity/blob/f3a72ccfd14f4155e91f8f0bd56ec586755d8932/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-pins/recovery.md#why-one-graph-bit-suffices-even-with-a-redesigned-context) write $r$ for the tree bit count, $Z$ for graph inputs, $M$ for the full biased mean, $C$ for the HC mean and $`G_Z`$ for the sum of the graph pivotal polynomials. An increasing control matching all named pins ignores the padding. Assume only that every **nonconstant** graph section has a common weight profile, with mean polynomial $P$. In particular this holds for any control factoring the graph through one bit.

With $U$ the probability of a constant-one section and $V$ that of a nonconstant section under the tree bias,
```math
M=U+VP,\qquad G_Z=VP',\qquad \deg U\le r.
```
The second identity uses just the **sum** of the graph derivatives within each section. By the linked inverse, $`\deg M=r+\deg C`$ and these equations force $`P=C`$. Indeed the leading term of $`MP'-G_ZP=UP'`$ first forces $`\deg P=\deg C`$. The right side now has degree below $`\deg M`$. Subtracting a multiple of $C$ to cancel the leading term of $P$ preserves this degree drop, which forces the difference to be constant. Normalization at zero and one fixes both coefficients.

If each section respects vertex permutations, the theorem above now gives **exact HC** on every nonconstant section. Some such section exists since $`G_Z\ne0`$. Any circuit for this control restricts to HC at no increase in physical gates or NOTs. This argument recovers no specific tree wiring. The pins are global observations, whereas the common profile condition concerns separate graph sections.

## Checks

[Orbit.lean](Orbit.lean) proves nondivisibility and existence of a fixed point for any finite family of the stated cardinality with a $p$-group action. It also proves the bound on the deficit from the edge inequality and the strict factorial inequality in (2). Printed axiom sets are contained in `propext`, `Classical.choice` and `Quot.sound`. The prime interval, graph theory, bounds on labelings and application to K3 are hand arguments.

[orbits.py](orbits.py) partitions the entire $e$-edge layer by adjacent transpositions for $`3\le w\le7`$. A subset sum over all orbits except the clique orbit never attains $N$. At six vertices 15 perfect matchings fit below 20 and at seven vertices seven stars fit below 35. The computation is a finite check only. The theorem uses eventual inequalities.

Replay from the repository root with the sibling math checkout.

```sh
set -e
ev="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-symmetry"
python3 -B "$ev/orbits.py"
node graph/github_math.cjs "$ev/"*.md
(
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  lean --version
  lean -t0 -DwarningAsError=true -j 2 --root="$ev" "$ev/Orbit.lean"
)
```
