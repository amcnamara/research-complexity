# Erasing the actual signed history on all the pair layouts

The [fixed grid](slots.md) answers the more constrained test with **only two count tables**. Now allow the decoder to read different positive bits separately and make an arbitrary signed decision. Even for products of arbitrary lengths with freely moving partners, a direct replacement preserves a supplied full decision with one copy of its circuit. We give two prices. Both freeze the entire actual NOT-input word over the union of all positive and negative supports. Neither freezes the final answer.

Use the [same syntax flags](../l3-moving-groups/redesign.md#checking-the-two-installations) $`L_0,U_0`$ from unmarked bits, with $`U_0\le L_0`$, and a positive $F$ on all permissions on the indicated band. For either version, let $C$ be **any** full raw decision of size $s$ with $k$ NOTs. Define

```math
              H=L_0\land\neg U_0,\qquad D=\neg H.
```

Compute the circuit $C$ just once with **every physical raw input** replaced by $`D\land x_i`$, including taps leading directly to a NOT or to the output. Charge the new gates and preserve all internal sharing and returns. Output

```math
                 (D\land C(Dx))\lor(H\land F).                      \qquad (8)
```

For $H=0$ the exact original decision survives. For $H=1$ the unmarked syntax was validated at the correct weight, so $F$ decides every promised mark pattern. These are both full closures, regardless of behavior in the gap. On the entire band all gates of the old copy, even the ones feeding the first and last NOTs, are constant. The two extra NOTs have fixed inputs there too. Thus **any** history extracted just from the actual signed word, even with the output appended on a fixed sign, has a single value. Selections of active slots and layouts after the circuit, including simultaneous choices for many prefixes and both polarities, cannot force different NOT words there. This uses $`s+O(P^4)`$ gates and $k+2$ NOTs. It does not assert small communication of $F$.

## Keeping the positive observations local as well

In this variant consider the input to the final decoder. It may use the masked output of $C$, the two outer flags and the separate observations specified here. For the cuts of the outer flags put all unmarked data on one side. In the cut for the masked $C$ put its entire internal computation on that side and mask remote inputs remotely, sending out $D$ and receiving back the masked values. The entire actual record is constant when $H=1$. This includes the inputs to all old NOTs even if additionally tapped on that side. There is no bypass to the decoder with unmasked remote bits.

Replace the $F$ in (8) as follows. Use the legal product lists of total incidence $O(P)$, with **no** distance, sparseness or arity condition. The list and pair locations are obtained from the unmarked simulation. Take the six unions of two out of four classes and the lower and upper checks $`L_j,U_j`$ from [the flag calculation](slots.md#leaving-both-full-closures-intact). Give as positive observations these twelve bits and the twelve masked copies $`L_j\lor F,U_j\land F`$, masking inputs and outputs as there. The decoder forms

```math
 l_*=\bigwedge_j L_j,\quad w_*=\bigvee_j U_j,\quad
 A=\bigwedge_j(L_j\lor F)=l_*\lor F,\quad
 B=\bigvee_j(U_j\land F)=w_*\land F .
```

We also need a positive computation $J$ from local observations agreeing with $F$ on legal settings. Split products at $`\lfloor\ell/8\rfloor`$ as before.

1. Send both rails of each [short masked evaluation](slots.md#a-fixed-family-of-eligible-slots). On legal settings both rails are positive computations using only retained whole pairs, unmarked data and constants. The unretained labels on the synthetic evaluation have known opposite constants. The decoder forms the parity, with its opposite, by AND and OR on each pair of rails.
2. For each long product assign each factor to the first union containing **both** of its sites. In each union send the conjunction of the assigned true rails and the disjunction of their opposite rails. Empty products of assigned factors give one and zero respectively. Pad missing long terms by fixing one partial false and its opposite true. Again every observation is positive and local. The assignment does not depend on labels. Restore each term and its opposite by AND and OR over the six answers and fold these into the total parity by positive gates. This gives $J$, including the unmarked flip.

The decoder needs $`O(P/\ell)`$ separate positive bits, with one common list of wires for all histories. It does **not** receive the original paired correction outputs. Use in place of $F$ in (8)

```math
          B\ \lor\ \big(A\land
            (\neg l_*\lor(J\land\neg w_*))\big).                      \qquad (9)
```

If $`l_*=0`$, then $A=F$ and $`B\le F`$, so (9) is $F$. If $`l_*=1,w_*=1`$, only $B=F$ contributes. Otherwise the setting is legal and (9) is $J$. Thus all illegal patterns are covered, including simultaneous missing and double permissions and any enabled unused position. The two new NOTs read constants on the **legal** supports. At those inputs every observation has its own cut, balanced up to rounding or with any smaller fixed fraction for the masked copies. Each has one possible crossing record on the whole union, counting both directions. This includes actual returns from the remote masking gates. Therefore even the joint tuple of these records and the actual signed word is constant on the union.

The $`O(P^4)`$ gate allowance beyond $s$ still suffices with explicit term and label lists as in the physical syntax. To detail the bound, share unmarked term incidence, orientation, endpoint and assignment indicators with both polarities across all cuts. The $O(P)$ literal occurrences can each have one of $O(P)$ product indices and $`O(P^2)`$ ordered site pairs. One-hot decoding or following the physical list already costs at most the stated fourth power. If starting with an incidence tensor rather than an occurrence list, number the occurrences by prefix counts and retain its linear-sized list. In the physical application the traversal already supplies one slot per switch, with unmarked flags for unused slots. With endpoint flags per occurrence, lookup in a given mask costs $`O(P^2)`$ per occurrence. Omit all terms of the multiplexer with unavailable endpoints, using the forced value for a pair the mask does not retain. Route selected values and their opposites to the designated terms by unmarked membership tests. At $`O(P^3)`$ gates per mask the $`O(P^{1/4})`$ short masks fit. The six long lists cost $`O(P^3)`$, the checks and masked copies $`O(P^4)`$. For a more general syntax charge the actual preprocessing cost to supply these occurrence lists. The total in the physical experiment is $`s+O(P^4)`$ gates, at most $k+4$ NOTs, and the same constant records on every legal layout. The fixed exponents do not depend on a target saving.

## What remains visible

The final positive combination can depend on all the outputs. The partial values themselves can reveal which terms are true. A common cut across the **whole** circuit is a different observation. The [generalized inner product law](../l3-moving-groups/records.md#physical-observation) still forces linear incoming information at a balanced final cut, counting the actual traffic. Likewise on a fixed signed word the [actual comparison](../l3-moving-groups/conflicts.md#the-actual-signed-source) for its true index contains the final bit. It need not have a small record. The constant joint tuple statement uses the **specified different cone cuts** before the decoder, and the true NOT-input word. It gives no bound on the record of an arbitrary downstream AND gate.

There is a simple illustration of the separation on the original switches. Keep two products live with all but one factor in each true. Starting with both remaining labels zero, switch them to one in turn. The parities of the two contributions sum to zero, one, zero modulo two along these three inputs. In (9) every signed word is identical. In [the new grid](slots.md) each mixed group still misses a fixed set on every layout. Repeating this with any number of products and any order does not control the joint positive outputs. A lower charge from alternations of a prescribed correction, of a prescribed matching or of prescribed addresses in its history fails first at the supposition that the decoder must reveal them.

For a residual-only source both constructions by themselves give residual correctness. For a full answer from a residual source use a priced fusion as in [the accounting](decision.md), or start with a full decision. Equation (8) alone cannot manufacture the missing off-band answers from a residual source.
