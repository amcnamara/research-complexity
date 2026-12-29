# Charging every choice of selected records

In [the signed correction](correction.md), the circuit gets $t$ records, a bit per record specifying membership in $J$, and a prescribed dummy. Each payload has $p+1$ bits. It has to put every selected payload once in $b$ slots and fill all other slots with dummies when $`|J|\le r`$. Even equal payloads from different positions have to count separately. Order within the $b$ slots has no effect on the product. We require one setting of all work wires. Summing freely over possible routings could change the tensor entry, even to zero.

## Elementary construction at one percent

Use $`t=8\lceil m/10\rceil`$, $b=7t/8$, $`r=\lfloor m/100\rfloor`$, so $`80r\le t`$. The following fixed circuit costs $`O(t(p+\log(t+1)))`$ binary gates, including the controls and the payload. It needs no uniformity. Its sole use is as a consequence of a putative small projection in a nonuniform lower bound.

Choose 17 slots per record independently and uniformly with replacement. With positive probability **every** set of $s$ records with $`1\le s\le t/80`$ touches more than $9s$ distinct slots. For a given $s$, a union bound over the records and a covering set of $9s$ slots gives failure probability at most

```math
 \binom{t}{s}\binom{b}{9s}\left(\frac{9s}{b}\right)^{17s}
 \le \left[3^{10}\frac{t}{s}\left(\frac{9s}{b}\right)^8\right]^s
 \le \left[3^{10}\,80\left(\frac{9}{70}\right)^8\right]^s.
```

Here $`\binom{n}{k}\le(3n/k)^k`$ and the middle base grows as $`(s/t)^7`$. The last base is strictly below $1/2$, so summing over $s$ gives less than one. Fix any successful incidence list once for the whole topology. The record choices are now hardwired. No random bits enter a tensor evaluation.

Start with the selected records live. With $s$ live records there are $17s$ live incidences, counting parallel incidences separately. If $u$ slots are touched and $v$ have exactly one live incidence, then $`17s\ge2u-v`$. Thus for $`s\gt 0`$, $`v\gt s`$. Each record touching a singleton chooses its first such incidence in its fixed list and retires. This removes at least $v/17$ records together. Two chosen slots cannot coincide within a round. An earlier choice cannot be incident to any later live record because that record was live at the earlier choice.

Each round leaves at most $16/17$ of the records live, so $`12\lceil\log_2(t+1)\rceil`$ rounds suffice. Slot counts capped at two and the singleton signals sent back along incidences take $O(t)$ gates per round. This includes copies to every incidence even for slots of large degree. Computing first choices among 17 flags, retaining chosen-edge flags and updating liveness also costs $O(t)$ gates per round. Run the prescribed number of rounds even if no records remain.

Only **after** computing these flags, send the payload bits along the 17 incidences, gated by the final choice flags. For each slot take the OR per bit, using the dummy when there is no choice. The total is $O(t(p+1))$ for data and padding, since there are $17t$ incidences. This avoids paying for a payload in every round. The same Boolean circuit has well-defined outputs on oversize selections, which the separate count pin rejects. Every surviving selector vector has exactly one extension, regardless of alternative matchings.

[Peel.lean](Peel.lean) checks the numerical probability comparison, the singleton counting inequality, the contraction given the charge of at most 17 singletons per retiring record, the number of rounds, and the batch rounding used here and in the projection. The union bound, the charge to retiring records, and the circuit implementation are hand arguments.

## Exact capacity for any error budget

For $`0\le r\lt t`$ one can instead take $b=r$ at the same circuit cost. For $r=0$ the count pin suffices. For positive $r$ use Holmgren and Rothblum, *Linear-Size Boolean Circuits for Multiselection*, CCC 2024, [Definitions 13–15](https://drops.dagstuhl.de/storage/00lipics/lipics-vol300-ccc2024/LIPIcs.CCC.2024.11/LIPIcs.CCC.2024.11.pdf#page=9) and [Corollary 19](https://drops.dagstuhl.de/storage/00lipics/lipics-vol300-ccc2024/LIPIcs.CCC.2024.11/LIPIcs.CCC.2024.11.pdf#page=10).

Use their bounded-degree acyclic network on $t$ inputs and $t$ outputs with $O(t)$ edges. For $`1\le |J|\le r`$ give its deterministic routing circuit the indicator of $J$ and that of the first $`|J|`$ outputs. A count and $t$ comparisons suffice to make the second indicator. For zero or oversize selections feed a fixed pair of singleton sets and mask all outputs to the dummy. The route circuit costs $`O(t\log(t+1))`$ and selects a set of vertex-disjoint paths joining the two sets. It makes one choice as a function of the indicators. There is no requested pairing.

In topological order, propagate each payload along the indicated edges, giving zero on unused edges. At receivers select the incoming value or the dummy according to the output indicator. Use only the first $r$ slots. This takes $O(t(p+1))$ binary gates including all copies. Every selected input is delivered exactly once. All choices, unused wires and payload copies are determined by the inputs. The equality trees converting either construction to trivalent tensors preserve this property.
