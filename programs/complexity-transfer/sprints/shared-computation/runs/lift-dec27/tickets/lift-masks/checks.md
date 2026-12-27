# Verification of the two-address mask inequality

The [hand proof](proof.md) is at `f156f112a8273815781090dd2b45f2a28f3b46eb`. The key tests are whether the same output pattern works on the entire subcube, whether arbitrary correlations in the two sets survive taking sections, and whether overlap allows a terminal to evade the count.

## Finite proof in Lean

The following statements were checked with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The parameter $q$ is rational with $`0\lt q\lt1`$ and $`s=1-q^2`$. All densities in the exact layer statement use the actual two-entry tables.

* [Mass.lean](Mass.lean) uses arbitrary sets of words indexed by `Fin n`. Each table is a pair of Booleans giving its constant flag and its entry at address zero. The row weight is $`1/2`$ per position, and a specified table has weight $`qs/2`$ when constant and $`(1-q)/2`$ otherwise. `splitMass` and `unionInter` work for all sets. The weighted mass is intentionally unnormalized.
* [Cubes.lean](Cubes.lean) defines a face by one optional pin per coordinate. `Contains` has the quantifiers **for every fitting word there exists a pair** in the rectangle decoding to it. `extendFace` transports an entire face across a prefix. `fixC`, `fixM`, `freeA` and `freeB` check the four options from the hand proof.
* [Costs.lean](Costs.lean) proves `combine` for raw section masses, including zero. Let $u,i$ be the row union and intersection densities, $`\alpha=(u+i)/2`$ and $y$ the average mass of the two mixed column sections. If both free extensions have mass at most $M$, multiplication by the complementary row masses and addition gives $`iuy\le\alpha M`$. The case split for (5) is at $`u=(1+q)\alpha`$.
* [Weighted.lean](Weighted.lean) proves `Masks.forbidden`. If every contained face has at least $k$ pins, then $`P(R)\le s^k`$. The proof does not even require nonemptiness. The recursion includes the dimension-zero case.
* [Mode.lean](Mode.lean) compares consecutive binomial masses and sums them. [Layer.lean](Layer.lean) factors each table weight by its count of constants. The definition `mu` sums weight $`2^{-2n}/\binom nt`$ per pair in the rectangle with exactly $t$ constants. With $`nq=t`$ and $`t\le n`$, `Masks.exactLayer` and `Masks.largeRectangle` give the finite estimate and its strict implication

```math
(n+1)s^k\lt\mu_t(R)s^t
\quad\Longrightarrow\quad
\exists F\subseteq\mathrm{image}(R\cap\{|C|=t\}),\qquad
F\text{ a subcube fixing fewer than }k\text{ letters}.
```

* [Cover.lean](Cover.lean) proves `Masks.labels` for arbitrary finite covers and `Masks.sinks` for a finite vertex set with a full root. For each pair inside any internal vertex there must exist a vertex of strictly smaller natural rank containing that pair. A finite binary rectangle DAG supplies this property using height above the sinks. The proof chooses a least-rank vertex containing each pair, then sums over the subtype of actual sink indices. Each sink may choose any single valid label on its entire rectangle. With minimum valid subcube codimension at least $h$, the conclusion is $`(1-q^3)^n\le L(1-q^2)^h`$. There is no tree-size term.

The clean run used warnings as errors and a fresh directory for compiled outputs. The three dependency reports for `Masks.forbidden`, `Masks.largeRectangle` and `Masks.sinks` each gave only `propext`, `Classical.choice` and `Quot.sound`. There is no external lifting premise. Reading the finite formulas as probabilities, assigning heights to the input DAG, and the logarithms, real parameters and limiting estimates in the hand proof are outside this formalization.

## Direct finite checks

Run from the repository root with Elan on the path and a Lake workspace with that Mathlib build.

```sh
d=programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-masks
python3 -B "$d/controls.py"
python3 -B "$d/replay.py" ../math
```

[replay.py](replay.py) checks the toolchain, Mathlib revision, clean tracked dependency sources and dependency reports. It omits the workspace's project build directory. [controls.py](controls.py) computes images without using prefix elimination. For each nonempty row set $A$ and nonempty allowed image $Z$, include every Bob column sending **all** of $A$ into $Z$. These maximal sets suffice. For an arbitrary rectangle use its own image for $Z$. Enlarging its column set this way cannot change that image and can only increase its mass. The same argument applies on a single layer.

All $`9+225+65025=65259`$ choices of $`(A,Z)`$ in dimensions one through three passed the weighted inequality at $`q\in\{1/10,1/4,1/3,1/2,2/3,3/4,9/10\}`$ and the exact-layer bound for every interior layer. The binomial check included all 780 interior layers through dimension 40. For $`n=3`$ these are the maximum layer probabilities by the **actual** minimum codimension of the layer image.

