# From paired circuits to locality two without evaluating the input

**Candidate for the lift obligation.** One can convert any two explicitly wired, ordered Boolean circuits on synthetic graph labels to two-input tables while preserving the entire set of answer colours. The new bit string consists of constants and individually copied bits of the old one. Its length grows by at most a constant factor for the format below. This makes restriction of a separator possible even when its observations include every wiring bit.

[The single-path restriction](projection.md) gives a tight probe example and a one-bit leak. Here the source itself has arbitrary paths, cycles, loops and isolated vertices. We need exact preservation of endpoints, including in components away from zero. We combine a local validity condition in the spirit of Rubinstein with Lee's two-input re-evaluation method. The intermediate validity tests let us apply re-evaluation to a circuit of **constant depth**, so we can add one whole layer per step with only constantly many copies of the trace.

## Model and result

Use the [sprint conventions](../../../../../../CONTROL.md) at `42aa24a52fe90123a9fdf7eb7d71019900045588`. For the source change only how the maps are supplied. Use $`n\ge1`$ input wires followed by binary gates in a joint array of $`s=2^k\ge3n`$ wires. Each gate has two $k$-bit zero-based earlier names (possibly equal) and four bits of an ordered truth table. The last $2n$ wires give the two proposals $F,G$ in that order. Fix $n,s$ before seeing the contents. The length $L=(s-n)(2k+4)$ also determines both parameters, since the ranges for successive powers of two are disjoint. Ordinary circuit pairs fit after adding copies for output positions and padding. The bit projection claim starts at this ordered format.

Require $G(0)=0$, $`F(0)\ne0`$, $G(F(0))=0$. Use exactly $`x\to y`$ with $F(x)=y$ and $G(y)=x$. An answer is a nonzero label with exactly one incident direction. Its colour is its first bit. No agreement assumption is needed to construct the map.

**Claim.** There is a uniform map to source-valid instances with $K=2$, $m=O(s)$ and $`N=2m(2\lceil\log_2 m\rceil+4)=\Theta(L)`$. Every output bit is a constant or a single uncomplemented source bit, with bounded repetition. The non-distinguished endpoints are in bijection, with colour and direction preserved. Both sides of the colour promise and even mixed instances are preserved. The physical first bit already gives the colour. Computing the embedding of an individual vertex is a separate task and is not required to print the new instance.

## 1. A graph with local legality tests

For any label $x$, form the ordered trace $H(x)$ consisting of the following $q=O(s)$ wires.

* Three evaluations of the array, on $x,F(x),G(x)$ respectively. Include all input positions in each block. The last two blocks receive their inputs by copies from fixed output positions of the first.
* Fixed gates computing three flags $o(x)=[G(F(x))=x]$, $i(x)=[F(G(x))=x]$ and $z(x)=[x=0]$. For example use individual bit comparisons and chains of binary ANDs.

Only the first $n$ positions are free inputs. After them each wire is a function of at most two earlier ones. This trace can have large depth. It is never computed in the description map.

Use two $q$-bit arrays $A,B$, a $q$-bit prefix mask, a fixed number of phase bits and a bit $p$ saying the phase is different from the origin. Write $`H_j(x)`$ for the first $j$ wires of $H(x)$ with the rest zero. A subscript $j$ on a state requires mask $`1^j0^{q-j}`$, and the origin and principal states have zero mask. Encode the origin with all bits zero and use fixed distinct nonzero phase codes elsewhere. The legal states are exactly

```math
\begin{array}{c|c|c|l}
\text{state} & A & B & \text{condition}\\[0pt]
O & 0 & 0 & \\[0pt]
R_j & H_j(0)&0&1\le j\le q\\[0pt]
Z(x)&H(x)&0&\\[0pt]
T_j(x)&H(x)&H_j(F(x))&0\le j\le q,\ o(x)=1\\[0pt]
E_j(y)&H_j(G(y))&H(y)&0\le j\le q,\ i(y)=1 .
\end{array}
```

Legality is the conjunction of $O(s)$ tests each on a constant number of named bits. Check phase and $p$, the boundary bits and adjacent mask bits, all prescribed zeros, and the flags in the table. In every full or partial trace check each present noninput wire against its two arguments. For a partial trace, check present input bits against zero or the appropriate fixed output of the full trace. Unused positions are zero. Induction in wire order proves sufficiency, since every earlier argument of a present gate is present. Thus an inconsistent prefix cannot be legal. There is no global validity bit.

