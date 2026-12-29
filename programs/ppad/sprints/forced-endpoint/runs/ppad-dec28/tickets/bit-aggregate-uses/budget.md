# Total literal use instead of a cap on every bit

**Candidate for lift.** Let $U$ be the total number of nonconstant literal slots in the two printed lists. The [earlier length bound](../bit-two-child-charge/charge.md) at `c8b5402f3116b5c216dd0666f8b8ca274366ee53` survives **arbitrary allocation** of $`U\le3L+o(L)`$ occurrences. In fact in the ordered projection model below I obtain

```math
33N+32U\ge (216-o(1))L. \qquad (1)
```

| Use assumption | Necessary printed length $N/L$ | Necessary label width $m/s$ |
|---|---|---|
| $`U\le3L+o(L)`$ | $40/11-o(1)$ | $20/11-o(1)$ |
| No additional use restriction | $216/65-o(1)$ | $108/65-o(1)$ |

The second line uses $`U\le N`$. A separate consequence of the proof is that the first line still holds with arbitrarily many copies on $o(L)$ exceptional argument bits, provided every other argument bit has at most three. No cap on source truth-bit use is needed for this last assertion.

There are two distinct issues. In [the pool argument](pool.md) we force three different records on almost every argument bit without an individual cap. Thus under the budget nearly all literal slots are in exact triples. But even a vanishing fraction of slots can touch a positive fraction of records. Below we keep such records in both tests. For the stronger tradeoff, copies four through six help to restrict the input names of the maps even though we never vary those positions in a paired test.

## 1. Model and counts

There are three input bits, $`s=2^k`$ wires in order and $s-3$ two-input gates. Each prints two $k$-bit names of earlier wires and four truth entries. The last six wires give $F,G$ on three-bit labels. There is an edge $`x\to y`$ precisely if $F(x)=y$ and $G(y)=x$. Validity requires $G(0)=0$, $`F(0)\ne0`$ and $G(F(0))=0$. A nonzero label with exactly one incident direction is an answer. A loop has both. Red means first bit one.

A fixed layout for each size prints maps $S,P$ on $m$-bit labels with the same conventions. Every output is a record with two input names and a four-bit table. A printed slot is a constant or a signed literal of one source position, without a limit on the number of occurrences. Either sign costs one use in $U$. If an input literal is constant throughout the required domain and exempted from the budget, hardwire it in that slot first. This preserves the required cases. All slots cost space, including constants, padding, repeated names, unused entries and every auxiliary record. Re-evaluation of printed data is unrestricted. Put

```math
L=(s-3)(2k+4),\qquad w=\lceil\log_2 m\rceil,\qquad N=2m(2w+4),
\qquad K=sk,\qquad M=mw .
```

Require a legal, valid target with the correct first bit on **every** answer for each valid source consisting of a six-edge path from zero and one isolated label. The source has a unique answer. We do not require target uniqueness. An answer bijection preserving signs and colours on all valid sources implies this guarantee. The projection has no error and no random coins. All random choices are in the lower-bound proof.

