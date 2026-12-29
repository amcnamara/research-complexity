# Two disjoint sets of addresses and whole records

Even if the varying fields can address $2m$ different coordinates, there is a second class of printers with

```math
                             n\ge (3-o(1))m .
```

Use the [literal model](uses.md), normalised crossings, exact subdivision plus isolates and [balanced old records](controls.md). The additional condition concerns **only the names in the target successor**. Fix two injections $`W_S,W_P`$ of the old indices into the target coordinates with disjoint images. In each successor row choose one of the following.

- Give both fields fixed addresses.
- Copy the pair of names from one old record of list $`h\in\{S,P\}`$. A name $x$ becomes $`W_h(x)`$ using a literal layout on that name alone. Permit exchanging the two fields.

Allow arbitrary row placement, including outside the two images, omitted records, repeated records and arbitrary literals elsewhere, even in the truth tables. The target predecessor is unrestricted within the literal model. The proof works with the same source edge and either one or three old edges. It uses no concentration hypothesis on successor addresses beyond the two injections.

## Separate the old uses

In the [absorbing triple](controls.md#a-zero-supply-that-absorbs-one-arbitrary-use), interchange $S$ and $P$ throughout the triple to absorb an arbitrary core use in $S$ instead of $P$. Swapping the two words in the proof forces all six bits to zero. The counts in total do not change. Reserve half the triples, up to rounding, for each direction, before fixing any loads. We will prescribe the direction of only a small portion of the missing uses. Assign the remainder arbitrarily to fill both quotas.

Use the ordinary segment, copies, fixed tables, common witness $r$ and tag $t$ of the [earlier tests](reach.md#tests-with-one-common-witness). Include the [two-exchange tests](controls.md#two-exchanges-control-the-existence-of-a-path), which impose no restrictions on the directions of the added uses. The switch tests below use the default flag and enable the witness, leaving any unused gates and banks disabled. Add an aligned bank of $s$ signals **below** the ordinary segment, with $s$ and $k$ as in [the allocation](controls.md#one-set-of-tables). Each bank record in both maps is an XOR of two distinct dedicated supplies, allowing $`0,r,t\oplus r`$. These values agree at both words. Reserve $`O(s)`$ low and high core zeros and high tag copies. All nondefault ordinary inputs here are core addresses. Provide at least $s$ holes per direction of absorption, adding unused core zeros if necessary. This still costs $`O(s)`$ including the triples. Thus the tests share one truth vector and the layout sees it first.

## Which copied rows can be protected?

Call the paired target coordinates $`W_S(x),W_P(x)`$ mates. A region is usable if it does not contain both mates of any index. Inside such a region, if $`W_h(x)`$ occurs, one can put every spare old reference to $x$ in the opposite list. This is why the [single-bank obstruction](lift.md) does not apply here.

Suppose $`n+10b\le3m`$ for $`b=\lfloor\rho m\rfloor`$ with $`\rho`$ fixed and small. Let $M$ count omitted old records, $d$ copies beyond the first of represented records and $e$ rows with both names fixed. Then

```math
                          n+M=2m+d+e .
```

The [omission estimate](uses.md#one-or-three-edges-suffice-for-the-successor) gives $`M=o(m)`$. Indeed each omitted ordinary record loses $2k$ counted positions from the successor name fields, and only $`O(m)`$ positions can occur in the remaining bits. There are $`O(s)`$ other old records. Assume $`2M\le b`$.

Draw arrows only for the $e$ fixed rows, from each address read to the output row. Mark the colour coordinate and every vertex of outdegree above $`\lceil100/\rho\rceil`$. Apply the [fixed-read removal](../bit-bounded-old-names/width.md#2-stop-the-propagation-through-fixed-fields) at `c30f4e5ade2d1ffea50403ae3de8a8334c8beb5e`. In brief, keep marked vertices or those with an arrow into the current set. Starting with all vertices, choose a round with at most $b$ further losses among the first $`\lceil n/b\rceil`$ rounds. There are at most $b$ marks. If the current set contains $c$ copied rows and $u$ fixed rows,

```math
                           c+u\le2u+2b .
```

Every survivor of the next round except the marks uses a distinct fixed read inside the current set. Outside the set, call rows safe. Every arrow out of a safe row leads to a safe row removed strictly earlier. The set reached from a safe row, including itself, has bounded size. Each vertex belongs to boundedly many such sets by the depth bound and indegree at most two. All bounds here may depend on $`\rho`$.

### A pairing lemma for the safe rows

Among safe copied rows, at most $`e-u`$ have a reachable set containing a pair of mates.

Consider a weakly connected component of the safe graph with $a$ copied rows and $f$ fixed rows. If $`a\le f`$ the claim holds in that component. Otherwise the number of arrows is at least $`a+f-1`$ and at most $2f$. Thus $`a=f+1`$, the underlying graph is a tree, and every fixed row has two incoming arrows in that tree. We need just **one** copied row whose reachable set has no pair.

For a single vertex this holds. In a larger tree remove a sink $z$. It has two incoming arrows, so removal produces two smaller trees of the same kind. Choose a part missing the mate of $z$, or either part if $z$ is unpaired. By induction it has a copied row with a reachable set containing no pair inside that part. Restoring $z$ can add at most $z$ itself to this set, since both arrows point into the sink. The restored set still contains no pair. This proves the lemma by summation. It allows many fixed rows to share inputs.

### Selecting ordinary records

Discard omitted and multiply represented old records, those whose unique copies are retained in the removal procedure, and those ruled out by the pairing lemma. Discard also

- all records outside the ordinary segment and all whose safe reachable sets contain a bank address of a nonordinary index,
- every ordinary record for which at least $`k/3`$ low digits in the positive slot have occurrences outside the successor name fields **within the successor print**, including headers.

The last two exclusions cost $`O(s)+O(m/k)=o(m)`$ by bounded reverse reachability and the number of non-name positions. Taking these costs to be at most $2b$, the number $`L_0`$ of discarded records satisfies

```math
           L_0\le M+d+c+e-u+2b
                \le 2M+n-2m+4b
                \le m-5b .
```

There remain at least $5b$ records from **each** old direction. Give each remaining record its reachable set of target rows and the set of old indices consisting of its own index and all indices represented by bank addresses in that reachable set. Each set is bounded and each row and index occurs boundedly often. Select $`\Omega(m)`$ records from each direction with the target sets disjoint and also the index sets disjoint. Indeed alternate directions greedily, discarding only a bounded number at each choice. In particular a selected index can have a bank address in its own set. It cannot occur in another selected record's set.

## A reciprocal test with exact loads

Use two records of opposite lists, at distinct old indices $`i\lt j`$, and a third selected record to mask an exchange. Let $h$ be the list of the lower record. At the lower and upper records take respectively

```math
                   D(A,j),\qquad D(i,Z)
```

where $`D(a,b)=a\land\neg b`$, $Z$ is a high core zero and $A$ denotes a low bank signal. The two ports make the mutual-pair equations for these outputs

```math
     x=A\land\neg y,\qquad y=x\land\neg0 .
```

These are soluble exactly for $`A=0`$, with $`x=y=0`$. Put the other records of the two indices at zero by $D$ on low and high core zeros. At the mask use its positive column with a high tag companion. The mask is always zero since all bank values vanish at tag zero.

Choose a low level not copied into successor non-name positions for either the lower record's or the mask's positive slot. Fewer than $`2k/3`$ levels have been excluded. In the aligned bank use two fresh addresses differing only at that level. The idle address supplies zero. For a demand $`a\in\{0,1\}`$, the other supplies $r$ for $`a=0`$ and $`t\oplus r`$ for $`a=1`$. Exchange these names at the lower and masked records to activate the demand. The bank wiring stays unchanged. Exactly two old digits change, the load vector stays fixed, and at tag one the condition becomes $`r=a`$. This is the zero-output orientation of the [reciprocal test](../bit-bounded-old-names/controls.md#reciprocal-switches) at the same pin.

Use two such triples of records for each switch, one per demand. There are enough records to take $`A_0=\lfloor\lambda s\rfloor`$ switches for a sufficiently small fixed $`\lambda\gt0`$. For each requested level there are $`s/2`$ disjoint bank pairs, so the fresh choices can be made greedily even for different levels. Let $R$ for a switch be the union of its six reachable sets. Across **all** switches the protected addresses contain at most one mate per old index.

We now pay for every old read.

1. Clear both records at every selected index, every index represented by a protected address and their immediate ordinary neighbours using low and high core zeros. Install the specified records. All unmodified ordinary rows vanish by increasing order of their positive inputs. The only remaining core reads of indices represented by protected addresses are reciprocal ports. The readers of such a port belong to its own switch, and each has only one successor copy.
2. Each selected index has at most one port use. Other core loads are within four by the [supply construction](controls.md), with fresh companions. Each active or idle address in a low bank pair has one user. Every represented old index $x$ with $`W_h(x)`$ protected has all its missing uses assigned to triples absorbing in the opposite direction. There are at most a constant times $`A_0`$ such uses by the reachability size bound. Choose $`\lambda`$ small enough that either quota suffices, including all neighbour and auxiliary costs in the allocation. Fill the rest freely. This assignment is identical on all settings.
3. At tag zero the only edge is the common source edge. At tag one every ordinary bit is forced to zero on both words and every demand must pass for the **same** witness. Conversely for each passing witness the controls supply exactly one detached blue–red–blue path. Both red incidences agree because the ordinary data vanish, the witness agrees across an edge and all other data are as in the controls. There are no further mutual edges.

Set all switches idle except two asking for $a$ and $`1-b'`$ respectively. The four settings have one edge for $`a=b'`$ and three otherwise. Every varying printed successor position under a single switch change is in its own $R$. Every fixed read of a protected coordinate outputs in the same $R$ by closure. Every copied read of such a coordinate also outputs there by the port and deficit assignments. Thus the successor iterates from zero agree outside this region when changing only that switch. The colour coordinate lies outside every region.

Apply the [predecessor lists and crossing argument](reach.md#safe-exchanges), with the identical list bound since there are two active settings per switch and an idle choice. Here $`A_0(A_0-1)\gt n(3+5C)^2`$ for large $m$ and record length $`C=O(\log m)`$. Off the diagonal the source path spends all the common crossings while a separate path still needs two. This contradiction proves the bound as $`\rho`$ can be arbitrarily small.

## Verification and limit

[Banks.lean](Banks.lean) checks the tree induction on the recursive sink decomposition, the component and loss arithmetic and the reciprocal Boolean equations. Its five axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The graph decomposition, selection, allocation, application to the print and asymptotic argument are by hand.

[banks.py](banks.py) checks $`54{,}527`$ topologically ordered trees with partial pairings through four copied rows, with exactly one surviving row in $`2{,}445`$ cases. It builds $144$ complete old prints with both orientations of the ports and mask, four distributions of protected addresses, $`1{,}581`$ coordinates, $`6{,}324`$ reads and $`82{,}212`$ bits each. It uses [the parser](balanced.py) with both triple directions and enumerates a bit for each reciprocal pair. There are $32$ prints with one edge, $96$ with three and $16$ idle diagnostics with five.

A successor row that draws from different old records need not contain a reciprocal port along with the changing digit. A field made from parts of several names may also read a protected address even when both constituent names individually avoid it. Neither inference is used for unrestricted projections.
