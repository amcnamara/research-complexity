# A dense family can reuse its labels

Here is a comparison at fixed $`m\ge3`$ and signed imbalance zero. Use blue $`q=0`$, red $`q=1`$. Write $`h=2^{m-1}`$. The two target choices are $h$ or $`3h/4`$ crossings **in each direction**, as in [the two-copy construction](../bit-two-map-copies/result.md) at `4d2e694bf4e6138bec5ed0b127c59a4cf38a30c5`. Crossings must form a matching.

For just one old edge, blue to blue from zero, put $T$ equal to the sum of both target counts. Exact subdivision puts them all on one path. Matching requires length at least $`2T-1`$. In the abstract graph this is enough. Cross to the opposite colour, take one same-colour step if a further crossing remains, then cross again. This uses $T$ vertices of each colour. Add the old isolates, preserving their colours. For the larger count the $`2T+2^m-2`$ used words force at least $`m+2`$ bits. That many suffice even with the old words fixed in one subcube, since the available number of each colour outside it is $3h$. This is a packing statement with no local maps specified.

For a dense family the same global counts permit **constant** maximum stretch with two local maps. We give the actual labels and the complete print.

## Old maps

Use bits $`q,t,b`$ and $`m-3`$ payload bits $x$. Let $`\pi`$ vary through all involutions of the payload coordinates. Both maps act by

```math
       q'=t\land\neg q,\qquad t'=t,\qquad x_i'=t\land x_{\pi(i)}.
```

Set $`S_b=\neg t\lor b`$ and $`P_b=t\land b`$. Thus $`P(0)=0`$. At $`t=0`$ the only edge is zero to the unit word at $b$. At $`t=1`$ every blue word is in a two-cycle with its red partner, obtained by flipping $q$ and permuting the payload. This gives $`2^{m-2}`$ cycles. Both old and new graphs have only blue endpoints.

## Larger count

Keep the first $m$ positions. Leave the rules for $`b,x`$ alone. Add four bits $`z_0,\ldots,z_3`$, two bits $`h_0,h_1`$ and a bit $p$. Use subscripts modulo four in the following updates. The values on the right are all from the input word.

```math
\begin{aligned}
 F_{z_i}&=z_{i-1}, & G_{z_i}&=z_{i+1},\\[0pt]
 F_{h_j}&=z_{2j-1}\lor z_{2j}, & G_{h_j}&=z_{2j+1}\lor z_{2j+2} && (j=0,1),\\[0pt]
 F_t&=h_0\lor h_1, & G_t&=h_0\lor h_1,\\[0pt]
 F_q&=z_0\lor z_1, & G_q&=z_2\lor z_3,\\[0pt]
 F_p&=p\oplus z_3, & G_p&=p\oplus z_0 .
\end{aligned}
```

For each pair $`i\lt j`$ forbid $`z_i\land z_j`$. Also forbid $`p\land\neg t`$. For each forbidden event $e$ add three private bits $`(y,u,v)`$ with the same update in both directions,

```math
                  (e,\ y\land\neg v,\ u).
```