| Constant count $t$ | $k=0$ | $k=1$ | $k=2$ | $k=3$ |
|---|---|---|---|---|
| 0 | 1 | $`1/4`$ | $`1/4`$ | $`1/4`$ |
| 1 | 1 | $`1/2`$ | $`1/6`$ | $`1/8`$ |
| 2 | 1 | $`3/4`$ | $`1/2`$ | $`1/12`$ |
| 3 | 1 | $`7/8`$ | $`3/4`$ | $`1/2`$ |

## Why a single column can fail

Take all rows of Hamming weight at most $`\lfloor n/2\rfloor`$, of density at least half. Use every column of the prescribed layer, with $`t\lt n/2`$. For any single column the image is a translated ball on the mixed positions with the other positions fixed. A face in that ball has at most $`\lfloor n/2\rfloor`$ free coordinates, by setting all its free translated bits to one. This many are possible by fixing the other translated bits to zero. Thus the minimum codimension is $`\lceil n/2\rceil`$ for **every** column, whereas all columns together give the full cube by taking the zero row. This separates the affine-row control from the arbitrary-row theorem. Direct checks at $`(n,t)=(4,1),(5,2),(6,2)`$ tested 64, 320 and 960 columns respectively.

## The all-mixed control and actual terminal prices

Ask for the parity of the decoded word, on $`n\ge1`$ letters. Its minimum valid codimension is $n$. With only mixed tables, revealing Alice's parity and Bob's parity suffices. The four terminal rectangles each have probability $`1/4`$. Every nonempty monochromatic rectangle fixes both parities, so four terminals are necessary. The script checks the even-even image through $`n=6`$.

On the **full** product, the exact minimum is $`2^{n+1}`$ sinks. Here is an elementary count. Write $m$ for the indicator vector of the mixed positions. The decoded parity is Bob's parity plus $`m\cdot x`$ over the binary field. In a nonempty rectangle with fixed answer, let $d$ be the dimension of the span of all row differences. There are at most $`2^d`$ rows. Each $m$ is perpendicular to that span, giving at most $`2^{n-d}`$ choices. For each such $m$, using one fixed row specifies the required parity of $b$, allowing $`2^{n-1}`$ orientations. Under the unrestricted uniform law the rectangle probability is at most $`2^{-n-1}`$. Covering requires the claimed count. An address tree followed by one Bob split according to the answer at the revealed row achieves it. The largest single-answer rectangles in dimensions one through three have 2, 8 and 32 pairs respectively, as checked directly. On a restriction to **one row** Bob alone can split by the answer. Such a restriction incurs the row density $`2^{-n}`$ in the full model.

## Source and priority checks

The precise conjecture and obstruction editions appear in the [source comparison](proof.md). I checked the LMMPZ full and ITCS statements and the Beame–Koroth v2 and ITCS statements and proofs. The parameter $`2^m\le n/(K\Delta)`$ in their Theorem 1.2 permits a deletion budget of $`(K-1)\Delta`$ at deficiency $`\Delta`$. Their example has more than that many all-one blocks in every column. A word identically zero on the undeleted positions is impossible. This comparison uses the all-one construction in Section 3, resolving a polarity switch in the surrounding prose. The [ECCC record](https://eccc.weizmann.ac.il/report/2022/173/) lists a December 20 revision. I did not establish byte identity across deposits.

A different constant-gadget comparison is [Pabbaraju, October 15, 2026, v2, Theorem 2](https://arxiv.org/pdf/2608.02533v2#page=4). It bounds the zero-cover number for a particular unambiguous DNF under a cyclic gadget. The [question on page 30](https://arxiv.org/pdf/2608.02533v2#page=30) concerns general lifting from worst-case zero-certificate complexity. Our hypothesis requires **every** allowed label to avoid all broad faces. Even for one function value, the minimum certificate size on that value may be tiny despite a large maximum. There is also a different gadget and a different set of inputs to cover. The calculation here does not settle that question.

Searches included the local program and semantic indexes, the library index, and public searches for subcube dispersers, constant Index gadgets, certificate complexity and nondeterministic lifting. The local historical vectors were stale. The offline academic sources reported S2AG CS v2 dated 2026-11-10, arXiv metadata through 2026-12-25 and Crossref links from 2026-07. S2AG returned 41 citations and 38 references for the LMMPZ proceedings DOI, 15 and 24 for arXiv 2211.17211, and 5 and 27 for arXiv 2608.02533. The Beame–Koroth proceedings DOI did not resolve there. A broad full-text search hit a temporary-space limit. Title, identifier, reference and citation queries and direct source checks were still available. This is a partial search. Neither a local miss nor the formal checks establish priority.
