# How much variation fits, and why a repair can need a second step

The following tests distinguish a genuine cube of independent choices from many single changes that each move an endpoint. Use the [fixed tables and banks](controls.md) throughout.

## The dimension bound is asymptotically sharp

Keep the [motion test](controls.md#what-remains-independent-under-the-cap) in the last two layers. Elsewhere keep the vertical base, allowing the following additional changes. At each ordinary position of an interior layer below the last two, take its low-index pair differing in the bottom bit. If the mate is ordinary too, independently toggle the bottom digit of any subset of its four names. Every such name remains ordinary in the prescribed neighbouring layer. The helper pattern is common to all layers.

Any pair of ordinary destinations in a layer can receive at most four references through positive slots from above and four through negative slots from below. These counts include the base choices that stay fixed. Even if every possible reference chooses the same member, the cap holds across both maps. Guard references stay fixed. The motion banks are separate, with their own eight-use bound. Every ordinary position below the last two layers remains zero at both ends by induction on the positive names. The two final layers keep their previous endpoint behaviour.

All but $`o(m)`$ indices are covered by the change rule or by the last two layers. This loses only the auxiliary area, a boundary layer, helpers and at most one ordinary mate per helper. Thus **one common cube of $`4m-o(m)`$ independent name digits** fits the cap with a fixed source edge and one detached path, against the universal upper bound of $4m$. This says nothing by itself about dependence of the endpoints on all these choices. The last two layers do supply $`\Theta(s)`$ independent endpoint changes if one column is held in the sensitive position. In a full group both maps together can use a bank location eight times.

## Single changes that cover almost all printed bits

For a stronger individual test take $`p=s/4`$ ordinary indices in one interior layer. Replace their two slots in each map by the two motion-bank names. Start each chosen index at its own odd low parity code in both banks, the same for both maps. Redirect the next layer's usual positive reads of these indices to distinct unselected ordinary indices of the chosen layer. There is room because $`s-o(s)-p\ge2p`$. Such a destination costs at most five references. No other ordinary position has a nonzero positive input and the red word is fixed.

Every chosen record sees $`(1,0)`$ at red. Flipping **any one** of its $2k$ low name digits changes the addressed parity. The other argument is still sensitive, so this moves precisely the corresponding blue endpoint bit. The new name is in the same bank and has even low parity, hence had no reads from the batch. All source and return conditions persist. One can even use each odd starting code for four indices at once if there are enough selected indices, for eight reads per starting coordinate across both maps. A single change then frees one of the eight reads. This latter choice still tests each digit separately.

A bounded number of batches covers a layer. Consequently $`O(m/s)`$ base prints cover $`(4-o(1))m\log_2 m`$ different individual moves. We have neither a claim that one base print observes every such change nor a need for arbitrary simultaneous changes of those digits.

## A repeated digit can displace a hit

[The finite probe](separation.py) uses nonidentity matchings in the [first step of the width proof](width.md#1-how-many-fields-can-be-fixed). It places two switches in opposite maps and exercises both offset orientations. For each switch let $`x,y`$ indicate a change of the bottom digit in the extra lower negative and upper positive names, respectively. Each indicator is a literal of a real old print position since the original bit is fixed. Both changes are allowed ordinary redirections in this layout.

Use a probe of $16$ successor records to inspect just the [confinement condition](width.md#5-repair-the-other-reads). Each has two sorted four-bit names and an XOR table. The second name is $15$. For the two switches take roots $`a=2,4`$ respectively. At row $a$ the first name is $8$ plus the two-bit square value. Row $`a+1`$ reads $a$. The intended protected set is $`\{a,a+1\}`$. Give two further records the first names below, with bitwise XOR and ordinary integer multiplication by a bit.

```math
                a\oplus 9x,\qquad
                a\oplus8\oplus8x\oplus (6-a)y .
```

Each position is a constant or a literal. The first name uses $x$ twice and the second uses it once. The four numbers of interest are the roots and their two successors. With $`(x,y)=(0,0)`$ the first record reads the root. With $`(1,0)`$ that read disappears but the **second** record reads the root. With $`(1,1)`$ neither record reads either protected set. The other switch has its own records and all unallocated first names are zero. The whole probe has $192$ printed bits including $12$ variable positions. It illustrates a local condition. It does not implement a subdivision.

The checks cover $108$ complete old prints under the two changes, with the original truth vector and all three square settings. They test the probe addresses and which rows change under every pair of final settings. They also verify $14$ settings of a $160$-position cube and $64$ separate low-digit moves on one batch. The asymptotic estimates are by hand.
