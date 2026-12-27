# Granting writers and defeating even short proofs

Use the [unbounded profile](weights.md) and the [estimate on one timeline](layers.md). We adapt the [length stage](../logic-proof-accumulator/length.md) and [clock argument](../logic-proof-accumulator/jump.md) at `c6199e54a1d92f896cb050d51f967f54c1562ad3`. The oracle constructed here has new raw tables and grants **only** the stated positive requirement automatically.

## Grant for the two forward heads

Enumerate the clocked $Q$ descriptions effectively. Use the address region starting with one for flags. A flag gives the code $e$ and **the full custom proof** $z$, both length-framed, then canonical zero padding to a length $`\lambda(e,|z|)`$. Choose a computable polynomial for each code, strictly larger than the header, proof length, and every query length in production or determining truth of its filtered output, including failure cases. For example add two, the header length and the explicit work, arity, fallback and time bounds. No flags are needed for the common branches. Invalid addresses return zero.

At the stage filling a length, for every active description set each new flag to the actual truth bit of the filtered output on that proof. Set all other new flags to zero. With the raw tables given, this is well founded by strictly shorter dependencies. Old bits never change.

One unrestricted target has the common complete and empty branches. Its custom frames give the description, proof, flag and unary fuel. Require the exact address of **that description on that proof**, require a one reply, and simulate the real host with all charges on the same input. Release the actual filtered text only on completion. Parsing, address verification, simulation, calls and output are fuel limited with fixed polynomial overhead, returning $`\tau`$ on any failure. Thus it is polynomial on arbitrary frames. Positive bits certify even a release attempted with an unsound description. The common branch gives surjectivity.

## A stage for each clock and each length bound

