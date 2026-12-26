# A dense case beyond either direction of masks

The [two cutoffs](prices.md) already separate one-sided from mixed access. Here is a guard which also defeats **both** bounded radii at once and has no nearby positive DNF or CNF with polynomially many entries. Polynomial elimination still holds for *all* total increasing outputs with this guard. The proof combines [the pivot test](core.md) and [the height transfer](height.md).

Take even $n$ sufficiently large, $`a=n/2`$, $`b=a+d`$ and $`d+1=\lfloor\log_2\log_2\log_2 n\rfloor`$. Write

```math
e=\lfloor d/2\rfloor,\qquad j=\lfloor d/4\rfloor,\qquad
L=\lfloor n/(32e)\rfloor,\qquad m=\lfloor n/32\rfloor .
```

Take $e$ groups of $L$ ports and $m$ groups of two ports each. Separately take $e$ disjoint blocks of $L$ more bits each. All these variables are distinct. Call the rest fillers. The number of nonfillers is at most $`n/8`$, so any nonfiller pattern can be padded to **every** weight in the band.

Define $H$ as the OR of the following positive tests.

1. Two different ports of the same group are on.
2. Some separate block is entirely on.
3. Every group is occupied and a specified positive circuit on the binary port groups accepts.

For definiteness let the third test require even parity of the choices on full single-port orientations of the binary groups. One can maintain even and odd prefixes by the two usual positive transitions, taking the two ports as indicators of the next bit being zero or one. More generally the third test may encode any polynomial Boolean circuit on these choices by computing both signs at each gate. For the lower examples we need only one accepting orientation. Keep the occupancy check. No promise on the actual input is made.

Set

```math
G=[|x|\ge b]\lor\big([|x|\ge a+1]\land H(x)\big). \qquad (15)
```

For the parity choice all of this costs $`O(n^2)`$. The guard has exponentially many minimal ones and maximal zeros **in the band**. For minimal ones fix a pattern with just a colliding pair and pad to $`a+1`$. For maximal zeros use the empty pattern padded to $`b-1`$. There are exponentially many choices of fillers in either case, and the adjacent outer layer forces the required extremality.

## Polynomial positive simulation

For $H$, use single deletions and the insertion menu consisting of the empty set, every same-group pair, and every separate full block. At a high word containing a pair or a block, that insertion fixes the word and takes even the empty set high. Otherwise the third test was used, and every group has exactly one occupied port. Deleting any occupied port turns the word low. Thus the pivots already contain all those choices and are high. This proves (1) without inspecting the internal gates of either frozen branch or decoding the binary choices. The same proof works if the predicate on full choices is supplied in any positive representation on the ports.

The number of menu entries is $`1+e\binom L2+m+e`$. Since (15) differs from $H$ only on the two extreme layers, use (9) at height one before applying (2). For a supplied source of size $s$ and the parity choice, the resulting binary cost is $`O(n^3(s+n^2+1))`$. For example this gives degree $`3+\max(A,2)`$ at source size $`n^A`$, independent of $d$. The same construction works at larger widths whenever the parameters and padding fit. If the positive predicate itself costs $c$, add $c$ to $s$ in this bound.

## Four obstructions for the same guard

Use only weights from $`a+j`$ through $`a+j+e`$, where $G=H$. The distance from either outer layer grows. On each test fix all filler ones in common so both endpoints have the indicated weights.

**Only insertions.** A single lower word has one fixed accepting orientation in the binary groups, no other occupied groups and all separate blocks empty. Make the upper word by selecting one port in each large group. All $`L^e`$ upper words are high, and no proper intermediate word is high. By [the first-drop test](core.md#why-missing-the-condition-defeats-all-postprocessing), on every seed distinguishing an incident pair, the lower query at some site must be precisely the upper word. This uses that the query is extensive and cannot cause a $B$ drop. All lower queries for the seed are fixed independently of the upper choice. Hence pointwise error $`\epsilon\lt 1/2`$ requires at least $`(1-2\epsilon)L^e`$ sites.

**Only deletions.** Fix one upper word with all separate blocks full and no ports. Delete one bit independently from each block to obtain $`L^e`$ different low words. Every strict intermediate word is high, since one restored bit already fills a block. A subset query cannot give an $A$ drop. A $B$ drop requires the upper query to equal the lower word. The same lower bound follows. These two conclusions allow arbitrary adaptive query maps in the prescribed direction. At the first growing width, $`L^e=n^{e-o(1)}`$.

**Bounded insertions and deletions together.** Put $`r=\lfloor\sqrt e\rfloor`$. Take only $r$ full separate blocks, everything else empty except fillers. Delete $r$ bits from each of these $r$ blocks. Pad the lower word to weight $`a+j`$ and the higher to $`a+j+r^2`$ using the same fillers. Each side of (6) requires $r$ changes. Making any block full requires restoring its $r$ missing bits, and spoiling every full block requires removing at least one bit from each. A simultaneous edit of any two bounded radii fails for large $n$, regardless of the number of sites. The actual polynomial construction has permission to insert **one whole block**.

**Nearby simple guards.** Suppose a positive guard agrees with (15) up to disagreement height $t$ for a fixed $t$. For large $n$ every word in the test strip can be extended and reduced by $t$ filler bits without leaving the interior. These moves do not affect $G$. By the [two forced sets](height.md#finding-simple-representatives-on-the-two-forced-sets), the guard must agree everywhere on the strip. In the insertion experiment each upper word therefore needs a DNF term containing every one of its $e$ newly chosen ports, since removing any one of them gives a low word in the strip. A term cannot serve two choices. In the deletion experiment each lower word needs a false CNF clause listing every one of its removed bits, since restoring any one turns it high. A clause cannot serve two choices. Thus each positive representation of the respective kind needs at least $`L^e`$ entries. This applies in particular to the guard itself.

The last argument is about the structure of possible representative guards. The first three concern universal substitutions at frozen branches. None excludes a circuit specially rewritten for one target. The positive construction needs neither a representation of the target by a code nor restrictions on overlap in its accepting proofs.
