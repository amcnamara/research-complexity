# What the original rim gives away

Keep [the grid, scan model and unary family](center.md), including the actual unary proposals. Revert just the one-sided tiles to the [original rim rule](https://github.com/amcnamara/research-complexity/blob/fb0fae733ce53be686e7822620146b7c4942fc58/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simplex/geometry.md#filling-a-tile). At identity the leading reread cost survives. **Some forward and inverse locality-three changes of names reduce it to zero at constant width.** The [matching lower bounds](use.md) isolate which uses of the extra data this requires.

## Four forms of address

Number the two shores along the alternating cycle so its edges are the diagonals $`(i,i)`$ and shifts $`(i,i+1)`$, with indices cyclic from one to $n$. Give edge bits the following order from most to least significant.

1. Shifts in increasing row order.
2. Matching chords in increasing order of their left ends.
3. Diagonals in increasing order.

Use $`n\ge3`$. Put $`q_i=r_i\oplus u_i`$. The mutual arrow leaving $`A(u)`$ goes to $B(q)$, because the anchor in row $j$ supplies the raw bit $`q_j`$. Write $`A\lt B`$ for the comparison of the two **vertices of that arrow**. On the shift in row $i$ compare

```math
r_i\oplus u_i\quad\text{with}\quad r_i\oplus u_{i+1}\oplus r_{i+1}.
```

There is always a first disagreement on these shifts. Otherwise XOR over the cycle gives $`\bigoplus_i r_i=0`$. On the left test recover $u$ from the offset-corrected diagonal. On the right test recover $q$ that way and XOR with $r$ to get $u$. In both cases a constant number of flags suffices to retain the first disagreement, including wraparound. Exclude a constant label vector on the tested shore and exclude $`u=r`$ on the left. These exclusions apply to the proposed endpoint only. The other vertex of its arrow may be internal.

Let $v$ be the integer of the proposed blue endpoint and write

```math
X=A+16v+x_0,\qquad Y=16(v+c)+y_0.
```

Here the standalone $A$ in the coordinate formula is the grid offset. The occupied cell touching the two rim marks gives this entire list.

| Endpoint | Comparison | Side | $`x_0`$ | $`y_0`$ | $o$ | $c$ |
|---|---|---|---:|---:|---:|---:|
| Left, negative | $`A\lt B`$ | Right | 15 | 8 | 1 | 0 |
| Left, negative | $`A\gt B`$ | Left | 0 | 8 | 0 | 0 |
| Right, positive | $`A\lt B`$ | Bottom | 7 | 1 | 0 | 0 |
| Right, positive | $`A\gt B`$ | Top | 7 | 0 | 1 | 1 |

The high prefixes of $X,Y$ are still 011 and 000. An all-ones payload cannot be in the right layer, since column one has incident rows one and $n$ with opposite offsets. Thus the top increment does not overflow. The supplied selector $o$ alone can occur on either shore. But bit 3 of $Y$, numbering from the low end starting at zero, is **one on exactly the left answers**. Call this bit $`\tau`$. This holds without any sign input.

## Identity

For the upper bound, check the high prefixes and the four low templates, including $o$. Use the cycle schedule starting with diagonal one, shift one, diagonal two and so on. At each vertex test the offset equalities for its shore on the two cycle bits and any chord at that end. Remember the first cycle bit for closure. Each chord of $X$ is read twice, once per end. Read the corresponding $Y$ bit at the left end, and read each cycle pair together. The diagonals allow the comparison and exclusions above.

Test that the payloads are equal for $`c=0`$ and consecutive for $`c=1`$. In decreasing significance, the pair language for an increment without overflow is

```math
(00\mid11)^*\,01\,(10)^* .
```

The shifts, chords at left ends, and diagonals occur in their respective significance orders. For each of the three streams record the transformation it induces on the states of the fixed automaton. Compose in significance order at the end. This is constant width with $`M-2n`$ total repeats. All inconsistent inputs are rejected.

For the lower bound use the [copy incidence proof, inequality (9)](https://github.com/amcnamara/research-complexity/blob/fb0fae733ce53be686e7822620146b7c4942fc58/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-label-rereads/aliases.md), including its partition by physical read names. Restrict the left test to first three labels $`u_1u_2u_3=101`$ and the right test to $`q_1q_2q_3=001`$. Both have $`A\lt B`$ by the first shift. This removes the common words and the left source. On each test separately the auxiliary fields are constant and the two payloads are literal identical copies. Both use the very same schedule and the same sets of physical names. The fixed values are allowed to differ between tests.

In the two-colour splice of that proof, vary only separated labels outside the three pins on the chosen shore. All varying repeated names have a single time colour. A mismatch at a varied label either violates equality of copies or contradicts a required incident equality. At a consistent splice of left words the corrected bits on $`(1,2),(2,2)`$ still differ. For a splice of right words the corresponding pair is $`(2,2),(2,3)`$. Thus the other layer is impossible as well. The tag also selects the tested layer. With $k$ time blocks at most $`(k-1)\log_2 w+3`$ separated vertices per shore are possible. This replaces the additive two by three in (9), with no repeated noncopy auxiliaries to flag, since within each test all other names are constant. The rest of the incidence count is unchanged. On the polynomial-time graph at polynomial width the minimum number of repeats is therefore

```math
M-2n-O(n\log\log n/\log n)\ \le\ R_{\min}\ \le\ M-2n .
```

## A single change of names with no repeats

For each off-diagonal edge $`e=(i,j)`$ XOR into **both** payload entries $`X_e,Y_e`$ the bit

```math
(1\oplus\tau)X_{jj}.
\qquad (3)
```

Leave all other slots fixed. On the entire cube this is an involution with three inputs per changed row, fixing zero and the literal half. The [earlier conditional change of coordinates](https://github.com/amcnamara/research-complexity/blob/fb0fae733ce53be686e7822620146b7c4942fc58/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-label-errors/phase.md#saving-one-input-by-choosing-the-order) used an approximate layer test. Here the geometry supplies the test, but the other coordinate and the direction must also be checked exactly.

Read all fixed fields, including the template choice and any padding. Then for each row $i$ in order, read its diagonal pair followed by its other pairs, each $X'$ bit followed by its $Y'$ bit. The sequence is independent of the word. Check the following conditions, remembering flags until the end.

* For $`\tau=1`$, every $`X'_{ij}`$ in the row must equal $`X_{ii}`$. For $`\tau=0`$, every off-diagonal $`X'_{ij}`$ must equal $`r_i\oplus r_j`$. Undoing (3), these are exactly the left and right requirements respectively.
* The unchanged diagonals must give the indicated comparison and pass the exclusions. Verify the complete template, including $o$.
* If $`c=0`$ require $`Y'=X'`$ on all pairs. If $`c=1`$ and some diagonal of $X$ is zero, check the increment language on diagonal pairs and require equality at every other pair. The diagonals form the entire least significant suffix, so no carry escapes.
* If $`c=1`$ and every diagonal of $X$ is one, the right test forces the fixed word $`v_*=B(\mathbf1\oplus r)`$. Check at each pair that $`X'_e\oplus Y'_e`$ is the corresponding bit of $`v_*\oplus(v_*+1)`$. This is an instance constant. Formula (3) cancels in each pair, giving the required increment exactly.

Run both carry checks while scanning, selecting the applicable flag at the end. This uses constant width with no repeated names, including on the top-entry branch. Reading a half or sign never substitutes for checking a coordinate. All tables and the scan can be printed in $`O(d\log(d+1))`$ bits after the graph has been chosen.

For the [centred placement](center.md), **appending the true sign** to each full address and demanding exact recognition of these enlarged words likewise enables (3). Use a negative-sign flag in place of $`\tau`$ and always check equality of the two payloads. If supplied the three ordered vertex labels instead, check their two permitted templates and use a bit distinguishing them as control, complemented in (3) if needed. A reported sign computed from the proposed bare address gives no such input. Requiring it as output still requires recognizing fullness, and the identity schedule can report it.
