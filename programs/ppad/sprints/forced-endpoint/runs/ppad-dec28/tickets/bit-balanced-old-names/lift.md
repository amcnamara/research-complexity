# When no exchange can move the last read

The [local repair](../bit-bounded-old-names/width.md#5-repair-the-other-reads) at `c30f4e5ade2d1ffea50403ae3de8a8334c8beb5e` clears all successor fields outside a protected set $R$ that read a coordinate in $R$. Consider the suggested transfer of this step alone. Can an arbitrary simultaneous exchange of old names accomplish that clearing, now with every old coordinate read exactly four times? **No**, even for a two-row set coming from two reciprocal ports, with no fixed read out of the set. This is a statement about readings of addresses, before the contradiction using total crossings.

## Pressure on a protected set

Let $W$ be the first $m$ target coordinates. Copy both old lists directly into the target successor $F$, with both using $W$ as their inputs. A name has one extra constant high zero when $`n=2m`$. For every balanced assignment, each $`i\in W`$ occurs in four **distinct** rows of $F$, since the names in a row are different. If no outside row reads $R$, counting slots gives

```math
                       4|R\cap W|\le 2|R|.
```

Also $`|R|\ge4`$ whenever $R$ meets $W$. Thus no nonempty subset of $W$ and no set of at most three rows meeting $W$ can work. These conclusions survive unlimited changes to the compensating slots, including helpers, tags and absorbing triples. Every table is essential. A remaining outside read even gives two words agreeing outside $R$ with outputs differing there, by setting the other argument to a sensitising value. This last test concerns all input words. It does not require that these words are reached from zero.

To see the size issue in the [earlier choice of region](../bit-bounded-old-names/width.md#3-find-many-possible-switches), take interior consecutive ordinary indices $`i,j=i+1`$ of the [default chain](controls.md#one-set-of-tables), away from the selected comparisons. Use the negative port at $`S_i`$ and positive port at $`P_j`$. These names are $j$ and $i$. Every name is copied intact. The two fields using those ports are in rows $`i,m+j`$, and an offset of either record changes just that same row in $F$. No additional field uses any part of those names. There is no fixed arrow from either row to close under. The four readers of $i$ at base are in the neighbouring records of both lists and all their fields naming $i$ can vary across the family. No field reads $`m+j`$. Thus closing the ports and changing offset under fixed arrows gives just $`R=\{i,m+j\}`$. Four readers cannot fit in these rows even if all other assignments are free. The same argument works with the lists interchanged. It applies to this prescription for the region irrespective of how one tries to implement the switch itself. A proof that enlarges the region or follows just the actual iterates would need a different argument.

## Realising the layout with labels

Use exactly the [two-exchange prints](controls.md#two-exchanges-control-the-existence-of-a-path) and [shared witness comparisons](reach.md#tests-with-one-common-witness) with one or three edges. Let $H$ be $S$ with the same names but AND at the colour and path rows $`q,b`$. Use the maps

```math
             F(x,x')=(S(x),P(x)),\qquad
             G(x,x')=(P(x),H(x)).
```

This fixed printer uses $2m$ target bits. Each old name digit occurs exactly once in each direction, with all target truth tables fixed. Across the two target maps each coordinate in $W$ has eight named uses and every other coordinate has none. The old cap applies to the old lists. Each target direction has $4m$ name fields and $2m$ four-bit tables. At standard name length the two lists cost $`4m(2\lceil\log_2(2m)\rceil+4)`$ bits in total, before any headers.

Projection onto the first block takes any mutual edge to an old edge. Conversely the **only** lift of $`X\to Y`$ is

```math
                   (X,H(Y))\to(Y,P(X)).
```

We must check that the lifts join at a common red word. On a detached path $`A\to D\to C`$, the blue words $`A,C`$ agree except at $b$. Indeed the tag, flag, test data, witness and tree values agree. Pulse copies are fixed by the colour and depth, and all triples and padding are zero. Outside rows $`q,b`$ we have $`P(A)=P(C)`$ and $`S(A)=S(C)`$ coordinatewise. The only other uses of $b$ are at the absorbing triples with the other AND input zero. Thus outside these rows $`P(A)`$ and $`H(C)`$ agree with $D$. At the two exceptional rows $`P(A)`$ is zero since $`A_b=0`$ and both zero inputs to $`P_b`$ vanish. The two new ANDs of $`H(C)`$ give zero since $`C_q=0`$. Hence $`P(A)=H(C)`$ as required.

Write $`e_b`$ for the unit vector at $b$. We have $`P(0)=0`$, $`S(0)=e_b`$ and $`H(0)=H(e_b)=0`$ by the same reads. The target zero source is valid and its lifted edge starts at zero. For every old word $x$, use first block $x$ and second block $`H(S(x))`$ if $`P(S(x))=x`$, otherwise $`P(P(x))`$. The join just proved ensures this injection agrees with both incidences. Isolates embed as isolates. Every embedded colour is preserved and all remaining vertices are isolated. The graph is an exact subdivision of stretch one.

**Crossing test.** The total is zero on the source-only cases and two with the extra path, one in each direction. Signed changes telescope correctly in both cases. The lift fails the common total required by normalisation. It therefore disproves the proposed repair inference on balanced address fields, and leaves open the width question for normalised printers. Indeed the [address bound](reach.md) rules out this common bank at width $2m$ as soon as normalisation is required on the full tests.

## Checks

[Lift.lean](Lift.lean) proves edge correspondence, the global embedding given a join identity and the slot inequality. Its three axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The Boolean join and source checks above and the application to the chosen region are by hand.

[lift.py](lift.py) checks the balanced old inputs, every target reference count, essential tables, source, projection lifts and red joins. It finds $48$ prints with no crossing and $48$ with two. The two target sizes are $`3{,}372`$ coordinates and $`188{,}832`$ bits for [the first template](balanced.py), and $`3{,}294`$ coordinates and $`184{,}464`$ bits for [the second](shared.py). The script also checks all four base readers of an interior coordinate.
