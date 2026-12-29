# A third level by maximizing the number of retained members

Use the [finite access model](two.md) with a bottom, middle and top level. Queries made by a verifier can only use strictly lower levels and raw bits. Keep the same common triple table, initial names and bounds $`H\ge1`$. We prove the same pair of completions under the sufficient condition

```math
2^n\gt 10^{21} H^{29}.
```

This extension allows the observer to put a whole two-level computation inside its proposed predicate. A count of *all* probes used while comparing earlier names could then feed back into itself. The trick here is to retain at most four accepting paths per middle predicate and to postpone many further checks.

## A changing list of preferred names

Keep the ordered list $V$ of the [two-level simulation](two.md), starting with at most $H$ old names including $x$. Add each new name proposed at the top level just before its first query. There will also be automatic additions. A free triple must pick an outside member if it has one, otherwise the last member to enter $V$. A fixed triple always uses its fixed winner. Appending to $V$ only reduces the choices on a free triple. If the last outsider enters, that word is the new last entrant on its triple.

A **batch** may fix several currently free triples by choosing any permitted table and recording its decisions on those triples. Count newly fixed wins awarded to a word while outside $V$. After the batch append each outside word whose count has reached $`B=32H^3`$, with a fixed tie order. Fixed entries are exempt forever. Batches below have size at most $`4H+1\le5H`$, so no name has more than $B+5H$ wins from its time outside the list.

For now keep only the singleton raw row. On bottom predicates use the table on exact triples and return zero otherwise. For this row the set accepted by any bottom predicate is independent of every table decision. All maxima below are arguments for existence on finite tables. The observer never sees a maximizer or a witness list.

## Three kinds of question

**Bottom.** On a direct question, determine the accepting set in the singleton row and answer as above. Bind the choice on its exact triple, if any, in a batch. Retain the question for the final audit.

**Middle.** Over all completions of the current table respecting the list, maximize the number of accepting words of the requested middle code, capped at four. Pick a maximizing completion. Retain that many distinct accepting words and the bottom and raw calls on their accepting evaluations. In one batch bind each exact bottom triple queried in these paths as in that completion. If there are three retained words also bind their middle triple in the same way. Return the specified pick on those three, and zero at all other sizes, including the capped case.

Every later permitted table preserves the retained paths. When the maximum was less than four, it cannot add a single further accepting word in the singleton row. It was among the tables in the original maximization, since the allowed tables only shrink. Thus the entire old set is then fixed. These statements also apply when the proposed word failed the test. Each middle call costs at most $4H+1$ new table entries. It is important here that each retained bottom reply on the singleton row requires at most one table decision.

**Top.** Use the [upper evaluation rule](two.md) verbatim. For the word $w$ record the current list and all partners of fixed wins at $w$ from its time outside. Evaluate the requested code at all these names of the right width, using the preceding rules. If exactly three evaluated words pass and all belong to the recorded list, fix their triple if still free, selecting its last entrant. Return one exactly when three tested words pass and their triple has already been fixed with winner $w$, including that last step. Otherwise return zero. Automatic list additions during the evaluations all come after $w$, so a new win for $w$ cannot involve any of them. Cache repeated questions.

## Bounds before the audit

Let $A$ count the direct calls by the observer and by the top evaluations combined. Write $M$ for the final size of $V$. At most $5HA$ new entries can contribute to the outside counts. Consequently

```math
M\le2H+5HA/B,\qquad
A\le H+H^2(M+2B+10H).
```

Substituting gives $`A\le77H^5+(5/32)A`$, hence $`A\le100H^5`$ and $`M\le18H^3`$. [Batch.lean](Batch.lean) verifies the bounds on $A$ and $M$ from these two inequalities after clearing the denominator. The number of new fixed triples including the top decisions is at most $`5HA+H\le501H^6`$.

## Two audits, each going down one level

Take $U$ to contain $V$, all names of fixed triples, and all middle proposals and retained members. Then $`\lvert U\rvert\le 2100H^6`$. Complete the table provisionally, preferring an outside member of $U$ first on free triples, then respecting the rule for $V$. This is permitted. Under that table, still on the singleton row, evaluate each asked middle predicate on all names in $U$ of its width. Also keep the originally retained paths. Record all raw and bottom accesses. This costs at most

```math
J=A+HA(\lvert U\rvert+4)\le 220000 H^{12}
```

direct or recorded raw and bottom accesses in total, counting duplicates generously. Include in $Z$ all of $U$, each recorded bottom proposal and up to four accepting words of each such bottom code. Thus $`\lvert Z\rvert\le 1200000H^{12}`$. Preserve the singleton-row bottom evaluations throughout $Z$ for these codes at a further cost of at most $`HJ\lvert Z\rvert`$ raw addresses. The forbidden raw indices including $Z$ and two spare places are at most

```math
J+HJ\lvert Z\rvert+\lvert Z\rvert+2\le10^{21}H^{29}.
```

Add two different marks avoiding these indices to form the second row. Use the same table as the provisional one throughout $Z$, and on any triple meeting the outside of $Z$ now choose an outsider. Every fixed entry and every exact bottom triple from the audits lies inside $Z$. The choice still prefers outsiders of $U$ and of $V$ on otherwise free triples.

* Recorded bottom proposals in $Z$ see the same membership, and no new win on a triple with a member outside $Z$. Four retained members preclude a final triple. At nontriples any prior positive stays legal since its word stays active.
* Therefore every audited middle evaluation in $U$ replays. A former small set cannot gain a member within $U$. Any new triple with a word outside $U$ selects outside $U$. Exact old triples that stay triples use their fixed winners. Four old members stay active. Again every prior positive remains at a genuine word.
* The top evaluations now replay as well. The last-entrant argument in [the earlier lemma](two.md) applies even during a batch. A win for $w$ fixed before the top question was tested with both partners. A win assigned later requires that both partners already preceded $w$ at its entry, so both were tested too.

On each row fill in unasked cells by increasing level and keep the recorded replies on nontriples. The raw triple in the larger row chooses outside $Z$. This completes the indistinguishability proof for three levels. Turning it into a separation for one fixed polynomial implementation requires control beyond any fixed number of levels.