Put a path from $O$ through $`R_1,\ldots,R_q`$ to $Z(0)$. For **each** mutual edge $`x\to y`$ put

```math
Z(x)\to T_0(x)\to\cdots\to T_q(x)\to E_q(y)
\to E_{q-1}(y)\to\cdots\to E_0(y)\to Z(y).
```

At the middle step the two full arrays are unchanged, since $y=F(x)$ and $x=G(y)$. This gives every legal intermediate exactly one incoming and one outgoing edge, also for loops. The new entry at $Z(0)$ makes it internal, because zero had no predecessor and did have a successor. Every other $Z$ keeps both incidence flags.

Call the intermediate successor and predecessor proposals $f,g$, with flags $`D^+,D^-`$ for existence of the respective direction. At $Z(x)$ use $o(x)$ and $`i(x)\lor z(x)`$ as flags. At $O$ use one and zero, and elsewhere both are one. On a missing direction let the proposal be zero. In particular $g(O)=O$. On legal states an enabled move reaches a legal state with the reverse move enabled and inverse. There is no enabled move into $O$.

Here is the local implementation of these proposals.

* Inspect the phase, first and last mask bits and the three fixed flags where applicable. They determine every phase boundary, including $Z(0)$ going backwards to $`R_q`$. For a backward step from $`R_1`$ also inspect the second mask bit. Take $`O\to R_1`$ with the first input bit zero.
* For an extension shift the mask with a leading one. For a truncation shift back with a trailing zero. Retain old present wires, set removed or absent wires to zero, and compute a newly present wire from its old arguments or its designated input. Per wire the old and new mask bits specify the case. The step back from $`R_1`$ clears everything.
* At boundaries move or retain whole arrays by copies in parallel. For example $`E_0(y)\to Z(y)`$ copies $B$ to $A$, and $`Z(y)\to E_0(y)`$ in reverse copies $A$ to $B$ when $i(y)=1$. The entry and exit steps with a full mask may set all mask bits in parallel.

Hence each proposal bit, each flag and each individual failure test has a constant-size binary circuit. Only a bounded number of templates are needed for each wire. In particular, tests of all coordinates of a mutuality equation were already distributed over the wires of $H$.

## 2. A shallow circuit whose normalization costs no input reads

Let $X$ denote a whole intermediate state. Build a joint binary circuit $J$ with primary inputs $X$ and outputs $`f,g,D^+,D^-`$ and the separate failure bits. Include $p$ as a designated output. Use depth $d=O(1)$ and $r=O(s)$ total wires, including inputs. On illegal $X$ only the failure tests have to describe legality correctly. The other functions can extend their rules arbitrarily.

A subtlety is that shifting by a circuit's trace on zero could cost many probes. Choose this realization of $J$ **before** shifting.

1. Every read of an original variable argument name uses its own copy gate from the corresponding array position in $X$. This applies in each of the three blocks, in either array. It separates even equal argument names. All such inputs are zero at $O$.
2. For a variable table $h$ on arguments $u,v$, replace a use by $`p\land h(u,v)`$. Use two gates $`b_c=p\land h(c,v)`$, then OR the two terms $`b_c\land [u=c]`$. Each $`b_c`$ has table $0,0,h(c,0),h(c,1)$. These rows and the argument taps are the only source-dependent parts of $J$. Everywhere outside $O$ in a legal phase $p=1$. At $O$ no original gate value is needed, including for the first step to $`R_1`$. On inconsistent phase codes the phase test itself fails.
3. The unshifted value $`c_j`$ at $O$ of every wire $j$ is now independent of the input description. This follows by induction, since the taps and guarded rows vanish there, and every remaining operation is fixed. In particular $`c_{D^+}=1`$, $`c_{D^-}=0`$ and every failure bit has initial value zero.

Use Lee's shift, writing one bit per wire equal to its actual value XOR $`c_j`$. For gate $`h_j`$ with parents $l,t$ its shifted gate is

```math
\widehat h_j(a,b)=h_j(a\oplus c_l,b\oplus c_t)\oplus c_j .
```

