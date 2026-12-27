# Split link trees at the eighth power

**All three assigned questions have affirmative answers.** The distinction between the published comparison and the additional check matters here. Write $`P=16v`$ and $`H=\lceil\log_2 P\rceil`$.

| Question | Verdict | Basis |
|---|---|---|
| Does $`H-14`$ suffice at size $`P^8`$? | Confirmed | The split-tree estimate in [the pinned parent](https://github.com/amcnamara/research-complexity/blob/e0b873fdfa455122e08e43bb92f1775770b38df8/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-attribution/comparison.md#what-can-be-gained-by-choosing-the-graph-first) works with width four. |
| Does $`H-16`$ suffice at the same cap? | Confirmed separately | The [supervisor's supplementary equation (1)](https://github.com/amcnamara/research-complexity/blob/76ade5f30716fcf83726aa5f753b6155c06051d0/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-174842-hour-three.md#sixteen-on-the-fixed-split-tree-family) uses 64 cycles. An independent grouping of 32 cycles also works. |
| Is $`C_k\le S_k(F)\le C_k+1185v`$ for every $k$? | Confirmed | The pinned two-round circuit works. A [different local circuit](independent.md#a-local-map-into-the-promise) gives $`S_k(F)\le C_k+434v`$ with no extra NOT. |

**Scope.** The first two answers hold at all sufficiently large orders for every allowed choice at fixed integer $`\Delta\ge3`$, including both skeletons, tree shapes satisfying the split convention, chords, owner order and permitted within-block orders. They use $`q=2^{32784}`$, $`L=\Delta+1`$, $`A=(4L+2)q^3`$, $`J=1000\Delta`$, the specified ordering and matching, and charge only at the first core vertex. The entire graph and charge stay fixed when the budget changes. The third answer holds on every connected simple four-regular graph with any odd charge and every integer $`k\ge0`$. No external mathematical premise, expansion, lower-bound theorem or uniform algorithm for selecting the hosts is required for these upper bounds.

The deterministic circuits count every physical binary AND, binary OR and unary NOT, including input complements and all shared producers, once. Constants, inputs, wires, fan-out and depth are free. The positive inputs contain the tuples of some common address assignment. A negative input is contained in the satisfying tuples of one collection of shared two-entry edge tables. Other answers of a separator are free. The total bit $F$ rejects exactly that negative set.

## Independence and evidence

The first test and exposure were frozen at 18:06:52 UTC on 27 December 2026 before deferred reading. The [published assignment snapshot](https://github.com/amcnamara/research-complexity/blob/7b030ff742b1aaac5fa1e408dd4eb081980629d1/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/status.json) links this review to `l2-attribution`, which was already closed. I resolved that link through its sole closing receipt, `e0b873fdfa455122e08e43bb92f1775770b38df8`. At 18:14:41 UTC I pinned the default six files, including the result. I checked the hashes and equality with the assignment snapshot, and inspected the sources by Git object. The parent obligation is `compare`.

**Supplementary source.** The hour-three report appeared after the parent pin. I separately checked [its calculation (1)](https://github.com/amcnamara/research-complexity/blob/76ade5f30716fcf83726aa5f753b6155c06051d0/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-174842-hour-three.md#sixteen-on-the-fixed-split-tree-family) at `76ade5f30716fcf83726aa5f753b6155c06051d0`. I verified the entire default parent set at that revision against the existing pin, with the same six paths and identical bytes. The report cites `59156e87de53d1b539f400cc6d54ef7f2afeaacd` for the host convention, where `comparison.md` also agrees byte for byte. The parent states fourteen. The report supplies the additional sixteen. The review is confined to their assigned fixed-degree cases.

This CHECK session previously reviewed historical search, GLOBAL, row edits, the uniform host, weighted parallel producers, total Alice edits, one-bit products, sparse bases and the fixed-cap comparison. I knew the grouped rank recurrence, the earlier guest and core counts, ordered requests and the span interpretation of the Bob closure. I may have seen summaries, filenames or commit subjects. I had not deliberately read the new proof in preparing the test. I recorded the 32-cycle grouping and 434-gate construction before opening the parent evidence. Independent here refers to those tests and deductions. They reuse the earlier rank method and the same two-address model.

The strongest rival was a loss at the many small filler boundaries or at an exact power of two, possibly forcing a width whose size estimate spends all eight degrees. For the total bit I tried missing rows, a solution supported with even local parity, and a gap word requiring five original terms to fill a particular tuple. A separator may answer maliciously on that word before preprocessing.

## The two budgets

**Boundary cost in the pin.** Let $`n=\lfloor v/(10A)\rfloor`$, let $r$ be the deficit after adding fillers, and put $`\ell=\lfloor r/(J+1)\rfloor`$. Each value tree has a full binary tree at each end with $`q^2`$ leaves. Joining the roots gives degree three at each root. All other interiors were already trivalent. There is just one edge per value crossing between owners. Thus all original links together cost at most $`\Delta n q`$ boundary incidences. Counting all opposite leaves, as for unsplit trees, would lose a factor $`q^2`$ here.

Use the parent's batching with $`B=d=\Delta`$ and $`z=\lceil n/\Delta\rceil`$ consecutive batches. Merge a core cycle taking all its requests from one batch into that batch. A cycle touching a guest batch without merging straddles a batch boundary or the last guest end. Each such boundary is internal to at most one cycle. At most $`(J+3)z`$ guest requests can cross. Put each filler vertex with its first matched cycle. At most $`\ell`$ isolated fillers cross boundaries, losing at most three requests each. At most four filler edges lose five edges each including the filler edge. Core links cost at most $`\Delta\ell`$ incidences. Chords stay inside cycles. Therefore the incidence count $D$ satisfies

```math
D+1\le\Delta n q+2(J+3)z+41+(\Delta+6)\ell\le v/320.
```

Indeed $`40\Delta q^3 n\le v`$, $`\Delta z\le2n`$ eventually and $`1000\Delta\ell\le v`$. The first term costs at most $`v/600000`$, the batch and constant terms at most $`4045n\le v/60000`$ and the last term at most $`3v/1000`$. Their sum is below $`v/320`$. All groups have bounded size. A batch contains a fixed number of bounded owners and can absorb at most one core vertex per request. A remaining cycle can absorb at most one filler per position. No step uses expansion or a common skeleton sequence. This checks the upper argument even when the two skeletons are chosen separately.

**Circuit supplying the comparison.** For each group list the boundary strings with an internal extension using present tuples, by constant-size monotone enumeration per group. Require nonempty lists and a common crossing assignment belonging to every local binary affine hull. A positive word has a witness. For a negative word sum the Bob equations within a group. Each table is affine in its address bit, so the equation holds on the hull. Internal contributions cancel, and then all crossing contributions cancel when summing over groups. This contradicts odd charge. Disconnected groups and parallel edges of the quotient do not change cancellation.

Use the [supervisor rank method](https://github.com/amcnamara/research-complexity/blob/0a2da9124592e0ddc1f568b36a2af4256162a328/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md#replace-a-negative-test-by-a-smaller-rank-problem) as in [the earlier review](https://github.com/amcnamara/research-complexity/blob/bc46dd502386253e31b5fd769f95f5da3387b2df/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-cap/review.md#from-boundary-incidences-to-paid-gates). The score sums affine dimensions and lies between zero and $D$. Local tests witness a point outside a given hyperplane. Their absent bits give the equations defining each live hull. Signed consistency costs $`O(P^3)`$ binary gates by echelon insertion, keeping both signs by De Morgan duals and swapping signs at NOTs. For the negative slots, intersect the corresponding list with the hyperplane and return the width-one-shorter answer at the same interval start. A true required complement leaves the lists unchanged. A false one empties a list or strictly lowers rank and preserves falsity. The guard rejects empty lists and scores below the start, and accepts live inputs above the interval. At width zero it just tests live status and the lower threshold. This proves correctness by induction even when a rank drops several levels.

There are $`\lceil(D+1)/w\rceil`$ intervals for width $w$. At each depth of a padded binary selector negate the OR of all active-flag and split-threshold conjunctions once. Only one flag is active. Route its children with the two signs. All recursive calls reuse the resulting start for the original score. The prefix tables for dimension thresholds and the guarded choice of endpoints take $`O(P^2)`$ gates per call. There are $`O(P)`$ children per positive-width call, each shared across uses of the same negative test. Thus the total is $`O_w(P^{w+2})`$ with the fixed group bound. The selector adds linear cost beyond the thresholds. This includes the physical producers of all negated bits.

**Fourteen.** For $`w=4`$ the pin gives $`D+1\le v/320\le4\cdot 2^{H-14}`$. Rounding up the interval count cannot exceed the integer on the capacity side after division by four. The selector uses at most $`H-14`$ NOTs.

**Sixteen, supplementary equation (1).** Specialize the report to $`B=d=\Delta`$. Keep the same batches of owners but now group consecutive core cycles into blocks of 64, with only the last block possibly shorter. Merge whole blocks instead of single cycles. Each partially covered block contains a distinct batch end in its interior, counting the final guest end if necessary. Thus at most $z$ blocks can incur guest losses. Each split isolate loses at most three edges and can be charged to a distinct block boundary. All core skeleton links may be counted even when internal. No cycle edges or chords cross. Each block has bounded size and absorbed positions still consume distinct requests. Splitting a disconnected group into components introduces no new crossing. The bound with both the filler-edge allowance and the rank-zero level is

```math
D+1\le\Delta n q+128(1000\Delta+3)z+41+\Delta\ell+6\lceil\ell/64\rceil.
```

There are $`v-r`$ noncore vertices, hence $`r\le4(v-r)`$ and $`r\le4v/5`$. Use $`3000\ell\le r`$, $`1000\Delta\ell\le r`$, $`1000\Delta+3\le1001\Delta`$, $`z\le2n/\Delta`$ and $`40\Delta q^3 n\le v`$. The final ceiling adds at most six, taking the constant to 47. For $`q\ge1024`$ and $`v\ge10^7`$ the resulting exact check is

```math
\frac{D+1}{v}\le\space
\frac1{40\cdot1024^2}+\frac{256\cdot1001}{120\cdot1024^3}+\frac4{5000}\left(1+\frac6{64\cdot3}\right)+\frac{47}{10^7}\space
=\frac{6540854429}{7864320000000}\lt\frac1{1200}.
```

These inequalities apply once $`n\ge\Delta`$. At width four, $`D+1\le v/1200\lt v/1024\le4\cdot 2^{H-16}`$. The ceiling therefore fits the budget on every sufficiently large order.

**Independent control for sixteen.** The certificate $`D+1\le v/320`$ alone is too coarse at powers of two. The [alternate partition](independent.md) keeps whole runs of 32 consecutive core cycles. There are at most two partial runs per original owner. A run boundary splits at most one isolate, so at most $`\lfloor\ell/32\rfloor`$ isolates can cost crossings. Also $`5r\le4v`$ from the degree cap on the noncore vertices. With unchanged matching and unchanged charge this gives $`D\le0.0009v`$ eventually. Then $`D+1\le v/1024\le4\cdot 2^{H-16}`$ eventually, even at a power of two. Thus the same width suffices. Both width-four implementations cost $`O(P^6)`$, leaving room for the exact $`P^8`$ cap at every sufficiently large order. This proof is uniform over the fixed-parameter choices.

## Exact total output at each NOT budget

**Why the total bit is a separator.** No coherent assignment fits under a Bob cover. Summing its enabled equations would count each edge twice and give odd charge on the other side. Thus $`C_k\le S_k(F)`$. Equivalently, each enabled tuple gives an equation on Bob's two table entries per edge with right side equal to its vertex charge. Nonexistence of a simultaneous solution means some sum has zero coefficients and right side one, by separating the right side from the coefficient matrix's image. This is the [earlier binary span interpretation](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bounds.md#a-fixed-total-extension-and-a-growing-budget).

**Why a separator can be used on every word.** The [parent](https://github.com/amcnamara/research-complexity/blob/e0b873fdfa455122e08e43bb92f1775770b38df8/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-attribution/comparison.md#a-single-total-output-with-an-additive-price) invokes [local affine completion](https://github.com/amcnamara/research-complexity/blob/b3b3b02857863019bc0820cc1f63097e470350c5/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-same-host/interface.md#what-the-messages-must-distinguish) and [the no-gap argument](https://github.com/amcnamara/research-complexity/blob/21d6c5c57f5be48a062dfdb0e15b4bdc1a0d40f3/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/projection.md#why-both-closures-suffice-to-encode-any-system-of-local-affine-constraints). I checked both at the cited revisions.

Replace every row by its binary affine hull, preserving the empty row. The same Bob tables cover before and after this operation since each local equation is affine and the new sets contain the old ones. Write the new lists as local affine systems on common address bits. An empty list has the equation $`0=1`$. If the systems have a common solution, the completed word is positive. Otherwise take a sum of equations witnessing inconsistency, now in the **address variables**. At each vertex $u$ sum its selected equations to one consequence with right side $`b_u`$, allowing the zero equation. The coefficient of each incident edge equals that at the opposite end because the global sum has zero left side. Call that bit $`s_e`$. The right sides sum to one. If $`c_u`$ is the charge, $`b_u+c_u`$ has even total. Set nontree offsets to zero and solve

```math
\sum_{e\ni u}p_e=b_u+c_u
```

from leaves to the root of a spanning tree. Even total ensures the root. Then $`p_e+s_e j`$ at address $j$ gives a shared Bob table satisfying every completed tuple, including vacuously at empty rows. This proves the promised dichotomy on any connected graph in the assignment. The separator can have arbitrary behavior outside the two closures. That behavior is never queried after completion.

**Physical cost.** For each of fifteen nonzero four-bit differences, the sixteen addresses form eight unordered pairs. OR the pair products for that difference, costing eight ANDs and seven ORs. Reuse these fifteen signals at both rounds. At each address one round ORs the previous bit with the fifteen products of a pair signal and the previous bit at the shifted address. This is fifteen ANDs and fifteen ORs. Each new point is an old point plus two original points. Conversely any point of the hull is an odd sum of at most five original points, by taking a basis among their lifts with a leading one in dimension five. Keep one summand as the start and use up to two disjoint pairs of the remaining summands. A basis uses distinct addresses, so the pairs have nonzero differences. Empty input stays empty. The price per vertex is exactly

```math
15(8+7)+2\cdot16(15+15)=1185 .
```

Attach these gates once to the inputs of a minimum separator. No input complement, new NOT or duplicated producer is needed. This proves $`S_k(F)\le C_k+1185v`$ even at $`k=0`$. The [independent construction](independent.md#a-local-map-into-the-promise) instead tests all fifteen nonzero linear forms at each output and shares the two possible value tests per form. It costs $`210+224=434`$ gates per row. Its dual argument starts from the table system itself and uses connectivity to force odd parity on every vertex. The local and global tests include an input where three summands alone do not suffice.

**What the additive estimate transfers.** Each displayed split-host circuit has enough size slack to add either preprocessing cost on connected instances. An arbitrary separator exactly saturating $`P^8`$ only gives a total circuit with an additive allowance by this argument. There is no claim of equal minima at that cap. The split-host separator bounds themselves require no connectivity.

## Replay, related work and limits

The independent code, its verification scope and commands are [recorded here](independent.md#replay-and-limitations). In addition, [Batches.lean](Batches.lean) proves both published numerical bounds and width-four rounding from the stated counting hypotheses at $`B=d=\Delta`$. The first two lemmas use `propext` and `Quot.sound`. The rounding lemma also uses `Classical.choice`. The pinned [Caps.lean](https://github.com/amcnamara/research-complexity/blob/e0b873fdfa455122e08e43bb92f1775770b38df8/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-attribution/Caps.lean) verifies the parent normalization and selector under hypotheses, using only those three standard axioms. All Lean runs used trust zero and warnings as errors. The graph counts, actual circuit implementations and asymptotic absorption are hand proofs.

The pinned Python run passed 65,536 row masks, 3,074 words on the five-vertex complete graph including 331 gap words, and 4,032 selector comparisons. The [supervisor's separate tests](https://github.com/amcnamara/research-complexity/blob/76ade5f30716fcf83726aa5f753b6155c06051d0/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/cycle_batches.py) passed 1,350 selectors and 37,044 layouts. The SHA-256 digests of the supplementary report and its Python check are respectively `d1f009bc8e7123078ccc685635d375eb902da0834ecc3be68484f92e480baadb` and `6e6ae7f20d32caf8c2bf66c5ce01d3165e4f52c4244876c017d28b2b00fc5263`. These sources are separate from the six-file pin.

```sh
base=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27
parent=e0b873fdfa455122e08e43bb92f1775770b38df8
report=76ade5f30716fcf83726aa5f753b6155c06051d0
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
git show "$parent:$base/tickets/l2-attribution/replay.py" | python3 -B -
git show "$report:$base/reports/cycle_batches.py" | python3 -B -
git show "$parent:$base/tickets/l2-attribution/Caps.lean" |
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin)
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$base/tickets/l2-check-split/Batches.lean")
```

[Kardeş v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) gives a fixed saving for monotone families in ordinary polynomial size, with degree depending on the saving. [McGuire's span predicate and positive and negative implications](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Circuit.lean#L83-L168) give the port comparison with the marked target. This review checks the additional claims about the split graph's fixed exponent and the cost of converting any separator. The [previous grouping](https://github.com/amcnamara/research-complexity/blob/52da50d3059db28908fdd0e65b20b7160a72b097/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/groups.md) used a different placement of link interiors. Its assignment of requests cannot simply be assumed for these halves.

I searched program, local and public indexes for affine hulls, lifted Tseitin, binary span, closures and negation windows. I checked reference and citation directions for `arXiv:2612.00464`, `10.48550/arXiv.2612.00464` and the related span program paper `10.1145/3188745.3188914`. The preprint had five selected OpenAlex citations and no S2AG resolution. The older paper had 35 indexed S2AG citations and 49 selected OpenAlex citations, with no outgoing S2AG or Crossref references returned. Coverage included S2AG CS v2 of 10 November 2026 with citing years from 2020, Crossref to arXiv from July 2026, arXiv metadata through 25 December and selected updates of 26 December. Local and DOI vectors were stale. Editions and citation coverage remain incomplete. No priority verdict follows.

The first remaining issue is whether any fixed polynomial size degree allows a growing saving on **one** fixed family. A concrete stress test is to keep the same matching and quantify the cost of increasing the group sizes when the list enumerations cease to be constant. This review does not assess the separate lower bound, other degrees or families, the subsequence saving or unrestricted complexity classes.
