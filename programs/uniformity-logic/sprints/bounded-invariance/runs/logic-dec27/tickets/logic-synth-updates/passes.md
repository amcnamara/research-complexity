# Several readings of a nondeterministic summary

The [single summary argument](transfer.md#an-ordinary-positive-result-with-a-cubic-word) keeps the answer on the actual supplied input. A different ordinary transfer works for a nondeterministic scan with **arbitrarily many possible outputs**. It uses the distinction between a clean horizon and an individual good word at a mixed horizon. All constructions below are uniform on explicitly given families of tests.

## First allow an output set

Use the independent bits $z$ at scale $t$ and their final row $R(z)$ from [the cyclic test](pages.md). Let a nondeterministic polynomial-time scan of $z$ in order with squared-logarithmic work produce a set $`H_t(z)`$ of possible completed outputs. Failed branches give no output. Suppose the error predicate of the tester is

```math
 \mathrm{bad}_t(z)\iff\exists h\in H_t(z)\quad V(t,R(z),h).
```

Here $V$ denotes existence of a legal accepting path, in polynomial time with squared-logarithmic work. Use explicit effective clocks, including all endmarker operations and final moves. All charges are per fixed description.

If every completed $h$ has $`O(L(t)^3)`$ bits and the test can reread $h$ arbitrarily, $`J_3`$ suffices for joint absence. Give the raw error machine $`(t,R,h)`$, verify feasibility of **this** pair by a guessed scan and then run $V$. Every global error is represented, and every successful raw witness represents an error. Use [the same increasing timer and canonical fields](transfer.md#comparisons).

For pointwise absence $`A_3`$ suffices if the unrestricted encoder can list in deterministic polynomial time a polynomial-size **superset** of $`H_t(z)`$ in the allowed size range. Query all listed pairs with the actual $R$. Accept if every answer certifies absence. Use a separate exhaustive branch for the particular input. A bad input has a listed feasible witness, so neither branch can accept. At a clean horizon every query has a short accepting run. Their concatenation is polynomial per description, even without a procedure computing that polynomial. At a mixed horizon an extraneous feasible value may block this shortcut. The exhaustive branch guarantees correctness. A precise list needs no such escape. Knowing just a cardinality upper bound supplies no listing algorithm.

## Now remove the list and the cubic output bound

The following hypothesis on $V$ suffices. It can scan its one output $h$ from left to right in $`r(t)\ge1`$ successive passes, with unrestricted rereads of $R$ during each pass. Require polynomial total time and **squared-logarithmic aggregate space** as specified below. In particular a fixed number of passes using squared-logarithmic space each suffices. Completion of $h$ may have any polynomial length.

More precisely, a path has boundary descriptions $`c_0,\ldots,c_r`$, initially the prescribed start and finally an accepting boundary. In pass $i$ a uniform forward machine takes $`c_{i-1}`$ to $`c_i`$ on the full marked word $h$. It may use $t$, $R$, the pass index and the length of $h$. It may save a halt through the suffix. Include in the boundaries all persistent information such as time, head positions, visited extents, and any pending oracle words if using charged access. Require that the boundaries, one live configuration for **each** pass, clocks and indexing together fit $`O(L(t)^2)`$ cells over a fixed alphabet. Use a uniform polynomial-time layout in this space. The formulation permits narrower passes in larger numbers. All pass costs and the scan of $z$ count.

**Grouped test.** Use just $`(t,R)`$ on the immutable word. Guess the length of $h$ and every boundary in advance. Guess $z$ once in order, checking each last owner against $R$, and run one nondeterministic scan producing $h$. For every exposed output bit feed that **same bit** to each pass simulation, initialized at its guessed starting boundary. Advance each through its local stays, including arbitrary reads of $R$, before forgetting the bit. Do this also for the markers. Require completion of the scan, the correct length and every endpoint check, including final acceptance. A failed scan cannot certify anything.

Given a real error, the true boundaries and one real scan make this computation accept. Conversely matching the endpoints concatenates all the simulated passes on **one** realized output. It gives an error on a genuine log ending at $R$. Local schedules can be interleaved this way because the interfaces carry all the persistent state. The simulations use the aggregate space above plus the space for a single scan and logarithmic counters. Repositioning the raw head for each virtual read costs polynomial time. Hence the same timer applies. In particular the number of possible outputs need not be bounded by a polynomial, and there is no need to store even one complete output.

Joint absence follows from $`J_3`$ by the exact existential projection onto $`(t,R)`$. For $`A_3`$ query the group of the actual terminal row and use the exhaustive branch as above. A group containing just one bad log can hide a good one. This loses no speed required at clean bounds. The argument also works for deterministic versions by dovetailing. In both sections the [proof release rules](transfer.md#proof-length-writers-and-exact-outputs) still require a genuine link and the original proof. A false semantic promise could compromise global soundness.

Terminal-row tests occur already with empty summary and one pass. Thus for the family with this interface, including those tests, the respective criteria are **equivalent** to $`A_3`$ and $`J_3`$ by the [terminal-row embedding](transfer.md#an-ordinary-positive-result-with-a-cubic-word). Applying the simulation to arbitrary forward testers would require a new restriction on their dependence on repeated observations. With the [first common oracle](oracles.md) no effective reduction of all those testers to these interfaces preserving the stated charges and answers can exist.

## Adverse test

[parallel.py](parallel.py) fixes a terminal zero overwriting one initial bit. The scan emits the initial bit and one arbitrary bit. It ranges over all ordered pairs of two-state binary transition tables for two passes, including nondeterministic and missing transitions. All 262,144 comparisons of the simultaneous boundary check with direct sequential evaluation agree. There are 24,386 mixed groups. Guessing separate outputs in the two passes makes 8,502 clean groups look erroneous. In 4,992 cases the error is possible even when those guesses use the same initial bit. An unchanged boundary alone cannot certify consistency.
