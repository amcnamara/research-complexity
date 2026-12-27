# Deciding whether one rule works at every length

Fix a sentence and a rule $R$ as in [the finite test](finite.md). A positive certificate consists of

* a finite word automaton on $`\Sigma`$, for a language $S$ of possible ordinary words, and
* an integer $`t\ge1`$, the number of colors allowed in a row.

Both are finite guesses. At length $k$ take $`S_k=S\cap\Sigma^k`$. Require **all** the [support conditions](finite.md#support-at-one-length) at every positive $k$ with this set, restricting the rows in steps 3 and 4 to those given by the [bounded-color representation](rows.md). In particular a row at a given source chooses one coloring of all positions and one table for **all** its incidences. A new row can be chosen for another source or for a dedicated copy.

## Why validation terminates

We describe validation explicitly to avoid treating an arbitrary binary relation on positions as a monadic guess. The universe is the set of positions in a finite word with its order. Labels, edge tests and slot numbers range over fixed finite sets. The following are regular tests on tapes read in parallel, with all tracks of the same length.

* A position variable is encoded by one track with a single marked place. Its order and equality with another such variable are finite tests. A view has one position and a sign. A cell has two positions and finite tags for the signs and letters, so quantification over names only needs two position tracks and a finite disjunction, restricted to defined names. The rule evaluates a lookup by order type and tags, including when indices coincide. Equality of points uses the rule's alias relation. Reflexivity on names, symmetry, transitivity and consistency of all data are tests on a fixed number of such variables.
* An ordinary word uses a track in $`\Sigma`$ with the proposed automaton accepting that track. Its letter at a designated position is read there. A named point's letter at that position is a lookup. Thus we can check flags, Boolean answers and diagonal tests at each view. The capped counts on $C$ ask only whether at least one or at least two inequivalent names have the given letters. A word in $`S_k`$ realizing the cell supplies two copies. Together these determine the required comparison of counts, including uniqueness of the prescribed name.
* Testing a bit between two points uses a universal position test over all the views for prohibitions and finite Boolean evaluation for each matrix. Slots at a source are indexed by position, sign and occurrence. A distinct target from $`S_k`$ can use the source word again. The pair check in that case still uses equality false. The check on a diagonal uses equality true and the loop bit false.
* To quantify a row, enumerate its finite table $T$ and existentially quantify **one** track with alphabet $`[t]`$. At the two positions of a name read the two colors. Their order, the colors and the name tags give the bit by lookup in $T$. Check that bits agree on aliases and are legal for every named target. Now universally test the obligations of the source. For each such obligation one may use the diagonal, an appropriate name with its assigned bit, or a word track from $`S_k`$ and a legal bit witnessing this obligation. In step 4 the bit at the requesting name is read from that **same** row. Test its coverage at the exceptional source as well.

The order of choices in step 3 is
```math
 \forall w\in S_k\quad \exists (T,a)\quad
 \big(\text{row legal and consistent}\ \land\space
       \forall\text{ required slots of }w\ \exists\text{ a payment}\big).
```
In step 4 an unpaid exceptional request first chooses a word and its row, then performs this row check with that incidence required. Consequently no per-slot reassignment of a row, no arbitrary binary second-order track, and no quantification over automata inside validation is used.

For clarity, conjunction is implemented by products, existential quantification by projecting a finite track with nondeterministic guessing, and negation by determinizing and complementing on valid encodings. Universal quantifiers follow by negation. This proves regularity by a finite induction on the tests. After dropping the tracks the only input is unary length. Test emptiness of the set of bad positive lengths by reachability of an accepting state. All computations are on finite objects effectively constructed from the sentence, rule, automaton and $t$.

## Why a certificate exists exactly in the positive case

**Soundness.** Passing validation gives a support at every positive length. The finite construction uses one graph at that length, realizing the prescribed table. Hence $`G_R(k)`$ holds for every $k$.

**Completeness.** Suppose $`G_R(k)`$ for all $`k\ge1`$. Use for $S$ the union of ordinary words from **all** finite realizations of the rule, each word at its own length. By [the row lemma](rows.md#the-graph-row) this is a regular language. Use the common finite color bound from the unmarked and marked families. Fix $k$.

1. One realization suffices to certify the fixed data and to supply the required points for every doubled cell. Taking the union of words can add no occurrence at a zero or singleton cell. Ordinary words from different realizations can be paired by the two-view compatibility proof using the common table. All the unary conditions hold.
2. For each word, use a realization of it with a bounded-color row. All witnesses required at this point are present in that realization. Each ordinary target word lies in $`S_k`$, and every exceptional target has its prescribed name and incidence. Thus the entire row passes step 3.
3. For an unpaid exceptional request take any realization. It has an ordinary witness, with a particular word and bit to the requester. Keep one name of the requester marked and apply the prescribed version of the lemma. This produces a realization at the same length with that word, the required bit and a bounded-color row. The bit still pays the same request, since the two letters, inequality and bit are unchanged there. The new row passes step 3 by the preceding argument.

The argument also covers $`S_k=\varnothing`$, in which case there cannot be an unpaid exceptional request. This proves completeness. The certificate need not compute a basis for an unknown hereditary language. All finite automata and positive $t$ can simply be enumerated, for example by increasing combined encoding length.

## Why repeated deletion cannot invalidate the test

For fixed $k$ start from all individually permitted ordinary words (unflagged, correct unary and diagonal data, all cells doubled). Delete words failing the row condition relative to the current set. If necessary check pair compatibility directly on a proposed support. In a genuine table the compatibility proof already covers all the initial words.

Row feasibility is monotone **upward** in the set of available ordinary targets. The very same choices and row still work in a larger set. This includes a prescribed incidence. If the initial set contains $`S_k`$ and each word of $`S_k`$ passes with targets in $`S_k`$, no word of $`S_k`$ can be deleted in any round. Dedicated rows also survive. This induction is separate from the existence of a compressed row for one word. A list of individually feasible rows before pruning would not prove the induction. The common support certified above is closed under the required supply of ordinary witnesses.

Thus there is no need to assert a uniform bound on the **number of rounds** of the parent deletion process. The all-length certificate directly exhibits sets that survive. It does not require that rows for every initially proposed word be compressible.

## A computable extension test

Run the following two searches in alternation for $R$.

* Test $`G_R(1),G_R(2),\ldots`$ by the finite graph decision and stop at a failure.
* Enumerate certificates and perform the terminating validation above, stopping at a success.

Exactly one search succeeds. In the failure case we obtain the first impossible length for this rule. In the success case the rule works at every positive length. This gives an effective cutoff for **genuine** rules. It is a termination argument, with no practical size estimate. In particular, regularity of an unknown support by itself would not give a means of computing the cutoff. We used both certificate validation and a separate negative test.
