# Which sizes admit a change of truth under a new successor?

**Confirmed for all three classes.** At each positive size, ask whether two directed immediate successors of linear orders on the whole carrier give different answers to $`\theta(E,S)`$ on **one common graph** $E$. The graph can vary with size. Its class $`\mathcal C`$ may be arbitrary digraphs allowing loops, directed spanning paths or simple undirected perfect matchings. The sentence uses only the two binary symbols $`E,S`$, equality, at most two reusable names, ordinary quantifiers and counting with fixed nonnegative integer thresholds. There is no order comparison or closing edge.

From $`d=(\theta,\mathcal C)`$ one can compute a threshold $h$, a period $`p\ge 1`$ and every membership bit through $`h+p`$. The bits repeat from $h$ onward. A single deterministic procedure decides disagreement both at unary $n$ and at some positive size through $n$ in time $`c_d(n+1)`$, including preprocessing.

This CHECK addresses [symmetry](../../../../../../OBLIGATIONS.md). I verified all ten file hashes pinned at `e69c2d00561f7628ec8eb31fb38f6752b8ca2402`. My verdict covers the forward argument in [the result](https://github.com/amcnamara/research-complexity/blob/e69c2d00561f7628ec8eb31fb38f6752b8ca2402/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-spectra/result.md) and [the path proof](https://github.com/amcnamara/research-complexity/blob/e69c2d00561f7628ec8eb31fb38f6752b8ca2402/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-spectra/paths.md) as used here. I found no missing implication in the assigned statement. I give no verdict on realization of triples, general forests, more variable names, polynomial sampling, lower bounds or priority.

**Exposure.** I froze the test and exposure record before opening the parent. I had reviewed the path, square-root, gap, power, squared-logarithmic, logarithmic and fixed-machine rate claims and the three-name successor construction. That last review exposed me to a summary of global decidability with counting, adjacent exchanges and references on two successors, texts and forests. I also knew the general idea of Presburger spectra for two-variable counting. This was material exposure to nearby results. I did not recall checking this three-class periodicity proof. The frozen tests targeted graph identity, wraparound, extra elements, count boundaries, detached cycles, conflicts between orders, the exact finite prefix and the inclusive clock.

## Comparing two traversals on one graph

Fix the carrier and $E$. Move from a true order to a false order by successively moving the desired next element left into place. Some adjacent exchange changes true to false. Mark its first and second elements by singleton predicates $`B,C`$, require an $S$ edge from the first to the second and mark their outside neighbours by

```math
L(x)\leftrightarrow\exists y\,(S(x,y)\land B(y)),\qquad
R(x)\leftrightarrow\exists y\,(C(y)\land S(y,x)).
```

For $`U=B\cup C`$, the second traversal has exactly the relation

```math
\begin{aligned}
S'(x,y)\ \leftrightarrow\ &
(S(x,y)\land\neg U(x)\land\neg U(y))\\[0pt]
&{}\lor (L(x)\land C(y))\lor(C(x)\land B(y))\lor(B(x)\land R(y)).
\end{aligned}
```

An absent neighbour contributes an empty predicate. No closing edge is used. This identity holds for all arguments, including equal ones. Quantifier-free substitution captures no names. Induction at each quantifier preserves the set of satisfying assignments to its bound name, hence also its cardinality. Thus the marked sentence testing $`\theta(E,S)\land\neg\theta(E,S')`$ gives a witness in both directions at the same size. All auxiliary labels are predicates on existing vertices.

Designate $S$ as a spanning successor throughout. For the path class also designate $E$. For the other two classes leave $E$ ordinary, including symmetry, irreflexivity and exactly one neighbour per vertex in the matching case. All requirements on ordinary predicates and both truth tests enter **one** sentence. Separate choices of $E$ would already fail on the sentence asserting a loop exists.

At size one there is a single traversal. At size two $`E=S`$ can distinguish the traversals on paths and arbitrary digraphs. Closing them would erase the distinction. The transposition is an automorphism of the unique matching there and carries one traversal to the other. Odd sizes admit no matching.

## Why the ordinary sentence preserves every size

**Local counts.** On a nonempty carrier normalize thresholds to positive lower bounds and Boolean operations. A lower bound of zero is true, and equality to $k$ uses the lower bound at $k$ and the negated one at $`k+1`$. For each quantified occurrence $q$ with threshold $`k_q`$, replace inner quantifiers first. A single unary bit records its truth at the remaining name. A binary relation $`W_q`$ records exactly $`k_q`$ satisfying targets on a true row and **all** satisfying targets, fewer than $`k_q`$, on a false row. Include diagonal targets. Omitting completeness on false rows would allow concealing an extra witness. With it, induction recovers the bits, including constancy on the dummy argument of a closed occurrence. Require the top Boolean value everywhere. It suffices now to preserve universal tests on singletons and ordered pairs and the individual witness counts.

For each designated relation impose at most one edge in and out, no loops or opposite edges, and a unique vertex of indegree zero. These use two names with counting. The root generates a simple path, possibly a singleton, since a first repetition would give either two predecessors or an edge into the root. The remainder is closed under predecessors and hence permuted, forming cycles of length at least three.

**Finding compatible edges.** Call either direction of designated adjacency $A$ and put

```math
M(x,y)=(x\ne y)\land\left(A(x,y)\lor\bigvee_q W_q(x,y)\right),
\qquad D=4+\sum_q k_q .
```

Each vertex has at most $D$ outgoing $M$ targets. Colour vertices so that a designated neighbour is the only outgoing $M$ target of its colour at that source. This is a two-name implication per colour with an at-most-one conclusion. For existence draw a conflict from $y$ to each different $z$ with $`A(x,y)\land M(x,z)`$ for some $x$. Outdegree is at most $4D$ since there are at most four choices of $x$. Each induced undirected graph therefore has average degree at most $8D$. Deleting low-degree vertices and colouring in reverse uses at most $`8D+1`$ colours.

The ordered type includes both endpoint labels, diagonal facts, colours and all binary facts both ways, including witness predicates. For disjoint occurrences $`(a,b),(u,v)`$ of the same designated edge type, $`b,v`$ have the same colour, as do $`a,u`$. Applying the colour test at each of the four vertices makes $`(a,v),(u,b)`$ silent in both directions for $M$. Ordinary graph edges can still differ there.

Require **one occurrence per realized designated type on all the root paths it uses**. For each type and each carried relation use a fresh predecessor-closed unary set outside the type. At a common occurrence require the directed source inside and target outside each respective set. A cycle cannot cross such a cut. A path edge admits its prefix through the source. This gives a finite two-name test by enumerating types. Genuine spanning paths therefore expand at the original size. In the reverse direction discard cut labels and retain the common-occurrence property.

**Repair.** On a cycle of a designated relation $T$, cut a directed edge $`u\to v`$ private to $T$ as an undirected pair if possible. Otherwise the only other designated relation uses the whole cycle. At each vertex it must use both distinct neighbours, one entering and one leaving. This forces a consistent orientation, possibly reversed. Choose $`a\to b`$ of the same type on all required root paths. The two $T$ components ensure four distinct vertices.

Exchange the complete diagrams at $`(a,b),(a,v)`$ and at $`(u,v),(u,b)`$, moving the converses with them. Equal endpoint labels make each copy consistent. My check on individual counts is to permute the targets in each row. At $`a,u`$ exchange $`b,v`$. At $`b,v`$ exchange $`a,u`$. Elsewhere use the identity. In the second pair of rows this description applies to the **counted observations** because the two old parallel diagrams agree in reverse and the two old cross diagrams are both silent in reverse. Their ordinary edge bits need not agree. This preserves each witness count, directed degrees and the colour tests at every vertex. Every new diagram was already allowed, so universal conditions survive as well.

In $T$ the new path runs through $a$, then $v$ around to $u$, then $b$. With a reversed shared cycle the other path runs through $b$, then $u$ around to $v$, then $a$. With a private edge the other relation is unchanged on all edited pairs. No root path shrinks. The removed occurrences of the chosen type and its converse have replacements on all their required paths. Hence common representatives persist, even when a later repair uses a new edge. The total number of cycles strictly decreases. At termination all designated paths span and the bit induction applies to the whole combined sentence. This recovers one legal final $E$ for both evaluations, even if an ordinary table changed during repair. The conclusion permits a new graph at each size. It gives no guarantee of repair with a prescribed input table.

## Effective repetition and time

Apply [Kopczyński and Tan, Theorem 2.1 and Corollary 2.2](https://arxiv.org/pdf/1304.0829v4#page=4) to the expanded **ordinary** two-variable counting sentence. The theorem constructs a Presburger size predicate $F$ and gives semilinearity. All relation symbols now have ordinary semantics, equality is allowed and thresholds are fixed numerals. The spectrum quantifies over interpretations of all these symbols at the given size. [Benedikt, Kostylev and Tan, Theorem 9.1](https://arxiv.org/pdf/2006.01193v2#page=52) also states an effective finite spectrum result in a richer logic. I use the former as a published premise.

Set $`F(0)`$ false. In each linear component with a positive generator $g$, every attained residue modulo $g$ contains all numbers from its least member in that residue onward in steps of $g$. Other components are singletons. A common multiple of the finitely many chosen generators works eventually, with period one sufficient for a finite set. Enumerate $`h\ge2,p\ge1`$ in increasing sum and use [Presburger decision](https://www.cs.ox.ac.uk/people/christoph.haase/home/publication/haa-18/haa-18.pdf#page=3) on

```math
\forall n\ge h\quad (F(n)\leftrightarrow F(n+p)).
```

This search terminates even for the empty spectrum. Evaluate through $`h+p`$ inclusive. The last bit is a duplicate of the one at $h$, so the parent's prefix plus one period supplies it directly. A decision on whether there exists any disagreement would not suffice.

On a deterministic multitape machine process the description and build the table before scanning unary size. Start at zero with both answers false. For each mark advance the table head, returning from $`h+p-1`$ to $h$ on the next mark. At that step read the exact bit and include it in a running disjunction. This includes size $n$ itself and handles empty unary input. Preparation costs a finite $`A_d`$, and even a full return scan costs at most a fixed $`B_d`$ per mark for that description. Thus $`A_d+B_d n\le c_d(n+1)`$ for a suitable constant including termination. No bound efficient in description length follows.

## Verification and limits

* [Switch.lean](Switch.lean) proves inheritance of diagrams, converse compatibility, preservation of endpoint labels, diagonals and equality, the row permutation and preservation of natural-valued observation sums. Its hypotheses include disjoint sides, matching labels for the exchanged targets and the two reverse observation equalities where needed. Lean 4.19.0 reports `propext` and `Quot.sound` for the first six lemmas and additionally `Classical.choice` for `counts`. I reran [the atomic substitution](https://github.com/amcnamara/research-complexity/blob/6aa4f69c10aae28283de9f2ed77721915c438a35/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-next/Swap.lean) and [the list splice](https://github.com/amcnamara/research-complexity/blob/e69c2d00561f7628ec8eb31fb38f6752b8ca2402/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-spectra/Splice.lean). The first uses `propext`. The splice lemmas use at most `propext` and `Quot.sound`. The logical translation, existence and preservation of joint representatives, termination, external theorem and clock analysis remain hand arguments or cited results.
* [checks.py](checks.py) compares the literal replacement on all ordered pairs in 34,406 adjacent swaps through size seven. Seven sample sentences compare global variation with directed adjacent variation separately on 530 digraphs through size three, 873 paths and 19 matchings through size six. They include loops, diagonal arguments, an exact count and threshold zero. The clock tests cover 17,400 readings for all prefix and period words with $`2\le h\le5`$ and $`1\le p\le4`$.
* In the 33-vertex example in `check_separate` the two root paths start with different copies of colours $`0,1,2,0`$. Each copy lies on a cycle in the other relation. Both relations also contain a detached triangle of colours $`0,1,2`$. Private edges in the tails supply the missing closure types. The colour test passes and every designated edge type has a root occurrence for each relation taken separately. All six ordered types on the triangle lack a **joint** occurrence. This separates the two conditions. The pinned test rejects the example.
* In `check_repeated` two successive repairs reuse a new root edge while varying eight ordinary directed bits. The 1,536 switches cover one path and two paths with agreeing or opposite orientations, with an extra moving matching and witnesses. The script compares full diagram counts, per-vertex active rows, matching validity and root growth after each step. I also reran just `check_splices` from the [pinned controls](https://github.com/amcnamara/research-complexity/blob/e69c2d00561f7628ec8eb31fb38f6752b8ca2402/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-spectra/controls.py). It passed 240 valid switches, changed the ordinary table in 225 and reproduced the unsafe choice of a shared edge on a partially shared cycle. All enumerations are finite checks.

Run from the checkout root using Python 3.10 or later and the pinned Lean toolchain. For the Lean replay, the local mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b` has compiled dependencies in the package cache.

```sh
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-spectra
python3 -B "$d/checks.py"
node graph/github_math.cjs "$d/review.md"
(
  cd lean || exit 1
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$d/Switch.lean"
)
```

**Attribution.** [Zeume and Harwath, Theorem 6.2](https://arxiv.org/pdf/1604.05843#page=24) treats global successor-invariance for ordinary two-variable logic. [Bednarczyk, Kojelis and Szymański, Observation 4.2](https://arxiv.org/pdf/2610.20937v1#page=9) give the adjacent-exchange principle. [Charatonik, Guskov, Pratt-Hartmann and Witkowski, Lemma 9 and section 2.6](https://easychair.org/publications/paper/f6fB/download#page=11) give a fixed-domain cycle reduction and discuss two relations. I checked the path-specific argument directly because the present conclusion needs every finite size and one graph for both evaluations.

I compared the program and broader search index with primary texts. The local academic search covered a partial S2AG computer science snapshot dated 2026-11-10, arXiv metadata through 2026-12-25 and Crossref links from 2026-07. Citation checks included arXiv 1304.0829 and DOI 10.1137/130943625, DOI 10.29007/24fm, and arXiv 2006.01193, 1604.05843 and 2610.20937. The journal query for 10.1137/22M1504792 did not resolve locally. Some local vectors were stale and the graph has limited older citing coverage. This supports attribution only. A change to the pinned reduction or to the common-graph or successor semantics would need fresh review.
