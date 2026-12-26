# How many matching links fit in one native input?

**NATIVE · [native obligation](../../../../../../OBLIGATIONS.md) · candidate.** At $`N=\binom v2`$ independent edges and threshold $`\lceil v/2\rceil`$, the ceiling is $`O_A(N/\log N)`$ for active minterms, at every fixed positive price exponent $A$ and accuracy exponent $`J\ge1`$, with componentwise forward gaps. The order is sharp under the audited degree-three matching premise. Overlap, random histories, repeated flags and changing coordinates between links cost no additional hypotheses.

Write $K$ for the number of yes/no pairs in the [alternating list](hall.md). A directed gap bounds the earlier minus later acceptance probability by $`\epsilon=N^{-J}`$ for **each** positive test of at most $`\lfloor N^A\rfloor`$ binary gates, with arbitrary depth, fan-out and redesign. An interior law is shared. Each component uses one full-cube positive projection on its two signs with every matching flag essential. Active slack is the number of present flags above the size of a perfect matching.

## Decision by hypothesis

| Hypothesis | Consequence |
|---|---|
| Componentwise gap, minterms or mean slack $`o(\log N)`$, $`A\gt0,\ J\ge1`$ | [Connected Hall tests, (5)](hall.md) imply the order ceiling. Native wire gaps alone suffice on the intervening links. A fixed positive fraction of components with that slack bound suffices if the rest retain the wire inequalities. |
| Componentwise gap at a sufficiently large fixed price, $`J\ge1`$ | [Shifted tests, (6)–(8)](slack.md) give the ceiling even if only a fixed fraction of active yes mass has at most $`C\log N`$ extra flags, for any fixed $C$. The price degree can be independent of $C$. [Local count profiles, (10)–(12)](profiles.md) cover additional cases with linear slack on either sign. |
| Arbitrary slack, $`0\lt A\lt1`$, any fixed $`J\gt0`$ | [One matching projection with long paths, (9)](series.md) permits **unbounded** length. The same pair repeats at gap exponentially small in $v$. Both signs have the same active weight. This uses the stated directed intervening gaps. |
| Only mixed native gaps, sufficiently high fixed price, $`J\ge1`$ | A [polynomial list of projections covering a fixed fraction of yes mass, (16)–(18)](menu.md) suffices with logarithmic recovered slack. No structure is needed on the no law. |
| Only mixed gaps, unlimited choice of projections | [At order fourteen times the original](mixing.md), **every** native list is representable by mixtures with active matching minterms. Absolute gate prices and all directed gaps are unchanged. This is equivalence to the unrestricted list question up to constant length factors and changes of polynomial degree. It gives no unconditional long high-price list. |
| $`0\lt J\lt1`$, even with minterms | Under the sparse lower bound, [a uniform cyclic mixture](limits.md) can pay for one reset and repeat forever. |

The first row uses a lower bound on the number of edges incident to a minimal deficient set. Passing all Hall tests through $r$ rows forces a negative subgraph with nonempty rows to have at least $`h+r-1`$ edges at side $h$. Grouping the connected tests pays for $`r=\Theta_A(\log N)`$. The second row instead permits unknown active counts above one per row. It uses positive support checks on subset choices and a recursion on colors of **excess** counts. In both arguments the native no-minus-yes increase in expected weight pays for a link, even when the active coordinates change completely. The [no-reset construction](limits.md#sharpness-with-minterms) attains the order with forward components of logarithmic size.

## Remaining high-price question

An escape at arbitrarily high polynomial prices with componentwise hardness and $`J\ge1`$ would require new matching hardness on two nearby weight layers. [The cell coupling, (13)–(15)](layers.md) forces almost all forward mass into costly cell pairs at distance $`o(\log N)`$ along a sequence beating the ceiling by a growing factor. This statement preserves the original native marginals. The replacement laws furnished separately by minimax do not automatically concatenate.

The assertion that **each** hard component must gain $`\Omega(\log N)`$ expected edges at some fixed polynomial price is equivalent to uniform polynomial positive circuits on logarithmic weight intervals for subcubic matching. The first missing implication for arbitrary slack at high prices is this band upper bound, or a global argument using the intervening links to bypass it. A single hard band would still need a mechanism for composing the pairs. The next distinct test is to separate the cost of two close layers after arbitrary polynomial subdivisions of both supports. The transport lemma specifies which support property would rule out a long list.

**Scope.** This limits a source of witnesses for native HALF-CLIQUE. It changes no integer NOT budget for that predicate or K3. [Verification and comparisons](verification.md) identify the external input to sharpness, the hand proofs, the finite checks and the exact Lean coverage. Priority and independent review remain open.
