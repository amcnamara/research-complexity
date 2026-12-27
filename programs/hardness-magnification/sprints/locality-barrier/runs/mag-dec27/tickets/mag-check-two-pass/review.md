# Two passes with fixed outside positions

**Confirmed under `merge`.** For every fixed $`0\lt\delta\lt1/2`$, exact membership is impossible for sufficiently large $n$ if $`|U|\ge (1/2+\delta)N`$. Under the requested accounting this requires at least $`(5/2-o(1))N`$ raw pins.

Here $`N=2^n`$, $`s=n^2`$, $`B=\Theta(n^4\log n)`$ is integral and $`L=N/B`$. Logs are binary. Membership means minimum size at most $s$ on the address inputs, charging one for each binary AND or OR, unary NOT and constant, with free inputs, fanout and output choice. Two fixed partitions each have $`O(L)`$ parts of size at most $B$. The implicit constants are fixed as $n$ grows. The **record** consists of all first-part parities and every raw value outside a fixed $U$. The outside positions are fixed in advance and their values can vary with the input. Each second part simultaneously gives an arbitrary Boolean function of its local word and this record. An unrestricted deterministic decoder receives the record and those bits and must be correct on every table.

The quantifier implies $`\limsup |U|/N\le 1/2`$ along any successful unbounded sequence with the stated size bounds. Otherwise a fixed positive margin below the excess occurs infinitely often. Thus two complete passes and one charge per distinct additional outside position cost

```math
2N+(N-|U|)\ge (5/2-o(1))N.
```

No sufficiency claim at this price follows. This leaves open the precise boundary at half, other first summaries, adaptive outside locations, feedback among second readers and unrestricted circuit cost. In particular the statement gives no magnification conclusion.

## Review scope and test

