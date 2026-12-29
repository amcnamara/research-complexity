# A selector tolerating either error at any one protected digit

**Candidate · matching upper bound for separate interventions.** Choose $`D=1+\lfloor P/g\rfloor`$, $`m=\lceil\log_2 D\rceil+1`$, and any positive integer $r$ with $`2r+4\le m`$. Put

```math
          h=\lceil\log_2 r\rceil+8,\qquad k=m+h .
```

Work at sufficiently large orders, so $h\le m$ uniformly. One selector has $r$ earlier sources and $r$ later targets. **Each of the $r^2$ direct dependencies changes the targeted digit on promised inputs in both trials. Both constants always preserve the full decision when tried individually.** Even an arbitrary change of one targeted digit at all downstream uses of its complemented value is tolerated. No fault indicator is given. The upper construction uses no lifting premises.

## Choose an ordered list

Use positions starting at one. Reserve the first four positions, use the next $r$ as sources and the next $r$ as targets. A payload is an $m$-bit word $a$. Its honest word $b$ appends a copy of its first $h$ bits. For every target $j$ require that

```math
                b_{j+1},\ldots,b_{j+h-1}
                \quad\text{contain both signs}.                 \qquad (7)
```

These are distinct payload positions read cyclically. Under uniform payloads a specified test fails with probability $`2^{2-h}`$. The total failure fraction is at most $1/64$. Even within any prescribed four-bit prefix, at most a quarter fail by conditioning. This is only a counting argument.

Choose $D$ valid payloads, sorted increasingly, and label them by ranks $`q=0,\ldots,D-1`$. Include all valid payloads starting with 0000 or 0001. They occupy at most $`2^{m-3}\lt D/2`$ places. Include also a payload starting with 1111 and continuing alternately, which is valid at all large orders. Fill the remaining places with any other valid payloads, for example in increasing order. There are enough since $`D\le2^{m-1}`$. Both bit values actually occur at every position, as witnessed also by the two alternating continuations of 0000.

## Describe the possible records before building the gates

For each $q$ include its honest word. For every target $j$ include another word of the same length formed from

```math
        a_1\cdots a_{j-1}\ (1-a_j)\space
        \underbrace{a_j\cdots a_j}_{h\text{ copies}}\space
        a_{j+1}\cdots a_m .                                    \qquad (8)
```

In (8) the **intended** input at $j$ is $a_j$. All other intended digits equal the displayed ones. The displayed word is what would be recorded if this one bit flipped. These are descriptions of a single run with at most one discrepancy. The data for the construction are fixed before any raw input or fault.

Here is the key order property. Take any two descriptions, at ranks $u\le v$, with displayed words $w,z$ and intended digits $d,e$. Compare prefixes in **coordinatewise** order. For any position $t$,

```math
 w_{\lt t}\ge z_{\lt t}\quad\Longrightarrow\quad d_t\le e_t,
 \qquad
 w\ge z\quad\Longrightarrow\quad u=v .                           \qquad (9)
```

**Proof.** Before any flip, the first unequal payload bit, if reached, is smaller at $u$. This proves the comparison there and stops prefix domination thereafter. It also handles two honest records, since distinct ranks differ within the payload. At the first flip still reached with domination, the earlier payload bits agree and the two intended bits are ordered.

* With both flips at this first position and equal intended bits, the displayed changed bit and the next $h$ copies are common. The remaining payloads compare in the original order. With unequal intended bits the flips give one on the left and zero on the right, but the very next digits are zero and one. The intended inequality holds there and domination stops.
* If only the left record flips, a one changed to zero breaks domination immediately. Otherwise the left emits $h$ zeros next, which cannot violate the intended inequality. The right must display a one by the end of those $h$ places. Its honest continuation has a one by place $h-1$ after the flip by (7). If that one itself flips, the next position is one. If the right flipped even earlier in this continuation, either its flipped digit or the next digit is one.
* If only the right flips, a zero changed to one breaks domination immediately. Otherwise the right emits $h$ ones. The same argument with zeros shows that domination stops by the end of the copies.

All positions used exist even for the last payload digit. This proves both assertions. In particular a later error in the opposite comparison record cannot be treated as though that record were honest throughout the copies.

[Recovery.lean](Recovery.lean) checks (9) using zero-based indices and the position just after the word as the no-flip choice. Its `present` lemma treats the later discrepancy inside the comparison window.

## A positive realization with just one bit inverted per level

