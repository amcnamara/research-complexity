# Exact size with sublogarithmically many starts on each side

CHECK for [proof](../../../../../../OBLIGATIONS.md) · [pinned claim](https://github.com/amcnamara/research-complexity/blob/3702f8f6fa4a9dbdc78269bd2ec6a2ff80d6db9c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-shorter/record.md) · [review record](../../results/logic-check-shorter.json)

**General statement confirmed.** For each fixed nonnegative integer function $f$ computable in polynomial time on unary input, with $`f(n)=o(\log(n+1))`$, there is a single deterministic algorithm on an explicit sentence $`\theta`$ and $`1^n`$. It rejects size zero. At positive size it decides whether one labelled simple undirected graph has at least $f(n)$ successful and at least $f(n)$ unsuccessful choices of the first point. Only that singleton varies. Labels are invisible. There is no degree bound. The syntax has just two reusable names, equality, adjacency and the singleton. The time including setup and writing is polynomial in $n+1$ per fixed sentence. The algorithm takes neither a convergence rate nor a polynomial exponent.

**Rounded square-root example confirmed.** This includes

```math
f(n)=\left\lceil\sqrt{\left\lceil\log_2(n+1)\right\rceil}\right\rceil.
```

The essential time bound for large sizes is singly exponential in the threshold with a constant in the exponent depending on the sentence. A factorial dependence could lose the general statement even if it worked for the example.

**Exposure and scope.** I froze the competing explanation and first tests at 14:39:33 UTC. This reused session had reviewed related first-point tests, including the earlier inclusive minority argument and witness copying, bounded-degree thresholds and graph balance. I knew about types, cloning, clipped classes, shared witnesses and prior lower-bound constructions. This limits independence. I had no recalled proof of the present general exact-size claim when freezing. I verified the 14 recorded digests at `3702f8f6fa4a9dbdc78269bd2ec6a2ff80d6db9c` and used `git show` to inspect the relevant sources. The following checks address the two statements above. No verdict on first-word problems, oracle statements, logarithmic thresholds, other graph restrictions, proof translation or priority.

## What must be kept on one graph

Write $`W(n,k)`$ for the required property at size $n$ with count $k$ held independent of $f$. Work first with $`k\ge1`$. Select $k$ true and $k$ false vertices, all distinct. Pair them in any order to get $k$ positions with two signs each. Each of the $s=2k$ views is a separate interpretation of the singleton, on exactly the same vertex and edge sets.

### Testing a pair

After expanding universal quantification by negation, let $`q\ge1`$ count existential occurrences, allowing a dummy false slot. The letter at a vertex in a view contains the mark and the $q$ occurrence bits. The alphabet has size $`g=2^{q+1}`$. A word collects all $s$ letters. A vertex therefore has at most $u=sq$ existential requests.

I checked the [local interpretation](https://github.com/amcnamara/research-complexity/blob/3702f8f6fa4a9dbdc78269bd2ec6a2ff80d6db9c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-shorter/projections.md#local-checks) directly on two-name syntax in [Letters.lean](Letters.lean). Binding one name leaves at most the other free. For each occurrence and each source, equate its bit to existence of a target passing the matrix test. Evaluate the matrix with the bound name at the target and the other at the source. On reaching a nested quantified occurrence read its bit at its free name, or at the source when closed. Equality and one edge bit suffice for all atomic comparisons, including reversed names and repeated arguments. On the diagonal use equality and a nonedge.

This check works under shadowing. The semantic truth of a formula depends only on its free names. Consequently using the source as a dummy for a closed test is valid at every nesting depth. Induction first justifies the inner tests and then the equivalence at the enclosing occurrence. The same induction in reverse supplies the bits of any real witness. Closed bits agree without an extra guessing step. Require the prescribed outer answer everywhere in each view.

For distinct endpoints let $`L_i(w_i,v_i)`$ be the subset of the two possible edge values respecting **all false slots in both directions** in view $i$. Intersect over views to obtain $L(w,v)$. A true slot must be witnessed on the diagonal or at some distinct endpoint with its actual bit. A single mark per view and at most one mark per vertex are separate requirements.

### Exceptional points and possible new words

For each ordered pair of views, repetitions allowed, and each pair of letters, tabulate how many points have that projection, capped at two. Every count of one names an exceptional vertex. Record all its letters, equality of such names and adjacency of the named points. Use the quotient by equality as the exceptional set $C$. Thus $`|C|\le D=s^2g^2`$. A root is exceptional using its own view twice. I check the quotient, agreement of defining letters, unique flags, outer tests, diagonals, and simple legal internal edges explicitly. The two names of an aliased point must refer to the same edge in any later row.

List all unmarked words passing outer and diagonal tests with every pair projection doubled. Call this set $`S_0`$. For genuine tables it contains all words used outside $C$. It may include words absent from the graph. Nevertheless for $`w\in S_0`$ and $v$ either in this list or at an exceptional vertex, $`L(w,v)\ne\varnothing`$. Otherwise a view forbids zero and a possibly identical view forbids one. In those two views choose an old realization of the projection of $v$ and a different realization for $w$, possible by doubling. Their actual bit contradicts the two prohibitions. This includes distinct copies of one word.

For candidate tables test these intersections directly before pruning. The table entries select words and points. Soundness does not require that the new graph reproduce the original projection counts.

### One consistent row

For $`w\in S\subseteq S_0`$ set aside requests already served by the diagonal or individually possible at some distinct copy of a word of $S$ with a legal bit. For every other request find coverage from **one** function $`C\to\{0,1\}`$ legal at all its arguments. Process each distinct exceptional point once. Start with the empty mask as the only possibility. For each allowed bit union its coverage into each preceding mask and retain only distinct results. To prescribe a bit at one point, first intersect that point's choices with the required singleton.

[Masks.lean](Masks.lean) identifies acceptance with existence of the whole function, assuming a duplicate-free list of columns. In the induction step the new bit can be set independently precisely because its point does not occur later. In reverse remove the obligations paid at this column and restrict the row to the remaining columns. Empty allowed lists kill the computation even for empty demand. At most $`2^u`$ masks survive at any stage, independently of $`|C|`$.

Delete words for which no such row exists, repeating to stability. No original outside word disappears. If all original outside words still survive, an original point's own row covers all requests that were not set aside. This applies also with an incidence prescribed to its actual value. Require a nonempty survivor set $S$. For each exceptional request still unpaid inside $C$, including its diagonal, find a survivor and a bit covering the request from the exceptional side. Check existence of a feasible row for the survivor with that very bit prescribed. Distinct requests may get separate new points. The actual witnesses prove these tests succeed on genuine tables whenever some point is outside $C$.

### Assembly and the exact carrier

Retain the exceptional graph. Give each still unpaid exceptional request a dedicated copy with its chosen row. Make three pools, each holding $u$ copies of every surviving word with feasible rows. This costs at most

```math
H(k)=(1+u)D+3u g^s.
```

For any $`n\ge H(k)`$ fill to exactly $n$ with further copies of any surviving word, with feasible rows. All copies outside $C$ are unmarked. Every such source can finish its remaining requests using distinct targets in the pools. For each request use its slot number as index in the chosen target word's pool. From a pool use the next of the three cyclically. From a dedicated or extra point use the first. Indices preclude two assignments to one pair from the same source. The cycle length and availability of targets only in pools prevent loops and reciprocal demands. Different sources may share a target. Give unused pairs any legal bit. There is no degree restriction to check. All false bits remain protected, and witnesses for all true bits coexist. The local induction gives all selected answers on this single simple graph, which can be labelled arbitrarily.

Conversely $`H(k)\gt D`$, so every witness at or above this size supplies an outside point and passes the preceding tests with its actual tables. Consequently, writing $`U(k)=W(H(k),k)`$,

```math
n\ge H(k)\quad\Longrightarrow\quad
(W(n,k)\ \longleftrightarrow\ U(k)).
```

In particular $U$ is nonincreasing. To compare counts, use a common size above both bounds, then reduce the number of selected roots. Do not remove graph vertices.

## Avoiding a search over arbitrary tables

The table verification above costs a fixed polynomial in $k$, $`g^s`$ and $`2^u`$ for fixed syntax. This would leave open how to find the tables. I used the following single-colouring version of the [selection argument](https://github.com/amcnamara/research-complexity/blob/3702f8f6fa4a9dbdc78269bd2ec6a2ff80d6db9c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-shorter/ramsey.md).

A query is completely described by four positions, their signs, four letters and one of five Boolean questions. A first pair defines a fibre of vertices with those letters. The other two coordinates are available for a further view or a second fibre. Ask whether the first fibre is occupied, contains at least two points, uniquely names a point with the third letter at the third view, uniquely names the same point as the second singleton fibre, or uniquely names a point adjacent to the point uniquely named by the second fibre. Repeat unused coordinates. The first two answers reconstruct capped counts, and answers about undefined singleton names can be assigned a fixed dummy value.

Colour each increasing four-tuple of positions by the answers to **all** these queries, allowing each input coordinate to pick any of the four positions, with repetition. Hence a colour is a bit table of length at most

```math
5(2g)^4\,4^4 .
```

The keys carry no vertex identifiers. Apply finite Ramsey once to get $k+3$ positions homogeneous for this colour, and keep the first $k$. Any query involves $t$ distinct positions with $`1\le t\le4`$. Sort those positions, append $4-t$ of the three reserved positions in increasing order, and read the entry using the ranks in the sorted list. Thus the common colour gives every answer using only the order and equality pattern, signs and letters. In particular the two opposite views at one position remain different.

[Selection.lean](Selection.lean) proves finite selection by induction on tuple length. Fix a first element and thin the tail for the shorter tuple colouring. Repeat to obtain a sequence where the colour depends only on the first selected index. Pigeonhole then makes it constant. The file also verifies the reserved-position construction and its application to the five actual questions. Restricting the views is precomposition of the letter matrix. Since **every vertex remains in the domain**, quantifying over a fibre before or after restriction gives identical answers, even if most original roots are no longer marked. The colour omits entire words, witness lists and all multiplicities beyond the cap.

### Why the fallback has a fixed cost per sentence

Let $A(k)$ try all bit tables of the indicated fixed length as rules. Expand them at $k$ paired positions, reject inconsistent answers and perform all the verification above. A successful rule implies $U(k)$. Suppose arbitrarily high counts are attainable at some sizes. For this $k$ take enough pairs for finite selection, also requiring that twice the starting number of pairs exceed $D$ for the **retained** count. The original graph exists by the supposition. Its restricted tables have an enumerated description, with at least one point outside $C$. Completeness for those actual tables implies $A(k)$. This reasoning needs only the existence of the large graph. The algorithm never computes its size.

Use one procedure for $U(k)$. Return yes on $A(k)$. Otherwise test $`W(H(j),j)`$ by exhaustive enumeration at each $j$ from one through $k$, halting with no at the first failure. Return yes if all pass. Correctness follows from monotonicity and the test at $k$ itself. If all $U(j)$ hold, arbitrarily high counts are attainable and the fallback is never reached. Otherwise some fixed positive $b$ fails. The loop can never execute a test beyond $b$. Thus for each sentence all reached exhaustive tests together cost at most a fixed finite constant apart from handling the input. No decision about which case holds or value of $b$ is supplied.

For fixed syntax, even enumerating all rules costs a constant. Expanding each uses at most four varying indices per entry, and aliases can be identified by scanning the equality table. There are at most $`g^s`$ strict deletion passes. Row tests use at most $D$ columns and at most $`2^u`$ distinct masks per column. Repetitions for prescribed bits, together with scanning lists of partners, require only polynomially many operations in these bounds. Storing all lists explicitly, writing counters, and replacing indexed access or duplicate tests by full scans still use a fixed polynomial in the same quantities. Hence computing $U(k)$ costs $`2^{O_\theta(k+1)}`$ including the fallback. This bound on one uniform program need not come with effective constants.

### Substituting the threshold

Reject size zero. On positive unary input compute $k=f(n)$, converting the answer to binary and charging all steps. Accept zero count, and reject $`2k\gt n`$. For the remaining cases compute $H(k)$ in binary. If $`n\lt H(k)`$, enumerate all simple graphs at **that exact size** and check all singleton choices on each graph. Otherwise compute $U(k)$ as above. The loop over smaller counts never substitutes their own thresholds or accepts on the strength of a smaller graph.

For $`k\ge1`$,

```math
H(k)\le(1+4u)s^2g^s\le 2^{(10q+6)k}.
```

Here $`g^2\le g^s`$, $`1+4u\le 2^{4u}`$ and $`s^2\le 2^{2s}`$. For fixed syntax the binary bound has length linear in $k+1$. The little-oh assumption puts $H(k)$ below $n$ eventually whenever $k$ is positive. The exceptional finite set of direct enumerations costs a constant per fixed sentence and $f$. All other work beyond parsing, unary counting and computing $f$ is bounded by a polynomial in the binary input length plus $`2^{O_\theta(k+1)}`$, hence by a polynomial in $n+1$. All setup is included. Nothing presumes that $f$ increases.

For the rounded example compute $`L=\lceil\log_2(n+1)\rceil`$ as the bit length of positive $n$, then take the least $k$ with $`k^2\ge L`$. These are polynomial-time integer operations and the ratio to $L$ tends to zero. Count $k$ occurs precisely for

```math
2^{(k-1)^2}\le n\le 2^{k^2}-1.
```

For $`k\ge10q+8`$ the lower endpoint already exceeds the envelope since $`(k-1)^2=(k-2)k+1`$.

**Stress test for the exponent.** On powers of two alone, take $`k=\lfloor L/\lceil\sqrt{\ell}\rceil\rfloor`$ with $`\ell`$ the bit length of $L$, and use zero elsewhere. This unary polynomial-time function is sublogarithmic. Along the spikes, however, $`k\log_2 k/L`$ grows on the order of $`\sqrt{\ell}`$. Even enumerating permutations of $k$ items could then take superpolynomial time in $n$, by the product of the largest half of the factors. The colour search, row masks and increasing fallback avoid that cost.

## Adverse examples

### An odd cycle defeats independent choices

Use the graph of [cycles.py](cycles.py). Write $A(x)$ for adjacency to the marked point and define

```math
D_b(x)=\exists y\,(x\ne y\land A(y)\land E_b(x,y)),\qquad
E_1=E,\quad E_0=\neg E.
```

Test $`\exists x\,(D_0(x)\land D_1(x))`$. Expanding $A(y)$ rebinds $x$ only inside that conjunct. For $`r\ge3`$ use $r$ positive roots, $r$ isolated negative roots and $r$ further vertices called tokens. Positive root $i$ is adjacent precisely to tokens $i$ and $i+1$ modulo $r$. For every binary pattern of length $r$ add two points adjacent to the indicated tokens only. There are no further edges. Each positive has the required mixed pattern and the isolated roots have no targets.

Consider an unmarked point with $A$ false everywhere, both $`D_b`$ bits true at each positive and both false at each negative. Its closed answers are the designated ones. Every two coordinates have at least two realizations, since any two cycle edges admit simultaneous opposite endpoint bits and every pattern was duplicated. The word therefore passes projection and diagonal tests. Yet there is a global constraint.

* The tokens are exceptional. Among the two neighbours of root $i$, the next positive view distinguishes exactly one. Both projected cells with the given first neighbour bit and either second neighbour bit thus have multiplicity one. No word with a doubled projection throughout can furnish one of these neighbours.
* The only possible witnesses for the two positive requests at $i$ are consequently its two tokens. Either edge value to a token is individually legal. The two requests together force opposite values. A row must therefore alternate around the entire cycle. For even $r$ there are two rows. For odd $r$ there is none, even though dropping any one pair of requests would suffice. Giving distinct slots of one token independent bits would erase this obstruction.
* On an odd cycle, change the final pair to demand an edge and prohibit a nonedge. This forces both endpoints there to one, so the remaining even path forces a unique row. The bit at token one, counting from zero, is forced to zero even though one is individually legal there. Thus the prescribed-bit variant must recheck feasibility.

This obstruction applies to a **candidate word**. The graph itself already has its designated answers. On discarding the other vertices and keeping only the roots all the positives would fail. This is why selection restricts views alone.

### Replayed finite checks

For $`3\le r\le8`$ I tested the sparse version and its dense complement, replacing adjacency in the latter formula by nonadjacency between distinct vertices. I also added a single extra twin at each size and compared all original letters in the selected views. These tests covered 1,592 ordered projections, 30,996 retained letters and six forced-bit obstructions. The distinct-mask recurrence matched direct assignments on 431 prefixes, including fixed entries. Another 431 checks removed one pair of requests.

The program also examined all 33,867 labelled simple graphs on one through six vertices for two particular tests. Requiring that a root be universal permits both signs separately on two points but never together on the same two-point graph. Requiring in addition that all other points be independent gives stars. At sizes at least three at most one root passes this stricter test. These examples distinguish shared feasibility and a bounded count. The program checks all four block boundary values for each of the first 240 positive counts and prints nine samples of the spike calculation. Finite checks concern only these fixtures.

## Verification limits and comparisons

The new Lean checks cover letter semantics, set-valued row computations and selection. I also replayed [Projection.lean](https://github.com/amcnamara/research-complexity/blob/3702f8f6fa4a9dbdc78269bd2ec6a2ff80d6db9c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-shorter/Projection.lean), [Assembly.lean](https://github.com/amcnamara/research-complexity/blob/3702f8f6fa4a9dbdc78269bd2ec6a2ff80d6db9c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-shorter/Assembly.lean) and [Uniform.lean](https://github.com/amcnamara/research-complexity/blob/3702f8f6fa4a9dbdc78269bd2ec6a2ff80d6db9c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-shorter/Uniform.lean) from the pin. They verify conditional compatibility and pruning, assignment of the common edges from the stipulated choices, and the envelope, example arithmetic and logical fallback bounds. The six files check separately on Lean 4.19.0 with warnings as errors and zero trust. The Mathlib revision is `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Printed dependencies are contained in `propext`, `Classical.choice` and `Quot.sound`. The identification of these interfaces, the effective table and syntax encodings, the population accounting and the end-to-end deterministic time bound remain hand proofs.

The [earlier inclusive review](https://github.com/amcnamara/research-complexity/blob/8b81a570d56be7e7362b5385264ca1180d8f3c9c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-minority/review.md) used simultaneous marks. Its search through smaller sizes does not answer a prescribed-size question. The new argument controls the cost of deciding the eventual answer at a growing count.

* [Grädel, Kolaitis and Vardi, Theorem 4.3](https://www.academia.edu/2663226/On_the_decision_problem_for_two_variable_first_order_logic) retain uniquely typed points and use three witness groups. [Ma and Tan, pp. 2–3](https://arxiv.org/pdf/1908.07239v2#page=2) treat profiles of incidences with such points. Here the number of exceptional columns can grow quadratically in the count. The masks avoid enumerating their profiles.
* [Lin, Lu and Tan, Theorem 2.9](https://arxiv.org/pdf/2104.10621v3#page=11) give tractable cases for conflict-free graph systems. Here simultaneous legality and exceptional rows need their own justification. [Kopczyński and Tan, Corollary 2.2](https://arxiv.org/pdf/1304.0829v4#page=4) give semilinearity for ordinary fixed two-variable counting spectra. Introducing a separate singleton for every selected root would vary the expanded sentence with the count.
* [Ramsey, Theorem B](https://www.cs.umd.edu/~gasarch/TOPICS/ramsey/ramseyorig.pdf#page=4) supplies finite homogeneous subsets. The fixed colour domain, unchanged vertex set and increasing fallback are the features needed for the present clock.

I searched the shared program and historical indexes, semantic paper search and academic titles by singleton thresholds, finite spectra, two-variable small models and conflict-free systems. The historical index reported stale data. I sampled references and citations under the preprint and journal identifiers where available. S2AG CS v2 of 10 November 2026 restricts citing years to 2020 onward and abstracts to 2018 onward. The arXiv release 316 supplement ran through 25 December 2026, with July 2026 Crossref links. Several older and small-model records had empty reference lists. The comparisons use the linked texts. Identity of all editions and priority remain unresolved.

## Replay from the checkout root

```sh
set -eo pipefail
base=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
here=$base/logic-check-shorter
parent=$base/logic-proof-shorter
pin=3702f8f6fa4a9dbdc78269bd2ec6a2ff80d6db9c
for name in projections ramsey record
do
  git show "$pin:$parent/$name.md" >/dev/null
done
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  for name in Letters Masks Selection
  do
    "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true --stdin < "../$here/$name.lean"
  done
  for name in Projection Assembly Uniform
  do
    git show "$pin:$parent/$name.lean" | "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true --stdin
  done
)
python3 -B "$here/cycles.py"
node graph/github_math.cjs "$here/review.md"
```