The [supervisor authorization](https://github.com/amcnamara/research-complexity/blob/7b6d90ff491f5544e641976789e1ce92639a5135/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-110944-edges.md#L74) specifies one default pin of `mag-merge-two-pass` at `42ae52dd61c0abd5e1024880724b8a2a337314d5`. I inspected and checked the SHA-256 digest of each of the two files at this revision.

| Source | SHA-256 |
|---|---|
| [two-pass.md](https://github.com/amcnamara/research-complexity/blob/42ae52dd61c0abd5e1024880724b8a2a337314d5/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-two-pass/two-pass.md) | `0ae6e1e8739b3671be223036b1150d06726b9020346ec7f9efc1675458401564` |
| [Blind.lean](https://github.com/amcnamara/research-complexity/blob/42ae52dd61c0abd5e1024880724b8a2a337314d5/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-two-pass/Blind.lean) | `6347101e69851ec1ef3f43421d3186dabe743a2efc8cd4725e091bdd45f79e0f` |

The independent test and prior exposure were frozen at 11:18:06 UTC on 2026-12-27.

> Try to disprove the claim using a first vector that selects local tests specifically protecting the positive tables of that transcript, including all-zero tests that forbid every nonzero local change. Pair unseen positions in each first part to freeze parity and model each paired flip as an edge between second parts, allowing loops, high multiplicity and a sparse high-girth remainder. Test if many alternatives can really coexist at a single positive table, or if one can splice short collisions at a threshold witness while keeping exactly the same outside word and full first vector. Stress an adversarial scattered unseen set that can bias or identify cheap inputs via the complement. Check the majority loss, selection order and charges for both full passes separately.

> I have checked prior claims in this run including the affine branches, pins, cuts, projections, hybrid and list costs, and most recently the four-reading result for simultaneous Boolean observations. I know the inexpensive sparse ball, the feedback upper construction with two initial parity readings, and the unused-input threshold and common positive table methods for producing a decision contradiction. I saw a supervisor note that a full parity vector can select many tests and that a two-pass test was open. I have not seen a proof of this assigned majority threshold for a fixed outside set.

The first adverse example matters. At a prescribed record, each second part can test equality with one favored word. Even all-zero tests suffice to isolate the zero table. An argument requiring a collision there would fail. I recorded the idea of pairing both halves, completing sparse changes by paths and covering all possible threshold stages before opening the evidence. Below I check the pinned argument, then give a different selection proof with fixed partners and a deterministic covering step. The two proofs share the threshold construction and the short path count. Only the second proof invokes a published bound on properly colored graphs. The verdict concerns the named files and claim alone.

## Common record at the decision boundary

**Why the threshold suffices.** Suppose $F$ ignores one coordinate $v$ and costs exactly $s$. Its restriction to $`v=1`$ costs exactly $s$ by free extension and constant propagation. It is nonconstant for large $n$. Any nonempty change confined to $`v=0`$ introduces dependence on $v$. A circuit for the changed table cannot output $v$ directly, by the unchanged restriction. On fixing $`v=1`$ at least one gate directly reading $v$ simplifies to a constant or a wire. Propagated constants can all be eliminated at a nonconstant output, even with paid constants. Thus the changed table costs at least $`s+1`$. One such change with the same observations refutes decision.

**Counting usable pairs.** Write $m$ for the larger number of parts. In each address direction, the number of pairs wholly inside $U$ is at least $`|U|-N/2\ge \delta N`$, by filling the $`N/2`$ pairs once before counting their second occupants. For a separate check of the loss to internal pairs, take an address uniformly in a second part $X$. The probability of another address in $X$ differing only in coordinate $i$ is exactly the conditional entropy of bit $i$ given all the other bits. The fiber size is one or two, with equal probabilities within a fiber. Summing over $i$ gives at most $`\log |X|`$ by dropping the later coordinates in the conditioning and using the chain rule. Each internal edge counts twice. Hence some $v$ loses at most $`N\log B/(2n)=o(N)`$ pairs. This argument permits the complement of $U$ to be arranged adversarially.

A context is the address without $v$. Removing contexts outside the central $`n^{2/3}`$ weight window costs $`o(N)`$ by variance. With $`h=\lceil(41/20)\log n\rceil`$ choose distinct coordinates $`w,y,u,x_1,\ldots,x_h`$. Requiring $`w=y=u=0`$ and all $`x_i=1`$ keeps an expected $`\Omega(2^{-h})`$ fraction. Each prescribed bit has conditional probability at least $`1/2-O(n^{-1/3}+h/n)`$, and the product of the $`h+3`$ lower bounds divided by $`2^{-(h+3)}`$ tends to one. Color second parts independently red or blue. Requiring the end with $`v=0`$ red and the other blue costs another factor four because those parts differ. Thus a pool of $M$ contexts exists with

```math
M=\Omega_\delta(N/n^{41/20}),\qquad
m/M=O_\delta(n^{-39/20}/\log n),\qquad
n^c B/M=o(1)\ \text{for every fixed } c .
```

Use $`a(e),b(e)`$ for the first parts at the zero and one ends of context $e$ and $`X(e)`$ for its red second part. Each fiber of these maps has size at most $B$. Toggling both ends in a set $S$ fixes the record whenever the edges $`a(e)b(e)`$ of $S$ have even degrees. A loop contributes twice. The outside word stays fixed because both ends lie in $U$. On a red part only the zero ends can change.

**One sequence for all even supports.** For every such $S$ of size at most $`1000n`$, start with its context indicator on $`w=0`$ and $y$ on $`w=1`$, ignoring $v$. Sharing prefix tests for chunks of $`\lfloor\log n\rfloor`$ variables uses $`O(n)`$ gates per chunk including negations. Combining the chunks costs $`O(n/\log n)`$ per specified point. Including a paid zero for an empty set and the selector, the total is $`O(n^2/\log n)=o(s)`$ uniformly.

For each desired conjunction of $`\lfloor h/2\rfloor`$ distinct variables among the $`x_i`$, successively substitute $`y\gets y\lor u`$, then $`u\gets u\land x_i`$ for its indices, then $`u\gets u\lor w`$. A single gate feeding every previous use of an input raises minimum cost by at most one. On $`w=0`$ the first substitution preserves the joint requirement $`y=u=0`$. A middle step with $`x_i=0`$ cannot create a new context because all selected contexts require $`x_i=1`$. The last step leaves $u$ unchanged there. Thus even the intermediate tables have the required indicator. On $`w=1`$ the last substitution supplies one, completing the disjunct and freeing $u$ for the next term. Every intermediate background there is common.

On $`w=1,y=0`$ the distinct choices of disjuncts give log count at least $`2^h/(h+1)`$ by testing the middle layer. This exceeds the $`O(s\log(n+s))`$ bits describing a circuit of cost at most $s$, including its two predecessor indices per gate and output choice. Choose a single endpoint outside all such restricted outputs. Its sequence has at most $`1+(h+2)2^h\lt n^3`$ stages. Every support therefore attains size exactly $s$ somewhere, possibly at a different stage for each. At any one stage $j$ the record is identical for all even supports.

Fix a comparison support $`S_j`$ of exact cost $s$ for each attained stage. Its at most $`1000n`$ touched red parts are exceptional. In another red part, call a local choice of zero ends **blind** if it gives the same answer as the empty choice on that stage's background, with the record fixed. Otherwise it is **visible**. Each comparison table agrees there with the empty choice, even if the full empty-support table is negative. A nonempty selection of blind choices in distinct nonexceptional parts giving even degrees at the first parts $a$ is impossible. Flipping exactly these zero ends preserves the record and each answer at $`S_j`$ while crossing the decision boundary. In particular all tests refer to the actual feedback, which may be different at every stage.

## Checking the pinned collision argument

**Color avoidance.** In a multigraph on at most $`m\le 2^n`$ vertices with at most $`\Delta`$ incident edges of each color per vertex, at most $`4n\Delta m`$ edges lack a path of length at most $`2n`$ between their endpoints avoiding their color. Loops have the empty path. If more edges failed, peel the failing subgraph below degree $`4n\Delta`$. This leaves a nonempty subgraph since deleting all vertices would remove fewer edges than it started with. From a root count walks of length $n$ with distinct colors. There are at least $`(3n\Delta)^n`$. Two ending at the same vertex with different color sets yield a closed walk with a color used once. Removing the unique edge gives a walk around it avoiding its color, which shortens to a path. Thus each endpoint has a fixed color set and contributes at most $`n!\Delta^n`$ walks. Even $`2^n`$ endpoints cannot account for the lower count. This requires neither simple walks nor a bound on edge multiplicity across colors.

**Repeated cells.** If at least half the contexts lie in repeated $`(a,X)`$ cells, disjointly pair contexts within those cells. At least a third of the population of a repeated cell survives as pairs, so there are $`\Omega(M)`$ pairs even after dropping red parts containing only one pair. Join the two $b$ values of each pair since its two $a$ incidences cancel. With distinct temporary edge colors the path count gives a cycle of at most $`2n+1`$ edges, including a loop or two parallel edges. Removing every used red part costs at most $`(2n+1)B`$ pairs per step. After $`n^3`$ steps the remainder is still larger than $`4nm`$. We get $`n^3+1`$ even supports each of size at most $`4n+2`$, with mutually disjoint sets of red parts.

Two supports attain exact cost at the same stage. At a red part used by the first, the second has the background word. Their two distinct local words lie in a common cube formed from all retained pairs of that part. It has at least four words, and moving from either base to any other word by toggling those pairs' zero ends preserves all first parities, the outside word and all other second answers. The new table is negative. Both base words would need singleton fibers for the same Boolean test on this cube. If their bits coincide they already violate this requirement. If the bits differ, a third word must share one of them.

**Simple cells.** In the remaining case retain just the unique $`(a,X)`$ cells, still a constant fraction. Within any red part the $a$ values are distinct. For each attained stage there are at most $m$ blind singletons at nonexceptional parts, since two with the same $a$ give a forbidden change. In any subset $H$ of first parts the number of nonexceptional red parts with a blind pair induced on $H$ is at most $`|H|`$. Select one such pair per part. Any cycle among these edges, including parallel edges, would be a forbidden change.

For tests on at most $K$ contexts per red part with at most $D$ partners per context, $`1\le D\le K`$, I obtain the pinned bound (2). Retain each first part independently with probability $`p=1/\sqrt{KD}`$. For $r$ blind pairs in one part the induced count $Z$ has expectation $`rp^2\le1`$. Conditioning on one pair being induced leaves at most $`2D`$ intersecting neighbors with conditional probability $p$ each. Every disjoint pair retains probability $`p^2`$. Consequently $`\mathbb E Z^2\le4\mathbb E Z`$ since $`Dp\le1`$, and $`\Pr[Z\gt0]\ge rp^2/4`$ by Cauchy–Schwarz, also valid at $`r=0`$. Summing over parts and using the induced bound gives at most $`4m\sqrt{KD}`$ blind test pairs overall.

**Two targets.** Take contexts $`d,d'`$ with common first part $a$ and distinct red parts. In each target use a partner $e$ of $d$ in its red part, and likewise $`e'`$. If both $`\{e\}`$ and $`\{e,d\}`$ are visible, their bits are equal since there is just one value opposite the background bit. The same holds at the primed target. Once an exact support realizes either pattern at each target, toggling just the zero ends of $`d,d'`$ preserves the first vector, outside word and these two answers. All remaining second parts see identical local inputs. This contradicts exactness.

I checked the two sampling cases with $`D_0=\lceil\sqrt n\rceil`$ and $M$ denoting the population after each constant-fraction thinning.

* For light $`(b,X)`$ cells, the edges $`a(e)b(e)`$ of color $`X(e)`$ have local color multiplicity at most $`D_0+1`$. Drawing uniformly and then uniformly again in the same fiber preserves the uniform marginal, even for unequal fiber sizes. Thus $`d,d'`$ are exchangeable, and the two further draws in their red parts are each uniform marginally. A target coincidence or a repeated local draw costs $`O(m/M)`$. Bad edges cost $`O(nD_0m/M)`$. Given $d,e$, at most $`2n`$ choices of $`d'`$ have a color on the fixed path for $e$, by uniqueness of $`(a,X)`$. Averaging costs at most $`2nm/M`$, also in reverse. The symmetric difference of the two completed edges is even and meets the targets in the desired singletons. Shared path edges can cancel safely. At a fixed stage exceptions cost $`O(nB/M)`$ and blind singletons $`O(m/M)`$. Within a red size band $`[r,2r)`$, (2) with $`K=D=2r`$ bounds blind unordered pairs by $`8mr`$. Each orientation costs at most $`1/(Mr)`$ in probability, giving $`O(m\log(2B)/M)`$ across bands.
* For heavy cells take even chunks of size $`k=2\lfloor D_0/2\rfloor`$, retaining at least half. Match uniformly within chunks. Contract each matched pair to an edge on its two $a$ values. Its $b$ incidences cancel and its color occurs at most once per vertex. Conditional on any matching, fix all paths before drawing the two targets. The bad-path and interference bounds now cost $`O(nm/M)`$. Expanding completed edges gives the desired doubletons in at most $`8n+4`$ contexts overall. The partner is marginally uniform even for a fixed matching. Averaging over the matching makes each ordered pair in a chunk have probability $`1/(M(k-1))`$ on either side. Applying (2) to all candidate pairs with $`K=B,D=k`$ bounds the probability of testing a blind pair on one side by

```math
\frac{8m\sqrt{Bk}}{M(k-1)}
=O_\delta\!\left(n^{-39/20+2-1/4}/\sqrt{\log n}\right)
=O_\delta\!\left(n^{-1/5}/\sqrt{\log n}\right).
```

These estimates use unconditional error probabilities. In particular the visibility bound does not require uniform partners after rejecting bad geometries. The light path loss is $`O_\delta(n^{-9/20}/\log n)`$, and the error for either trial is eventually at most $`n^{-1/10}`$ per attained stage.

Fix comparisons first. With 64 independent trials, the probability of missing some attained stage is at most $`n^3 n^{-64/10}=o(1)`$. Separately a designated target hits any given red part with probability at most $`B/M`$ before any filtering. Independence between trials bounds all cross-trial interference by $`2\cdot64^2(8n+4)B/M=o(1)`$. Their symmetric difference is even, uses at most $`64(8n+4)\le1000n`$ contexts and preserves each successful target pattern. Its own exact stage was among those covered. This closes the dependence on the eventual support. No independence of stages or positivity of an empty-support comparison is required.

## Independent check with fixed partners

Here is a second way to handle the simple cells. It removes the light and heavy split, fixes all partners before testing visibility and covers stages deterministically. It uses the same pool, common backgrounds and short path fact already checked. I developed the fixed matching argument after reading the pin.

### Complete the parity constraint first

Within each red part $X$, pair as many contexts as possible at equal $b$. Pair the leftovers in $X$ arbitrarily, dropping at most one. Only $m$ contexts are lost, and among the leftovers each $b$ occurs at most once in $X$. Write $e$ for the fixed partner of $d$. Construct one multigraph on the first parts, using color $X$ for every edge made at $X$.

* For $`b(e)=b(d)`$ use a single edge $`a(e)a(d)`$, representing both contexts.
* For $`b(e)\ne b(d)`$ use the two ordinary edges $`a(e)b(e)`$ and $`a(d)b(d)`$, each representing just its own context.

Each vertex sees at most two incidences of a given color, at most one from an $a$ and at most one from a leftover $b$. The edges represent disjoint context sets and preserve parity on expansion. A **target** named by $d$ requests the single edge representing both contexts in the first case and only the edge of $e$ in the second. Complete the requested edge by its fixed short path avoiding color $X$. At most $`O(nm)`$ names fail, since any edge is requested at most twice. After expansion a successful completion has at most $`4n+2`$ contexts. Its intersection with $X$ is exactly one of the two patterns for $d$.

Group the remaining names by $`a(d)`$. In one group all target colors differ. A name rules out at most $`2n`$ other names whose colors occur on its path. Take a maximal disjoint pairing of names within the group such that neither rules out the other. If $u$ names remain unpaired then $`\binom u2\le 2nu`$, because every unpaired pair has at least one exclusion. This wastes at most $`4n+1`$ names per group. Therefore $`\Omega(M)`$ disjoint pairs of names survive. Each pair defines a trial by taking the symmetric difference of its two expanded completions, of total size at most $`8n+4`$. Its target colors do not interfere, and the two proposed flips share one first part.

### Bound bad trials at each stage

At a fixed attained stage the singleton estimate costs at most $m$ names because the partner map is a bijection. Exceptional targets cost at most $`1000nB`$ names. For the remaining blind partner pairs, draw an edge between $`a(e)`$ and $`a(d)`$ with color $X$. These edges are properly colored since the partners form a matching inside each part and $`(a,X)`$ is unique. A loop is impossible. Parallel edges would have distinct colors and give a forbidden even change. More generally a rainbow cycle of any length gives one blind pair per distinct part with every first incidence even, which is forbidden on the exact comparison table.

Now apply [Alon, Bucić, Sauermann, Zakharov and Zamir, Theorem 1.1](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/plms.70044) (published 16 April 2025, [preprint v2](https://arxiv.org/pdf/2309.04460v2#page=2)). For a properly edge-colored simple graph on $`q\ge3`$ vertices with no rainbow cycle it gives average degree $`O(\log q\log\log q)`$. With at most $`m\le2^n`$ vertices this bounds the blind partner pairs by $`O(mn\log(2n))`$, including smaller graphs trivially. This use needs no length bound since blindness already applies to changes of arbitrary size at an exact input. Counting both names of each pair bounds the number of bad trials per stage by

```math
b_* = O(nB+m+mn\log(2n))=O_\delta(Mn^{-19/20}).
```

The published theorem is an external input to this cross-check alone. The pinned argument obtained its own bound (2) using the induced subsets above.

### Cover all stages before evaluating the final support

A trial conflicts in one direction with any trial whose target part it touches. Each red part is a target in at most $B$ trials since no name was used twice. Thus the outdegree is at most $`D=(8n+4)B`$. Discard trials of indegree above $`2D`$ by averaging, leaving a set $P$ with $`|P|=\Omega(M)`$. Counting conflicts in either direction now gives at most $`H=3D`$ per trial. Self-conflicts may be included.

Set $`d_*=\lfloor\sqrt n\rfloor`$. Eventually

```math
d_* b_* + 8 H \lt |P|,\qquad n^3\lt d_*^8.
```

With $T$ the set of stages still uncovered and more than $`d_* b_*`$ available choices, count bad choice-stage pairs. There are at most $`|T|b_*`$. Some trial leaves at most $`|T|/d_*`$ stages uncovered. Delete its conflicts and repeat. After at most eight choices every stage is covered. The chosen supports together have at most $`8(8n+4)\le1000n`$ contexts. Their symmetric difference preserves both targets of each selected trial. At the stage where this combined support has exact cost, use the covering trial to apply the two flips described above.

This checks the timing against an arbitrary choice of second-pass functions for every record. The possible dependence of the threshold stage on the combined support creates no opportunity to change the local tests after the two flips.

## Sources and formal scope

The walk argument agrees with the uniquely occurring color method in [Hsieh, Kothari, Mohanty, Munhá Correia and Sudakov, Lemma 2.5, v2](https://arxiv.org/pdf/2401.11590v2#page=5) and the endpoint comparison in [Keevash, Mubayi, Sudakov and Verstraëte, proof of Theorem 1.7](https://mathweb.ucsd.edu/~jverstra/rainbowturan.pdf#page=14). The first result supplies a walk with some color used once under a local multiplicity bound. The pinned count applies the idea to failing edges and includes loops and parallel edges explicitly. The fixed-partner proof uses the stronger all-distinct cycle theorem cited there only for the separate graph of blind pairs. For comparison, [Chen et al., Definition 6 and Remark 7](https://arxiv.org/pdf/1911.08297#page=13) distinguish promise versions of MCSP. The one-gate change across the exact threshold here need not cross a promise gap.

I compared the scoped and local indexes and public search, including available references and citations for the graph papers under [arXiv:2401.11590](https://arxiv.org/abs/2401.11590), [its journal DOI](https://doi.org/10.1093/imrn/rnaf045), [Rainbow Turán Problems](https://doi.org/10.1017/S0963548306007760), [arXiv:2309.04460](https://arxiv.org/abs/2309.04460) and [its journal DOI](https://doi.org/10.1112/plms.70044). The local history vectors were stale. The academic index includes an S2AG computer science subset dated 2026-11-10 with citing years from 2020, the July 2026 Crossref to arXiv map and arXiv updates through 2026-12-25. Coverage is incomplete, including unresolved journal records for the even-cover paper. I checked its author PDF and arXiv text. A later parent summary surfaced in the index after the pin and supplies no premise to this review. Priority is open.

**Lean replay.** Run from the repository root with the pinned Lean 4.19.0 and adjacent Mathlib build.

```sh
set -o pipefail
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
git show 42ae52dd61c0abd5e1024880724b8a2a337314d5:programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-two-pass/Blind.lean |
  (cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true --stdin)
file="$PWD/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-two-pass/Stage.lean"
(cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true "$file")
```

* The pinned `BlindPairs.induced` proves the count of represented parts on an induced vertex set given absence of parity cancellation. `BlindPairs.blindBound` proves the sampling inequality under that count and the local moment hypotheses. Its quadratic bound $`8Z\le Z^2+16\mathbf{1}_{Z\gt0}`$ gives the same factor four. The translation to finite pair sets uses injectivity of $`(a,X)`$.
* [Stage.lean](Stage.lean) proves `StageReview.reduce` and `StageReview.cover` for the finite incidence count and compatible selection in the alternative proof. Use the retained trials as choices, both directions of conflict within $P$, attained stages as the universe to cover, and the actual integer maximum bad count for $`b_*`$. `StageReview.twoTargets` proves the contradiction for opposite decisions with a common record, identical local inputs away from the targets and answers differing from the same reference at each target. It permits an arbitrary deterministic decoder.
* All five axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. The circuit construction and size change, graph estimates, geometry, asymptotics and application of the finite lemmas to those data remain hand proofs.

**Next decision.** Retain the fixed-margin bound for this two-pass model. Any transfer to a different first pass needs a replacement for the parity-preserving changes on both the symmetric supports and the final two zero ends.