Work on any subsequence with $N/L$ bounded, hence $m=O(s)$ and $`U\le AK`$ for some fixed $A$. By [the three-record conclusion](pool.md#2-the-two-record-test-needs-a-support-bound), $w=k+O(1)$ and $`w\ge k`$ eventually. A good position is an argument bit occurring precisely three times in names in three distinct records, with no other occurrence. In the counts below let $`P_3`$ be their number and let $`D=2K-P_3`$. Let $`F_6`$ count argument positions with four through six uses, $`H_7`$ those with seven or more. Then

```math
D=F_6+H_7+o(K),\qquad
U\ge 3P_3+4F_6+7H_7\ge6K+F_6+4H_7-o(K). \qquad (2)
```

This includes the difference $6k$ between the actual number of argument positions and $2K$. If $`P_3=o(K)`$ then $`U\ge8K-o(K)`$, sufficient for (1). By taking subsequences we may therefore assume $`P_3\ge c K`$ for fixed $`c\gt0`$. In particular, for the requested budget $D=o(K)$.

### Fields defined from positions used up to six times

Fix $`0\lt\epsilon\lt1/65536`$ sufficiently small for $c$, and $`\gamma=\sqrt{\epsilon}`$. Write $`\mathcal E`$ for errors $`O(\gamma K)+o(K)`$ of either sign with a uniform big-oh constant for small $`\epsilon`$ given the bound on $N/L$. Other parameters will be fixed for each $`\epsilon`$ before taking $k$ large.

Call an argument position moderate if used at most six times, counting everywhere. A target name is weak if it has fewer than $`2\epsilon k`$ slots copying moderate positions. All good positions are moderate. A full record has no weak names and a mixed record exactly one. Crucially the counts below record **good slots only** as contributions from the source.

For a map $R$ and its opposite $J$, write $`n_R`$ for good copies in $R$ names, $`u_R=2M-n_R`$, $`W_R`$ for the number of weak fields, and $`X_R`$ for all slots of nonweak names other than good copies. Let $`\ell_R,c_R,q_R`$ be the good copies in full records, nonweak names of mixed records, and weak names respectively. Put $`X=X_R+X_J`$. Then

```math
\begin{aligned}
n_R+n_J&=6K-3D,\qquad n_R=\ell_R+c_R+q_R,\\[0pt]
u_R&=wW_R+X_R-q_R,\qquad 0\le q_R\le2\epsilon k W_R,\\[0pt]
X&\ge 4F_6-\mathcal E. \qquad (3)
\end{aligned}
```

Indeed among the occurrences from $`F_6`$ positions only $8m$ can enter target truth tables, and at most $`2\epsilon k(W_R+W_J)`$ can enter weak names. Those in nonweak names count in $X$. Use the same threshold and layout in both experiments.

## 2. A common restriction in the presence of heavy copies

We adapt [the common circuit and block tests](../bit-two-child-charge/bypass.md) at `c8b5402f3116b5c216dd0666f8b8ca274366ee53`. The underlying [joint test](../bit-packed-names/joint.md) and [packing argument](../bit-packed-names/packing.md) are at `56ba090e8f2df4f3cb0372718aa3bc0c2ac61364`. This section checks the uses of the old pointwise cap. It would be invalid to apply the old length theorem just by removing the high-use positions.

### Two selector intervals

Take a positive dyadic fraction $`\rho\le\epsilon^4`$ and put $`b=\rho s`$, $`B=\lceil A/\rho\rceil`$, $`C=\lceil32A/\gamma\rceil`$. Fix a dyadic fraction $`0\lt\tau\le\rho/(1000(B+C+1))`$, $`t=\tau s`$. Use the first $256b$ wires for [the larger control pool and table](pool.md#1-a-large-pool-and-a-smaller-table) and the last $16t$ for comparisons. The remaining gates form the middle. At most $`\gamma s/32`$ gates have more than $Ck$ literal occurrences of their two arguments together. Exclude them from selection **as selectors**. They can still be selected as ordinary gates.

Take the shortest suffix of the middle with at least $`\gamma K`$ good positions. The count is at most $`\gamma K+2k`$ and enough remain earlier since $`\gamma`$ is small compared with $c$. Choose $R$ so that at least $`\gamma K/2`$ of the suffix positions have majority $R$, meaning at least two of their three copies. With $`\eta=\gamma/16\gt4\epsilon`$, gates with fewer than $`\eta k`$ such marks in each argument supply at most $`2\eta K`$ positions. At least $`3\gamma s/16`$ gates qualify before the $Ck$ exclusion. Use the earlier middle interval for $H$.

If the middle contains fewer than $`3\gamma K`$ good positions with majority $J$, set $`H'=\varnothing`$. Otherwise take the shortest middle suffix with at least $`\gamma K`$ good positions of majority $J$. As above at least $t$ eligible selectors remain. The earlier interval supplying $H'$ has at least $`\gamma s-1`$ gates. With both families use $t/2$ selectors from each supply, disjointly. Otherwise use $t$ from the first supply. Remove all selectors from both ordinary sets. The cuts guarantee an injection into earlier gates for each family. They also give

```math
n_R(\bar H)+n_J(\bar H)\le\mathcal E,\qquad
2n_J(\overline{H'})\le\ell_R(\overline{H'})+c_R(\overline{H'})+\mathcal E. \qquad (4)
```

Here parentheses restrict counts to the indicated source gates, and complements are taken among all gates. For the second bound almost all the omitted good positions, up to $`\mathcal E`$, have at most one copy in $J$, hence at least twice that number in $R$. Weak good copies cost $`q_R`$. The first suffix can have **many** gates. All that matters in (4) is how many good positions it removes.

Fix the selector copying sides, all ordinary XOR tables and the other source truth bits. In each selector's copied name mark its good positions with the required majority. In its opposite list a field containing more than half these marks is dominant. There is at most one per selector since each mark occurs there at most once. It is nonweak. Forbid these at most $t$ fields when choosing the $6t$ controls. Each chosen control has at most $B$ uses, and every target name contains at most one distinct control. Program the same completed injections for the two experiments, sampled independently within the two families with overlap of their images allowed. Disable the other selectors by role $11$. This uses the [six-edge test](../bit-leading-length/six.md#wiring) at `0d67d8af482c7374ab8a398fc4af8a05fabf7211`. All controls can vary. The truth bits of the source are fixed in both experiments.

### Bias before choosing the selectors' addresses

Set $`\lambda=\epsilon/128`$. In both lists together call the low $`\log_2 t`$ bits of both arguments of every ordinary middle gate available **only when moderate**. Fix all the other ordinary low bits arbitrarily. The aligned table makes every such address legal. Hold controls and selector names temporarily fixed. Set aside a nonweak field if it contains fewer than $`\epsilon k`$ available slots or more than $`\lambda k`$ copies of selector or control positions.

In the first case it consumes at least $`\epsilon k`$ moderate slots outside the available set. Their total is $O(bk+tk)+o(K)$ by the bound of six, including high bits since $`k-\log_2 t`$ is fixed. In the second case charge at most $Ctk+6Bt$ slots, using the bound on each chosen selector's **total** use. These cases cost $`O(\epsilon s)+o(s)`$ fields by the parameter choices. No other field is set aside for merely touching a high-use bit.

Apply the following version of [the simultaneous bias lemma](../bit-leading-length/bias.md) at the six-edge revision. There is one assignment of the available bits and a common set $Q$ of $o(s)$ legal indices containing all legal values of all remaining nonweak fields except $o(s)$ exceptions, even after changes in $`2\lambda k`$ slots per such field.

To check this extension, join fields sharing an available variable. The maximum degree is at most $5w$. Use at most $5w+1$ colours and independent uniform templates of $w$ bits, one per colour. Each variable independently chooses a uniform owner slot among its occurrences in these fields and is set so that its signed copy there matches the template. In any field let $`H_0`$ count owners and $Z$ count agreements. We have $`\mathbb E H_0\ge\epsilon k/6`$ and $`\mathrm{Var} H_0\le w`$. Conditional on owners and all templates except this field's, the mean of $Z$ is $`(w+H_0)/2`$. A nonowner compares a template bit with a fixed bit or a possibly negated **other** column. Each template bit participates in at most seven comparisons, and each comparison involves at most two bits. Thus the conditional variance is at most $14w$. The unconditional mean is at least $`w/2+\epsilon k/12`$ and variance at most $14w+w/4$. Chebyshev gives an assignment missing the threshold $`w/2+\epsilon k/16`$ in only $o(s)$ fields. After the changes, at least $`w/2+\epsilon k/24`$ agreements remain. By the fair-bit tail bound the union of the corresponding sets of names has size at most

```math
(5w+1)2^w\exp\big(-2(\epsilon k/24)^2/w\big)=o(s).
```

Intersect this union with the legal indices for $Q$. The conditioning treats arbitrarily repeated frozen bits as constants. From now on freeze **all** ordinary positions except candidates among the good triples. The first $`\lambda k`$ changes per field allow programming controls and selectors. The remaining $`\lambda k`$ are for sparse reopening.

### Candidate positions

Call nonweak fields covered by the bias conclusion concentrated and the other nonweak fields exceptional. Call a record usable when it contains no exceptional field or control literal, including truth entries. There are $`O(\epsilon s)+o(s)`$ nonusable records, since controls touch at most $6Bt$ records. Remove good positions touching them or weak fields at cost $`O(\epsilon K)+o(K)`$. Only at most $`2\epsilon k`$ good slots per weak field need be charged.

Use also [within-record concentration](../bit-packed-names/joint.md#4-concentration-within-records) with tolerance $`\epsilon`$, restricted to good positions. To verify the change of hypothesis, suppose $`\epsilon K`$ good positions violate the property at the constant $`\alpha`$ of that proof. In a separate experiment take the larger pool with prefix fraction sufficiently small compared with $`\epsilon`$ and the table fraction sufficiently small after that. As in [the support test](pool.md#2-the-two-record-test-needs-a-support-bound), at least half the violations survive the exclusions. Choose $t$ gates with a linear number of violations on one argument and fixed later selectors. The proof with at most three designations per word now uses only good positions as variables. Its incidence bound of three, pattern thinning, injection into the sampled sets and pins therefore apply exactly. At three designations each surviving position would already have three records with at least $`\alpha k`$ distinct positions of its own argument, contradicting failure. The resulting two-designation contradiction proves the restricted property. The separate experiment does not consume space in either family of the main test.

Thus after omitting at most another $`\epsilon K`$ good positions, each record sees candidate positions from only $`D_0`$ different source arguments for a constant $`D_0`$ at fixed parameters. For either family keep the remaining good low positions in its ordinary set. No assertion is made about the number of other arguments contributing frozen slots to the same records.

## 3. What remains true for two selections

Here are the details needed to apply the prior block estimates, before charging missing positions. Fix either family and the completed choices in the other. Call the observed list $R$ and the other $J$ locally. Use the [completed partition](../bit-packed-names/packing.md#2-observations-on-a-completed-injection) and [partial experiments](../bit-two-child-charge/bypass.md#free-choices-and-blocks) with the new field classification. There are two alternatives for a usable record's name. A concentrated name reads in $Q$. A weak one has a fixed address at completion, since no candidate can touch it and it has no control. This dichotomy includes weak names made entirely of high-use literals.

### Observations and possible readers

At a completed injection, conservatively allow all reads in $Q$ for concentrated fields. Nonconcentrated fields cannot change with reopening, and each has at most two possibilities over controls. Omit unread $R$ coordinates outside $Q$. A usable $J$ parent can combine with the children at all its weak names when they point outside $Q$ to distinct, uniquely read, usable full records. Every leaf of the resulting evaluation reads in $Q$.

The [observation test](../bit-packed-names/joint.md#3-joint-test-lemma) still forbids a positive density of selected words with a linear number of candidate positions in at most two observations, or disjoint selected pairs with a linear matching in at most five observations per tied pair. Each reopened variable has at most three slots per member. Sampling proposed variables at rate $`\lambda/10`$ and removing those meeting fields over the $`\lambda k`$ budget costs only $o(K)$ expected slots in the trimming step, by the same variance bound using at most six slots per tied variable. The reserved bit that separates the two images is taken from this sample. Only the proposed variables are reopened. The count of designated words per observation uses its $O(k)$ slots. All varying positions are good and their observations have no controls.

In particular the collection of joint tests is fixed over the two vertices on $Q$ before roles, and the remaining constraints are one-sided after fixing controls and pins. The red sink witness is a mutual pair $S(u)=v,P(v)=u$, first bit of $v$ one, with a failed composition $`P(S(v))_j\ne v_j`$. The path from zero supplies such a witness on a red hit. The old substitution argument with at most nine records pinned preserves it under acceptance. Any nonempty error confined to one role gives a blue path, on which that witness is impossible. Both vertices and all the pins are still charged. Frozen literals, however numerous, supply no dependence on a free cell or role. Thus [the completed consequences](../bit-packed-names/packing.md#2-observations-on-a-completed-injection) hold uniformly, including the $o(K)$ bound on small positions and the $o(s)$ bound on any bounded-degree multigraph of qualifying selected pairs.

Now leave one selector free, or two with disjoint sets of touched $J$ fields. Sample a uniform injection and choose the free selectors independently of it, uniformly over eligible indices or ordered pairs. Each copied selector argument touches at most $Ck$ fields. Each field contains at most $w$ different selectors, so there are only $O(Ckw)$ forbidden partners per selector. Both marginals have weight at most twice uniform eventually.

Use the list of fixed reads by weak fields in usable $J$ records, omitting fields touching free choices. Call an $R$ index paid if on that list. The exclusion set consists of $Q$, remaining nonconcentrated possibilities absent from the list and independent of free choices, and possible reads of nondominant fields touching a free choice. Such a field sees at most $`k-\eta k/2`$ distinct bits of that choice. Repeating an unmarked bit does not reveal a missing marked bit. Thus these last fields add at most $`2Ck\cdot2^{k-\eta k/2+1}=o(s)`$ indices even allowing controls. In total the exclusion set has size $`O(\epsilon s)+o(s)`$. Outside it, the only extra possibilities are at most one index per free choice, fixed by that selector and the revealed choices alone. The forbidden control fields ensure this even at a nonusable parent.

Discard candidates from already selected gates of the tested family and those with an $R$ slot at an excluded index. All omissions from the good positions in this family's ordinary set total $`\mathcal E`$. When comparing the two-free experiment to just one free, at most $Ck$ fixed read entries and $o(s)$ exclusion memberships change, by the same nondominant bound. This changes $o(K)$ candidate incidences and $o(s)$ possible blocks by uniqueness of the paid children. A record may contain many copies of a **frozen** bit. Changes at the newly free selector are bounded by the $Ck$ restriction, including in the observed list.

### Gate and block estimates

For each remaining candidate $p$ count its unpaid observed occurrences by $a(p)$. Let $`b_g`$ be the largest number of unpaid candidate slots of gate $g$ at one index, or zero if none, and $`d_g`$ its remaining unpaid count. Call the gate and all its candidates active when $`b_g\ge\epsilon k`$.

* [Concentration at a maximum](../bit-unbalanced-selectors/activation.md#2-one-large-unpaid-coordinate-per-gate) at `554c30bd441df99195af41b76e3e565e9a48e0a0` gives $`\mathbb E\sum_g d_g=o(K)`$. In the one-free test a choice of $g$ misses at least $`d_g`$ unpaid slots, hence at least $`d_g/3`$ candidate positions become small. The transition to two uses the changed incidences above. With two free, [the own-read argument](../bit-two-child-charge/bypass.md#2-the-second-selector-must-usually-supply-its-own-read) has only $o(s)$ expected active exceptions per selector. The other selector can rescue at most $`2w/\lceil\epsilon k\rceil`$ maxima at any fixed index, regardless of the multiplicity of frozen literals.
* An ordinary block has a usable parent with one or two weak fields all contributing to the paid list, with distinct uniquely paid children outside the exclusion set, all usable and full. Let $`A_C,I_C`$ be active and inactive candidate occurrences in the block. By [the active block argument](../bit-unbalanced-selectors/activation.md#3-activating-all-the-positions-of-a-gate), $`\mathbb E\sum_C(A_C-2k)_+=o(K)`$, where $`x_+=\max(x,0)`$. The success count uses at most $6k$ **candidate** occurrences per gate, irrespective of how many other copies that gate has.
* For high ordinary blocks, meaning $`A_C\ge\epsilon k`$, [the one-bypass estimate](../bit-two-child-charge/bypass.md#3-inactive-occurrences-in-ordinary-blocks) gives
```math
\mathbb E\sum_{\mathrm{high}} I_C
\le 2w\,\mathbb E L_0+
\mathbb E\sum_{\mathrm{high}}(2w+e_C-A_C)+o(K),
\qquad e_C=(A_C-2k)_+ . \qquad (5)
```

Here $`L_0`$ is the number of inactive gates in the family's ordinary set. For all but the negligible exceptional mass, an inactive gate can protect only the one block its own extra read reaches. Pairing it with a different active gate in any other high block forces the common observation. The $6k$ incidence bound and $`D_0`$ argument bound above give the same bounded degrees. This proof of (5) does **not** assume $6k$ slots actually survive.

* The [extended block estimate](../bit-two-child-charge/bypass.md#4-when-a-child-has-a-weak-input) gives the same $o(K)$ expected active excess when a two-weak-field parent has one usable full and one usable mixed child under the same payment and uniqueness conditions, and the mixed weak input avoids the free choices and points to a usable full $J$ record. The latter record is kept separately. Its value at the old mutual pair can be evaluated from $Q$ in the designated observation. Thinning for other words in that record uses $`D_0`$ candidate arguments. Even if one high-use bit is in every such weak input, it is fixed throughout the test unless it belongs to the chosen controls or selector arguments. Controls are excluded from usable records, and the varying selectors touch only $O(Ck)$ such fields.

These arguments apply to both orientations on the **same** physical slots, using possibly different reopened positions, demands and witnesses. In particular usable weak fields read the same indices for the common completed injections in the two tests. No source truth bits are reprogrammed when switching tests.

## 4. Charging missing positions once

Return to $R$ as the first observed map. In its ordinary set $H$, count **nongood** positions at active and inactive gates by $`D_a,D_i`$, respectively, taking expectations over the partial experiment. Thus $`D_a+D_i\le D`$. These quantities count positions, regardless of how many target slots they occupy. Exclusions of good positions cost $`\mathcal E`$ separately.

We use the [slack of a row](../bit-two-child-charge/charge.md#3-keep-the-slack-from-each-record) in the earlier count. Assign each paid candidate occurrence once, splitting slots of repeated indices as evenly as possible between two of their readers. For a $J$ row let

* $d$ be the number of weak fields, $T$ the assigned slots and $`B_0`$ the assigned slots from mixed children,
* $`A_0,I_0`$ the active and inactive candidate slots among the assigned and local slots together,
* $`D_0'`$ the local count contributing to $`\ell_J(\bar H)`$, present only for $d=0$,
* $e$ the excess $`e_C`$ at an ordinary block, zero elsewhere.

The expected sum of the following nonnegative slacks is $`S_R`$. Define $`S_J`$ analogously with letters interchanged using $H'$, putting all candidate counts zero if it is empty.

```math
\sigma=(2+4d)w+e-2T-A_0-B_0-D_0' .
```

The same row inequalities apply because the counted slots avoid weak fields, repeated readers are split and omitted or nonusable records receive no candidate assignment. In particular at a nonblock with $`d\gt0`$, $`T\le(2d-1)w`$ and $`T+B_0\le2dw`$. No capacity lower bound on the number of surviving slots is used in proving $`\sigma\ge0`$.

We claim

```math
\begin{aligned}
2n_R+c_R+S_R+4X_J &\le 2M+4u_J+D_a+\mathcal E,\\[0pt]
2n_J+S_J+4X_R &\le 2M+4u_R+c_R+\mathcal E,\\[0pt]
2u_J &\le 4S_R+3S_J+c_R+4X_J+3D_i+\mathcal E . \qquad (6)
\end{aligned}
```

### Active positions

For a candidate with $r$ observed copies, $`2T+A_0`$ contributes $2(r-a(p))$ and an additional $3-a(p)$ if active. Relative to $2r$ the expected deficits are $`\mathcal E`$, since inactive maxima are small and the sum away from maxima is negligible. An active candidate with $a(p)=0$ supplies three extra units. Keep one.

Paid mixed slots are counted by $`B_0`$. To pay for unpaid mixed slots use [the mixed-slot estimate](../bit-unbalanced-selectors/activation.md#4-unpaid-occurrences-beside-a-weak-field) with a modified loss. In an active gate let $z$ count candidates with no unpaid copies, $h$ its unpaid mixed slots and $l$ the number missing from its $2k$ positions. Then $`2k\le z+b_g+d_g+l`$. If the maximizing record is mixed, $`b_g\le w`$ and

```math
h\le b_g+d_g\le z+l+2(w-k)+2d_g .
```

Otherwise $`h\le d_g`$. The expected total of $l$ over active gates is at most $`D_a+\mathcal E`$. Inactive gates contribute at most $`\epsilon k+d_g`$ unpaid occurrences each. Thus the retained units pay for unpaid mixed slots up to $`D_a+\mathcal E`$. Restoring omitted **good** positions and using (3) and the first part of (4) gives the first inequality of (6).

In the opposite direction we do not need the bonus $`c_J(H')`$. Count just twice the observed copies, keep the slack and retain the outside term $`\ell_R(\overline{H'})`$. The candidate deficits alone are $`\mathcal E`$, with no need to account for missing nongood positions. Thus

```math
2n_J(H')+\ell_R(\overline{H'})+S_J+4X_R
\le 2M+4u_R+\mathcal E.
```

This holds by definition also for empty $H'$. Apply (4) for the second inequality of (6).

### Inactive positions

In the first experiment sum over high ordinary rows using subscript $h$, all other rows using $o$. Let $`W_h,W_o`$ count their weak fields, $`W_h+W_o=W_J`$. In an ordinary block set

```math
r'=2dw-T,\quad q'=2w+e-A_0,\quad
\delta=(2-d)w-(A_0+I_0-T).
```

Then $`\sigma=2r'+q'`$ and $`dw+q'=I_0+\delta+r'+e`$. The sum $`\delta_h`$ counts local nonweak slots not carrying candidates. It is at most $`X_J+\mathcal E`$ since the first cut omits only $`\mathcal E`$ good positions. Here $`I_h,I_o`$ denote sums of $`I_0`$. Put $`Y=2wL_0`$. For inactive gates the expected total of represented candidate slots satisfies

```math
3\mathbb E Y\le\mathbb E(I_h+I_o)+3D_i+\mathcal E .
```

Indeed the reference count $`6kL_0`$ loses **three** per missing nongood position, at most three per omitted good position and the negligible or small unpaid mass of the inactive gates. The difference from $3Y$ costs only $O(s)$. Use (5) to eliminate $Y$ as in [the high-block sum](../bit-two-child-charge/charge.md#high-blocks). We obtain

```math
2w\,\mathbb E W_h\le\mathbb E(I_o+\sigma_h)+2X_J+3D_i+\mathcal E .
```

For completeness the [other-row calculation](../bit-two-child-charge/charge.md#the-other-rows) gives

```math
2w\,\mathbb E W_o+\mathbb E I_o
\le4\mathbb E\sigma_o+c_R+3S_J+\mathcal E .
```

To check the change of field types, low ordinary rows have $`\sigma\ge2w-\epsilon k`$, $`I_0\le4w`$. Outside ordinary blocks $`\sigma\ge I_0`$ for $d=0$, and $`\sigma\ge w+I_0`$ for $d=1$. At $d=2$ outside an ordinary block the uncovered amount in $`2dw+I_0`$ after $`4\sigma+B_0`$ is $`3(3T+A_0+B_0-12w)`$. A positive amount requires one full and one mixed child, both uniquely assigned. In fact $`T\le3w`$, and if $`4T+B_0\gt12w`$ then $`B_0\gt0`$, $`T\gt2w`$ and the mixed child must contribute over $`\lceil w/2\rceil`$. This uses $`8w+5\lceil w/2\rceil\le12w`$ for $`w\ge2`$. The full child also contributes over $w$. These contributions preclude a repeated index or a nonusable child.

The amount is at most $3w$ and at most $`3(A_0-2w)_+`$ when positive. If the mixed child's weak field touches a free selector, discard this cost on $O(Ck)$ rows, a total $o(K)$. If it reads a usable full record, use the expected extended-block excess in Section 3. Otherwise that same mixed record in the opposite test is a one-weak-field parent outside ordinary blocks, costing at least $w$ there. Even omission of its field when freeing the opposite selectors leaves it outside ordinary blocks. Each such charge uses a different record, by uniqueness. This comparison uses equality of weak reads on the same completed choices, even if a high-use bit occurs in many of them. Finally $`\sum B_0\le c_R`$.

Combining the high and other rows cancels $`I_o`$. Using $`u_J\le wW_J+X_J`$ proves the last inequality of (6).

## 5. The tradeoff

Add the first two inequalities of (6), using (3). Then use just the first and third inequalities of (6), writing $`n_R=6K-3D-2M+u_J`$. The two results are

```math
\begin{aligned}
S_R+S_J+4X+36K &\le20M+18D+D_a+\mathcal E,\\[0pt]
12K &\le6M+6D+3(S_R+S_J)+D_a+3D_i+\mathcal E .
\end{aligned}
```

Eliminating the slacks gives

```math
120K+12X\le66M+60D+4D_a+3D_i+\mathcal E
\le66M+64D+\mathcal E . \qquad (7)
```

Already $D=o(K)$ suffices for the old factor. This is true under the requested budget by (2), and also when arbitrary use is confined to $o(K)$ argument positions and the source truth positions.

For arbitrary $D$, the $12X$ credit matters. A position used four through six times supplies at least four slots toward $X$ except for the aggregate weak and truth losses of (3). A position used seven or more times already costs four uses beyond three. Hence (2), (3) and (7) give

```math
120K\le66M+16F_6+64H_7+\mathcal E
\le66M+16(U-6K)+\mathcal E .
```

Equivalently $`216K\le66M+16U+\mathcal E`$. Let $k$ grow at fixed parameters, then let $`\epsilon`$ tend to zero. Since $L=2K+o(K)$ and $N=4M+o(K)$, this proves (1). The subsequence argument is exhaustive because any violation by a fixed margin has bounded $N/L$ and admits a further subsequence with convergent $`P_3/K`$. The width conclusions follow from $N/L=2m/s+o(1)$ on bounded subsequences. Under $`U\le3L`$ the print must also include at least $(7/11-o(1))L$ constant slots. All but $O(s)$ of these are in names at linear length.

## 6. One address bit shared by many blocks

Here is an adverse print for the intermediate counting method. It explains why it is important to keep high-use slots in place. It meets the aggregate cap and has a legal valid target throughout, but fails colour preservation.

Use $m=4s$, $R=S$, $J=P$, naming coordinates from zero. Each source gate $g$ has both argument names copied to record $s+g$ of **both** maps. Put a third copy in record $2s+g$ of $R$ for odd $g$, of $J$ for even $g$. Prefix these names with two zero bits. Take one low address bit $h$ of a fixed gate. For each $`1\le j\lt s/4`$ use record $3s+j$ of each map as a parent. In $J$ its two names are $s+4j+h$ and $s+4j+2+h$. In $R$ replace $h$ by $1-h$ in both. Each of these is a literal print with the low bit in its specified polarity. Other names are zero.

There are $s-4$ uses beyond the original triples, all of $h$, so $`U=6k(s-3)+s-4\le3L`$ for large $s$. The parents have two weak fields. Their reads point to disjoint full children on either value of $h$, with no other readers in that bank. At $h=0$ the observed gates in both directions have only one record each in that observed map, paid by the corresponding parent. Thus a single bit can serve a linear number of pairs of low-activity children at the level of incidences. At $h=1$ both lists switch to gates with an additional unread copy in the observed list. Removing every record carrying $h$ would lose a positive density of parents. Freezing it in an ordinary gate preserves the whole chosen arrangement. A gate carrying this much use need never be a selector.

For an explicit failure test give every target record constant truth output zero except the first coordinate of $S$ with constant output one. The graph has exactly one mutual edge, from zero to the red label with only its first bit set. The [replay](reuse.py) takes $h$ to be the bit differing between [two ordered six-edge inputs](../bit-two-child-charge/fragment.py) with opposite answer colours, at the previous revision. The switch changes all the indicated reads but the target stays red. This tests the simultaneous physical incidence. It provides no projection correct on all controls.

## 7. Scope, prior work and next decision

I authored the earlier [literal transfer](../bit-map-cost/transfer.md) at `ac81f0bd320c741d73f37078f42ad467de25d822` and the subsequent use and length arguments through [the two-child bound](../bit-two-child-charge/charge.md). Before new comparisons I predicted that $40/11$ would survive a global budget of $3L$. My first adverse test was a layout concentrating uses on the control pool or one bit per selector. The pool argument handles the first by choosing the controls after inspecting the layout. Restricting only the **total use of a chosen selector's argument** keeps access to all earlier gates in the second test. The bias step permits higher multiplicities elsewhere. The added distinction between four through six and seven or more uses gives (1).

The [earlier upper construction](../bit-three-copies/three.md) at `023f23f66f04a04a6d6143758b0dc901b6c93072` uses three copies per argument bit and one per truth bit. Its larger linear length remains compatible with (1). The new estimate concerns printing the two maps exactly as literal arrays while transporting the required endpoint colour. A correct array could be substituted into a target computation. An arbitrary separator reading explicit source descriptions need never print such arrays. It may share computed values, generate new bits and choose its answer freely on mixed inputs. A supplied computed answer bit would invalidate the count of observations. There is no unrestricted decision lower bound here.

One next decision is whether the **fourth** occurrence can be priced more sharply when it shares a record with one of the first three. The cost calculation in [Tradeoff.lean](Tradeoff.lean) is tight at four and seven uses, but the support test charges records. A fourth copy of the same source position within one record gives no new record for a paired witness. Reopening three-record positions with one duplicated slot, while tracking the signs of both occurrences, tests whether this distinction yields a better bound without a use cap. A new argument would have to account separately for four distinct records.

### Comparison and priority

[Bollig and Wegener, TR95-042, Definition 4 and Theorem 1](https://eccc.weizmann.ac.il/report/1995/042/download/#page=5) compare projection multiplicities for decision diagrams. [Hrubeš and Joglekar, STACS 2025, page 53:2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol327-stacs2025/LIPIcs.STACS.2025.53/LIPIcs.STACS.2025.53.pdf#page=2) define a per-variable multiplicity condition for determinantal representations. Their algebraic target differs from the two Boolean record lists here. [Liao, Sotiraki and Zampetakis, v1, Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=11) treat exact search at constant locality. [Lee, 16 December 2026, Theorem 4.1(1b)](https://zenodo.org/records/25293698/files/Main.pdf#page=10) gives locality two with an endpoint correspondence and a quadratic width guarantee. These results leave open the total literal count versus printed length for the stated colour requirement. No completeness assertion is used in (1).

The inherited rectangle estimates depend on [the role argument](../bit-promised-copies/roles.md#4-the-signed-estimate-only-on-a-single-role) at `191f8a425603db48e66d077b27dc1308cface816` and [the earlier filter test](../bit-two-copies/filter.md#statement) at `5ec85498ff1129683dca7d371d44de50a50c6653`. [Sherstov, equation (2.2) and Proposition 2.2](https://arxiv.org/pdf/0906.4291#page=8) is a norm comparison.

On 29 December 2026 UTC I searched the program, historical and semantic indexes, the academic graph and public literature on aggregate use, read-bounded projections, local exact search and pattern matrices. The historical index was stale. S2AG computer science is dated 10 November 2026 with incomplete coverage before 2020, the arXiv update window runs through 25 December and Crossref-to-arXiv is from July 2026. The Bollig and Wegener [conference](https://doi.org/10.1007/3-540-60922-9_40) and [journal](https://doi.org/10.1006/inco.1998.2710) identifiers gave no local citation neighbours. The STACS identifier had two citing matches and six references, with no separate preprint resolved in the title search. Sherstov's preprint and [journal](https://doi.org/10.1137/080733644) had 14 and 11 incoming S2AG matches respectively, possibly overlapping, and no outgoing matches. The December citation neighbourhoods did not resolve. I used the cached primary Lee theorem and the earlier inspected ECCC report for the Bollig and Wegener locator. Missing editions, incomplete coverage and intermittent access leave priority open.

## 8. Verification

Run `python3 -B replay.py` here. These are author checks.

* [The pool checks](pool.md#4-checks) cover control conflicts, the larger prefix and the six-edge proposals.
* [The heavy-bit test](reuse.py) counts both signs of the shared bit in 1,025 records at $s=2048$. It has 2,047 occurrences and switches 1,022 parents. The entire print uses $U=137014$ slots of its $3L=159510$ budget, with $N=491520$ including constants.
* [The replay](replay.py) checks 9,600 conditional template cases with two variables used six times each, including opposite signs. It checks 729 nondominant ranges and 32,768 five-position profiles of use counts from three to 5,000. There are 243 profiles tight in the numerical use test.
* Under Lean 4.19.0 [Pool.lean](Pool.lean) covers greedy extraction and the surplus implication. [Tradeoff.lean](Tradeoff.lean) checks both missing-position losses, the elimination giving (7), the local use charge and both length deductions. Its seven results report only `propext` and `Quot.sound`. Expectations in the linear arithmetic can be cleared of denominators over each finite experiment.
* I checked the pinned dependency files and reran `python3 -B ../bit-two-child-charge/replay.py`, `python3 -B ../bit-unbalanced-selectors/replay.py`, `python3 -B ../bit-packed-names/replay.py`, `python3 -B ../bit-leading-length/six_check.py` and `python3 -B ../bit-leading-length/bias_check.py`.

The asymptotic control pool, bias, joint test and sampling arguments, the transfer of the row estimates and the limits remain handwritten. The result is a candidate for independent review.
