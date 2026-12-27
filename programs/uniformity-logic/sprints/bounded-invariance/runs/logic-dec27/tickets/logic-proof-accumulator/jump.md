# Where can a recursive jump take its values?

Use the [definition of a recursive jump operator in Egidy, ICALP 2026, p. 7](https://drops.dagstuhl.de/storage/00lipics/lipics-vol374-icalp2026/LIPIcs.ICALP.2026.88/LIPIcs.ICALP.2026.88.pdf#page=7). Use the charged oracle language of [the diagonal](diagonal.md#models). In particular this is a claim about the specified oracle tautologies. The input code is for an ordinary oracle transducer, with **no clock annotation**. The promise is that the transducer itself, with the final oracle, runs in polynomial time and maps onto this language. The jump returns a code of a proof system for the same language that the input system does not simulate even in polynomial **length**. No strict ordering in the opposite direction is part of this definition.

**Candidate corollary.** In the [two length counterexamples](length.md) at `8afcbb115855dab4daa8678fee28397bc517bc17` one can choose the oracles so the following additional conclusions hold.

| Positive writer requirement | Range allowed for the recursive jump | Range impossible for any jump |
|---|---|---|
| $`P^X(B_0)`$ | $`A_1`$ | $`B_0`$ |
| $`P^Z(A_{\rm fin})`$ | $`B_{\ast}`$ | $`A_{\rm fin}`$ |

The possible ranges can even be restricted to $`D_1`$ and $D$ of [the joint budget test](threshold.md) at unbounded $M$, choosing the oracles for those caps. The recursion does not query the oracle. It need not recognize valid systems.

## Why a clock need not be supplied

Fix an effective enumeration of all deterministic oracle transducers $`F_i`$, including partial ones. Use the same single source $`D_i`$ for index $i$ regardless of any clock. In the finite stages use all triples $`(i,k,d)`$ of index and positive integer exponents. Use the proof bound $`(n+2)^k`$ on full source length $n$. On any proposed target proof $z$ run $`F_i`$ for at most $`(|z|+2)^d`$ steps. Use $`\tau`$ on timeout, discarding even a complete-looking prefix. Include a halt on the final step. Use this clocked function in the [search and verification argument](length.md#after-the-elimination-test). Its budget constant can depend on all three entries. Its index in the raw table and source remains just $i$.

An elimination only commits tables with no joint witness. In a planted case the clocked function returned the actual source text and this text is false on the planted completion. It cannot be $`\tau`$. Thus it was an **actual halt** of $`F_i`$, even if $d$ was far too small on other inputs. That halt and the failure of the formula survive in the final oracle. In particular no triple at a sound input index can use the planted case. This works through all retries and clock guesses, so the entire $`D_i`$ is globally sound at a promised index.

Choose any $d$ bounding that promised transducer on all words in the **final** oracle. For each $k$ the completed stage of the triple therefore kept an unmarked prefix with no short proof under that clock. Its absence is permanent for the clocked function, since it covers all runs of that clock up to the proposed proof bound. On the final oracle this clocked function agrees everywhere with the unclocked one. Thus every polynomial length bound fails for the same pair $`F_i,D_i`$. We did not need to know a correct $d$ when generating $`D_i`$ or to assume that it works on provisional oracles.

Return the code that implements the host, custom path and decoder of $`D_i`$ with $i$ hardwired and the common complete and empty branches. This transformation is total recursive by construction. It encodes no choices of hidden tables, no stage successes and no clock found by search. In the other direction the single unrestricted system supplied by the positive requirement has polynomial simulation even by writing for **all** systems in the forbidden range. On its own code no proposed jump into that range could return a defeating system.

[Egidy, Corollary 33](https://drops.dagstuhl.de/storage/00lipics/lipics-vol374-icalp2026/LIPIcs.ICALP.2026.88/LIPIcs.ICALP.2026.88.pdf) constructs a different oracle excluding recursive jumps while excluding optimal systems. Here the additional restriction is **which competitors the jump can output** in the presence of actual translation for a smaller family. There is no inference of a recursive jump merely from nonoptimality, and no ordinary jump or hierarchy conclusion.
