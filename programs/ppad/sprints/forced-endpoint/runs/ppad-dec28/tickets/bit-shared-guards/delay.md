# Making a distinct outside error more expensive

This optional change keeps the [common-error law](law.md) and [guard cost](guards.md), including the [monitored-output obstruction](observations.md). It strengthens the [comparison for arbitrary redesign](comparison.md). The old operation permits a new mark on each successful OR. Make marks cost $r$ consecutive ORs apiece, for any integer $`1\le r\le w`$. For the asymptotic claim take $`r=\lceil\sqrt w\rceil`$. The circuit may branch at any time and reuse any physical wire. There is no assumption about the order or uniqueness of the proposed marks.

## Reuse of the validation rows

Recall [the parent rule](https://github.com/amcnamara/research-complexity/blob/02e2a825b48e84a37b6d01fa855d61b54dd5764c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-generated-probes/cube.md#certifying-all-the-axes). Every generated entry into marking has a certified full cube of $w$ axes. Its loss relation is frozen through matching. The $`2^w-1`$ nonempty subfamilies $A$ of the axes have distinct unions $`U_A`$ of their masks, since each axis has a singleton representative. The validation rows $`J(U_A)`$ have just finished their task and the test at $`J(I)`$ is one.

Leave other instructions intact. For marking still require a positive state, the old full frame check, a token and the old tag and phase conditions. Change only the following actions.

* A successful OR entering marking from validation accepts the mark and initializes pending as before. A token OR continuing marking accepts and adds its proposed mark **only if** the old $`J(I)`$ bit is one. Whenever accepting a mark restart a count at age one by setting the bits at $`J(U_A)`$ to $`[|A|+r\le w+1]`$.
* A token OR continuing marking when $`J(I)`$ is zero keeps pending unchanged. For singleton $A$ write one. For larger $A$ write the conjunction of the old bits for **all** deletions of one axis from $A$.
* An AND that would launch matching from marking must also see one at $`J(I)`$. Otherwise reset, with no partial progress retained.

Only genuine nonempty unions receive the special writes in marking. Keep ordinary values on the other validation rows at these steps. Preserve the original matching actions, including the outside flip rule. Keep the common overrides and guard priority as in [the new operation](law.md#operation). An invalid frame cannot mark. Failed instructions still reset. These prescriptions on all columns commute with renaming, as the extracted frame and the family of all deletions do. They depend only on the two operands and the requested row.

## Agreement and physical count

At age $a$ counting the accepting OR itself, the time bit for $A$ is exactly

```math
[\,|A|+r\le w+a\,]. \qquad (5)
```

This is the specified restart. Each deletion from a nonsingleton decreases the left hand side by one and therefore gives exactly the next bit. Singletons are already one. In particular $`J(I)`$ first reads one at age $r$. [MarkDelay.lean](MarkDelay.lean) verifies agreement of the universal and any one deletion, and the full-set test from (5). This argument is local to one restarted count. No stale bit, including one already present at entry into marking, can shorten it.

On generated pairs the numerical axes are the full frame in some order. Use the existing deletion of the numerically chosen pivot on a validation query. The parent prefetch already includes that smaller union when needed. It also always includes $`J(I)`$, the tag, phase and token tests. Determining genuine unions and their sizes is local processing of the request. Thus **54 fixed other rows** still suffice. Only the same $n$ union rows can acquire these new local errors. This is why writing all nonunion cells afresh would be inappropriate. Marking still requires actual tokens, which vanish on validation rows.

Follow one outside hit back through its unique state ancestry, skipping pairs of NOTs. All $n$ noncolour coordinates have been marked, one per accepted token at most. For each mark in this chain the accepting gate and the next $`r-1`$ required ORs before further acceptance or matching are distinct. A premature AND loses the pending marks. Neither an extra parent nor a branch from an earlier state merges two histories. Thus at least $`rn+2`$ physical gates occur, including a matching launch and the hitting gate. All carry the same frozen base. If two different outside prints shared even one of these charged gates, both would have to agree with its full base, impossible since the header and all records then agree. We choose just one history per distinct print, even if the same print has many hits.

It follows that the count off $`G\cup E`$ improves to $`\lfloor s/(rn+2)\rfloor`$. Replace just the corresponding term of (2) by this number. The old bound on eligible face hits still uses actual accepting marks. To hit any desired target insert $`r-1`$ extra token ORs after **each** of the $n$ chosen marking ORs in the original sequence. The common budget is now

```math
18m+3w+2+(r-1)n=o(N) \quad\text{when }r=o(w). \qquad (6)
```

The two-gate common hit and the guard rules are unchanged. Thus one can raise the price of unrelated outside errors by a growing factor without adding a new read or requiring a new type of guard.