All shifted gates send zero to zero, and primary bits are unshifted. Both inputs and the output of each variable row have zero mask, so its table still uses only constants and direct copies. The taps still copy. All other tables in this step are input-independent. Write $W(X)$ for the shifted trace. It has $W(O)=0$. Any actual flag or proposal bit is available as one wire with a **fixed** optional inversion. This convention applies throughout the next step.

## 3. Two-input records

The following construction uses Lee's forbidden-predicate test, shifted re-evaluation, source and slot arrangement. The changes are to use the shallow circuit, advance by **depth** and test legality separately. For clarity all updates are simultaneous and read the old state.

Give primary wires level zero and each gate a level strictly above both parents and at most $d$. Let $`W_j`$ keep levels through $j$ inclusive, with $`W_{-1}`$ empty. Reserve slots with an activity bit each. In the following list the data descriptions are the *intended* states, which we will force by mutuality.

* $U$ has no data. It will supply a new source.
* $C(X)$ contains $W(X)$ and a tag $b=[X=O]$.
* $`L_j(X)`$ contains $`W(X),W_j(f(X))`$ when $`D^+(X)=1`$.
* $`M_j(Y)`$ contains $`W_j(g(Y)),W(Y)`$ when $`D^-(Y)=1`$.

Both lists run over $`-1\le j\le d`$. Each intended state has only its own slot active, with all other data zero. Let $`a_C,a_U`$ and the analogous indexed bits denote activity. When referring to a function or flag in a rule below, use its designated wire in the sending slot with the fixed inversion from Section 2. This notation does not presume correctness of its contents.

### Rejecting bad pairs

For each of the following forbidden events use one separate triple of bits $(y,u,v)$, updated in both directions by

```math
(y,u,v)\longmapsto (B,\ y\land\neg v,\ u),
```

where $B$ is the bit indicating that event.

* Two activity bits are both one, or one stored bit is one with its activity zero. Include $b$ among the stored bits.
* A failure output in the full trace of $C$, the left full trace of $`L_j`$ or the right full trace of $`M_j`$ is one.
* An active $`L_j`$ lacks $`D^+`$ on its left, or an active $`M_j`$ lacks $`D^-`$ on its right.

