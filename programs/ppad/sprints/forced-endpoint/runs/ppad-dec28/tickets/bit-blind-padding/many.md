# Linearly many old positions must be copied more than once

**Strengthening for projections.** Use conditions 1 and 2 of [the single-change obstruction](price.md). Require a projection of printed bits at a fixed wiring. Each output bit, including each bit of every name, is constant, an input bit, or its complement, at a fixed position throughout the family. Omit condition 3. Then there is **one input wiring of locality two** at each width $`m\ge5`$ on which at least

```math
\left\lfloor\frac{m-3}{2}\right\rfloor
```

distinct old truth-table positions must occur at least twice. This holds even if the projection is chosen separately for each wiring. It requires edge inclusion on mixed inputs as well as promised ones. The width, locality and printed length on the output side are otherwise unrestricted, subject to the fixed layout and distinct names. [Pure padding](detached.md) duplicates all $8m$ truth bits once at this input locality, so the linear order is sharp.

Use three common positions $`q,u,w`$, first bit $q$, and as many disjoint ordered pairs $`i,j`$ of remaining positions as possible. The wiring stays fixed throughout. At output $q$ take names $`(q,u)`$ for $S$ and $`(q,w)`$ for $P$. Use $`(q,u)`$ in both maps at $`u,w`$ and every $i$, and $`(i,j)`$ in both at each $j$. Any leftover position uses $`(q,u)`$ and is reset. In testing one pair all other pairs are reset. Each mutual word then has zeros there. A truth bit such as $`S_i(01)`$ denotes the row of the coordinate table on its two names.

For the chosen pair, suppose all four positions

```math
R=S_i(00),\qquad E_0=S_i(01),\qquad E_1=S_i(11),\qquad G=P_j(10)
```

occur at most once each in the output. They will all be forced to occur. The groups for different pairs are disjoint. It suffices to contradict the supposition for one pair.

## Force the location of each copy

Write a word as $`(q,u,w\,;\,i,j)`$ with remaining positions understood to be zero. Use one family where both old maps copy $`q,u`$, the successor sets $w$ to one and the predecessor to zero. Set $`S_i`$ to the four rows $`(R,E_0,0,E_1)`$, and reset every other private output in both maps. The four words $`(q,u,0\,;\,0,0)`$ have their mutual exits to $`(q,u,1\,;\,S_i(q,u),0)`$, for every assignment to the three variable bits. Zero is a valid source. Some instances are mixed.

Change $R$ alone. The retained head at zero changes at position $i$ only. Its unique copy must lie in the new successor record at $i$ and must be a table bit since changing a name has no effect at zero. The retained heads at the two words supported on $q$ alone and on $u$ alone are fixed. Consequently both $q$ and $u$ must be named in this record. This holds for every choice of $`E_0,E_1`$.

Now change just $`E_c`$ for either $`c\in\{0,1\}`$. The retained head at the word $`v=(c,1,0\,;\,0,0)`$ changes at $i$. Every nonzero coordinate of $v$ is named on both sides of the change. Altering a single address could never change its evaluation. A name for a nonzero coordinate cannot be moved to another list position in one edit while still being present exactly once. All other coordinates at $v$ are zero. Hence $`E_c`$ also has a unique copy in the **table** of the new successor record at $i$. By the projection assumption this placement persists in every subsequent comparison, even if other input entries change the names.

## A terminal that can be extended

Use the following old proposals for a fixed choice of $c$. The common parts are

```math
\begin{aligned}
S_q&=\begin{cases}c&u=0\\[0pt]1-c&u=1,\end{cases}
& S_u&=1,& S_w&=u\land[q=c],\\[0pt]
P_q&=\begin{cases}c&w=1\\[0pt]q\land[q\ne c]&w=0,\end{cases}
& P_u&=u\land[q\ne c],& P_w&=0 .
\end{aligned}
```

Use $`S_i=e\land u\land[q=c]`$, $`P_i=0`$, $`P_j=f\land i\land\neg j`$, so $`e,f`$ are exactly the two entries $`E_c,G`$. Ordinarily $`S_j=j`$. Define

```math
\begin{aligned}
v&=(c,1,0\,;\,0,0), & v'&=(c,1,0\,;\,0,1),\\[0pt]
z&=(1-c,1,0\,;\,0,0), & y_t&=(1-c,1,1\,;\,t,0).
\end{aligned}
```

First, as a separate comparison set $`S_j=0`$ and $`e=1`$. For $`f=0`$ the mutual predecessor of $`y_1`$ is $v$, and for $`f=1`$ it is $`v'`$. Indeed both propose $`y_1`$ and its predecessor proposal changes exactly at $j$. In both cases zero goes to $v$ and is a valid source. Edge inclusion forces the unique copy of $G$ into the **predecessor** record at $j$ in the output. This applies across the whole wiring by projection.

Restore $`S_j=j`$. The complete list of mutual edges is

```math
0\to v,\qquad z\to z,\qquad
v\to y_e\ \text{unless } e=f=1.
```

To see this directly, a possible tail has $`w=i=0`$ by the predecessor rule. It also has $`j=0`$ because $`S_j`$ copies $j$ and a head with $`j=1`$ returns zero there. On these four common prefixes with $`w=0`$, either choice of $q$ at $`u=0`$ proposes $v$, which returns only zero. At $`u=1`$ the two possibilities are $z$ and $v$. The former loops, and $`P(y_e)`$ is $`v'`$ for $`ef=1`$, otherwise $v$. In particular the unused proposals create no other endpoints.

Fix $`f=0`$ and vary $e$. At $v$ the retained head changes in position $i$, whereas at $z$ it stays fixed. Thus the one changed table row in the output must read $q$ and can apply only to tails of colour $c$, since $v$ and $z$ differ only at $q$. Now put $`f=1`$. Changing $G$ cannot change any successor record, as its sole occurrence is in a predecessor record. The very same restriction to tails of colour $c$ therefore holds when varying $e$ at $`f=1`$. All predecessor records are fixed under this change of $e$.

Here the old endpoint is $`y_0`$ of colour $`1-c`$ at $`e=0`$ and $v$ of colour $c$ at $`e=1`$. Both instances are promised. Consequently $`c=0`$ forces the normalised red-to-blue count to agree for opposite answers, since every red tail has unchanged successor and all predecessors are fixed. With $`c=1`$ the same holds for the blue-to-red count. The two pairs use the same length and wiring. This violates the signed difference identity, proving the bound.

## Verification

[many.py](many.py) enumerates every old word for all 20 descriptions per pair at widths 5 through 11. It verifies the common wiring, full lists of mutual edges, promise sides used, changed entries and disjointness of the groups. There are 320 cases in this replay. In [OneBit.lean](OneBit.lean), `supported` proves the single-address restriction for words whose nonzero coordinates are named on both sides. The lemma `opposite` proves the colour restriction from the unchanged neighbour. Both use `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19.0. The projection and counting argument is by hand.

```sh
dir=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-blind-padding
python3 -B "$dir/many.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/OneBit.lean")
```

This lower bound counts distinct reused truth entries. It gives neither the exact minimum fraction nor a lower bound on the total running time of a separator. Allowing the old edges to be subdivided removes the canonical inclusion premise.