On a mutual pair, substitution from the other word gives $`u=e\land\neg u`$ at each end. Thus $`e=0`$ and all three bits vanish at both ends. Conversely the zero triples work whenever the events vanish at both ends. This uses the mechanism in [Lee, v1.0.0, Lemma 3.1, p. 9](https://zenodo.org/records/25293698/files/Main.pdf#page=9).

On **any** mutual edge, the two $z$ words are opposite shifts of one another. Hence at either end $`h_j=z_{2j}\lor z_{2j+1}`$, $`q=z_1\lor z_2`$, and $t$ is the OR of all four $z$ bits, the same at both ends. The updates compute the shifted expressions directly. This proves the following classification even for arbitrary initial labels.

- At $`t=0`$ the clock is zero, $`p=0`$, and both payloads vanish. The sole old edge survives with all extra bits zero. The predecessor of zero is zero.
- At $`t=1`$ exactly one $`z_i`$ is set. Use time $`i+4p`$ modulo eight. The toggle at the wrap advances time by one and the reverse toggle undoes it. The bit $b$ stays fixed and the payload undergoes $`\pi`$ on every step. All these pairs are mutual. Every orbit reaches time zero exactly once per eight steps. It has a unique blue word there, so the partition into orbits is indexed by the old blue words with $`t=1`$.

Embed every $`t=0`$ word with zero extra bits, including the isolates. Embed a $`t=1`$ blue word at time zero and a red one at time five, setting the auxiliary bits as forced above and retaining **all** old bits. The five and three steps on either side apply $`\pi`$ an odd number of times. They realize the old edges exactly. Colour in time order is blue, red, red, blue, blue, red, red, blue. The four changes are disjoint as unoriented edges, two each way. This supplies $`2\cdot2^{m-2}=h`$ of each sign and maximum stretch five.

## Smaller count

Add two bits $`d_3,d_0`$ representing $`b\land z_3,b\land z_0`$. Set $`F_{d_i}=b\land z_{i-1}`$ and $`G_{d_i}=b\land z_{i+1}`$. These equations force the intended values on mutual edges. The change of $b$ at the one base edge is harmless because both $z$ words vanish there. Now toggle $p$ by $`d_3`$ forward and by $`d_0`$ backward. Add one triple forbidding $`p\land\neg b`$.

The $`b=1`$ cycles keep length eight. For $`b=0`$ we have $`p=0`$ and just four phases. Embed red at time one in this case. The distances are one and three, again both odd. The two changes on a four-cycle are disjoint. There are $`2^{m-3}`$ cycles of each length and hence $`3\cdot2^{m-3}=3h/4`$ crossings each way.

## All printed positions

Use two zero-based sorted names per record, allowing ignored inputs. We can pad a unary table with an unused different name. The $t$ row in each old map names $`q,t`$. Write $`\ell=\lceil\log_2m\rceil`$ and $`w=\lceil\log_2n\rceil`$. For the larger count there are $`m+7+21=m+28`$ active bits including guards. For the smaller count add five. Where occurrences are optional, the active part alone suffices by hardwiring control rows and copying just the payload records. To pay for **every** occurrence, proceed as follows.

1. Copy each payload record in its own direction into the corresponding row, including its truth table. The names extend by fixed high zeros because the first $m$ indices have not moved.
2. In each direction use $`m+3`$ further zero rows. Give the first $m$ the name pairs of the entire opposite map, and the other three the name pairs of the old $`q,t,b`$ rows in this direction. In both directions the output is identically zero, so all such bits vanish at both ends of every mutual edge.
3. In eight more rows, name the first two zero rows. In $F$ put zero at table argument $00$ and fill the three other entries by consecutive groups of three of the $24$ old control table bits. In $G$ return zero. Thus both ends also have these eight bits zero, and the source equations are unchanged.

The complete widths are $`n=2m+39`$ and $`2m+44`$. Each old name bit appears once per map and each table bit once overall. The print is a positive projection using the same layout for every $`\pi`$ at a fixed width and offset. The old length is $`2m(2\ell+4)`$. The new length is $`2n(2w+4)=8m\log_2 m+O(m)`$, apart from fixed headers. If there are $`O(1)`$ additional arity or padding bits per record, use full two-input records here and put their old extra bits once overall in $`O(m/\log m)`$ further zero rows. For example use first name zero and second name $`2^a`$ plus a batch of $`a=\lfloor\log_2m\rfloor`$ low bits. This stays below $2m$. The extra print costs $`O(m)`$.

Thus many cycles can share the **same positions** for the clock, and a single path can require exponentially many more steps per old edge. No inference to a general projection follows from the dense example. Its paired names and its fixed control rules are restrictive.

## Checks

[dense.py](dense.py) prints symbolic records, checks uses, lengths, sorted names and source equations, and compares the parsed mutual graph with an independent enumeration by time around each cycle. It tests every suffix involution at $`3\le m\le7`$, 18 per offset. After the forced zeros it enumerates every tail of the remaining label, including arbitrary values of the supposedly redundant bits. It tests 207,872 and 831,488 tails, finding 3,266 and 2,454 mutual edges respectively over these tests. It also checks all 256 combinations of two events and two triples. Zero rows and unreachable entries are justified by hand.

[Clock.lean](Clock.lean) proves the guard equivalence using `propext` and the inverse shifts, tag, colour and pulse identities with no axioms. It does not formalize the whole subdivision.
