# The cost of printing two local maps with shared preparation

**Candidate for lift and sharing.** The lower bound survives. One fixed nonuniform DAG of $o(L)$ arbitrary binary gates, even with free signs and unbounded fan-out, leaves the necessary target length at $`N\ge(40/11-o(1))L`$ when at most $3L$ raw literals are printed. The target label still needs $`m\ge(20/11-o(1))s`$ bits. This uses ordered sources and a guarantee on every answer on six-edge controls. It does not establish optimality of the constant.

In fact, allow any functions of one common fixed set $V$ of $o(L)$ source positions at the prepared slots. Count separately the direct literal slots copying positions **outside** $V$, with total $`U_0`$. I obtain

```math
33N+32U_0\ge(216-o(1))L. \qquad (1)
```

The proof extends [the aggregate-use bound](../bit-aggregate-uses/budget.md) at `511efbe4a1e339acc39bbea516fdce6ac18ecaee`. Applying its conclusion directly after fixing $V$ would leave an unproved hypothesis. The fixed print need only work on the corresponding slice of valid sources. In particular, a single prepared digit on each selector could put half the ordinary gates beyond its reach. [Changing selectors](switching.md) supplies the replacement argument.

## 1. Exact model and cost

Three input bits precede ordered two-input gates on a total of $`s=2^k`$ wires. Each gate prints two $k$-bit names of earlier wires and four truth bits. The last six wires give two maps $F,G$ on three-bit labels. The mutual edge relation is $`x\to y`$ if $F(x)=y$ and $G(y)=x$. Require $G(0)=0$, $`F(0)\ne0`$ and $G(F(0))=0$. An answer is a nonzero label with just one incident direction. A loop has both. Red means the first bit is one.

For each size, one fixed print layout supplies the two maps $S,P$ on $m$-bit labels with the same conventions. Each output record has two names of label coordinates and a four-bit table. Require legal names, a valid target and the source answer's first bit on **every** target answer whenever the valid source consists of a six-edge path from zero and one isolated vertex. There is just one source answer. The target can have many. A signed endpoint correspondence preserving colours on all valid sources would suffice. There is no error or randomness in the print. All random choices below are proof devices.

Put $`w=\lceil\log_2 m\rceil`$, $K=sk$ and $M=mw$. Count the following resources.

```math
\begin{aligned}
L&=(s-3)(2k+4),\qquad N=2m(2w+4)=U_0+U_V+H_{\rm tap}+H_{\rm const},\\[0pt]
U&=U_0+U_V,\qquad
2g=r_{\rm raw}+r_{\rm prior}+r_{\rm const}.
\end{aligned}
```

* $U$ counts signed direct source pins in both target lists. $`U_V`$ counts those in $V$. Each repetition costs one. The budget is $`U\le3L`$.
* $`H_{\rm tap}`$ counts every target use of a prepared output including repetitions and either sign. $`H_{\rm const}`$ counts all constant slots. Both names and all four truth entries cost space, including unused entries, padding and auxiliary records. Each additional record costs $2w+4$ at the actual final width. Any extra label coordinate adds a record to **each** list and can increase $w$ for every record.
* In the DAG model $g=o(L)$ is the number of physical gates. The $2g$ ordered inputs are raw literal contacts, earlier output contacts or constants, counted with repetition. Signs and fan-out need no new gates. Direct source contacts including preparation total $`U+r_{\rm raw}`$. A truth-table listing of the gate functions takes $4g$ bits. This gate bound does not imply that writing all connection indices takes $o(L)$ bits.
* Let $V$ be the union of the raw positions on these gate inputs. Then $`|V|\le r_{\rm raw}\le2g=o(L)`$. Induct over the topological order. Fixing $V$ fixes both inputs to the first gate, then both inputs to each subsequent gate from the same raw positions and the previous values. All taps stay fixed simultaneously, irrespective of their count. This proves reduction to the common-set version. One may use any such common set in that version, even if computing the functions on it is expensive.

By (1), $`U_0\le3L+o(L)`$ suffices for the claimed factor. With $`U\le3L`$, at least $(7/11-o(1))L$ slots are constants or taps combined. The argument gives no corresponding lower bound on constants alone. Even with no use budget, $`U_0\le N`$ gives $`N/L\ge216/65-o(1)`$ and $`m/s\ge108/65-o(1)`$. We justify the width conversion below.

## 2. Which positions can be reopened

Work on a subsequence with $N/L$ bounded. Thus $m=O(s)$, $`w\le2k`$ eventually and $`U\le AK`$ for fixed $`A\ge1`$. The argument also applies with an arbitrarily large fixed bound on $N/L$. We first check the structural ingredients from the earlier proof.

### Choosing controls after seeing the preparation

