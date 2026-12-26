# Attribution decision for the simulation obligation

**Retire priority for the qualitative separation. Retain the reviewed direct proofs and their quantitative claims. Reserve separate review of unrestricted real mass and the joint regularity candidate.** This is a SYNTH comparison under [the revised sprint](../../../../SPRINT.md) at `0e2df15306039ccddae10ce904bdbea0bc5721cf`, for [simulation](../../../../../../OBLIGATIONS.md). I developed the original width-eight product and have seen all the arguments compared here. This record supplies no independent review.

[The source trace](sources.md) locates the question in April 2022, compares versions and follows the December 2026 references. [Göös et al., §2.5(3)](https://arxiv.org/pdf/2205.02168v3#page=10) ask for simulation of integer by unary NS. [Braulov, Filmus and Smal (BFS), v1, Theorem 4.1 and p.14](https://arxiv.org/pdf/2612.37676v1#page=13) report the negative answer and [credit Cavalar, Göös, Riazanov, Sofronova and Sokolov by personal communication](https://arxiv.org/pdf/2612.37676v1#page=30). I could not recover their proof. **Known** below includes an explicit attribution when marked as such. **Different** identifies a concrete distinction from the statements I could inspect. Priority and overlap with unpublished work are **unresolved** throughout.

## What follows before comparing constructions

| Claim | Assessment | Decision |
| --- | --- | --- |
| Polynomial binary integer proofs can beat all polynomial unary replacements on CNFs | Known by attribution. BFS Theorem 3.4 proves the dictionary. Theorem 4.1 reports this edge externally. | Retire a first-answer claim. Keep the independent mathematical basis of the two-chain argument. |
| Some real support or mass obstruction | Conditional consequence. The [rounding argument](rounding.md) combines BFS's sparse pivot with UNARY's rectangular correction. A polynomial integer list plus **both** polynomial real support and mass would give polynomial unary mass, with arbitrary degrees and different supports allowed. | Narrow. A qualitative disjunction alone needs no new witness once the reported strictness and this argument are accepted. |
| Qualitative separation with short Resolution and unary SA, even on deletion-minimal exact triples of occurrence four | Conditional consequence with further work here. [Protected auxiliary bits](normal.md) and [a representative per variable](minimal.md) preserve a superpolynomial unary gap on a changed formula even for growing initial degree. | Narrow. Do not attribute this reduction to the five authors. Keep explicit rates, degree limits and the stated common families. |
| Low degree for the short integer proof, explicit input exponent, sharp tradeoffs or cheap small-mass rational repair | Different. The conditional reductions allow arbitrary starting degree and give no such explicit parameters. | Retain each on its own evidence. |
| Exponential **minimum real mass** at unrestricted support and degree, with a polynomial monomial comparator | Different. Neither the reported direction nor the short-support test gives this estimate. The small-rational-mass candidate below would itself rule out that inference from a qualitative gap. | Retain the two new candidates separately. Evaluate them against [Potechin–Zhang §4 question 4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=13). |

## Common ledger

A single finite list sums to one on **every** Boolean assignment. Each term is a complete violation of some input clause times any further literals on any inputs, including across blocks, with either polarity. Drop conflicts, collapse repeated literals and merge equal cubes, keeping any legal source. For the remaining real coefficients let $S$ count nonzero cubes and $`L=\sum_W|c_W|`$. Write $`L_{\mathbb R}`$ for the minimum real mass and $U$ for the minimum integer mass. A repeated signed-unit list realizes exactly the latter cost at optimum. Integer lists satisfy $`L\ge S`$. A real list need not. A short signed integer list with large binary coefficients is also a short rational list.

Degree includes the violation. No proof extensions, approximate equalities, dynamic rules or promises of consistent copies are allowed. Cut bits, activities, selectors, masks present as inputs, split bits, copies and enforcers all count toward $N$. Latent signed tests and parity **fillings** are analytical tools. Twins denote complements. Formal Boolean and twin side equations vanish on evaluation at every degree. On bounded-degree upper lists one can expand complements while saving each side multiple at constant cost. For the growing rational degree the exponential-in-degree cost is included. See [the precise translations](sources.md#what-is-proved-and-what-is-reported).

The next table prices printed proofs excluding the common input. Integer columns give degree, unmerged term upper bound and total signed binary bits with labels, sources and side terms. Resolution gives width and steps. Unary SA gives degree and units including slack and any signed terms moved across. A dash means no such short upper is used for that row. In the first five rows $n$ is the construction parameter. In the last row $`n=2^h,\ a=h^3`$.

| Formula | Inputs $N$ | Clause width and occurrence | Deletion-minimal | Binary integer NS | Resolution | Unary SA |
| --- | --- | --- | --- | --- | --- | --- |
| Two arms | $`\Theta(n^4)`$ | At most 8 and 336 | No | $`8,\ O(n^4),\ O(n^6)`$ | — | — |
| Shrinking arm $A$ alone | $`\Theta(n^3)`$ | At most 8 and 336 | No | $`8,\ O(n^3),\ O(n^4)`$ | — | — |
| $`A\land B\land P`$ | $`\Theta(n^3)`$ | At most 8 and 336 | No | $`8,\ O(n^3),\ O(n^4)`$ | $`6,\ O(n^2)`$ | $`8,\ O(n^2)`$ |
| Exact triples | $`\Theta(n^3)`$ | Exactly 3 and 4 | No | $`15,\ O(n^3),\ O(n^4)`$ | $`6,\ O(n^2)`$ | $`15,\ O(n^2)`$ |
| Minimal triples | $`\Theta(n^3)`$ | Exactly 3 and 4 | Yes | $`63,\ O(n^3\log n),\ O(n^4\log n)`$ | $`18,\ O(n^3)`$ | $`63,\ O(n^3\log n)`$ |
| Four blocks with selectors | $`\Theta(an^2)`$ | Exactly 3 and 4 | No | $`15,\ O(a^4),\ O(a^6)`$ | $`6,\ O(a^2)`$ | $`15,\ O(a^2)`$ |

The first three rows use the original two-bit XOR lift. An activity starts at most three ports and a cut touches two steps, each with at most six mismatches and one ascent. The raw cap 21 becomes at most $`21\cdot16`$ by complete parity preimages. No exact cap is claimed there. Even the first shrinking link alone would require $`2n+1=2C_1`$ on a satisfying assignment, impossible for an integer count. Hence deleting a later clause leaves a contradiction. In the redundant regular rows the Resolution proofs use fewer sources than the total number of clauses. In the minimal row every clause has a private witness. The satisfiability boundary at cap three and the force gadget are [earlier work](sources.md#search-coverage-and-boundaries).

## Claims and pins

### Two arms

**Reviewed, different quantitatively.** [UNARY's core](../ge-unary-diagonal/core.md) at `604a353e62029a5818e4719f4b43290ac5fbd43d` and [CHECK nine](../ge-check-nine/review.md) at `78921004e64a579518434981b28e39893dca9490`. For $`n\ge128`$ the shrinking chain has length $`n^2`$ and the growing chain length $n$. The shrinking terms suffice for the short proof. At every replacement degree,
```math
 S\ge (4/3)^{\lfloor n/32\rfloor}
 \quad\text{or}\quad L\ge 2^{n^2/2}.
```
Thus $`U\ge 2^{\Omega(n)}`$. The displayed integer construction gives $`U\le O(n^2 2^{n^2})`$ by geometric summation over the shrinking links. Keep the larger **conditional** mass exponent. The lower proof selects a restriction after seeing the list. The conclusion does not bound all real masses below by the second threshold.

### One shrinking arm with both separate easy blocks

**Reviewed, different quantitative conjunction.** [Product](../ge-synth-simultaneous/product.md) at `0678f4e969e162e882d25e0ae2932376702c2740` and [CHECK ten](../ge-check-ten/review.md) at `89ab9a7ee8178a91e761f0398da423635e6df894`. For $`n\ge32`$ and $`q=\lfloor2n/3\rfloor`$,
```math
 S\ge(4/3)^q\quad\text{or}\quad L\ge 2^{n-q}/3,\qquad U=2^{\Theta(n)} .
```
On one input the arm of length $n$ pays binary NS, the optional link $B$ pays SA with slack, and the pyramid $P$ pays Resolution in $`9n(n-1)+3`$ inferences in the reviewed trace. The lower argument controls arbitrary mixed terms with one common restriction. Already a lower bound on $U$ of this order, combined with [rounding](rounding.md), forces some exponential real disjunction. Keep the precise thresholds. Theorem 6 of Göös et al. gives the resulting Reversible Resolution implication.

Credit the [shared chain shortening](../../reports/2026-12-26-062058-ports.md) at `b3788bc41e1a5b2d212d3f32ed863d4c45555867` once. I separately obtained a factor-six estimate before reading that report. UNARY supplied the count law, and the joint proof used an improved moment ratio. [The prior receiving record](../ge-synth-simultaneous/decision.md#prediction-attribution-and-receiving-decision) distinguishes UNARY's prediction, acceptance in principle, and subsequent occurrence test.

### Real mass without a support budget

[UNARY's handback](../ge-unary-real/result.md) at `fbc855ab75ebca642c8c15cd997e08b90a68e724` records the following as candidates. **No independent review of these estimates is credited.** They compare the same formula and input encoding on both sides within each row.

| Claim and exact proof | Price against all real lists | Distinct input to the argument |
| --- | --- | --- |
| **Different, candidate.** [Shrinking count only](../ge-unary-real/count.md), `7c6288fef11cdbfd3a4f4b5fab5d384a2f41d20a`, $`n\ge32`$ | $`2^n\le L_{\mathbb R}\le U\le O(n^2 2^n)`$ | Bound sign moments through $n$ by controlling signed cells, then set higher characters to zero. Uniform parity completion discounts $k$ full pairs and $p$ other bits by $`2^{-k-p}`$. |
| **Different, candidate.** [Unchanged width-eight conjunction](../ge-unary-real/joint.md), `c3231d1c2da01e897e0fc5e66ce96af99aceb267`, $`n\ge32`$ | $`2^n\le L_{\mathbb R}\le U\le O(n^2 2^n)`$ | Two further all-width estimates, on the optional and pyramid blocks. The earlier three upper proofs are unchanged. |
| **Further candidate on the single block only.** [Common port order](../ge-unary-real/ceiling.md), `faed619375a5f1d619484bdcb7b5773a889d0106`, $`n\ge256`$ | $`8n(2n-1)2^n\le L_{\mathbb R}\le U\le O(n^2 2^n)`$ | Optimize low moments as well. Do not carry this factor to the product. |

A competing proof on the conjunction may ignore $A$ entirely. For $B$, signed retention on an injection uses moments $`(n+1)/(n+1-s)`$. An alternating difference over a matching of size $n$ cancels the mismatch unless all retained-edge choices are tested. For $P$, the path test pairs masks differing at an unqueried mark and uses the set of first tested vertices from the other sources. The pyramid isolation parameter is $n$. Each normalized factor must bound **every** lifted cube by one in absolute value and its own violation refinements by $`2^{-n}`$. Only then does multiplication control a mixed term. The joint proof even gives
```math
 \sum_W 2^{-p(W)}|c_W|\ge 2^n
```
for the number $p(W)$ of partially read pairs across all blocks. The tests are fixed before the list is known. The reviewed restriction needs to know its support.

For clarity, $`L\ge H`$ implies a coefficient of magnitude at least $H/S$ on a list of support $S$. There can be a very long list of tiny coefficients in the support branch of a disjunction. Conversely, even a universal real mass bound permits a partition into full assignments, one unit per assignment, choosing any violated clause there. So it forces no large **individual** coefficient at unrestricted support. And the polynomial integer lists themselves refute a superpolynomial lower bound on the number of rational terms without a mass budget. The comparison to Potechin–Zhang is the larger-mass direction for NS on constructed examples. It leaves their naturalness criterion to the reader.

### Exact triples with four occurrences

Use $`n\ge512`$ and $`q=\lfloor n/8\rfloor`$. Both rows keep
```math
 S\ge(4/3)^{q/(16\cdot1682)}
 \quad\text{or}\quad L\ge 2^{\lfloor n/2\rfloor-q},
 \qquad U=2^{\Theta(n)} .
```

* **Reviewed, different quantitative package.** [Simultaneous triples](../ge-unary-three/simultaneous.md) at `d4337517778b933262517898188bfa71777b55a6`, confirmed by [CHECK twelve](../ge-check-twelve/review.md) at `b013d5cfb2037c12dfa4676bfb46210b08a179e0`. Count this separately from CHECK ten. Split fillings must kill expensive tests even on auxiliary bits. Relay corrections must handle inconsistent copies for the upper lists. These operations also charge the copied slack and the lifted Resolution derivation.
* **Different, candidate.** [Deletion-minimal regular formula](../ge-unary-minimal/regular.md) at `ee30ee3b520b1e54ab72b234a6e374dee33a4244`. Switches and a second split make every clause indispensable. Shared masks, directed triangles and four-pattern replacements preserve private witnesses. The final projection on arbitrary terms is lossless back to the preceding triple formula. The claimed costs on this specific construction remain unreviewed here. [The separate representative construction](minimal.md#putting-the-promises-together) gives a candidate degree 41 and Resolution width eight on a **different** formula from the same seed. It changes neither the original pin nor its verification status.

No unrestricted real mass conclusion for these triples follows just by the split proof, which uses the size of the competing support. The reviewed bound survives even though a many-term real proof could pass its first branch.

### Four blocks with small rational mass

**Different, candidate.** [The supervisor's joint regularity calculation](../../reports/2026-12-26-065058-alignment.md) at `1b70b3d7a5c93b84f67181b69f6cd233812e465e` is distinct from the three-block real-mass claim. Use both arms at parameter $a$, the optional link and pyramid at $a$, and a selector block with $h$ selectors on $n$ labels. All selector copies and consistency clauses count. For sufficiently large $h$, $`q=\lfloor a/32\rfloor`$ and $`t=\lfloor q/8\rfloor`$, the all-degree claim is
```math
 S\ge R=\frac{\binom n h}{\binom{8t}h}
 \quad\text{or}\quad L\ge 2^{a^2/3}.
```

1. The growing arm's residual is repaired with a selector expansion. The resulting rational witness has degree at most $8h+32$, mass $`O(a^2)`$, denominators dividing $`2^a`$ and $`2^{h^2+O(h\log h)}`$ terms. It need not be a polynomial-bit rational list. The binary integer proof uses only the shrinking arm and has a different cost profile.
2. The candidate gives $`\log_2 U=h^2+O(h\log h)`$, and the same log minimum support under the indicated small mass budget. Minimum degree at any fixed polynomial mass budget admitting that witness is $`\Theta(h)`$. This follows on the lower side by counting at most $`(1+2N)^d`$ cubes of degree at most $d$. Given only that unary exponent, the [integral correction](rounding.md#reading-the-implication) recovers a leading coefficient $`1/(\log_{3/2}2)`$ in the support lower estimate, short of one.
3. With degree at most $t$ and $`L\lt2^{a^2/3}`$, **any** designation of one source per term must touch at least $`(h-1)n(n-1)`$ underlying selector collision clauses. This counts underlying sources even with auxiliary names. A support lower bound alone does not distinguish many refinements of a few sources.

Keep these three claims together as promises of the same formula but test each separately. The rational construction allows small real mass. It provides no counterexample to the three-block claim, which lacks this extra source of cheap mass.

## Actual indexed length and decision boundary

Let $I$ denote the length in bits of an explicit list of clauses using a sign and a fixed-width index per literal. All rows have $`\Theta(N)`$ clauses of bounded width. For the count blocks, interior ascents already supply the lower count. For the regular formulas the count is exactly $4N/3$. Thus $`I=\Theta(N\log N)`$, independently of whether the proof cost includes a copy of this input.

* For the two arms, $`n=\Theta((I/\log I)^{1/4})`$. The guaranteed log unary lower bound is of order at least this fourth root. The conditional log mass threshold scales as $`\Theta((I/\log I)^{1/2})`$.
* For the single arm, the product and both triple variants, $`n=\Theta((I/\log I)^{1/3})`$. The log unary cost has this cube-root order. Only the new real candidates give this order for log minimum real mass on the single arm and original product.
* For the selector formula, $`\log_2 I=2h+4\log_2 h+O(1)`$. Its log unary cost and log minimum small-mass support are $`\tfrac14(\log_2 I)^2+O(\log I\log\log I)`$. The short binary cost is $`O(h^{18})`$ before the common input. This is a quasipolynomial list separation.

Retain the reviewed negative answer on its local proof. Keep the new real-mass claims, the selector tradeoffs, the deletion-minimal variant and the general reductions at candidate status until independently checked. The first external gap is a public proof identifying the already attributed witnesses. The first gap in promoting the reviewed width-eight result to an unrestricted real statement is validation of the completed moments and **both** extra tests. Source pins and access limits are in [sources.md](sources.md). The new mathematical arguments, exact checks and Lean coverage are in [rounding.md](rounding.md), [normal.md](normal.md) and [minimal.md](minimal.md).