Compute the raw thresholds of $`q=\lfloor |x|/g\rfloor`$ with a quadratic positive count. At each level $t$ take the OR over **all** descriptions $`(u,w,d)`$ having $d_t=1$ of

```math
            [q\ge u]\ \land\space
            \bigwedge_{s\lt t:\ w_s=0} o_s ,                    \qquad (10)
```

where $o_s$ is the physical output of NOT $s$. Invert this OR once. When the displayed prefix is that of a description at $q$, its own term gives any intended one. A passing term with smaller or equal rank has a displayed prefix dominating that prefix, so (9) forbids a false one. Thus the circuit realizes the honest record. A substitution at target $j$ either leaves the input unchanged, or makes the circuit follow (8) from that point. For an intervention on a NOT output itself use the complement of the supplied output as the displayed bit. The only later access is through that output.

For each description take the AND of $o_s$ over **all** zero positions of its displayed word. OR by rank, then take cumulative ORs in increasing rank. The cumulative OR through $l$ is exactly $`[q\le l]`$ on every described run. The current description passes. A smaller rank cannot pass by (9). Larger ranks may pass harmlessly. Use these positive flags to enable exactly the first $`P-gq`$ padding columns, as in [the checked selector](../l3-review-middle/review.md#a-single-selector). No equality check, compensating NOT or choice of decoder depends on the trial.

This circuit uses $k$ physical NOTs, $`O(P^2+D(r+1)k^2)`$ total selector gates and just one positive padded decision. Build the positive parts (10) separately per level, sharing only the raw thresholds and NOT outputs. Each trial changes only the named earlier supply inside that level with no positive cone copy needed. Counting a separate copy instead would add at most the selector cost. In the full decision use the original port columns and the checked common identity padding, or the checked zero padding with the corresponding supplier. Every raw word, including a truncated last block, gives the same permissions after a single trial as on the honest run. This proves correctness for all successful and failed span instances and both full closures, with no assumptions on the gap answer.

## The interventions are effective

For any designated $i,j$ choose prefix 0001, set all sources to zero and alternate from the first target through the end, choosing the phase with $a_j=1$. The label is valid. Forcing $o_i=0$ in (10) kills every passing term. Indeed a remaining term would have a one at $i$ and dominate the honest prefix before $i$, yet have rank at most the current rank. No description has a flip at or before $i$, so this contradicts payload order. The honest one at $j$ becomes zero.

For the other direction take the same prefix, all sources one, and the phase with $a_j=0$. Clear $i$ and raise $j$ to get a smaller valid payload. To see validity in both tests, a window with at least four remaining positions in the alternating tail contains both signs even after changing one bit, and any shorter remaining tail leaves room for the full 0001 prefix on wrapping. Thus the earlier payload was included. Its honest term at $j$ passes when $o_i$ is forced to one, changing the targeted zero to one.

Every rank in the 0001 group satisfies

```math
          q\ge(3/4)2^{m-4}\ge3D/32,\qquad q\lt D/2 .
```

The raw weight $gq$ therefore lies between $v=P/16$ and $P-16$ at large orders. It occurs on both signs. Extend any coherent row on the positive side. On the negative side omit all ports at one vertex, as in [the missing-vertex argument](../l3-strict-words/replacement.md#how-many-digits-can-be-exceptions) at `795f2484f276be557c68f6cfc31e2359ae1b9474`. Hence these dependencies are genuine on both signs even though either constant preserves the final answer in a single trial.

## Scale

For $`g=\lfloor\ell/128\rfloor`$ the entire selector costs $O(P^2)$ and the [reviewed full decision](../l3-review-middle/review.md#paying-once-for-the-repetitions) fits $o(P^8)$. The stronger reviewed joint repetitions at $`g=\lfloor c\ell\rfloor`$ give every fixed exponent $a\gt5$ with $37c\lt a-5$. The [reviewed image construction](../l3-review-images/review.md) at `ae8e3b973120a86cd4d12ca768dcaa5a0c3fa39a` also works with the same replacement at every fixed $a\gt4$ by choosing $`0\lt c\le1`$ and $2c\lt a-4$. In each case,

```math
                  k=\ell-L+\log_2(r+1)+O_a(1).
```

No exponent depends on $r$ or the saving. The cost applies to every allowed $r$ at every sufficiently large order, including $`r=\lfloor\ell/3\rfloor`$. Only the selector is replaced. The supplier checks are used at their own pins, without extending their verdicts to (7)–(10).
