# A common test of signed decisions

Use [the two sets of auxiliary tasks and all its conventions](banks.md). A **screen** is an output of a raw circuit. A positive certificate $A$ must vanish on $V$, a negative exclusion test $B$ must equal one on $U$. It suffices for these guarantees to hold inside $`Z^\dagger`$, even after [the joint tests](price.md). There is no requirement that the outputs be monotone or arise from a particular list procedure. They can use the whole word to select and join probes, recompute their inputs, share graphs and use arbitrary NOT gates. Their relevant price here is the number of **actual changes of record** on specified comparisons.

## Common selection theorem

Fix $`0\lt\tau\lt 1/8`$. Take $`m=\Theta(P/\ell)`$ in both sets of [the mixed construction](banks.md), then $`s=\Theta(P/\ell)`$ small enough for at most $`\tau m\ell`$ data permissions, possible since each task uses $`O(\ell)`$ bits. Fix at most $`2^{\tau m\ell}`$ screens, each computed with at most $`P^8`$ physical gates. This catalogue is an adversarial quantifier. To implement several outputs at once one must pay for their physical union. Fix any topological order of the NOTs for each. One choice of all auxiliary rows and columns satisfies the following simultaneously, for **every** data word $X$ and every screen in the catalogue.

For the actual NOT **input** record $p$ in this order, write $`r_A(X,b)`$ for the number of strict decreases along $`x_{0b},\ldots,x_{mb}`$ for $A$. Similarly $`r_B(X,a)`$ counts strict increases along $`x_{a0},\ldots,x_{am}`$ for $B$. The record is read as a binary integer, first bit most significant. With $`e=\lfloor\tau m\rfloor`$ we have

```math
 \begin{aligned}
 \#\{1\le a\le m:A(x_{ab}(X))=1\}&\le r_A(X,b)+e,\\[0pt]
 \#\{1\le b\le m:B(x_{ab}(X))=0\}&\le r_B(X,a)+e .
 \end{aligned}                                                   \qquad (5)
```

The first bound includes $`b=0`$, the second $`a=0`$. More precisely at most $e$ counted answers on each line lack a strict change at that step. This is a simultaneous assertion even if the data word and the other index are chosen after seeing **all** selected probes. No assumption on prefix scores is used.

## Proof

**Hard laws.** On each task there is a law on its coherent rows for which any positive circuit of size at most $`P^8`$ rejecting its columns accepts at most $`P^{-4}`$ mass. There is also a law on its columns for which any such positive circuit accepting its rows rejects at most $`P^{-4}`$ mass. Here positive circuit means built of binary AND and OR alone. For the first statement, if no uniform law on a nonempty subset worked, repeatedly remove more than that fraction of the remaining rows by one such circuit. There are at most $`2^P`$ rows, so $`(P+1)P^4`$ steps suffice by exponential decay. OR these circuits, costing at most $`(P+1)P^4(P^8+1)\lt P^{14}`$ eventually, contradicting [the task bound](banks.md#geometry). For columns remove rejected words and AND the resulting circuits. Count distinct permission words, again at most $`2^P`$. This uses the [earlier covering argument](../l3-reused-piece/survival.md#one-law-for-every-future-top) at `76ad33747adeacf1fd7170bf5d693929a1aee94f` in both directions. No regularity, symmetry or independent bits within a column are assumed.

**Guard.** On comparable inputs the actual record is nondecreasing, since at the first differing bit the upstream NOT outputs are identical. For a threshold record $t$, fix NOT outputs to the complements of its bits. Starting at the resulting positive output, process NOTs backwards, AND with that cut producer for $`t_i=1`$, OR for $`t_i=0`$. Call the result $`H_t`$. At the first mismatch the corresponding gate sets the correct comparison, overriding everything later. Thus

```math
 H_t(z)=[p(z)\gt t]\lor([p(z)=t]\land \text{output}(z)).
```

Use one copy of each original binary gate and at most one extra gate per NOT, even for shared producers. Other task bits fixed at constants and the raw wire substitution cost nothing. This is the [shared guard](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing). The proof builds only the single guard for a given comparison. It never feeds a guessed record to an alleged raw decision.

**One step, conditioning on the past.** Draw the rows and columns independently from their respective hard laws. For fixed $`X,b,A`$, reveal all parallel choices first. Expose the series rows successively. Just before drawing $`w_a`$, use the guard at the preceding record, with the current series task at top. Every column substituted there makes the word negative by (4), even for arbitrary data. Its record is at most that threshold. Hence the guard rejects every column. If $`A=1`$ at the new row without a strict drop, the guard accepts this row. Conditional probability is at most $`P^{-4}`$.

For fixed $`X,a,B`$, reverse the order of exposure. Just before $`y_b`$, use the guard at the preceding record with that parallel task at bottom. Every row substituted there makes the word positive. Its record is at least that threshold, so the guard accepts every row. If $`B=0`$ at the new column without a strict increase, the guard rejects that column. Again conditional probability is at most $`P^{-4}`$. These two analyses concern the **same product law**. Neither presumes that events across lines are independent.

**All words on all lines.** For any $`e+1`$ specified positions the conditional bound gives probability at most $`P^{-4(e+1)}`$ by successive conditioning. Union bound over the positions, screens, data words and other index costs at most

```math
 2(m+1)\,2^{2\tau m\ell}\,2^m\,P^{-4(e+1)}=o(1).
```

This proves (5). The auxiliary assignments, exteriors, threshold records and hard laws are analytical choices. There are no new input bits.

## When one entire product survives

Suppose $A$ is nondecreasing in the series permissions at fixed data and parallel permissions, and $B$ is nondecreasing in the parallel permissions at fixed data and series permissions. It suffices to have the corresponding order on these comparison lines. These are conditions on the **output**, even if it has a signed implementation. If on the respective lines ending at $`x_{mm}`$ we have

```math
 r_A(X,m)+e\lt m,\qquad r_B(X,m)+e\lt m                  \qquad (6)
```

for every $X$, then **the whole data product at that one corner** survives all such screens. Indeed a one from $A$ there would force all $m$ ones on its series line. A zero from $B$ would force all $m$ zeros on its parallel line. Both violate (5). Different screens can use entirely different computations. They may be arbitrary signed functions of $X$. Globally monotone tests preserve their answers also on downward changes of the missed positives for $A$ and upward changes of the passed negatives for $B$, wherever those promises persist. For unrestricted additions the separate [joint-list witnesses](joint.md#extra-permissions-and-scope) remain available as stated there.

In particular (6) holds for **every positive circuit** at the cap, with no separator, rank or overlap restriction on the checks it computes. It holds also with arbitrary signed preprocessing outside the respective task set and a positive continuation there. In the latter case the only NOTs vary on exterior coordinates, constant on that line. In general $`r\le 2^k-1`$ for $k$ real NOTs in the corresponding circuit. Thus all the stated monotone-output screens with $`2^k\le(1-\tau)m`$ satisfy (6) even if every producer reads every task. For larger $k$ the condition requires an actual bound on changes. An arbitrary signed output need not inherit its answer from the end of a line. The [count for such outputs](dense.md) uses all the interior points.

The theorem is quantified over **each preselected catalogue** of the stated size. It does not give one common corner for all possible polynomial circuits. If the placement and auxiliary failures are supplied in advance one can hardwire a positive test for the absence of that particular negative downset. Conversely a test that can decide just by recognizing one special layout need not work on all the comparison words (4).