Use [the large pool and smaller table](../bit-aggregate-uses/pool.md#1-a-large-pool-and-a-smaller-table) and [the ordered six-edge wiring](../bit-leading-length/six.md#wiring) at `0d67d8af482c7374ab8a398fc4af8a05fabf7211` for the latter. Choose small dyadic fractions $`\rho,\tau`$ in that order. Let $`b=\rho s`$, $`B=\lceil A/\rho\rceil`$, $`t=\tau s`$ with $`\tau\le\rho/(1000(B+1))`$. Reserve the first $256b$ wires for the pool, decoder, aligned table and padding, and the last $16t$ for comparisons and outputs.

The control pool in $[2b,130b)$ contains $`128b\log_2 b\ge64bk`$ candidate first-argument digits eventually. Disallow $V$ at cost $o(K)=o(bk)$, all positions used directly more than $B$ times at cost at most $bk$, and up to $t$ forbidden target names at cost at most $tw$. Greedily choose $6t$ positions on distinct gates. Each choice costs at most $k+Bw$ further positions by the same-gate ban and by forbidding a second distinct control in any target name. Thus the exclusions fit. This concerns direct copies only. Prepared slots never vary with controls.

A chosen digit $j$ chooses between wire $b$ and $`b+2^j`$, fixed zero and one. The table at $[192b,192b+t)$ uses $3t$ controls. A selector copies an earlier ordinary XOR of two table addresses. Its two role bits and comparison bit use three more controls. At role $r$, offset a demand by the table bit in role $r$ at the frozen address. The comparison then tests exactly the other address. Code $11$ disables a selector. All correct comparisons yield a red path. A nonempty set of errors confined to one role yields a blue path. No change to source truth entries is needed.

### Three different records and concentration within records

Call positions outside $V$ external. The [two-record test](../bit-aggregate-uses/pool.md#2-the-two-record-test-needs-a-support-bound) applies to external argument positions counting only direct slots. Indeed if at least $`\delta K`$ such positions touch at most two records, take $`\rho`$ small compared to $`\delta`$, then $`\tau`$ sufficiently small. The losses for ends, selectors, high digits, target truth slots and records touching any control are

```math
O\big(bk+tk+(k-\log_2 t)s+m+Btk\big).
```

At least half the failing positions remain. There are $t$ earlier gates with a linear number in one argument apiece. Choose them by fixing the last $t$ middle selectors **before** reopening those positions or programming controls. Every digit in $V$ now has a fixed legal value. The table address block is aligned, so low ordinary digits in $V$ can simply be fixed to zero. Other gates and unused digits take their prescribed or fixed values. The taps are constants throughout this experiment, including when table, roles and demands vary. Thus the signed literal test on these words, with no erasures, is unchanged. It contradicts the [promised test](../bit-leading-length/six.md#the-promised-version-of-the-two-record-test). Deleting also positions touching target truth slots costs $O(s)$.

Consequently all but $o(K)$ argument positions have direct occurrences in names in three different records, counting only external positions. Thus $`4mw\ge6K-o(K)`$, $w=k+O(1)$ and $`w\ge k`$ eventually. A good position is external with exactly three direct occurrences, all in names in distinct records. Let $`P_3`$ count these. Call an external argument position moderate if it has at most six direct copies. Write $`F_6,H_7`$ for counts of external argument positions with four through six and at least seven uses. Then

```math
D=2K-P_3=F_6+H_7+o(K),\qquad
U_0\ge 3P_3+4F_6+7H_7\ge6K+F_6+4H_7-o(K). \qquad (2)
```

Here the omitted positions include at most $`|V|`$ touched argument bits and the $6k$ input-wire difference. Under the cap, $D=o(K)$, and $`U-3P_3=o(K)`$ includes **all** raw pins to $V$. There can still be many taps.

We will also use the [within-record conclusion](../bit-packed-names/joint.md#4-concentration-within-records) at `56ba090e8f2df4f3cb0372718aa3bc0c2ac61364` with any fixed tolerance $`\epsilon`$. After omitting at most $`\epsilon K`$ good positions, every record meets the remaining ones in at most a constant $`D_0`$ different source arguments. To transfer it, suppose there were $`\epsilon K`$ violations of the earlier property that each of a position's three records carries linearly many distinct positions of its argument. Use the same separate experiment as above with $`\delta=\epsilon`$ and just these good positions. Once again the selectors are fixed first. At three designations a surviving variable would already touch three such large records, by the fixed fraction retained in each designation. With at most two designations the grid argument gives a contradiction as in [the aggregate adaptation](../bit-aggregate-uses/budget.md#candidate-positions). Only good external positions are variables in that proof. The large records give the stated $`D_0`$ by their $O(k)$ slot capacity. This preliminary experiment makes no choice for the two main tests.

## 3. One restriction for both directions

If $`P_3=o(K)`$ then $`U_0\ge8K-o(K)`$, so (1) follows even from $`N\ge U_0`$. Otherwise pass to a subsequence with $`P_3\ge c_0K`$ for fixed $`c_0\gt0`$. Fix sufficiently small $`0\lt\epsilon\lt1/65536`$ depending on $`c_0`$, and put

```math
\gamma=\sqrt\epsilon,\qquad \eta=\gamma/16\gt4\epsilon,\qquad
\alpha=\eta/16,\qquad \lambda=\epsilon/128.
```

Use $`\mathcal E`$ for errors of size $`O(\gamma K)+o(K)`$, with the big-oh constant uniform for small $`\epsilon`$ given the bound on $N/L$. The little-oh terms are taken at fixed parameters.

A name is weak when fewer than $`2\epsilon k`$ slots are direct copies of moderate positions. A full record has no weak name, a mixed record exactly one. Count good slots in list $R$ by $`n_R=\ell_R+c_R+q_R`$ for full records, nonweak names of mixed records and weak names respectively. Let $`W_R`$ count weak names and $`X_R`$ count all nongood slots in nonweak names, including taps. Define $`u_R=2M-n_R`$ and use the same notation for the opposite list $J$. Then

```math
\begin{aligned}
n_R+n_J&=6K-3D,\qquad u_R=wW_R+X_R-q_R,\qquad q_R\le2\epsilon kW_R,\\[0pt]
X&=X_R+X_J\ge4F_6-\mathcal E. \qquad (3)
\end{aligned}
```

Indeed only $8m$ truth slots and at most $`2\epsilon k(W_R+W_J)`$ moderate slots in weak names can escape the last count among copies of $`F_6`$ positions.

### The selectors

Use $`\rho\le\epsilon^4`$, $`C_1=\lceil32A/\gamma\rceil`$ and $`0\lt\tau\le\rho/(1000(B+C_1+1))`$ dyadic as in Section 2. Apply [the two interval cuts](../bit-aggregate-uses/budget.md#two-selector-intervals) to the good positions as defined here. Exclude from selector service gates with over $`C_1 k`$ direct copies of their two arguments combined, and also gates having more than $`\alpha k/2`$ digits of either argument in $V$. These exclusions cost at most $`\gamma s/32+o(s)`$ gates, since the latter count is at most $`2|V|/(\alpha k)`$. They still may be chosen as ordinary gates.

For precision, take the shortest middle suffix with at least $`\gamma K`$ good positions. At least half that many have two or three copies in the same list $R$. With these as marks, there are at least $`3\gamma s/16`$ gates with at least $`\eta k`$ marks in one argument, before the exclusions. Gates with fewer marks in both arguments account for at most $`2\eta K`$ positions, and each remaining gate supplies at most $2k$. Use the earlier middle gates for $H$. If at least $`3\gamma K`$ good positions in the middle have majority $J$, use the shortest suffix containing $`\gamma K`$ such positions and its earlier interval $H'$ for the other direction. Otherwise put $`H'=\varnothing`$. Take $t/2$ distinct selectors from each supply when both are needed and $t$ from the first otherwise. Remove all selectors from both earlier sets. Each nonempty family has $`\Theta(s)`$ selectors and enough earlier gates for an injection, since the first cut leaves at least $`(c_0-O(\gamma))K`$ good positions and the second, if used, at least $`2\gamma K-2k`$ positions of its majority.

Parentheses restrict counts by source gate, with complements among all gates. These cuts give

```math
n_R(\bar H)+n_J(\bar H)\le\mathcal E,\qquad
2n_J(\overline{H'})\le\ell_R(\overline{H'})+c_R(\overline{H'})+\mathcal E . \qquad (4)
```

In the second inequality all but $`\mathcal E`$ omitted good positions have at most one $J$ copy, hence at least twice as many $R$ copies. The weak loss is $`q_R`$.

In each selector choose the marked side as its copied name, set the other side and all source truth bits, and mark its good positions with the required majority. There is at most one direct copy per mark in its opposite list. Forbid a name of that list containing over half its marks when choosing the controls. Such a name is unique if present and is nonweak. Thus at most $t$ names are forbidden. The controls avoid $V$ as above.

### When the pattern is fixed

In a copied selector name specify exactly the columns in $V$. Draw uniform injections for the two families independently, allowing overlap between their images. Use the same pair in both experiments and disable the opposite family by role $11$. A **pattern** consists of the values of all specified columns in both injections. Fix all ordinary low digits except the moderate ones at legal table addresses and fix the aligned high digits. All remaining available low digits are external. Every position in $V$ is now fixed given the pattern, since the prefix, suffix and comparison wiring can vary only at the chosen controls. In particular, given a pattern **all taps in both lists are constants before the bias argument**.

Choose a single restriction deterministically for each feasible pattern, for example the first successful one in a fixed order. No other information from either injection is used in choosing it. Here are the checks for [the simultaneous bias argument](../bit-aggregate-uses/budget.md#bias-before-choosing-the-selectors-addresses).

1. Put aside nonweak fields containing fewer than $`\epsilon k`$ available slots or more than $`\lambda k`$ direct control or selector slots. For the first test there are $O(bk+tk)+o(K)$ moderate slots outside the available range because each moderate position costs at most six and the high part of an ordinary address has fixed length. For the second test there are at most $`C_1tk+6Bt`$ slots in total. Thus $`O(\epsilon s)+o(s)`$ fields are set aside. Indirect occurrences have already been fixed, even if one tap appears in every record.
2. Temporarily fix the remaining selector and control digits. Colour fields sharing an available bit differently, using at most $5w+1$ colours. Choose independent uniform templates per colour. Each available variable chooses an owner uniformly from its slots in these fields and matches the signed template bit there. As in the cited calculation, each field has mean agreement at least $`w/2+\epsilon k/12`$ and variance at most $14w+w/4$. The owner count has variance at most $w$. Conditional on owners and other templates, each template bit is in at most seven comparisons and each comparison uses at most two bits. Frozen taps do not enter the dependence count.
3. Some assignment misses $`w/2+\epsilon k/16`$ agreements in only $o(s)$ fields. Allow up to $`\lambda k`$ selector and control changes and $`\lambda k`$ reopened slots per remaining field. There are still $`w/2+\epsilon k/24`$ agreements or more. The union of these sets of legal names over the templates gives $Q$ of size at most $`(5w+1)2^w\exp(-2(\epsilon k/24)^2/w)=o(s)`$. This holds throughout the pattern.

Call the covered fields concentrated, the remaining nonweak fields exceptional. A usable record contains no exceptional field or direct control, including in truth entries. There are $`O(\epsilon s)+o(s)`$ nonusable records. For each family keep a pool $`\mathcal P`$ of the good low ordinary positions in its earlier set, omitting those touching weak names or nonusable records or lost to within-record concentration. Losses total $`O(\epsilon K)+o(K)`$ because weak fields contain at most $`2\epsilon k`$ good slots. Freeze all ordinary positions except the pool positions to be sparsely reopened in an individual test. A weak name of a usable record is fixed throughout either test for the same completed injections. This assertion allows arbitrary multiplicities of raw bits inside $V$, heavy external bits and tap outputs.

## 4. From completed observations to a common count

Use [the switching lemma](switching.md) at `0e57a87393e632eee1bd9c237dedf317def8891b`. We check its hypotheses in either orientation, using $R$ locally for the observed map and $J$ for its opposite.

At a completed state $z$, allow every concentrated field to read anywhere in $Q$. A nonconcentrated name cannot vary on reopening because it contains no pool position. It has at most two possibilities over controls. Let $`F_z`$ consist of **all** weak reads of usable $J$ parents. Add to $Q$ the legal possibilities of every other nonconcentrated $J$ name to obtain $`B_z`$. Its size is $`O(\epsilon s)+o(s)`$ by nonusability and the control rule. Discard from $`\mathcal P`$ any positions on gates already selected in this family or with an $R$ occurrence in $`B_z`$. This costs $`O(tk+w|B_z|)=O(\epsilon K)+o(K)`$ positions. These discards are only for charging at $z$. For tests of selected gates at any completion retain the larger pool $`\mathcal P`$.

### Completed tests and the promise

Use the [completed partition](../bit-packed-names/packing.md#2-observations-on-a-completed-injection) and [joint test](../bit-packed-names/joint.md#3-joint-test-lemma) at the packed revision in Section 2, and [the separately retained full record](../bit-two-child-charge/bypass.md#4-when-a-child-has-a-weak-input) at `c8b5402f3116b5c216dd0666f8b8ca274366ee53`.

* Outside $Q$ omit unread coordinates and combine uniquely read usable full children with their usable parent when all its weak fields qualify. Each combined observation uses only the old vertices on $Q$. Call a position small if it has at most two observations. Every pool position whose record disappears or whose two records combine is small. Two tied positions sharing a combined observation have at most five. They have at most six original records together.
* In an extended block keep separately the usable full $J$ record $U'$ at the mixed child's weak input. In the designated parent's evaluation at an old mutual pair $R(x)=y,J(y)=x$, use $U'(y)$ for that input. At agreement the separate check forces its updated value at $y$ to equal the old bit of $x$, so the parent is evaluated through the actual updated child outputs on $x$. This record can serve many blocks. The proof thins proposed words by excluding dependencies on other words in each designated parent, two children and outside record. There are at most $`4D_0`$ represented pool arguments there, giving bounded average degree in every induced subgraph of the proposed words. A linear subcollection survives. The outside record remains a separate observation, and the parent already observes every variable of the designated word via a child.
* A linear collection of such words with linear supports in one argument each could be thinned for the $`\lambda k`$ limit by sampling at rate $`\lambda/10`$ and dropping variables meeting overloaded fields. At most six slots per variable give variance at most $6w$ in a field and total expected trimming loss $o(K)$. For paired words reserve a sampled column in one member to separate the two address images, fixing the same column oppositely in the other, losing at most two variables. This touches only sampled variables on the changed side. Fixed positions inside $V$ need never change.
* The hit witness has $S(u)=v,P(v)=u$, first bit of $v$ one and $`P(S(v))_j\ne v_j`$ for some $j$. On a red hit a sink exists at the end of the path from zero. Agreement of observations and the [at most nine original pins](../bit-packed-names/joint.md#2-substituting-outputs-in-a-mutual-pair) preserve a red sink. The joint functions are fixed over at most $`2^{2|Q|}`$ choices of the old vertices on $Q$ **before roles**, since all leaves of combined tests are concentrated and every record touching reopened variables is control-free. An original record with one varying name can be tested by that read alone. For one with two varying names use the output. The taps introduce no additional choices. In particular the pattern is already fixed in this test. We never take a union of filters over patterns. Thus a single address has three requested table bits and at most two joint tests, or a pair has six requested bits and at most five tests. The remaining checks are one-sided after the partition, controls and pins. Illegal local reads can fail those checks. Each grid cell has a legal completion by giving correct demands. A nonempty error confined to one role gives a promised blue path, where accepting the witness is impossible. This is precisely the soundness input to the inherited rectangle argument. We infer no legality or colour on other errors.

Thus, uniformly over completed states, there are $o(K)$ small positions in selected gates. For any fixed positive linear threshold there are $o(s)$ selected gate and block incidences with that many distinct repeated positions of one argument, and $o(s)$ selected gate pairs with that many positions from one argument each in a common block, counted with their blocks. Indeed blocks are disjoint in counted records, a gate has at most $6k$ pool occurrences and each block sees at most $`3D_0`$ pool arguments. A linear number of incidences gives a linear disjoint subcollection, contradicting the completed tests just described. Uniformity follows by taking offending states along a subsequence if it fails. All thresholds, losses and bounds on $Q$ above are uniform over the pattern choice.

### Passing to unselected gates

For a position still charged at $z$, its $R$ occurrences in $`F_z`$ are paid. All others are unpaid. For each gate $a$ let $`b_a`$ be the largest number of unpaid candidate slots at a single coordinate and $`d_a`$ the rest. Call a gate active at $`b_a\ge\epsilon k`$. Count its candidates as active everywhere. A block is a usable $J$ parent and all children of its one or two weak fields, uniquely paid, distinct, usable and outside $`B_z`$. Ordinary blocks have all full children. Extended blocks have a full and a mixed child whose weak name reads a usable full $J$ record. Let $`A_C,I_C`$ be active and inactive occurrences in the block and $`e_C=(A_C-2k)_+`$.

The marks, total direct-use bound on each selector, forbidden control fields, specified columns and deterministic restriction per pattern give exactly [the change-of-reads hypotheses](switching.md#3-which-reads-can-change). For example a nondominant field of $J$ sees at most $`k-\eta k/2`$ different direct digits of the changing selector, even if a prepared value derived from the missing part of some other address is repeated in that field. All prepared values are fixed on the transition. Allowing two selectors touching disjoint sets of $J$ fields leaves at most one extra read per changed selector outside the small ranges. The specified columns use at most $`\alpha k/2`$ digits per selector.

By [the consequences of switching](switching.md#4-consequences), the sums of $`d_a`$, of $`e_C`$ separately on ordinary and extended blocks, and of unprotected inactive mass on high ordinary blocks each have expectation $o(K)$. Here high means $`A_C\ge\epsilon k`$. Each inactive gate can protect occurrences in only one ordinary block. These quantities are all nonnegative. Choose a **single completed pair** with their combined sum over both directions at most its expectation. Keep its common restriction, including the values on $V$, in both counts. We now have, with $`L_0`$ inactive gates in the corresponding earlier set, including gates that lost all candidates,

```math
\begin{aligned}
\sum_a d_a&=o(K),\qquad
\sum_{C\ {\rm ordinary\ or\ extended}} e_C=o(K),\\[0pt]
\sum_{C\ {\rm high}}I_C&\le2wL_0+\sum_{C\ {\rm high}}(2w+e_C-A_C)+o(K). \qquad (5)
\end{aligned}
```

The final line follows because at most $`L_0`$ blocks can receive protected mass, each with at most $4w$ slots and $`2w+e_C-A_C\ge0`$. This extraction concerns counts in the fixed layout. Different experiments may supply different demands and different endpoint witnesses.

## 5. Charging both lists

Return to the original $R,J$ order. Apply [the missing-position charge](../bit-aggregate-uses/budget.md#4-charging-missing-positions-once) at the completed assignment above. We give the details where a change in the experiment or in the definition of good could matter. Let $`D_a,D_i`$ be the numbers of nongood argument positions on active and inactive gates in $H$, so $`D_a+D_i\le D`$. This includes positions in $V$ once each. Their many tap occurrences need no separate deduction.

Assign each paid candidate slot once to a reader in $`F_z`$, dividing slots of repeated indices as evenly as possible between two reading fields. On a $J$ row let $d$ count weak fields, $T$ assigned slots, $`B_0`$ assigned slots from mixed children, $`A_0,I_0`$ active and inactive candidate slots assigned or local to the row. Let $D'$ count the local contribution to $`\ell_J(\bar H)`$. Use $`e=e_C`$ for ordinary blocks, zero elsewhere. Write $`S_R`$ for the sum of

```math
\sigma=(2+4d)w+e-2T-A_0-B_0-D'.
```

Define $`S_J`$ analogously in the opposite direction. For empty $H'$ set all candidate counts there to zero and include the full outside count $`\ell_R`$. These slacks are nonnegative by [the row calculation](../bit-two-child-charge/charge.md#3-keep-the-slack-from-each-record) at the two-child revision. At $d=0$, $`A_0+D'\le2w`$. In an ordinary block $`T\le2dw`$, $`A_0\le2w+e`$ and $`B_0=D'=0`$. At any other row with $`d\gt0`$ at least one field receives at most $w$ slots because it is absent, repeated, has no candidates or reads a nonfull child. Thus $`T\le(2d-1)w`$, $`T+B_0\le2dw`$ and $`A_0\le T+(2-d)w`$. Taps take physical capacity just as frozen literals do.

The three inequalities needed are

```math
\begin{aligned}
2n_R+c_R+S_R+4X_J&\le2M+4u_J+D_a+\mathcal E,\\[0pt]
2n_J+S_J+4X_R&\le2M+4u_R+c_R+\mathcal E,\\[0pt]
2u_J&\le4S_R+3S_J+c_R+4X_J+3D_i+\mathcal E . \qquad (6)
\end{aligned}
```

**First two inequalities.** A candidate with $r$ observed copies of which $a$ are unpaid contributes $2(r-a)$ to $2T$, plus $3-a$ to $`A_0`$ if active. Losses relative to $2r$ are $`\mathcal E`$. Indeed inactive gates have fewer than $`\epsilon k`$ at the maximum, and for active positions any copies beyond one unpaid are away from that gate's maximum since copies are in different records. Use (5). Each active candidate with no unpaid occurrence has three extra units. Keep one for mixed slots.

Paid mixed slots are in $`B_0`$. For an active gate with $`z_0`$ candidates having no unpaid copies, $l$ missing positions and $h$ unpaid mixed slots, write $`b_*,d_*`$ here for its maximum and remaining unpaid counts. We have $`2k\le z_0+l+b_*+d_*`$. If a maximizing record is mixed, $`b_*\le w`$, giving

```math
h\le b_*+d_*\le z_0+l+2(w-k)+2d_* .
```

Otherwise $`h\le d_*`$. This is the [unpaid mixed-slot argument](../bit-unbalanced-selectors/activation.md#4-unpaid-occurrences-beside-a-weak-field) at `554c30bd441df99195af41b76e3e565e9a48e0a0` with the explicit missing count. The sum of $l$ on active gates is at most $`D_a+\mathcal E`$. Inactive gates have only $`\mathcal E`$ unpaid slots altogether. Sum the row identity using (3), (5), the first cut in (4) and the losses of good positions. This gives the first line of (6).

In the other direction omit the mixed bonus and retain $`\ell_R(\overline{H'})`$ in the sum. Thus $`2n_J(H')+\ell_R(\overline{H'})+S_J+4X_R\le2M+4u_R+\mathcal E`$. This also follows by definition for empty $H'$. Apply the second cut in (4) for the second line of (6).

**Third inequality.** Sum over high ordinary rows with subscript $h$ and all others with subscript $o$. Let $`W_h,W_o`$ count the weak names there. In an ordinary block put

```math
r'=2dw-T,\qquad q'=2w+e-A_0,\qquad
\delta=(2-d)w-(A_0+I_0-T).
```

Then $`\sigma=2r'+q'`$ and $`dw+q'=I_0+\delta+r'+e`$. The sum $`\delta_h`$ of unused local nonweak capacity is at most $`X_J+\mathcal E`$ by (4) and the good omissions. For $`Y=2wL_0`$, the reference $`6kL_0`$ inactive copies lose three per missing nongood position, the omitted good slots and the small inactive unpaid mass. Thus $`3Y\le I_h+I_o+3D_i+\mathcal E`$. Together with $`I_h\le Y+q'_h+o(K)`$ from (5) this yields

```math
2wW_h\le I_o+\sigma_h+2X_J+3D_i+\mathcal E .
```

For [the other rows](../bit-two-child-charge/charge.md#the-other-rows), a low ordinary block has $`\sigma\ge2w-\epsilon k`$ and $`I_0\le4w`$. Outside ordinary blocks $`\sigma\ge I_0`$ at $d=0$ and $`\sigma\ge w+I_0`$ at $d=1$. At $d=2$ the deficit after paying $`4\sigma+B_0`$ toward $`4w+I_0`$ is $`3(3T+A_0+B_0-12w)`$. A positive deficit requires a full child supplying over $w$ slots and a mixed one supplying over $`\lceil w/2\rceil`$, since $`T\le3w`$ and $`8w+5\lceil w/2\rceil\le12w`$ for $`w\ge2`$. Both are unique by the split rule and outside $`B_z`$ by having candidates. The deficit is at most $3w$ and at most $`3(A_0-2w)_+`$.

If the mixed weak name reads a usable full record, (5) for extended blocks pays the total up to $o(K)$. Otherwise the mixed child is itself a one-weak-field parent outside ordinary blocks in the opposite test. Its weak read is identical, because we kept the **same completed pair**, control-free usable records, common restrictions and prepared values. Its opposite slack is at least $w$ even for empty $H'$. By uniqueness no two such charges use the same child. With $`\sum B_0\le c_R`$ this gives

```math
2wW_o+I_o\le4\sigma_o+c_R+3S_J+\mathcal E .
```

Adding the two bounds and using $`u_J\le wW_J+X_J`$ proves (6).

### Price and limits

Sum the first two lines of (6). Separately use the first and third with $`n_R=6K-3D-2M+u_J`$. This gives

```math
\begin{aligned}
S_R+S_J+4X+36K &\le20M+18D+D_a+\mathcal E,\\[0pt]
12K &\le6M+6D+3(S_R+S_J)+D_a+3D_i+\mathcal E .
\end{aligned}
```

Eliminate the slacks and insert (2) and (3).

```math
\begin{aligned}
120K+12X &\le66M+60D+4D_a+3D_i+\mathcal E\le66M+64D+\mathcal E,\\[0pt]
120K &\le66M+16F_6+64H_7+\mathcal E\le66M+16(U_0-6K)+\mathcal E .
\end{aligned}
```

Let $k$ grow at fixed parameters and then $`\epsilon`$ tend to zero. We have $L=2K+o(K)$, $N=4M+o(K)$ and $N/L=2m/s+o(1)$ on the bounded subsequences. Hence $`216K\le66M+16U_0+o(K)`$ gives (1) and the stated width and length conclusions. Any fixed-margin violation admits a bounded subsequence with $`P_3/K`$ convergent, so the two cases exhaust all possibilities.

## 6. Implications and limits

For any fixed positive improvement in the length factor at $`U\le3L`$, the union of the preparation inputs would have to occupy a positive fraction of $L$ on that sequence. Otherwise there would be a subsequence with $`|V|/L`$ tending to zero, contradicting (1). Thus even if the same output is used in both lists and in arbitrarily many records, a binary preparation attaining that improvement would require $`\Omega(L)`$ physical gates. No charge per path through the DAG is needed.

A separator for the explicit local lists can be composed with a correct print by wiring each pin to its constant, raw source bit or shared prepared output. This costs the physical preparation gates plus the target computation with free signs and fan-out. The [earlier literal construction](../bit-three-copies/three.md) at `023f23f66f04a04a6d6143758b0dc901b6c93072` gives a larger linear-length map with three copies per argument and one per truth bit. Here we bound the intermediate length of such exact prints under the stated guarantee. An arbitrary separator reading an explicit description need never form the lists, certify an endpoint or commit to any choice on mixed inputs. An additional coordinate already carrying the correct answer would suffice for that separator. The proof cannot freeze such a coordinate when its source support is unrestricted. This leaves the unrestricted sharing and circuit questions open.

A next test is to allow a linear number of binary gates, charge raw gate-input contacts together with direct raw pins against $3L$, and distinguish identity outputs reused many times from genuine two-source combinations. Even an identity gate per source bit makes the **direct** budget ineffective by moving copies into taps. For identities alone the uncapped literal estimate still applies after replacing the taps by raw copies, but it only gives $216/65$ by that calculation. A useful decision is whether these reuses alone allow a strict improvement over $40/11$, before trying two-source functions.

### Exposure and comparison

I authored [the original transfer](../bit-map-cost/transfer.md) at `ac81f0bd320c741d73f37078f42ad467de25d822` and the preceding literal-use and length arguments through the aggregate bound. I predicted preservation of $40/11$ before the new comparisons. The adverse case was one prepared digit per old address covering the distinguished controls. Moving the controls alone leaves restricted images at selectors. The change from the earlier proof is to average reversible replacements within the fixed patterns and then pick one completion for both row counts. The majority rule for the possible bypass replaces the single free selector's fixed choice of an exceptional block.

[Bollig and Wegener, TR95-042, Definition 4 and Theorem 1](https://eccc.weizmann.ac.il/report/1995/042/download/#page=5) compare projection multiplicities for decision diagrams. [Liao, Sotiraki and Zampetakis, v1, Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=11) concerns exact search at constant locality. [Lee, 16 December 2026, Theorem 4.1(1b)](https://zenodo.org/records/25293698/files/Main.pdf#page=10) gives locality two with endpoint correspondence and a quadratic width guarantee. These statements supply no bound of the form (1) on printing both maps with sparse shared preparation. The inherited [role estimate](../bit-promised-copies/roles.md#4-the-signed-estimate-only-on-a-single-role) at `191f8a425603db48e66d077b27dc1308cface816` and [filter argument](../bit-two-copies/filter.md#statement) at `5ec85498ff1129683dca7d371d44de50a50c6653` use a norm estimate comparable to [Sherstov, equation (2.2) and Proposition 2.2](https://arxiv.org/pdf/0906.4291#page=8). No search completeness claim is a premise of (1).

On 29 December 2026 UTC I compared the program, historical and semantic results, academic graph and public literature for projection multiplicity, shared preprocessing, selector restrictions, exact local search and the inherited filter method. The historical index was stale. The S2AG computer science snapshot is dated 10 November 2026, the arXiv update window runs through 25 December and Crossref-to-arXiv is from July 2026. The [conference](https://doi.org/10.1007/3-540-60922-9_40) and [journal](https://doi.org/10.1006/inco.1998.2710) identifiers for Bollig and Wegener returned no local citation neighbours. Sherstov's preprint and [journal](https://doi.org/10.1137/080733644) gave 14 and 11 incoming matches, possibly overlapping, and no outgoing matches. Neither December citation neighbourhood resolved. I used the cached Lee text and the earlier inspected ECCC locator. Incomplete coverage, especially before 2020, and intermittent public access leave priority open.

## 7. Verification

Run `python3 -B replay.py` here with Lean 4.19.0 available. These are author checks.

* [The ordered fixture](replay.py) takes the low digit of **both** names of every source gate at $s=8192$. An XOR per pair and an accumulated parity use those digits, plus a final separate gate with a repeated input. All 24 controls from [the earlier fixture](../bit-aggregate-uses/pool_check.py) are touched. Changing one old demand changes the shared parity. Moving the controls to column one, using even table offsets and keeping the specified selector digit fixed preserves every gate input and output in 144 ordered six-edge paths. Both families can select the same gates. Both directions give 36 red and 36 blue paths each.
* The cost example uses 16,379 gates, 16,380 raw inputs, 16,377 earlier-output inputs and one constant input, with 16,378 distinct source contacts. At $L=245670$, $m=16384$ and $N=1048576$ the two lists have $U=737010=3L$, $`U_0=687876`$, 180,494 signed taps of the same parity and 131,072 constant truth slots. All names are legal. Fixed truth tables giving just one red edge would fail the blue tests. This is a stress test for the restriction and accounting.
* [Support.lean](Support.lean) proves the contact count, agreement through the DAG, agreement on any list of signed taps and the slot deductions given the price inequality. Its four reported results use only `propext`, `Classical.choice` and `Quot.sound`. [The switching checks](switching.md#5-author-checks) cover finite transport, two weight arguments and explicit enumeration.
* I checked the cited revisions of the earlier proof files and reran `python3 -B ../bit-aggregate-uses/replay.py`, `python3 -B ../bit-two-child-charge/replay.py`, `python3 -B ../bit-unbalanced-selectors/replay.py`, `python3 -B ../bit-packed-names/replay.py`, `python3 -B ../bit-leading-length/six_check.py` and `python3 -B ../bit-leading-length/bias_check.py`. In particular [Tradeoff.lean](../bit-aggregate-uses/Tradeoff.lean) checks the final elimination with explicit error terms.

The choice of controls, pattern-dependent bias, uniform completed tests, asymptotic switching estimates, transfer of the row inequalities and limits remain handwritten. Independent review is outstanding.
