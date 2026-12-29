# Conditional records and their deferred verification cost

[Undo.lean](Undo.lean) proves a version of the preparation argument in [the oracle construction](oracle.md), Sections 3–5. It uses a budget that permits redundant facts. This gives a second way to control proof size through many reversals of the default list.

## Meaning of the hypotheses

Fix one world $j$. A `Patch` assigns values on a finite set $F$ of positions. An extension retains every position with its value. Use vertex records with the entire mate field and table entries with their bits. Values at positions outside the footprint are immaterial. Interpret `Rules` as follows.

* `legal` checks local types, the two directions of every recorded matched pair and the colour of any unmatched vertex. Compatible patches can be merged. A second partner for a vertex would disagree on the first vertex since both ends are always present. Global completion and size are separate issues.
* `proves x v f` means that a witness for the indicated value has an accepting deterministic verification using only fixed answers and variable answers in the patch. This is just the immediate verification, stable under extension by replay. A proof of a subordinate value is imposed separately by `Ready`. The strictly decreasing address lengths ensure well-founded dependencies.
* `val` gives the chronological default at each prepared position, with arbitrary values elsewhere. These choices can be extended as the construction continues. `load` is the address length at required table positions and zero at all other positions.

For a prefix with domain $A$, `Ready` requires legality, agreement with all overlapping defaults and an immediate verification of **every** positive-load value in $`F\setminus A`$. A fresh root of length $l$ has a separate proof of the desired bit on this patch. Take the candidate family of all such patches using positions of length at most $`l^{1/4}`$ and satisfying

```math
\mathrm{cost}_A(F)=|F|+\sum_{x\in F\cap A}\mathrm{load}(x)\le l .
```

Here is why the family includes the witnesses needed for conditional existence. Set $`t=l^{1/4}`$. The root verification uses at most $`2t`$ immediate positions, counting any matched partners. Among its at most $t$ queries, each required table occurrence either costs its address length as a deferred obligation or uses a subproof with cost at most that length, by induction. Either contribution is at most $t$. Taking unions only decreases this count. Thus the extracted record costs at most $`2t+t^2\le l`$. The extra freedom to keep redundant facts does not require any new oracle assumption.

## Checked steps and application

1. `pack_or_hit` gives either $B$ disjoint residual sets (possibly repeated empty sets), or a set of at most $`B W`$ positions hitting every residual set of size bounded by $W$ in a given family. Use the family of residual footprints for one bit, with $W=l$. Choose a record realizing each packed set. A hitting set can be intersected with the allowed positions outside $A$ without losing a hit.
2. `Supply` requires the packed options in the world of a required position. In the other world its load is zero. `avoid` shows that a footprint of size below $B$ misses at least one option outside earlier defaults. A collision for every option would inject $B$ indices into that footprint.
3. `undo_one` and `undo` extend a ready patch back through one step or a prepared history, with **nonincreasing cost**. When a used position loses its trusted status, `refund` releases precisely its load. `merge_cost` and the option bound show that this pays for its entire proof, including any remaining deferred verifications. Recorded raw values persist. A matched pair addition can be split into two zero-load insertions for this history. Conditional existence is used only between complete pair additions.
4. `decrease` gives strict decrease of the residual size bound for all new patches of the same root and value when the newly prepared positions hit every old candidate. Pass the same maximum over both bits for each invocation. For this step restrict the position type to the allowed length range for the root, with one additional symbol for the root in `proves` that `legal` forbids in a patch. Project the preparation history to that range. Every option used to prepare a retained entry stays in the range because its positions are even shorter. The prefix domains intersected with each such option are unchanged. Thus supply, legality and cost survive projection. The projected history is sufficient to apply `decrease` with $`W=l\lt B`$. The root symbol itself is never added.

For the actual machine transcript, apply `undo` on the full interval. The initial observations lie in the final defaults. Their patch costs at most $`2T+T^2\lt B`$, since there are at most $T$ direct table probes, each with load at most $T$. At the empty prefix all recorded required values have verification, including any redundant recorded values. Complete in order of length as in Section 6.

## Replay and limits

Run `bash replay.sh` from this ticket directory. The script uses the adjacent math checkout, the repository toolchain and the pinned mathlib revision. The Lean invocation uses trust level zero and treats warnings as errors. The printed axioms of `avoid`, `undo`, `decrease` and `pack_or_hit` were `propext`, `Classical.choice` and `Quot.sound` only.

The instantiation above, the reduction to matching, projection of histories, conditional existence, recursive space bound, diagonal clocks, computability of the oracle and the unrelativized consequences are written arguments. Lean checks the abstract patch lemmas, including the spending bound for undo. It does not formalize the whole separation.