Fix a standard enumeration of arbitrary deterministic oracle transducers $`V_i`$ including partial ones. Stage $n$, starting at one, handles the next triple of index $i$ and positive integers $k,d$. Truncate the proposed target on input $z$ after $`(|z|+2)^d`$ steps, permitting a halt on that step and using $`\tau`$ on timeout, discarding every prefix. Denote this clocked output by $V$. Use **the same** source $`D_i`$ from [the direct construction](weights.md#direct-sweeping-source) for every triple at $i$.

Activate the first $n$ descriptions of $Q$ except those permanently eliminated. Start with a finite prefix (the empty oracle word has answer zero). For the new full source length $`N=m+1`$ set the target proof bound to $`M=(N+2)^k`$. Fix $D$ per triple so that $`p=2^{Da}`$ covers the full verification of **any one** target proof of length at most $M$ including its queries, as well as $M$, the source length and all current raw addresses at large scales. This is possible for fixed $i,k,d$ since $`m+2\le 2^a`$.

Choose $m$ sufficiently large on the divergent sequence, with $a$ larger than the previous cutoff. Give freedom to the two raw tables at exactly this $i,m$. They are wholly above the old cutoff and within $p$. Fix all other new raw entries through $p$ to zero. For each proposed completion fill all new flags through $p$ in increasing length as above. Consider the active flags in this new range.

**Isolation.** Their underlying tests use full proof lengths at most $p$. Every production or atom query has length at most $`C_n a^2`$, since the active set is finite. A query to another new flag of that size therefore depends only on oracle words of lengths $`O_n((\log(a+2))^2)`$, strictly below $`8a^2`$ eventually. By length descent all those replies are independent of the current tables. Old flags and inactive replies are fixed. Thus the only varying probes inside these tests are individual raw bits. Eligibility depends just on code and full length by the padding and cutoffs.

### First try to eliminate a positive description

Search all safe pairs of raw tables for an active new flag testing a false output. If found, commit that completion through $p$ and eliminate the description. Its actual false output is permanent by length descent. Safety protects $`D_i`$ at this scale. Retry the **same triple** at a fresh length. At most $n$ eliminations occur during this stage.

### If there is no elimination

Every eligible flag test is true on every safe pair. For each key vector $x$, complete through $p$ with $`G_x`$ and empty $R$. Call this oracle prefix $`O_x`$. By finite exhaustive search test whether

```math
 \exists z,\quad |z|\le M,\qquad V^{O_x}(z)=F_x . \qquad (1)
```

Include all encodings and both common branches. If (1) fails for even one $x$, keep its entire prefix. Every execution involved in (1) stays within the prefix. Hence there will be no short proof for the clocked function on the final oracle at this source proof.

Otherwise choose one such $`z(x)`$ for **each** $x$, before drawing the vertex values $y$. Draw $x$ uniformly and consider just the verification transcript on $`z(x)`$ in $`O_x`$. Change $R$ to $`R_{x,y}`$ with uniform independent $y$, recomputing the new flags through $p$. We need preserve just this transcript.

1. By [the estimate](layers.md#the-estimate-needed-by-the-oracle) the bad fraction of $x$ is below $`2^{-u}`$. For every other $x$, every active new flag in the **old** transcript concerns one particular eligible proof. The probability of its becoming false together with production avoiding the new triples is below $`2^{-u}`$ for each such flag.
2. Each direct raw probe and each raw probe of any of those old productions hits a new triple with probability at most $`2^{-8u}`$ given $x$. Even one specified vertex costs that much. There are at most $p$ direct calls, and at most $p$ relevant productions of length at most $`T=2^{O_n(a)}`$ per production. Other probes in production are fixed by isolation. A flag's evaluation calls are accounted for by the first estimate.

Taking the union over this already chosen transcript gives a failure probability at most

```math
 (1+p)2^{-u}+p(1+T)2^{-8u}\lt 1 .
```

There is no conditioning on the absence of earlier hits. With some $x,y$ the whole verification is unchanged, by induction on its adaptive calls. Commit this planted prefix. The clocked target outputs $`F_x`$ on the same proof, now false. Since $`F_x\ne\tau`$ this is a genuine halt, **even if the proposed clock was far too small on other inputs**. That halt and the falsifying assignment are permanent. No bound was imposed on how $`z(x)`$ was found, what it encodes, or how it authenticates the printed bits. Preserving the transcript of the exhaustive search would have been unjustified.

All choices can use the first finite success. For example try increasing fresh lengths passing the format and cutoff tests, perform the finite elimination and proof searches and, if needed, search all plantings for a saved transcript. Skip the length without committing any bits if all three searches fail. The estimates show eventual success, without needing a modulus of divergence or guessing which isolated lengths will work. Each stage terminates and the cutoffs grow without bound. This defines a recursive oracle.

## Final quantifiers and stronger uniformity

A globally sound $Q$ producer is never eliminated. From its introduction every new flag for that code is exact. The writer copies common proofs and supplies the flag and measured fuel on all large custom inputs. On earlier lengths the common padded proof of the actual output works.

In fact the cutoff **before** introducing a description is computable from its enumeration index. Run the finite recursive construction up to that point, a constant computation per code. For full lengths no larger than this cutoff, simulate the producer and use the complete branch, padding for a full truth table with one bit per distinct variable. A computable bound follows from the fixed clock at that finite cutoff. At larger lengths construct the flag and use the indicated frame, even for other descriptions (or give the empty proof for a missing flag). A sufficient polynomial budget is computable from the code by the explicit host and address calculations. The construction time through the finite cutoff is itself computably bounded by measuring it. This gives a single algorithm, polynomial per code with a computable bound. Only global soundness is promised for its correctness. In particular $`P^O(Q)`$ holds with the required original quantifiers.

Now suppose the unclocked $`V_i`$ is a sound polynomial-time target on the final oracle. No trial for **any** triple at index $i$ can have committed a planted completion. Every elimination or missing-proof completion there was safe. Raw entries at unused lengths are zero, and other indices have disjoint words. Thus $`D_i`$ is globally sound, including all malformed inputs and the common branches. Choose $d$ large enough for $`V_i`$ on the final oracle. For each $k$ the stage $`(i,k,d)`$ ended with failure of (1) at some actual full source proof. That failure persists and the truncation now agrees with the real target. Every polynomial length bound is dominated by one of the tested powers. Hence this **one** sound $`D_i`$ defeats every such bound for $`V_i`$.

The map from $i$ to a code of $`D_i`$ is recursive without access to the oracle and uses no runtime annotation of $`V_i`$. Thus for the oracle tautology language we have a recursive jump (in the sense of [Egidy, ICALP 2026, p. 7](https://drops.dagstuhl.de/storage/00lipics/lipics-vol374-icalp2026/LIPIcs.ICALP.2026.88/LIPIcs.ICALP.2026.88.pdf#page=7)) into the indicated sweeping class. No jump with range in $Q$ is possible there by the positive side. Neither claim concerns existence of a strict improvement also simulating the input. The length conclusion implies writer failure since writing costs time.
