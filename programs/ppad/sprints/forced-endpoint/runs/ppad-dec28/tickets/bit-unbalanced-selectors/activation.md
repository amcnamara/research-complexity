# Count both arguments of a gate when one needs a read

**Intermediate result for lift.** In the selector experiment of [bit-packed-names](../bit-packed-names/packing.md) at `56ba090e8f2df4f3cb0372718aa3bc0c2ac61364`, a position was called regular when it had exactly one occurrence outside a fixed list of reads. We can charge **all candidate positions of its source gate** when one such output coordinate carries many of the gate's positions. They need not be in the same argument. The choice of gate forces a read at that coordinate even if we later vary only the other argument.

## 1. Inherited experiment

Here and below the [joint test](../bit-packed-names/joint.md) and [packing argument](../bit-packed-names/packing.md) are used at the revision above. The following specifies the parts of that experiment needed here.

There are three input label bits and $`s=2^k`$ ordered wires. A fixed literal layout prints two lists on $m=O(s)$ target coordinates, with two $w$-bit names and four truth bits per record, $`w=\lceil\log_2 m\rceil=k+O(1)`$ and $`w\ge k`$ eventually. Each source position has at most three occurrences across the lists, counting both signs. A good source argument position occurs in names in three distinct records. All but $o(sk)$ argument positions are good by [the prior record count on six-edge paths](../bit-leading-length/six.md#the-promised-version-of-the-two-record-test) at `0d67d8af482c7374ab8a398fc4af8a05fabf7211`.

The guarantee used here is correct first bit on every target answer, with a legal and source-valid target, whenever the mutual source graph is a six-edge path from zero and one isolated label. The [source switch](../bit-leading-length/six.md#three-tests-on-eight-labels) uses a table of triples. Ordinary source gates can XOR two entries of the table one bit at a time on the three roles. A later selector copies a chosen earlier gate. By fixing one of its addresses and offsetting the demand by that entry we can independently vary the other. Success gives a red path, and wrong demands confined to one role give a blue path. This also works with complemented XOR and the corresponding demand flip.

Fix small $`\epsilon\gt0`$ and a dyadic fraction $`\tau\le\epsilon^4`$. Use the first $256t$ wires for setup and last $16t$ for tests, where $`t=\tau s`$. Fix an orientation $R$ for the records under observation and $J$ for the opposite list. Choose $t$ selector gates **later** than an entire set $G$ of $`\Omega(s)`$ ordinary gates. In its copied argument each selector has at least $`\eta k`$ good positions with at least two copies in $R$, where $`\eta\gt4\epsilon`$ is fixed. For the comparison here assume only this direction is available. The estimates in this note hold as $k$ grows with these parameters fixed.

Call a name weak if fewer than $`2\epsilon k`$ slots are source argument copies. Use [the common restriction](../bit-packed-names/packing.md#1-fixing-a-family-of-experiments) of the two maps. There is a set $Q$ of $o(s)$ coordinates to which almost all nonweak fields are confined even after programming selectors and controls and sparsely reopening ordinary bits. There are $`O(t/\epsilon)+o(s)`$ exceptional fields. Usable records have no exceptional field or control literal. The candidate pool $M$ consists of good low argument positions in $G$, excluding positions touching weak fields or nonusable records, and those failing [within-record concentration](../bit-packed-names/joint.md#4-concentration-within-records). The exclusions from $G$ cost $`O(\epsilon sk+tk/\epsilon)+o(sk)`$ positions. Each record contains candidates from only a bounded number $`D_0`$ of different source arguments, for fixed $`\epsilon`$.

For a completed injection $z$ of the selectors into $G$, use [the fixed partition into observations](../bit-packed-names/packing.md#2-observations-on-a-completed-injection). It omits unread outputs and combines a reader and its uniquely read children when every leaf read is concentrated in $Q$. It is fixed for each $z$ before any coupling of arguments. Write $`o_z(p)`$ for the set of observations containing position $p$. We use two consequences proved there.

1. Uniformly over $z$, among the positions in $M$ of the selected gates there are $o(sk)$ with $`|o_z(p)|\le2`$. Call them small.
2. For every fixed $`\nu\gt0`$, any bounded-degree graph on selected gates has $o(s)$ edges if every edge admits a matching of at least $`\nu k`$ distinct position pairs from $M$ in one argument per gate, with $`|o_z(p)\cup o_z(q)|\le5`$ on each matched pair. Bounded multiplicities are allowed.

The second test uses a common variable in the two names at each matched pair and keeps the images of the two addresses disjoint. The resulting six table bits face at most five joint tests. The earlier proof covers all choices of the remaining truth data allowed by that experiment and pays for both target vertices and the failed composition test. The matching can use **any** positions satisfying the support bound in the partition fixed for $z$.

### One or two free selectors

Sample $z$ uniformly. Independently leave one uniformly chosen selector free, or choose uniformly among ordered pairs of distinct selectors whose copied arguments touch disjoint sets of $J$ fields. Only $`O(k^2)`$ possible partners per selector are excluded. Reveal the other selectors. Use [the conditional lists](../bit-packed-names/packing.md#3-leaving-selectors-free) with this partial injection.

* $F$ consists of the indices read by weak $J$ names in usable records not touching a free choice, counted once per such name. More precisely omit a name if it contains a copied-argument slot of a free selector. Call a coordinate paid if in $F$.
* The set $B$ contains $Q$, the possible reads of the remaining nonconcentrated names independent of free choices, and the full ranges of the nondominant names touching free choices. The latter cost $o(s)$ coordinates since each sees at most $`k-\eta k/2`$ bits of one free choice and at most one control. There is at most one dominant name per free choice. It contains over half that selector's marked positions, is nonweak, and has no control by construction. Thus $`|B|\le O(t/\epsilon)+o(s)`$. On completion the only possible additional reads outside $F$ and $B$ lie in a set $E$ with at most one index per free selector. This set also accounts for any extra reads of paid coordinates outside $B$.
* The remaining candidates $`M_*`$ are the positions of $M$ outside gates already selected by the revealed choices, with no $R$ occurrence in $B$. This costs an additional $`O(tk/\epsilon)+o(sk)`$. Write $a(p)$ for the number of occurrences of $p$ in $R$ outside $F$.
* A block consists of a usable $J$ parent with at least one weak field and the children at **all** its weak fields. Those fields must have contributed to $F$. Their indices must be distinct, unique in $F$ and outside $B$. Each child must be usable with two concentrated names. Blocks are disjoint in records. If the extra reads avoid paid coordinates, all blocks are combined in the partition for the completed $z$.

## 2. One large unpaid coordinate per gate

For each $`g\in G`$ let $`M_g`$ be its candidate positions in $`M_*`$. For every unpaid $R$ coordinate $x$ let $`l_g(x)`$ count the occurrences there of positions of $`M_g`$. Define

```math
b_g=\max_x l_g(x),\qquad
d_g=\sum_{p\in M_g}a(p)-b_g.
```

Take the maximum as zero if there are no unpaid indices. For $`b_g\gt0`$ choose a maximizing index $`x_g`$ before completing the injection. These are counts of slots. Within a coordinate the slots correspond to distinct positions by goodness.

**Claim.** In either experiment $`\mathbb E\sum_g d_g=o(sk)`$.

For one free selector, condition on the revealed choices. If the free selector chooses $g$, at most $`b_g`$ of its unpaid occurrences can be reached by the extra index. The others are omitted in the completed partition, as none lies in $B$. Each such occurrence makes its position small. This gives at least $`d_g/3`$ small positions in $g$. The chance of every available $g$ is at least $1/s$. The expected number of small positions at the freely chosen selector is $o(sk)/t=o(k)$ by Section 1, because the free index was chosen independently of the uniform injection. Summing the conditional lower bounds proves the claim with one selector.

For two free selectors $i,j$, compare on the same $z$ with leaving just $i$ free. At most $3k$ entries change in $F$. The symmetric difference of the two $B$ sets has size $o(s)$ uniformly, by the nondominant range bound on the fields touched by $j$. Thus $o(sk)$ candidate memberships and unpaid slot incidences change in total, including the gate of $j$. Both the sum of counts and the sum of maxima change by $o(sk)$, since changing one slot changes its gate maximum by at most one. The marginal weight of any $i$ in allowed pairs is at most $2/t$ eventually. This proves the claim for two selectors as well.

## 3. Activating all the positions of a gate

Fix any constant $`\beta\gt0`$. Call $g$ active if $`b_g\ge\beta k`$. Call **all** positions in $`M_g`$ active then. For a block $C$ write $`v_C`$ for the number of active occurrences in its records. We claim that with two free selectors

```math
\mathbb E\sum_C (v_C-2k)_+=o(sk),\qquad x_+=\max(x,0). \qquad (1)
```

The earlier proof counted only positions with $a(p)=1$. Here even a position with $a(p)=0$ can be active.

### Repetitions in a block

With one free selector the expected number of active occurrences repeated within blocks, counting beyond the first copy per block, is $o(sk)$. To prove this let $`D_g`$ count such repetitions from an active gate $g$. It is at most $6k$. On choosing $g$ there are two cases.

* If $`x_g`$ is missed, at least $`\beta k`$ distinct positions in $g$ are small. These need not be the repeated positions.
* If $`x_g`$ is hit, the extra read is spent outside $F$. All blocks are combined. At least $`D_g/3`$ positions in $g$ are small by repetition.

Thus the chosen gate supplies at least $`\min(\beta/6,1/3)D_g`$ small positions. The same conditioning as in Section 2 proves the assertion.

When passing to two free choices compare to the one-free experiment with threshold **$`\beta/2`$**. Except on $o(s)$ gates, a maximum of at least $`\beta k`$ with two free choices was at least $`\beta k/2`$ with one, by the bound on changed incidences. Only $o(s)$ blocks can appear or disappear. Each changed field affects its own parent and each coordinate with changed multiplicity or changed membership in $B$ can affect at most one block in each list by uniqueness. Adding $o(sk)$ for changed candidates, blocks and threshold exceptions proves the repetition bound for two choices.

### Distinct positions and the two ways of matching

Fix $`\xi\gt0`$. For every block containing at least $`(2+\xi)k`$ distinct active positions, choose two distinct active gates $g,h$ contributing at least $`\nu k`$ distinct positions each in a single argument, for a fixed $`\nu\gt0`$. Indeed at most $`3D_0`$ arguments are represented. Take a largest one, then remove its whole gate (at most $2k$ distinct positions) and take a largest remaining argument. Choose an order in advance. Call it a success if the free selectors choose these two gates in that order.

Consider a success after completion. If either maximizing index is missed, one of the selected gates has at least $`\beta k`$ small positions. In the other cases we can use a matching.

1. If $`x_g=x_h`$, this record contains at least $`\beta k`$ distinct candidates of each gate. For each, one argument supplies at least half. Match them **at that record**, even if these arguments differ from those proposed in the block. Each matched pair shares an original record, which belongs to at most one observation. The union of supports has size at most five.
2. If $`x_g\ne x_h`$ and both are hit, both available extra reads are outside $F$. Every block is combined. Match the originally proposed positions within the block. The shared observation again gives a union of size at most five.

In the first matching case the common unpaid record and the paid block can be different. Demanding that the two arguments used to force a read also be the ones tested in the block would lose the result.

### Counting successes in one partition

For fixed completed $z$, all successful blocks belong to one disjoint collection of possible blocks. Take usable parents whose weak fields point to distinct children read just once among **all** weak fields of usable records at this $z$. A missing weak field from $F$ touching either free choice can read only in $B$ because it cannot be dominant. Thus no such field can share a successful child. This holds even if a nonweak extra read bypasses a parent.

Each gate contributes at most $6k$ occurrences over these disjoint blocks. Since each proposed gate contributes at least $`\nu k`$ in its proposed block, and each block has $O(k)$ slots, the multigraph of successes has bounded degree. Indeed the ordered gate pair fixes the ordered selector pair by injectivity. By Section 1, only $o(s)$ gates have at least $`\beta k`$ small positions. Thus there are $o(s)$ successes due to a missed maximum. Every other edge has the matching property with a fixed positive threshold, say $`\min(\nu,\beta/2)/2`$ for large $k$. There are only $o(s)$ such successes as well.

There are $`\Omega(s^2)`$ allowed ordered selector pairs. Averaging first over pairs given $z$ therefore gives $o(1/s)$ expected successes. Conditional on a partial injection, each proposed ordered gate pair has chance at least $`1/s^2`$. Hence the expected number of blocks exceeding the distinct threshold is $o(s)$. These blocks have $O(k)$ slots each. The others have excess at most $`\xi k`$ each before repetitions. Using the repetition bound and taking $`\xi`$ arbitrarily small proves (1).

## 4. Unpaid occurrences beside a weak field

Say a record is mixed in its **name slots** when exactly one name is weak. This use of the two field types is unrelated to the colours of endpoints. For each gate let $`h_g`$ be its number of unpaid candidate occurrences in such $R$ records. Let $`z_g`$ count its candidate positions with $a(p)=0$ when it is active and be zero otherwise. Then

```math
\mathbb E\sum_{g\in G}h_g
\le \mathbb E\sum_{g\in G}z_g+
O\big((\epsilon+\beta)sk+tk/\epsilon\big)+o(sk). \qquad (2)
```

In fact for an active gate put $`L_g=2k-|M_g|`$. If a maximizing record is not of the indicated type, $`h_g\le d_g`$. Otherwise $`b_g\le w`$, because all candidate slots avoid weak names. Since at most $`b_g+d_g`$ candidate positions have even one unpaid occurrence,

```math
h_g\le b_g+d_g\le z_g+L_g+2(w-k)+2d_g .
```

This also holds in the first case. For an inactive gate $`h_g\le\beta k+d_g`$. Sum over $G$. The total of $`L_g`$ is bounded by the exclusions in Section 1, including the gates selected by the revealed choices. Use $w-k=O(1)$ and Section 2. This proves (2).

For example, consider a gate with $2k$ candidate positions, the first $k$ with one unpaid copy each in the same record beside a weak name and the last $k$ with none. The last $k$ positions are exactly what pays for the first $k$ in (2). They would be absent from the old regular count.

## 5. Checks

[Gate.lean](Gate.lean) proves the local incidence estimates. For a gate with lists of at most three unpaid indices per position, `Suffix.largest` bounds the mass away from a maximum by three times the number of positions missed by a single extra index. When there is no extra read any one index gives a lower bound on misses. `paired` gives the two-index case split and `half` checks the active-gate arithmetic of Section 4. From `lean/` with Lean 4.19.0 run `lean ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unbalanced-selectors/Gate.lean`. The reported axioms are `propext` for `allHits`, `propext` and `Quot.sound` for `offCentre`, `largest` and `half`, and `propext`, `Classical.choice` and `Quot.sound` for `paired`.

Run `python3 -B gate_check.py` here. The [script](gate_check.py) checks all four-position profiles allowing exclusions and arbitrary subsets of three unpaid records, two with only two available slots each. There are 15,684 completions with one or zero extra reads, including 1,836 underlying profiles with tied maxima. With no exclusions and no mass off the maximum, 20 profiles still require credit from fully paid positions. In the two-gate check, 279 cases miss a maximum, 33 share a hit maximum and 12 use both extra reads outside the paid coordinates. These are local author checks. The matching, expectation bounds, inherited rectangle test and their application remain handwritten.
