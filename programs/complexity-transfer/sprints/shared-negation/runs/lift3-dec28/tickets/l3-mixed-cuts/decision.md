# How much of a row survives mixing?

**REDESIGN · compare · candidate.** A common observation of mixed gates leaves at most **two** symbols per center, out of sixteen. Both selectors can hide a prescribed pair even from someone reading every mixed gate. Near equality in the forward and return bound has a different consequence. It exposes actual labels on one large class at the chosen cut. A raw input can supply such a label for free.

Use the [brief](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc` and the [common restriction](../l3-redesign/feedback.md) at `e041592aed158357c386462a4df39c8b26a7cb50`. Fix the labelled Lift2 ordered split graph, singleton charge and both full closures. The circuit answers exactly on the promise, with no randomness. There are $P=16v$ ports, $s\le P^8$ physical gates and $k$ physical NOTs. All sources and producers are counted once regardless of reuse. The only distribution below is a test on coherent matches after the circuit has been fixed.

## What the tests decide

1. [Three matches](triple.md) give a simultaneous bound. Fix the circuit, then the wiring of $162v$ summaries, then a common terminal pinning for budget $r$. Take any $m\le r$ independent clean centers. Each summary reads outputs of mixed binary gates with at least one input from a single row. On the $16^m$ uniform matches, any joint value at the centers and neighbors has multiplicity at most $2^m$. This forces at least $3m$ bits of min-entropy and $3m$ distinct mixed sources. The full summaries cost at most $162s$ new positive gates. For $2^k=o(P)$ a growing selection admits overhead $`3240ms/v=o(s)`$. Physical addition at a saturated cap still needs room.
2. [Two hidden choices](stars.md) attain the multiplicity $2^m$ on a linear pool of interior stars with either selector. This changes the local realization of the group lists while preserving their values on every input. It needs no auxiliary report. Both implementations cost $O(P^6)$ with respective NOT caps $`\lceil\log_2 P\rceil-16`$ and $`\lceil\log_2 P\rceil-17`$. They have $`2^k=\Theta(P)`$. This proves sharpness for the general observation, leaving open a stronger conclusion restricted to growing savings.
3. [Near equality](stability.md) concerns a single partition. Count $f$ distinct forward sources and let $h$ be the min-entropy in bits of the actual vector of distinct return sources. For $`\Delta=f+50h-16m`$, we obtain $h\le4\Delta$. On one class of at least $`2^{4m-68\Delta}`$ matches with identical returns, all sixteen indicators occur as actual forward signals for all but at most $46\Delta$ centers. If $`\Delta=o(m)`$ the exceptional set is sublinear. The class can depend on the partition. No sum of these costs across partitions is justified.

**First failed step.** With one changed center a pure wire from a different center can keep a mixed OR high on all the comparison matches. The [first proof](mixed.md) accounts for this dependence by ordering the coordinates twice and obtains $6^m$ for a different observation. The stronger proof changes the query too. Each changed row contains its row from at least two of three matches. At a binary OR two sets of at least two matches intersect. This replaces the rank classification and the assumption of separated stars in the first proof.

## If both incoming wires must be pure

Even the ordinary direct enumeration in [the two selectors](stars.md#fixing-the-two-implementations) defeats this narrower observation. In each group with at least two vertices mark two of them. Mark the only vertex of any singleton group. In each product testing one consistent assignment of that group, AND the two marked ports first and append each remaining port by binary AND. OR the completed products for each boundary string. The truth table, gate count of each product and NOT budget are unchanged.

Use the terminal pins of [the sharpness example](stars.md#which-step-can-forget-a-symbol). Exclude centers within distance two of a crossing endpoint or distance one of a mark. With $N$ groups and $D$ boundary incidences this loses at most $17D+10N$ vertices. Eventually $N\le D$ by connectivity and bounded group size, and $D+1\le v/1200$. Greedy selection at distance at least three still gives linearly many centers. Varying all their symbols leaves all marked rows unchanged. Every first AND is therefore constant across these matches. Every later product gate has a mixed predecessor. The downstream lists agree because only internal edges have been fixed consistently. Thus **every** mixed gate with two pure predecessors agrees even on the full $16^m$ choices.

There are no extra messages in this example. Each whole product is needed in direct enumeration. Extend its edge assignment arbitrarily to a coherent singleton input. This is the only live product of its group. Deleting it empties the list and forces rejection. Deleting a literal instead permits the same product when just that row is emptied. Then all lists agree with those of the coherent input, although the word is negative by placing the sole parity defect at the empty row. These are tests of deletion in the specified implementation. Allowing general redesign is why the simultaneous bound includes a pure input joining a computation that is already mixed, at arbitrary depth.

## Comparison and next decision

The [prior comparison](../l3-redesign/comparison.md#sources-and-limits) supplies the history of row rectangles and the density step, including [Göös, Pitassi and Watson, Section 3.3](https://arxiv.org/pdf/1703.07666v1#page=6). [Tamo and Barg, Lemma 2.1](https://arxiv.org/pdf/1402.0916#page=2) use an ordering for local recovery. Here the weaker argument has word-dependent parity helpers. The classical [majority characterization of bijunctive relations](https://users.soe.ucsc.edu/~kolaitis/bio11/papers11/siamjc09.pdf#page=5) gives another comparison. The three-match proof uses majority on four query bits and agreement of gate summaries. It assumes no closure of the circuit relation under majority.

These are candidate deductions. Program and historical searches, semantic searches and local citation checks for local recovery and Boolean relations have partial coverage. The historical index reported staleness. The local computer science citation snapshot is dated November 10, 2026 with citing years from 2020, arXiv metadata through December 25 and July Crossref matches. Priority is open. The [separate window check](../l3-review-windows/review.md) covers the width-seven ingredient. This record supplies no independent verdict on the new deductions.

**Next test.** Under $2^k=o(P)$, compare several terminal contexts on the same DAG. Test whether the mixed sources needed on different contexts can always be reused behind the same NOT inputs. The current observation already varies while every NOT input stays fixed within each context. A lower bound for $K_8$ would need to force further costs after reuse or control how those inputs must change between contexts. Neither a gate minimum nor a new unrestricted NOT bound follows here.

## Replay from the repository root

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-mixed-cuts
for f in mixed slack triple; do python3 -B "$d/$f.py" || exit 1; done
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
t="$PWD/$d"
for f in Mixed Slack Triple; do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$t" "$t/$f.lean") || exit 1
done
pin=eeb35dde75116c6810c5b5b0054146a5b5e6c319
git show "$pin:programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/verify.py" | python3 -B -
git show "$pin:programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-window/replay.py" | python3 -B -
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

[Mixed](mixed.py) checks 65,535 projections, 16,800 splits and 511 paired trees. [Slack](slack.py) checks 5,460 profiles and 960 plane decisions. [Triple](triple.py) checks 560 triples, all $2^{24}$ local inputs, 120 hidden pairs, the deletion witnesses for 85 clauses and 480 literals, and 1,280 capacity cases. The pinned controls test the split host and window ingredients. The width-four bound uses the rank recursion.

Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` checks [first decrease and helper logic](Mixed.lean), [slack arithmetic](Slack.lean) and [binary gate steps and local clauses](Triple.lean). The reported axiom union is `propext`, `Classical.choice` and `Quot.sound`. The physical DAG arguments, entropy estimates, embeddings in the closures and complete size bounds are hand proofs.