Each event uses at most two bits. No extra condition equating $b$ to an origin test is assumed. For a mutual pair, two applications restore the triple. If the first event bit is one, the restored middle bit would satisfy $`u=\neg u`$. Interchange the ends to exclude the second event as well. With both bits zero the restoring equations force both triples zero. Conversely clean pairs with zero triples pass. This is [Lee, Lemma 3.1](https://zenodo.org/records/25293698/files/Main.pdf#page=9). In particular all putative mutual pairs now have at most one active slot at each end, even on arbitrary corrupt data.

### Specifying the two maps

To **recompute** a trace in the receiving slot, copy each primary bit unless an input rule is specified below. Compute each receiving nonprimary bit by its shifted gate on the corresponding sending trace. This takes two arguments and works even when adding a level, since all needed parents are already present. Dropping to level $-1$ writes nothing. For an input rule taking a bit of $f$ or $g$ from the companion full trace, AND that bit with the sending activity. Thus an inactive sender with zero data produces zeros even with fixed inversions.

1. **At the source and the principal slot.** In $S$, set $`a'_U=0`$, $`a'_C=a_U\lor a_{M_{-1}}`$, $`b'=a_U`$. Recompute the trace of $C$ from $`M_{-1}`$'s full trace. In $P$, set $`a'_U=a_U\lor b`$, $`a'_C=a_{L_{-1}}`$ and $`b'=a_{L_{-1}}\land\neg p(L_{-1})`$. Recompute the trace of $C$ from $`L_{-1}`$'s full trace. Here $p$ is the nonorigin bit on the left. In particular $S(U)=C(O)$ and $P(U)=U$ before changing the source coordinates.
2. **Leaving the principal slot.** In $S$ the destination $`L_{-1}`$ receives $`a_C\land D^+(C)`$ as activity and each bit of the full trace of $C$ ANDed with $`D^+(C)`$ as its data. In $P$ the destination $`M_{-1}`$ uses the same rule with $`D^-(C)`$. No three-way AND is required. Zero data suppress the output on an inactive sender.
3. **Changing levels.** The forward order goes from $`L_{-1}`$ up to $`L_d`$, then $`M_d`$ down to $`M_{-1}`$. The backward order is its reverse. Between two consecutive slots of the same letter pass the sending activity and recompute both traces in their own positions. For the partial trace of $L$ take all receiving primary bits from $f$ on the sending left trace. For the partial trace of $M$ take them from $g$ on the sending right trace. These rules apply also when a partial trace first appears or becomes full.
4. **Between the two full slots.** Pass activity and recompute both traces. In $S$ from $`L_d`$ to $`M_d`$, copy the left primary bits and use $f$ of the sending left trace for the right primary bits. In $P$ from $`M_d`$ to $`L_d`$, copy the right primary bits and use $g$ of the sending right trace for the left primary bits.

Here the rule for each *destination* field is fixed. There is no multiplexing by a global slot index. The only merging of senders is explicit in step 1. Inactive sources contribute zero when their stored data vanish. Extra alignment positions are set to zero by both maps. Each component is a table on at most two named coordinates.

### Proof of the complete edge description

Two elementary consequences of wire order are useful. Whenever the primary inputs on both ends of a stored trace are correct for a common word, bidirectional re-evaluation forces correctness at both ends. Induct on level simultaneously on the two records. Each receiving gate sees lower, hence correct, levels on the other side. This works with cutoffs differing by one. A new level has no dependency on another wire added that same step. If one side is empty, only primary bits can be newly present. When one direction copies a whole trace and the other recomputes it, the same induction applies with the two records equal.

Consider any mutual pair after the event tests. With no active slot the zero vector has only its loop. With one active slot a forward move reaches the stated next slot, except that a disabled launch yields zero and cannot be mutual since $P(0)=0$ in these coordinates. For the possible slots:

* $U$ reaches exactly $C(O)$ with tag one and zero trace. The predecessor proposal at $U$ is $U$. Here $`D^-(O)=0`$, so $P(C(O))=U$.
* Between $C$ and $`L_{-1}`$, mutuality requires the forward flag and therefore copies the full data in that direction. Backward re-evaluation forces the true $W(X)$ and the tag $[X=O]$ since $p$ is correct on legal states. The failure tests ensure legality. Between $`M_{-1}`$ and $C$, reverse activity requires the incoming flag. Copy and re-evaluation again force the trace. The forward tag is zero, as a legal state with an incoming move cannot be $O$. Thus a wrong tag cannot create a one-sided edge.
* Within the $L$ list, the full records share primary bits. Re-evaluation makes both full traces exact. The failure and flag tests certify a legal $X$ with an enabled successor. Hence the partial primary inputs, where present, equal $f(X)$ at both ends. Re-evaluation forces both partial records exactly. Within $M$ the full records are on the right, with $Y$ legal and $g(Y)$ forced on the left by the same induction.
* At $`L_d\to M_d`$ the forward copy identifies the two left primary words and the backward copy identifies the two right primary words. Both full pairs are thus exact. The remaining primary equations are precisely $Y=f(X)$ and $X=g(Y)$, with both flags and both legalities checked.

Conversely every indicated move on the intended records passes both directions and all event tests. The intermediate graph has inverse enabled moves, so every legal $L$ or $M$ in the lists has both neighbours. Each of its edges $`X\to Y`$ becomes the path from $C(X)$ through these two lists to $C(Y)$. Only $C(O)$ gains an incoming edge, from $U$. In particular a disabled move at another principal state introduces no truncated path. This accounts for every mutual pair, independently of the component containing the source.

Finally conjugate both maps by XOR with the vector that has only $`a_U=1`$. This turns $U$ into zero and its predecessor proposal into zero. The new successor at zero is different and mutual. Conjugation only permutes table rows or flips a fixed output, without changing names. Put the first input coordinate of array $A$ in the primary part of $C$ at physical position zero. It is untouched by the conjugation. The non-distinguished endpoints are exactly $C(Z(x))$ in the new coordinates for the original answers $x$. In particular no choice of decoder or of one preferred path is needed.

## 4. Cost on the printed input

Let $a=2d+6$ be the slot count. There are at most $2ar+1$ stored bits, including the tag. At most

```math
\binom a2 +(2ar+1)+ar+a
```

event triples suffice, accounting respectively for conflicts, inactive storage, failures and disabled moves. Each costs three bits. Before address alignment this gives at most $`a+2ar+1+3(\binom a2+3ar+1+a)`$ bits. The number of layers of $J$ is independent of $s$. This is why there is no factor of $q$ multiplying the size of a trace. The width of $H$ only enters the number of *parallel* local rules. Constants can be large.

In every stored primary word put each of the six source-array blocks (three inside each of $A,B$) at the start of its own aligned interval of $s$ positions in the same wire order. Place the block specified for colour first. Reserve the entire interval even when a position is unused. This needs at most $12as$ additional positions. If necessary add spare zero positions to give distinct padding names. Print every record with exactly two names and four bits, names in argument order. Fixed unary gates may use a dummy outside the variable block. Fixed repeated arguments can be identified beforehand. The total width can be padded to $m=C s$ for a fixed sufficiently large power of two $C$, or computed exactly from the layout. Charge padding in $N$.

There are only two places where the input can affect the printout.

* For a variable tap, its source name in the sending primary word has a fixed high part and the original $k$ low bits. The sender and its block are determined by the receiving field. Every other name is fixed, including all event and activation wiring. There is no test in the encoder for coincident original arguments or for inessential table variables.
* A guarded row in $J$ contributes two independent source entries. The shifted gate still has these entries. Its two arguments and its output are not the physical $U$ flag, so conjugating the source cannot complement them. All gating of slots takes place in different fields. Every other target truth-table bit is fixed.

Every source gate is used in constantly many local tests or updates per trace copy. Even if a gate has large fan-out, a **printed name** belongs to one receiving gate, and an argument tap reads a primary coordinate without expanding the circuit computing that coordinate. There are constantly many copies of each local template per slot and constantly many slots. This proves the bounded repetition and $`N=\Theta(L)`$ claims.

For uniformity, enumerate fixed fields by phase, block, wire and row, in an order independent of the source contents. The three trace blocks and fixed comparison chains are indexed by simple counters. For $J$ allocate a fixed pattern of gates per test or update type (padding to fixed layer bounds if desired). The choice of a variable tap always references a primary bit, so levels need no graph traversal. The zero shifts can be computed by expanding a constant-depth template with the taps and variable rows at zero. Thus a log-space transducer can compute the address or constant for each position. Even re-enumerating the layout and scanning the input for every output position costs $`O(N^2\log^2 N)`$ bit steps with these nested counters and elementary index arithmetic. An output tape, or $N$ bits of storage when materializing, is additional. No advice about the instance or randomness is used.

Consequently for **every** exact deterministic separator on all locality-two promised descriptions of this length:

* A bit-probe tree yields a tree on the paired circuits with at most its depth. Answer a constant for free and substitute one original read for any copied bit. Count all observation in preprocessing, including reads outside the truth tables. The uniform transducer's scans are an alternative time bound. For the probe simulation compute addresses from length alone, without first scanning source data.
* A circuit of size $b$ and depth $h$ over any Boolean basis with constants and free fan-out yields a source circuit of size at most $b$ and depth at most $h$ by input substitution. Charge physical gates, with no duplication at reconvergence. This also preserves formula size measured by leaf occurrences. No consistency of outputs on mixed or malformed descriptions is needed.
* One machine running in time $T(N)$ on all strings gives uniform time $`T(N)+O(N^2\log^2 N)`$ after materialization. Layout parameters must be checked for malformed lengths, which can be rejected within the same bound. The mapping can be defined on malformed gate records by copying their fields anyway. Only legal sources need land on the proper promised side. This is a polynomial-time implication, with no claim of linear uniform running time.

A family at any other **fixed** locality with ordinary padded records also fits. Copy each variable name into the low part of a primary name of the ordered source format, extending with zeros. Buffer each argument, supply the truth entries by constant gates whose four bits repeat that entry, and use a fixed binary selection tree on the buffered arguments. A Boolean multiplexer can be written with two ANDs (one input complemented) and one OR. Each coordinate uses $`O(2^K+K)`$ gates. Add output copies, pad to a power of two and apply the map. With $K$ fixed this is still a positive projection of linear printed length and bounded repetition. In the reverse direction two-input tables are special cases of ordered circuits by the same encoding. Thus **for this common-bit decision**, existence of a uniform polynomial-time separator at locality two is equivalent to existence for the ordered general pairs. The transfer concerns descriptions of the same decision. It supplies no lower bound for the general source.

## 5. Adverse tests and verification boundary

The hint attack in [projection.md](projection.md) also applies here. Reserve one extra zero position and let a constant table there name position zero or one, with second name two. Changing this low bit leaves the entire new graph unchanged. In a correlated image obtaining this bit may already require the full source decision. A full-promise separator must also work when it is fixed to zero. For instance the single-path parity examples can first be printed as ordered pairs by the fixed selection templates above. A hint supplied by their original parity source still costs every one of its $B$ probes. The unrestricted substitution proof never assumes a particular separator ignores a hint.

In [components.py](components.py), run `python3 -B components.py`. The first test compares the ideal incidence lists with the original endpoint set on all 3,072 valid pairs of maps on two-bit labels (912 blue, 1,824 red and 336 mixed), and the five three-bit controls including the disjoint cycle and multiple red answers. It uses a representative three-step prefix. The second test instantiates the slot equations for independent shallow graphs with two primary bits and one layer of eight gate bits. It enumerates all single-active-slot states passing the stated event tests, **including incorrect principal tags**. For each of three examples 527,873 candidates give respectively 15, 15 and 22 mutual edges, exactly the predicted lists. These examples include a disabled incoming move, an invalid label advertising an edge, a loop and a path of three edges. The zero-slot loop is handled separately in the proof. The script tests the two graph constructions separately. It does not compile the entire two-stage layout.

[Reciprocal.lean](Reciprocal.lean), checked on Lean 4.19.0, proves the triple equivalence (`guard_pair`, no axioms) and the induction for bidirectional layer updates and for one copy (`Trace.both_updates` and `Trace.one_copy`, `propext` and `Quot.sound`). Run `lean ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-map-cost/Reciprocal.lean` from `lean/`. Primary-input equalities, the level bounds and correct evaluation given all lower wires are hypotheses of the latter lemmas. The slot case analysis, placement, construction of $J$, positive projection and asymptotics are handwritten. All checks here are by the author.

## Comparison and remaining decision

* [Rubinstein, arXiv v2, 29 August 2016, Definition 5.1 and Theorem 5.2](https://arxiv.org/pdf/1606.04550v2#page=22) already gives a linear-time reduction to LocalEndOfALine, using partially populated circuit records and local validity tests. His problem includes failures of neighbour validity and asks for only constantly many changes per step. Here many bits may move in parallel. The intermediate states support *exact* incidence and deliberately include isolated labels.
* [Liao, Sotiraki and Zampetakis, arXiv v1, 8 December 2026, §3.2](https://arxiv.org/pdf/2612.13413v1#page=11) use Local-EOL to obtain constant-locality exact search. [Lee, 16 December 2026, Lemmas 3.1, 3.3, 3.4 and Theorem 4.1, pp. 9–12](https://zenodo.org/records/25293698/files/Main.pdf#page=9) gives locality two and exact correspondence with a quadratic upper bound on width. Lee's decoder copies the original solution coordinates, so colour preservation after coordinate placement is already suggested directly by that result. The three-bit test, trace shift, build and erase slots and source change are prior methods. The current argument proves what it uses and does not rely on external verification of the preprints.
* The proposed difference is the **simultaneous** linear printed length and bit-by-bit positive projection, including the normalization cost. The local stage makes re-evaluation shallow. Starting from an empty phase and disabling the variable rows there removes the need to compute a trace of the original circuit at zero. No optimality claim applies to either construction. Priority remains open.
* In addition to the [search coverage](projection.md#evidence-and-comparison), checked the Rubinstein preprint and the identifiers [FOCS](https://doi.org/10.1109/FOCS.2016.35) and [SIGecom](https://doi.org/10.1145/3055589.3055596) for incoming and outgoing coverage. The FOCS identifier alone did not resolve locally. The SIGecom record merges with the preprint. The statement comparison uses the preprint. External searches for linear width and exact locality did not settle overlap with other editions.

The most consequential independent test would challenge the two layers together, especially the empty-source shift, alignment of variable taps, and reciprocal pairs with a stale partial trace. A lower bound surviving this restriction would still need a source obstruction to arbitrary inspection and sharing on every completion. Query cost by itself is at most the full source length.
