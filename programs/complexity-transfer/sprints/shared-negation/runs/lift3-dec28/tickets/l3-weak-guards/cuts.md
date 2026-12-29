# A hidden inner product on physical permission ports

**GUARD · reuse · candidate.** This supplies the second inequality in [the joint law (1)](law.md). A parity equation on a matching permits sampling both laws **before** choosing the two tests. The construction works despite errors on both sides. Each trial below defines a distribution of actual raw masks. Its internal choices are never advice to the physical decision.

## One large piece and eight choices per owner

Use the pruned data piece $Q$ in [the placement](law.md#install-three-large-pieces-alongside-the-sweep). Its owner graph $G$ has $`m=\Theta(P)`$ vertices, maximum degree at most the fixed $\Delta$ and edge expansion at least some fixed $`\sigma\gt0`$. Its socket graph consists of one cycle per owner and one link per edge. Each cycle has a reserved socket with no link. Delete **only for defining the following connected subgraph** all reserved sockets with their incident cycle edges. The remaining paths, joined by the links, form a connected graph $H$.

At each reserved socket choose one cycle edge as its connection, with other endpoint called the reader. Every logical edge label used below fits in the original alphabet. Interpret a few of its bits as coordinates over the binary field, setting all unused bits to zero.

* For each owner $u$ sample a uniform symbol $`s_u\in\{0,1\}^3`$ independently. At its reserved socket permit exactly two tuples. Both pin the other edge to zero. The connection may carry zero or $`(1,s_u)`$. Thus among the eight fixed physical permission ports for the nonzero choices, exactly one is enabled. These are the $`8m`$ marked inputs. The two tuples form a line. This use of the reserved socket works also for the unit tree root since that equation prescribes a coefficient total.
* Take a layout of vertex-disjoint simple paths in $G$, each with two distinct endpoints and fixed orientation. The next section specifies its law. Each path lifts to a path in $H$ from one endpoint reader to the other via its successive links and the intervening owner paths. Lifts are disjoint. On every edge of $H$ keep one parity bit. On the lifted paths also carry a payload bit. Set this coordinate to zero on all other edges. At internal vertices of a path equate the two payload bits. Choose independent uniform **nonzero** three-bit linear forms $`g_u`$, applied by the readers. Let $`b_u=g_u(s_u)`$.
* At a sender reader require the first connection bit to be one. Transmit the form applied to the last three bits as payload. At the receiving reader require the first connection bit to equal the arriving payload. Add the form applied to the last three connection bits as a local demand. Elsewhere outside these endpoints require connection zero at the readers. At each vertex of $H$ require the sum of incident parity bits to equal its local demand, zero away from receivers, plus one independent fair bit $e$ added at a single fixed vertex. All rules at a vertex are imposed together, including when that vertex is the fixed one.

The permissions at nonreserved sockets are **all** tuples satisfying these equations. They depend on layout, forms and $e$, never on the symbols. For each fixed choice of the symbols all lists are affine relations. For unit demand one, odd total at every socket and equality of the marginal sums for each label yield a common binary vector on each edge by summing its labels with the tuple coefficients. Each local vector lies in the local relation since an odd affine sum stays in it. Conversely one consistent assignment suffices, taking the chosen tuple at each socket. There is no relaxation at a fixed layout. The physical direct system is homogeneous at demand zero.

The receiver's last three connection bits are the sender's transmitted bit times the receiver's symbol. The contribution is exactly $`b_u b_v`$ on a path from $u$ to $v$. All other payload equations can be satisfied. The parity equations on the connected $H$ are solvable precisely at even total demand by spanning-tree elimination. Consequently

```math
 Q=1\quad\Longleftrightarrow\quad
 W=e+\sum_{(u,v)\ \mathrm{paths}} b_u b_v=0 \pmod 2 . \qquad (6)
```

Here $W$ denotes the resulting bit. The extra fair bit makes the two signs equiprobable even for an empty layout. Use the laws conditional on $`W=0,1`$ as $`Q^+,Q^-`$ in [equation (3)](law.md#the-sweep). The total count of $Q$ permissions at fixed layout, forms and $e$ is independent of **all symbols**. This remains true for the exterior count compensation. In the comparison of $\mu$ with $`\nu_p`$, the total physical weight is determined by the fixed pins, group count $R$, sweep and independent extra padding. It is independent of the layout, forms, symbols and $e$. Both laws give the same weight distribution. One may fix an offset or use the whole overlapping range.

## One layout law against two physical partitions

The opposite-cell counting device and sampling of disjoint short paths are adapted from [REDESIGN's sound-pair test](../l3-boundary-queries/game.md#many-common-crossings-for-any-fixed-pair-of-cuts) at `ebb14f03a1bfdd079ee1080564ae5ce9d4917a7e`. We use the owner expander inside $Q$ instead of routing the comparisons on the physical core.

Fix any two partitions satisfying the balance in (1). Color each marked port by its two sides. The largest of the four cells has at least $`2m`$ ports. Its opposite differs in size by at most $`8m/9`$ since each marginal is within $`4m/9`$ of $`4m`$. Both have at least $`10m/9`$ ports. For either cell there are at least $`m/63`$ owners having two or more of its ports, since $r$ such owners give at most $`m+7r`$ ports. Choose disjoint sets of at least $`m/200`$ owners on the two sides, rounding up for large orders. Fix two eligible symbols per selected owner.

Some fixed $b$ allows $`\Omega(m)`$ mutually vertex-disjoint paths of length at most $b$ between these two sets. Indeed every vertex separator, allowing deletions at the terminals, has linear order. If it removes fewer than $`m/400`$ vertices, the remaining components containing the first set and the remaining components containing the other each have union of size at least $`m/400`$. They are disjoint. The smaller union sends at least $`\sigma m/400`$ edges to the separator of degree at most $\Delta$. Integral vertex flow gives linearly many disjoint paths. Since their vertex counts sum to at most $m$, at least half have length bounded by a common constant $b$ fixed from these estimates.

**Sample without using the cuts.** Include every simple path of length from one through $b$ in a catalogue, once up to reversal. Orient each by any fixed order of its endpoints. There are $`O(m)`$ entries. Their conflict graph for sharing a vertex has bounded degree $F$, since the graph has bounded degree and $b$ is fixed. Mark each independently with probability $`1/2`$ and keep exactly the isolated marked entries. This is the layout law in (6).

For the two cuts fixed above, thin the guaranteed paths greedily to a linear list with disjoint closed conflict neighborhoods. This loses at most a factor $`1+F^2`$. The retention events are independent with probability at least $`2^{-1-F}`$. For analysis draw each endpoint symbol by first deciding whether it lies in its designated pair, then choosing uniformly within the indicated set. The chance to lie in the pair is $`1/4`$. The independent form separates the pair with probability $`4/7`$, since exactly four nonzero forms are one on their difference. Retention with both endpoint conditions therefore occurs independently on the list with probability at least

```math
 p_*=2^{-1-F}(1/7)^2 .
```

For $N$ candidates and $S$ such successes, $`\mathbb E2^{-S}\le\exp(-Np_*/2)`$, so the probability of fewer than $`Np_*/2`$ is at most $`\exp(-(1-\ln2)Np_*/2)`$. Thus outside an event of probability $`2^{-\Omega(P)}`$ we have $`r\ge\beta P`$ independent crossing products for some fixed $`\beta\gt0`$.

Condition on the layout, forms, $e$, pair-membership flags, and all symbols except those of these retained crossings. Also condition on controls, sweep and independent padding, in the unconditioned law **before splitting by $W$**. The remaining endpoint bits $`x,y\in\{0,1\}^r`$ are independent fair bits and

```math
                 W=e'+x\cdot y \pmod 2
```

for fixed $e'$. Orient the variables by color even if the transmission direction was reversed. In each of the two partitions, all changing raw inputs on a given side now depend on just one of $x,y$. The sides may interchange. Unmarked raw inputs, compensation, weight and ordinary regional answers are fixed. By [the simultaneous control estimate](law.md#control-laws), outside another exponentially small event all allowed free answers are fixed too. Their qualification used no part of $x,y$. Thus two protocols using different cuts, in any order, act here on a **common** product space. This step would fail if matching and symbol choices depended on the data tests.

## Comparison calculation

The exponential comparison bound for uniform inner product is prior work. In particular see [Werby, Hexagon v3, Theorem 1.1 and Corollary 1.4](https://hexagonmath.org/pdf/2612.02955v3#page=2), with sharper constants, and the earlier potential in [Chattopadhyay, Lovett and Vinyals](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CCC.2019.14). Here is a direct weaker argument retaining an explicit tail for use on individual paths.

A deterministic ordinary transcript cuts out a rectangle. On each such rectangle use the uniform product distribution. To resolve a comparison, take a median of the left values, known from the transcript and the protocol description. Exchange each side's ternary relation to that median at cost at most four ordinary bits. This determines the answer except if both lie strictly above or both strictly below. In these two cases retry on the indicated rectangle. The chance of retry is at most one half since either strict side of the left distribution has mass at most one half and the two right probabilities sum to at most one. Ties are resolved. The next rectangle still has independent uniform sides. One-sided messages finish in one trial.

For at most $t$ comparisons or bits, truncation after $d$ trials loses at most $`2^t(3/4)^d`$ probability. After completion count dummy completed queries in any remaining trials. At each trial the conditional expectation of two to the negative number of completions so far decreases by a factor of at most $`3/4`$. Apply Markov's inequality. Up to truncation there are at most $`2^{4d}`$ rectangular transcripts. On any rectangle $`U'\times V'`$ the absolute sum of the signs of inner product is at most $`2^{r/2}\sqrt{|U'||V'|}`$ by Cauchy–Schwarz and orthogonality of the rows of the sign matrix, obtained by pairing columns differing at a coordinate on which two rows differ. In particular the normalized sum, divided by $`2^{2r}`$, is at most $`2^{-r/2}`$. Every Boolean outcome $H$ of the computation therefore satisfies

```math
 \left|\mathbb E\,(-1)^W H\right|\le
                   2^{4d-r/2}+2^t(3/4)^d . \qquad (7)
```

With $`d=\lfloor r/16\rfloor`$ and $`t\le r/128`$ this is exponentially small. This proof only uses analytic transcripts. It does not replace physical comparisons by free primitives.

Take $H$ to indicate a hit completed within $`\delta P`$ total queries, zero on timeout. For fixed partitions apply (7) in the exposed product and average over the conditioning, bounding the exceptions by their probabilities. Since the two signs in (6) have equal probability before conditioning, this gives

```math
 \big|\mu H-\nu_p H\big|=2\big|\mathbb E\,(-1)^W H\big|
             \le 2^{-cP}. \qquad (8)
```

The conditioning is only for this unconditional signed expectation. Conditioning first on the sign would destroy independence. The bound holds at any fixed total weight of the two compared laws as well, since that weight is independent of the layout and of the controls by compensation. In particular arbitrary weight-dependent cuts and continuations are allowed. Finally $`H\le D`$, so

```math
 \Phi(D)=\mu D-\nu_sD-\nu_pD
 \le\mu(D-H)+\mu H-\nu_pH\le\Pr_\mu[E]+2^{-cP}.
```

This proves (1). If the implementation uses unexpected long traces even on some failures, no correct answer on those failures was assumed. For zero negative hits, (8) even bounds the mass of **all short positive hits** by $`2^{-cP}`$ for each pair separately.

### Other uses of the partitions

A short hit can be described by a Boolean event whose truth requires following a particular path of comparisons and messages. Guessing that path for analysis fixes all comparisons and both partitions. For each such event the previous bound applies separately, including if one partition is unused. Thus:

* The two partitions may be chosen along the computation using recorded answers, with at most two on each short accepting path. For each path verify its comparisons with the proposed prefix fixed. There are at most $`2^{\delta P+1}`$ short paths, so shrinking $\delta$ further below the fixed exponent in (8) absorbs the sum. Here every choice of question must be determined by that prefix, the public weight and fixed circuit. An unrecorded arbitrary selection of a cut from the layout is excluded.
* More generally each test can be a signed sum of bounded outcomes evaluated with their own two partitions, with sum of absolute coefficients $`2^{o(P)}`$ and $`o(P)`$ queries per term. By linearity its expectation difference between $\mu$ and $`\nu_p`$ stays exponentially small. Apply that to both endpoints, using $`B\le A`$ only for dropping the penalty on $`\nu_s`$. This includes disjoint sums and mixtures. A rule for a union of overlapping events must justify its coefficients. There is no automatic addition of their negative hit probabilities.
* A single message giving the result of a comparison between two arbitrary weighted sums of locally computed values is allowed. It may be chosen from any number of candidate comparisons based on the history. A whole integer result sent across the cut must be encoded or its used threshold tests counted. Revealing its binary digits, addresses or extra internal signals without accounting would change the test. The physically priced pair (5) is an explicit escape. Any descriptions of both its outputs in this model must have at least $`\Omega_a(\ell/P)`$ long positive hit mass.

The previous [two-cut result](../l3-boundary-queries/game.md#proof-of-the-record-bound) takes a law on positives and prohibits every negative hit. An equality disagreement chosen after seeing a record repeated on two positives may have negligible mass under a fixed negative law. Equation (6) supplies enough **signed average** obstruction to use with a negative law fixed before choosing the tests. [The supervisor's two-law calculation](../../reports/2026-12-29-014629-two-laws.md#why-both-bounds-hold-at-once) supplies the other half of the challenge. The comparison bound alone, even in its stronger published forms, does not supply the physical masks or the combined laws.

## Verification

[TwoLaws.lean](TwoLaws.lean) checks the receiving bit, median retry and potential inequalities, the mixture bound, summation and the physical veto identity. Lean 4.19.0 at trust zero with warnings as errors reports at most `propext`, `Classical.choice` and `Quot.sound`. [two_laws.py](two_laws.py) checks 12,544 coefficient systems on a contracted single link with both demand values, 33,762 cell counts, 110,875 terminal rectangles from adaptive comparisons with ties and 5,033 mixture inequalities. These are finite controls. The geometric construction, restriction to product laws, comparison simulation, complexity estimates and mathematical deductions on the full promise are hand proofs. No independent verification of those arguments is claimed.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-weak-guards
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/TwoLaws.lean")
python3 -B "$d/two_laws.py"
node graph/github_math.cjs "$d/law.md" "$d/cuts.md"
```
