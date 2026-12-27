# Can a late failure escape the test?

Statement-only CHECK for `logic-check-unbounded` under [proof](../../../../../../OBLIGATIONS.md). I checked the [linked claim](https://github.com/amcnamara/research-complexity/blob/18edf5fefcd33bd04bb31260074106a2c962e965/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-unbounded/record.md) at `18edf5fefcd33bd04bb31260074106a2c962e965`. The [review record](../../results/logic-check-unbounded.json) gives the frozen test, exposure and the 14 hashes. The verdicts below apply only to the two assigned assertions at this pin.

**1. Unboundedness and the conditional bound — confirmed.** For any input sentence in the specified fragment one can decide whether every positive count is possible. One can even return the first impossible count in the negative case. The algorithm certifies a positive answer with one finite object validated at *all* lengths. Neither a long successful prefix nor the existence of an unspecified finite forbidden basis would suffice.

**2. Exact sizes and charged time — confirmed.** For the specified rounded square root of the binary length, a computable finite prefix suffices. The tail equals the first decision. A single deterministic multitape machine takes $`C(\theta)+O(n+1)`$ steps on the sentence and unary size, with total computable startup cost and an absolute scan constant. The setup can be very large.

**Prior exposure.** This is a reused CHECK session. I had just reviewed the [earlier sublogarithmic result](https://github.com/amcnamara/research-complexity/blob/965f0ee80492449c6f02f863152894ac699faa3a/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-shorter/review.md) and knew its open effectivity question. I knew the letters, exceptional points, doubled projections, whole rows, pruning, three pools, finite thinning and increasing fallback. I had formalized the letter, selection and row-mask arguments and tried an odd-cycle obstruction. Earlier related graph, minority, clock and threshold assignments also informed the test. I had not inspected this parent for the present test and did not recall a proof of its effective cutoff. The test and exposure were frozen at 15:00:36 UTC on 27 December 2026, before opening this evidence. My new checks include an alternative way to preserve a whole prescribed entry, a direct search across rules and a family with arbitrarily late failures. The earlier [selection proof](https://github.com/amcnamara/research-complexity/blob/965f0ee80492449c6f02f863152894ac699faa3a/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-shorter/Selection.lean) is an explicit dependency.

## What one count requires

Use ordinary first-order sentences with two reusable names, equality, a simple undirected graph and one predicate $F$ reset to a singleton. There is no order or label predicate. Let $`W(n,k)`$ mean that some graph of positive size $n$ has at least $k$ true and $k$ false choices of singleton. All these choices must use the **same graph**. Write $`P(k)\iff\exists n\ge1\,W(n,k)`$. The graph can change with $k$.

I checked the [fixed-count test](https://github.com/amcnamara/research-complexity/blob/18edf5fefcd33bd04bb31260074106a2c962e965/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-unbounded/finite.md) as follows. Choose $k$ disjoint pairs of opposite signs and call the resulting $`s=2k`$ evaluations views. Replace universals by negated existentials. Take $q$ to be the number of existential occurrences, using one false placeholder when necessary. A letter gives the flag and these bits, so $`g=2^{q+1}`$ letters suffice. Each point has a word of $k$ letter pairs. There are $`u=sq`$ slots per point.

* A quantified subformula has at most one free variable. Read its bit at the point assigned to that variable. For a closed occurrence require the existential equivalence at every dummy source. Induct from the innermost occurrences, reading each maximal inner occurrence at its own argument even after rebinding. Once inner values are correct, the source and target letters, equality and edge bit determine the matrix. A true slot needs a witness and a false slot forbids every success. Test the diagonal with equality and no loop, and every other pair with inequality in both orientations. This proves the recorded bits and hence the outer signed evaluations. Flags must designate exactly one point per view and at most one view per point.
* Count each pair of letters in each ordered pair of views up to two, including repeated views. A singleton cell names its point. Keep names modulo equality, all their letters and their mutual edges. These named points $C$ include every flag and number at most $`D=s^2g^2`$. Every other point is unflagged and uses only doubled cells. For a proposed set $S$ require each word to be unflagged, to use only doubled cells and to pass the Boolean and diagonal tests. Check exact capped counts on $C$ plus two copies per word, with the specified names, consistent aliases and fixed data. Copying ordinary words in this test preserves actual counts up to the cap, even for a word originally present only once.
* The two available edge bits are essential. If both are illegal for distinct points, take a prohibiting view for each bit. In any graph realizing the same table choose a point for the second word's projection there, then a different point for the first, ordinary, word's doubled projection. Their actual edge avoids both prohibitions, a contradiction. This also covers coincident views, repeated ordinary words and words drawn from different realizations. For a guessed table require pair legality directly.
* An ordinary row fixes **all** incidences to $C$ coherently. On that row pay every required slot from the diagonal, a named target on its fixed bit, or a distinct ordinary target on a legal bit. For each request at $C$ still unpaid by the fixed part, take a dedicated copy with such a row paying that request too. Rows may differ between copies. For each supported word supply three pools of $u$ copies each. An ordinary request goes to its slot index in the next pool cyclically, from a dedicated source to pool zero. Equal destinations from one source imply equal slots. No loop or opposite request can arise. Fill unassigned pairs legally. This realizes one graph, keeps every count and introduces no new name. Empty support requires the named graph alone to work.

Thus one can rebuild within

```math
 H(k)=(1+u)D+3u g^s.
```

If there is any ordinary point, further copies can use a working row and request from pool zero, at every size at least $`H(k)`$. Conversely $`H(k)\gt D`$, so any such witness has an ordinary point. Thus all sizes at least $`H(k)`$ agree and we can decide $`P(k)`$ by finite enumeration through that bound. The same search can check any stipulated table by enumerating the designated pairs. A yes at a smaller size alone does not imply stabilization to yes.

## Why a finite certificate can settle every length

Write $`G_R(k)`$ for actual realization of a table given by a rule $R$. Each lookup uses the order type, including ties, of at most four positions, its kind, signs and finite letter arguments. This gives a computable finite list of rules. If all counts succeed, then at every desired length some rule works. Start with sufficiently many pairs and apply [finite Ramsey, Theorem B](https://www.cs.umd.edu/~gasarch/TOPICS/ramsey/ramseyorig.pdf#page=4) at arities one through four, recording every lookup on exactly those positions in rank order. Include equality of named points without recording their identities. For short lengths thin first to at least four and restrict.

Keep **every vertex** when retaining a subsequence of pairs. Every retained cell counts the very same points, aliases are preserved and ordinary points stay ordinary. A point losing its last name can become ordinary. Deleting vertices here would be unsound. For the test of having a neighbor, take the two endpoints of an isolated edge as positive roots and two isolates as negative roots. Deleting a discarded pair would leave the retained positive root isolated. Thus each $`G_R`$ is downward closed in length. If every rule failed somewhere, at the maximum of these finitely many failures none would work. Hence a single rule works everywhere.

### The part a guessed language cannot supply by itself

Fix such a rule. Take the ordinary words from **all** finite realizations, and at each occurrence retain its actual row. Its ordered pair entry $`d(i,j)`$ is the vector of bits to all names indexed at those positions, using slots for the signs and letter tags and a fixed zero for undefined names. Word and vector alphabets are finite. Restricting views as above gives a hereditary family of words with pair data, adjoining the empty restriction if needed.

The [row proof](https://github.com/amcnamara/research-complexity/blob/18edf5fefcd33bd04bb31260074106a2c962e965/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-unbounded/rows.md) applies Higman's lemma only to the projected words. Their downward closure has a finite forbidden subsequence basis. A greedy test remembers the unmatched suffix of each forbidden word. Each state change decreases total remaining length, initially $M$. These are finite states, since each component is a suffix of one fixed word. Between changes one can repeat each whole gap any number of times without changing the end state. For an empty language the initial test rejects everything. If the language is all words, the list of forbidden subsequences is empty and there are no changes.

Here is my check on the order of the choices. Repeat all gaps with a common large multiplicity, then take *some* expansion of that enlarged word. For each gap and letter pick one site per repetition. Each state-changing position has a site independent of repetition. For a pair of repetition indices in increasing order record the diagonal vector for every site type at the earlier index, and the cross-index vectors for all pairs of types in **both directions**. For a word of length $m$, thin to $`m+1`$ indices with one common record. Use the first $m$ in order, one per position across all gaps. The spare last index gives diagonal information even at the last position. The selected sites embed the word increasingly and hence give an allowed replacement. Each entry factors as

```math
 d'(i,j)=T(a(i),a(j),\mathop{\mathrm{cmp}}(i,j)).
```

Only the gap and letter or the state-changing position need be encoded by $a$. Their number is bounded in terms of $M$ and the alphabet alone. This proves existence of a suitable replacement, with no requirement that the initial map factor this way.

**Independent prescription test.** For alphabets $A,B$ of words and pair entries use the single decorated alphabet $`A\times(B\cup\{\bot\})\times\{0,1\}`$, with a fresh symbol $`\bot`$. Require membership after erasure and impose just this implication on each pair of positions. If the first carries payload $b$ and the second has flag one, the entry must be $b$. This family is hereditary even if either tag disappears. Mark only position $i$ with the whole payload $`d(i,j)`$ and flag only $j$. Apply the same argument once to this enlarged alphabet. Erasure gives the original word and a replacement preserving the entire chosen entry. This handles $`i=j`$, reversed positions and the unmarked case. The bound is common to *all* requests. The replacement is an actual row, so all other names of the requested point agree as well. [Marked.lean](Marked.lean) proves this version.

### Checking the guesses and the quantifiers

For each rule enumerate finite word automata and positive palette sizes $t$. The following checks clarify the [validation argument](https://github.com/amcnamara/research-complexity/blob/18edf5fefcd33bd04bb31260074106a2c962e965/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-unbounded/certificate.md).

1. At a candidate length, the automaton specifies exactly the proposed support. Represent one position by a track with one mark, a view by a position and sign, a name by two positions and finite tags, a word by a letter track. Use the rule for defined names, their letters, equality and edges. Test equivalence, congruence, dummies and all fixed data. Counting to two needs only two inequivalent named points or one supported word realizing that projection for a doubled entry. For singleton entries check the actual name and absence of further points. This excludes fictitious doubles.
2. For **each** supported word choose **one** color track and one finite table before testing any slots. Check all aliases and all fixed incidences on that row. For each slot requiring an ordinary target, quantify a supported word and a legal bit, testing the prohibitions over all views. A copy of the source word is a possible distinct target. For each unpaid named slot choose a word and a row. Require that same row to pass the entire source test and to pay the named slot at its requester. No freely chosen binary relation on positions occurs.
3. The pair check quantifies two supported words or a supported word and a name. It tries each bit against all prohibitions with inequality, even for two copies of one word. All atomic tests use finite tags, order, track letters and finite lookups. Products implement conjunction. Existential quantification projects a track, and determinization and complement relative to valid encodings give negation. This gives a finite automaton for bad positive lengths. Reachability decides emptiness. There is no search for an automaton *inside* this validation.

Passing implies a finite graph at every length by the construction above. For completeness take the regular language of all actual ordinary words and the common palette just proved to exist. At each length the union over realizations adds nothing at a zero or singleton cell. One realization already accounts for each required double, and the two-view argument permits mixing ordinary words. Each replacement row has witnesses in its own realization, hence its ordinary targets lie in the union. An unpaid named slot has an actual ordinary witness. Preserve its bit at one name as above. The unchanged letters, inequality and bit still satisfy the matrix at the requester. Different requests can now be assembled with dedicated copies. This also explains why repeated deletion cannot remove a first member of that union. Its witnesses all remain available up to that step. No bound on pruning rounds is needed.

### Alternative terminating search

I checked effectivity by interleaving just two **global** tests. In round $`j\ge0`$ decide $`P(j+1)`$ by the finite test and check certificate code $j$ for each rule. Decode malformed codes as failures, using any exhaustive coding of automata paired with positive integers. Each round terminates. Stop negatively at a false count, positively at a verified certificate. By the common-rule and validation arguments exactly one stopping reason occurs. The code of a successful certificate need never be predicted. In particular this procedure extracts neither a forbidden basis nor a coloring bound from a presentation of an unknown language.

[JointSearch.lean](JointSearch.lean) checks the combination. With either outcome return the stopping round plus one as $B$. This is total computable and in the negative case is the **least** impossible count. Conversely any promised positive upper bound on the first failure suffices by downward closure and the finite test there. I also checked the [pinned construction](https://github.com/amcnamara/research-complexity/blob/18edf5fefcd33bd04bb31260074106a2c962e965/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-unbounded/cutoff.md) using a maximum of first failures of negative rules, with one included, and then a Ramsey number for that length. Each rule admits its own two searches. A sufficient finite Ramsey number is computable even by exhausting all colorings at successive finite sizes. Either argument supplies the bound needed below.

## Exact-size compiler

For positive $n$ define

```math
 k(n)=\left\lceil\sqrt{\left\lceil\log_2(n+1)\right\rceil}\right\rceil,
 \qquad K=\max(10q+8,B),\qquad N=2^{(K-1)^2}.
```

For every nonnegative integer $j$, $`k(n)\le j`$ exactly when $`n+1\le2^{j^2}`$. Thus the block for positive $k$ includes its bottom $`2^{(k-1)^2}`$ and excludes $`2^{k^2}`$. For the size estimate, use $`qk\lt2^{qk}`$, $`s\le2^{qk+1}`$, $`1+4u\le2^{qk+4}`$ and $`g^s\le2^{4qk}`$. For $`k\ge K`$ this gives

```math
 H(k)\le(1+4u)s^2g^s\le 2^{7qk+6}
 \le 2^{(10q+6)k}\lt 2^{(k-1)^2}.
```

The strict step uses $`10q+6\le k-2`$ and $`k(k-2)=(k-1)^2-1`$. At $`n\ge N`$ we have $`k=k(n)\ge K`$. In the negative case the failure at or below $B$ forbids $k$. In the positive case first ask for count $`\max(n,k)`$. Any realizing graph has at least $n$ points and supplies count $k$. It is large enough to rebuild and pad to size **exactly** $n$. This argument avoids inferring large witnesses from a single possible count.

Evaluate every smaller positive size by finite enumeration at its own count. Write one dummy initial cell, the answers at positions one through $`N-1`$ and a tagged terminal answer at $N$. Rewind the work head. With the input head at the start of the unary field, move it right once per mark. Advance the work head one cell unless it sees the terminal tag. At the end read the current bit. After $n$ marks its position is $`\min(n,N)`$. Terminal detection uses the fixed tape alphabet. There is no binary address, threshold calculation, sentence scan or variable-sized transition lookup per mark.

This uses an ordinary delimited input, with the sentence first or on its own tape. Syntax normalization, the two searches, computing the bounds, all enumeration, table writing, rewinding and positioning at the unary field are deterministic terminating computations on the sentence alone. Count the steps of that fixed setup on the given sentence to compute $`C(\theta)`$. Malformed sentences can be rejected at parsing. A fixed number of transitions per mark and constant end work give the asserted additive bound. [Startup.lean](Startup.lean) checks the integer estimates, tail implication and pointer invariant. The tape implementation and its time charge are hand arguments.

## Adverse tests and what they establish

[adverse.py](adverse.py) checks explicit finite instances. The following descriptions also give hand arguments where stated.

### A row that loses a required incidence

For a singleton $F$ let $A$ mean adjacent to its point. Let $`B_2`$ mean having a neighbor in $A$, $`D_0`$ a neighbor outside $`B_2`$, $`P_0`$ a neighbor outside $A$, and $Z$ a neighbor outside both $`P_0`$ and $F$. All are unary formulas using alternate bound names. Test whether $A$ has two distinct elements. Include $`D_0`$ and $Z$ by disjoining contradictions of the form $`\exists x\,(D_0(x)\land\neg D_0(x))`$ and likewise for $Z$. Thus these slots matter to a claimed table even when the outer truth is unchanged. The script stores one coordinate per distinct open test, including existence of another element of $A$, collapses repeated occurrences and suppresses constant false bits.

Take $m$ positive roots with two private leaves each and $m$ negative roots. A hub is adjacent to every root. Put one token adjacent to each unordered pair of positive roots, meaning one vertex per pair with those two root neighbors. Of two further vertices $x,y$, join $x$ to tokens for consecutive pairs on the cycle and $y$ to the remaining tokens. There are no further edges. The positive views see several neighbors and the negative views see only the hub. In a negative view the points satisfying $`B_2`$ are exactly the roots. Each token must see an ordinary neighbor to pay $`D_0`$. The two positive views of a token identify it by common adjacency, distinguishing the hub by $Z$. The reversed views name the same token.

For $`4\le m\le8`$ I recomputed capped counts, names, letters and fixed edges under all 491 nonempty restrictions and compared them after reindexing. For all 190 ordered position pairs, including repeats, replace $x$'s row by all token edges, omitting only the chosen token if its original bit was zero. All letters and tables survived. The pair vectors factored using colors for the two marked positions and the remainder, together with order. In the 60 positive off-diagonal cases dropping the protected edge instead leaves $x$'s entire word unchanged but falsifies $`D_0`$ at the token. Checking the source word alone would miss the failure.

### Doubled projections without a simultaneous row

Use a separate cycle of $m$ roots. Each positive root sees exactly its two incident tokens, each negative root is isolated. Give every subset of tokens two points adjacent precisely to that subset. Use the closed test that $A$ is nonempty and expose the two unary tests for seeing both a neighbor and a nonneighbor in $A$ via contradictions as before. Require both at each positive view, neither at each negative view, with no flags or root adjacencies.

Every projection to two views is doubled. Consecutive positive views single out the common token and the other neighbor of the first root, leaving no room to add another neighbor. The row bits to successive tokens must alternate. For lengths three through nine the script found zero rows on odd cycles, and two rows on even cycles, exactly one for either prescribed bit at any token. This is a control on a proposed word in a fixed table. It rules out a pairwise shortcut. It does not contradict existence of a different support.

### Delayed failures and small sizes

For each $`m\ge2`$ take $m$ successive layers, each defined as all universal or all isolated vertices within the remaining graph, alternating and ending with universal. Require each layer to be a singleton and accept precisely when the flag lies in their union. These are ordinary two-name sentences. Membership in the remaining set is unary, so it can be inlined separately at each endpoint. Singleton tests use existence and exclusion of two distinct members.

There are at most $m$ true points on any graph. Realize the layers by starting with an independent set of at least $m$ points and adding vertices in reverse layer order, universal first, then isolated, alternating. The independent set has at least two points. Each insertion creates the unique vertex of its prescribed kind, since the preceding insertion had the opposite kind. Removal recovers the preceding graph. Consequently the first impossible count is $`m+1`$. At all sizes at least $`2m`$ the exact-size answer remains yes up to $`2^{m^2}-1`$ and turns no at $`2^{m^2}`$. The code checked the layer witnesses on $`2m`$ points for $`2\le m\le64`$ and computed both boundary counts using integers. The extension in size is by the hand construction.

The script also enumerated all 33,867 labelled simple graphs of sizes one through six. Having a neighbor first permits the assigned inequality at four. Having exactly one neighbor and one distinct nonneighbor permits count one on an edge and an isolate, but forces size three for any true start. The requested count there is two. Separately I checked 128 block boundaries, 256 size estimates and eight million synthetic tape steps with both terminal bits. These finite runs check neither termination of the general search nor the cost of compilation.

## Comparison and limits

* [Grädel, Kolaitis and Vardi, Theorem 4.3](https://www.academia.edu/2663226/On_the_decision_problem_for_two_variable_first_order_logic) give a small model for a satisfiable Scott-class sentence. [Kopczyński and Tan, Theorem 2.1](https://arxiv.org/pdf/1304.0829v4#page=4) construct a Presburger description of the sizes of models of a fixed two-variable counting sentence. For fixed $k$ one can name $`2k`$ singleton predicates in a longer sentence. This changes the sentence with $k$. Keeping a root as an extra variable instead can require a third live name. Neither direct comparison supplies the uniform decision for reinterpreting the singleton throughout one graph.
* [Haines, Theorems 1–3 and discussion](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1967/Archive/ERL-m-219.pdf#page=4) distinguish regular subword closures from procedures to construct them. [Zetzsche, Theorem 1](https://arxiv.org/pdf/1503.01068v2#page=3) relates computable downward closures to simultaneous unboundedness for a full trio. No such presentation or separate decision oracle for the graph language was assumed. The [finite-word automata equivalence, Theorem 3.1 in Thomas](https://www.cmi.ac.in/~madhavan/courses/logic2008/thomas-mso-finite-words.pdf#page=3) applies after replacing the binary row guess by a finite table and a unary track.
* I compared the program index, historical local index and semantic paper search on hereditary rows, singleton interpretations, subword closure and unboundedness. I checked title and citation leads, including both directions for the preprint and published identifiers of Zetzsche and Kopczyński–Tan, and the DOIs for Grädel–Kolaitis–Vardi, Higman, Haines and Ramsey. The historical local index was stale. Discovery snapshots were S2AG CS v2 dated 10 November 2026 with citing records from 2020 and abstracts from 2018, arXiv release 316 with metadata through 25 December 2026, and Crossref to arXiv from July 2026. Several citation or reference lists were empty or unresolved. I used the linked editions for statements and did not reconcile every version or citation. Priority remains open.

**Formal boundary.** Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reported only `propext`, `Classical.choice` and `Quot.sound` or subsets. `Marked.replace` instantiates both combinatorial hypotheses of the pinned `Colors.rowBound` and proves replacement preserving one entry in any hereditary family over the stated nonempty finite alphabets. `JointSearch.Tests.correct` and `firstFailure` assume the Boolean finite tests, genuine restriction, selection, realization and certificate equivalence. `Startup.tail` assumes capacity, downward closure, large-size stability and the negative bound. `Startup.scan` assumes a constant tail. The graph interpretation, support assembly, effective automata construction, instantiation of these interfaces and machine costs are checked by hand. The finite tests are independent controls. There is no end-to-end formalization or implementation of the full compiler here.

No failed implication remained in the two statements. I give no verdict on variants, sharper rates, other vocabularies, priority or general proof translation. The review supplies evidence for reassessment of this fragment only. A change allowing more edge values or imposing additional global graph requirements would need fresh compatibility and assembly arguments.

## Replay

Run in Bash at the repository root with the pinned Lean installation and built package cache. The temporary imports use the two exact published source revisions. All four tests are independent of the size of the theoretical compiler output.

```sh
set -eo pipefail
here=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-unbounded
export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
python3 -B - "$here/Marked.lean" <<'PY'
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory
import os, sys
root = Path("programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets")
sources = [
    ("Selection", "965f0ee80492449c6f02f863152894ac699faa3a", "logic-check-shorter"),
    ("Colors", "18edf5fefcd33bd04bb31260074106a2c962e965", "logic-proof-unbounded"),
]
lean = [Path.home()/".elan/bin/lean", "-t0", "-j1", "-DwarningAsError=true"]
with TemporaryDirectory() as directory:
    temp = Path(directory).resolve()
    env = dict(os.environ, LEAN_PATH=f"{temp}:{os.environ['LEAN_PATH']}")
    for part, rev, ticket in sources:
        src = temp / (part + ".lean")
        src.write_bytes(check_output(["git", "show", f"{rev}:{root/ticket/src.name}"]))
        run([*lean, f"--root={temp}", "-o", src.with_suffix(".olean"), src],
            cwd="lean", env=env, check=True)
    run([*lean, "--stdin"], input=Path(sys.argv[1]).read_bytes(), cwd="lean",
        env=env, check=True)
PY
for file in JointSearch Startup; do
  (cd lean && "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true --stdin < "../$here/$file.lean")
done
python3 -B "$here/adverse.py"
node graph/github_math.cjs "$here/review.md"
```
