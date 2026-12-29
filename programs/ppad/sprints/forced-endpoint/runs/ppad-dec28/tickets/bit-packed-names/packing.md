# How many source positions can a weak read carry?

**Intermediate capacity bound for lift.** This uses [the paired experiment and joint test](joint.md). A weak name carries few source argument positions itself, but can point to the result of an entire earlier record. Count the information in that record together with the other input of the reader. The main result here bounds this combined count when the reads that depend on the remaining choices of gates are scarce.

## 1. Fixing a family of experiments

Use [the model of Section 1](joint.md#1-model-and-experiments). Assume $m=O(s)$. A **good** source argument position occurs in three distinct records and only in name fields. All but $o(sk)$ argument positions are good, by [the distinct-record result for six-edge paths](../bit-leading-length/six.md#the-promised-version-of-the-two-record-test) at `0d67d8af482c7374ab8a398fc4af8a05fabf7211`. Thus $`m\ge s`$ eventually and $w=k+O(1)$.

Fix a small $`0\lt\epsilon\lt1/1000`$. For any map call a target name **weak** if fewer than $`2\epsilon k`$ slots copy source argument positions. Put $`t=\tau s`$ for a fixed positive power-of-two fraction $`\tau\le\epsilon^4`$. Choose one of the maps as $R$ and call the opposite map $J$. Suppose the $t$ selectors have been placed after a common set $G$ of $`\Omega(s)`$ ordinary gates. Each selector copies the argument chosen for it, which has a marked subset of at least $`\eta k`$ good positions with **at least two copies in $R$**. Assume $`\eta\gt4\epsilon`$ is fixed. We later give two choices of the interval and the marked positions. The estimates are for fixed parameters as $k$ grows.

The selectors' copied names will form an injection $z$ into $G$. This gives each selector a choice of the full printed index of a gate. Before making these choices perform the following steps.

1. For selector $i$, a $J$ field containing over half its marked positions is dominant. At most one exists since each marked bit occurs at most once in $J$. A dominant field cannot be weak. Forbid the at most $t$ dominant fields when choosing the $6t$ source controls, and ensure every name contains at most one distinct control using [the pool argument](../bit-leading-length/records.md#realizing-the-test-in-ordered-pairs) at the above revision. Choose all fixed truth tables. Ordinary gates may independently compute XOR or its complement. For complement, flip the programmed comparison bit as well. Fix these choices before making the restriction.
2. Let $`\lambda=\epsilon/100`$. Regard all low bits of both arguments of all ordinary middle gates as available. The copied selector names and control bits are temporarily fixed. Aside from weak fields, set aside every field of **either** map with fewer than $`\epsilon k`$ available slots or with more than $`\lambda k`$ selector and control slots. There are $`O(t/\epsilon)+o(s)`$ such fields. Source argument positions outside the available set number $`O(tk)+O((k-\ell)s)`$, and each has at most three copies. In the first case at least $`\epsilon k`$ such copies are required. In the second, charge the $O(tk)$ printed selector and control slots. Here $`k-\ell`$ is fixed.
3. Apply [the bias lemma](../bit-leading-length/bias.md) at the above revision to all remaining nonweak fields **simultaneously in both maps**. It gives fixed ordinary addresses, a common set $`Q\subseteq[m]`$ of size $o(s)$ and $o(s)$ further exceptions. Indeed with at most three copies overall the conflict degree and variance bounds of that lemma apply to the union of the lists. Call the covered fields concentrated and put all set-aside fields and further exceptions in a class of exceptional fields. The legal values of concentrated fields stay in $Q$ for all selector and control choices and any reopening of low positions affecting at most $`\lambda k`$ more slots in each such field. This uses $`2\lambda\lt\epsilon/24`$.
4. An ordinary target record for purposes of the count is called usable if it has no exceptional field and no control literal, including in its truth table. All but $`O(t/\epsilon)+o(s)`$ records are usable. Discard from consideration any source position touching a nonusable record or a weak field. This costs $`O(tk/\epsilon+\epsilon sk)+o(sk)`$ positions. Such positions of ordinary source addresses remain fixed. Also discard those failing [the within-record concentration property](joint.md#4-concentration-within-records) with tolerance $`\epsilon`$. For the remaining positions any record contains positions from at most a constant $`D_0`$ distinct source arguments, because each such argument uses at least $`\alpha k`$ slots of that record. The constant depends on $`\epsilon`$. It will enter existence and sampling arguments only.

Let $M$ be the set of good low argument positions in gates in $G$ surviving these exclusions. We state the estimates with errors $o(sk)$ for this fixed $M$, allowing its construction to vary with size. No concentrated field need give its old **value** after reopening. Only its membership in $Q$ is used.

## 2. Observations on a completed injection

For a fixed $z$ we can predict a conservative set of readers for each output of $R$.

* Allow every concentrated field of $J$ to read anywhere in $Q$.
* Every nonconcentrated field of $J$ has its selector positions fixed by $z$ and cannot change with reopening in $M$. Include every legal value over all control choices, at most two per field. A weak name in a usable record now has one fixed value, legal by completing to a hit.

Choose the following **one partition** of records for this $z$, before selecting active words or tying any variables.

* Omit every $R$ coordinate outside $Q$ with no possible reader.
* At a usable $J$ record with at least one weak field, substitute the children of **all** its weak fields if they meet the following requirements. Their $R$ indices are outside $Q$, distinct and each read only by its specified name among all possible readers. Each such child is usable with two concentrated names. The other field of the $J$ record, if only one child is substituted, must be concentrated.
* Keep the other records as separate observations.

This is [the substitution rule](joint.md#2-substituting-outputs-in-a-mutual-pair). Every changed input in an observation comes from $Q$, and **all** leaf reads in a substituted observation come from $Q$. All observations touching the free positions are control-free. Multiple original records can now have the same observation. Each original record belongs to at most one. Write $`o_z(p)`$ for the set of observations containing a particular position $`p\in M`$.

### Two forbidden outcomes

Neither of the following is possible along an infinite sequence, for any fixed positive constants in the lower bounds.

1. Some $z$ selects $`\Omega(s)`$ gates each with $`\Omega(k)`$ positions $p$ in one argument satisfying $`|o_z(p)|\le2`$.
2. Some $z$ selects $`\Omega(s)`$ disjoint pairs of gates, each with $`\Omega(k)`$ matched positions $(p,p')$ in one argument per gate, with no reuse inside the matching, satisfying $`|o_z(p)\cup o_z(p')|\le5`$.

In the first case use one free variable per position. In the second tie each matched pair to one variable. Keep each proposed variable independently with probability $`\lambda/10`$. In any concentrated field the number of slots involved has expectation at most $`\lambda w/10`$ and variance at most $6w$, since a variable reaches at most six slots. Delete any sampled variable touching a field over the $`\lambda k`$ budget. The expected loss is at most $w$ times the expected number of fields over budget, hence $`O_\lambda(s)=o(sk)`$ by Chebyshev. Some sample leaves $`\Omega(sk)`$ variables and thus $`\Omega(s)`$ groups with $`\Omega(k)`$ variables each.

For each surviving pair, reserve one sampled low bit of the first address. Fix that bit opposite the same column in the second address, freezing any sampled variables touching this column in either member. At most two variables are lost. The reserved bit is within the change budget since we counted **all** sampled slots before assigning them. Freeze the other discarded bits at their old values. This makes the two injections disjoint. Reopen the remaining bits and use [the joint test lemma](joint.md#3-joint-test-lemma) with $d=1$ or $d=2$ respectively. There are at most $3d-1$ observations per variable. This proves the two exclusions.

Consequently in the first case the maximum total number of such positions across selected gates, over all $z$, is $o(sk)$. Otherwise averaging gives the first forbidden outcome. In the second case even a graph of eligible pairs of uniformly bounded degree can have only $o(s)$ edges, for any fixed positive linear threshold on matching size. A greedy matching would otherwise give the second forbidden outcome. These are uniform statements since the proofs apply on any subsequence.

## 3. Leaving selectors free

Take $z$ uniformly among injections. Leave one selector $i$, or two distinct selectors $i,j$, free and fix all the others. In the two-selector case restrict to pairs whose varying arguments touch disjoint sets of $J$ fields. At most $`O(k^2)`$ other selectors are forbidden for each $i$, since its $k$ bits touch at most $3k$ fields each of width $w$. Choose uniformly among allowed ordered pairs, independently of $z$. In the one-selector case choose $i$ uniformly. Conditional on the other choices, the remaining gates are uniform without replacement among the gates not yet used.

Use a multiset $F$ of read indices, one per weak $J$ field in a usable record whose value is independent of the free selectors. For precision omit any field containing even one slot of their varying arguments. All other such weak fields are fixed now. A coordinate in $F$ is called paid. Count multiplicities when deciding whether a paid coordinate has a unique reader in $F$.

Define a set $B$ of indices to avoid, independent of the free choices.

* Include $Q$ and all possible indices of nonconcentrated fields not touching free selectors which are absent from $F$. This last group lies in nonusable records or consists of exceptional fields.
* For each field touching a free selector, except that selector's dominant field, include all its possible legal indices as the choice varies, allowing controls to vary as well. It sees at most $`k-\eta k/2`$ distinct bits of the varying argument and at most one control position. No field sees two free selectors. At most $6k$ such fields contribute at most $`6k\cdot 2^{k-\eta k/2+1}=o(s)`$ indices.

Thus $`|B|\le O(t/\epsilon)+o(s)`$. A dominant name has no control occurrence and can contribute only one index once choices are made. Let $E$ be the set of these additional indices for the one or two free selectors after completion. For a dominant name that is concentrated, its indices are already in $Q$ and it may be ignored. Every possible read outside $F$ and $B$ lies in $E$. When discussing uniqueness of a read in $F$ we must still allow a dominant name to repeat that same index.

Use candidates $`M_*`$ obtained from $M$ by discarding the gates already selected by the frozen selectors and positions with any $R$ occurrence at an index in $B$. These losses are $`O(tk/\epsilon)+o(sk)`$ because each record contains at most $2w+4$ slots. For $`p\in M_*`$ let $a(p)$ count its occurrences in $R$ whose coordinates are outside $F$. Call $p$ regular if $a(p)=1$. Use the unique such index $u(p)$ in that case. Positions with $a(p)=0$ can occur even when $p$ has no copies in $R$.

### One free selector

With one selector free, the expected number of candidates with $`a(p)\ge2`$ is $o(sk)$. Indeed for every such position choosing its gate leaves at least one $R$ index unread, since $`|E|\le1`$. The observation set of that position then has size at most two. Conditional on the frozen selectors the chance of choosing its gate is at least $1/s$. The unconditional expected number of such small supports in the chosen gate is $o(k)$ by the uniform bound of Section 2 divided by $`t=\Omega(s)`$. This proves the assertion.

### Blocks

For each usable $J$ record with one or two weak fields, form a block if all its weak fields belong to the list defining $F$ and their children are distinct, uniquely read in $F$, outside $B$, usable and have two concentrated fields each. A block consists of this parent and these one or two children. A parent with one child has a concentrated second name. Blocks are disjoint in records.

For such a block, count **occurrences** of regular candidates in any of its records. A child occurrence is paid, so the unique unpaid $R$ occurrence of a regular position always lies outside the block. If two block occurrences are of the same regular position, then on choosing its gate with one free selector, at most two observations remain for that position.

* If $u(p)$ is missed by the extra read, its record disappears.
* If $u(p)$ is read, the one extra index is spent outside $F$. No child of the block gains another reader. The block is therefore substituted in the completed partition. The two occurrences share its output.

The random-selector argument just given now shows that the expected total number of repeated regular occurrences in blocks is $o(sk)$, counting occurrences beyond the first within each block. A single affected position can be charged at most three times.

### Passing from one free selector to two

Both expectation bounds remain true. Compare with leaving only $i$ free in the same $z$. In $F$ at most $3k$ entries change. In $B$ the symmetric difference has size $o(s)$ uniformly, since the extra fields meeting $j$ previously supplied at most two indices each and now supply the small nondominant ranges, or are omitted as dominant. Only $o(sk)$ candidate memberships and regularity decisions can change, including the gate of $j$ itself. Only $o(s)$ blocks can appear or disappear. To check this, changed weak fields affect their own parents, and a changed coordinate or membership in $B$ can affect at most one block using it as a uniquely read child in either list. Each block has $O(k)$ slots. Finally, the marginal probability of any $i$ among the allowed pairs is at most $2/t$ eventually. This proves both bounds for two free selectors. Observations and $E$ may change freely in the comparison. Neither enters these two counts.

## 4. Two free selectors bound the block size

For each block $b$ let $`n_b`$ count occurrences of regular candidates. We claim that in the two-selector experiment

```math
\mathbb E\sum_b (n_b-2k)_+ = o(sk), \qquad (1)
```

where $`x_+=\max(x,0)`$. This counts both arguments, repetitions and all records of the block.

Fix $`\xi\gt0`$. Ignore repeated occurrences within each block for now. A block containing at least $`(2+\xi)k`$ **distinct** regular candidates has two different source gates with at least $`\nu k`$ candidates in a single argument of each, for some constant $`\nu\gt0`$. Indeed at most $`3D_0`$ source arguments are represented and one gate supplies at most $2k$ distinct positions. Choose a largest argument, remove its whole gate, then choose a largest remaining argument. One can use $`\nu=\min(1,\xi)/(3D_0)`$. Match the two groups position by position up to the smaller size.

Choose the two gates with the two free selectors. For **each** matched pair $(p,p')$ the union of its two observation sets has size at most five in the resulting partition.

1. If $u(p)=u(p')$, the six original occurrences already share an original output record. Each record can contribute to at most one observation.
2. If either unpaid coordinate has no extra read, that coordinate is omitted. This is sufficient even if a paid coordinate now has more readers.
3. Otherwise the two distinct unpaid coordinates exhaust $E$. No extra read can touch a paid child of this block. The block is substituted in the completed partition. At least one occurrence of each position belongs to the block, so at most five observations remain between them.

In the third case, for any child every possible reader outside the defining list for $F$ would have to come from $B$ or $E$. The former was excluded when forming the block and the latter lies outside $F$. Thus the test uses the entire range of controls with the chosen selectors fixed.

### Simultaneous pairs

We verify that the probability count actually yields many **disjoint** pairs with one common partition. For a given partial injection let $`b_\xi`$ count the blocks meeting the distinct threshold. Assign to each such block an ordered gate pair as above. Its conditional probability of being chosen in that order by $i,j$ is at least $`1/s^2`$. Count all resulting successes with their block identities.

For a fixed completed $z$, form a larger disjoint collection of possible blocks as follows. Use every usable $J$ parent with at least one weak field whose weak children are distinct and each occurs just once among **all** weak fields in usable $J$ records at this $z$. Ignore extra readers in nonweak fields. Every successful block for this $z$ belongs to that collection. In fact the fields missing from $F$ among these weak fields touch $i$ or $j$. They cannot be dominant and all their possible reads lie in $B$. None can read a successful child. This argument applies even in cases 1 and 2 above where actual substitution might fail.

For every source gate, over this collection the total number of occurrences of its argument positions is at most $6k$ by disjointness. Each successful block involving the gate requires at least $`\nu k`$ such positions. Also any one block has at most $3(2w+4)$ slots, hence only a bounded number of gates can meet the $`\nu k`$ threshold there. The selector injection assigns each gate to at most one selector, so each block and ordered gate pair determine at most one success among all possible ordered selector pairs. Consequently the multigraph of successes for this $z$ has bounded degree, with bounds depending on $`\nu`$ alone. Each edge meets the second forbidden outcome's matching condition in Section 2. Its number of edges is uniformly $o(s)$.

There are $`\Omega(s^2)`$ allowed ordered selector pairs. Averaging over this choice, the expected successes are $o(1/s)$ by the completed-injection bound, and at least $`\mathbb E[b_\xi]/s^2`$ by conditioning on the other selectors. Hence $`\mathbb E[b_\xi]=o(s)`$. Each such block has $O(k)$ slots and all other blocks contribute at most $`\xi k`$ excess each before repetitions. Add back the $o(sk)$ expected repetitions and let $`\xi`$ tend to zero. This proves (1).

## 5. Verification

[Fold.lean](Fold.lean) checks the mutual-pair operation used here. [Packing.lean](Packing.lean) proves `Packed.single` and `pair` without axioms. They show that consuming all the extra indices outside the paid set prevents any extra read inside. `oneWord` and `twoWords` derive supports of sizes at most two and five for the repeated and paired tests, given the omission and substitution conditions. An omitted occurrence maps to `none`. Both proofs report `propext`, `Classical.choice` and `Quot.sound`. From `lean/` with Lean 4.19.0 run `lean ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-packed-names/Packing.lean`. The experiments, sampling, degree estimate and asymptotic implication are handwritten.

Run `python3 -B packing_check.py` here. The [finite test](packing_check.py) varies both two-input child tables independently, reducing the 256 pairs to nine possible sets of outputs for all choices of four arguments and two more unpaid bits. For each set it independently varies the full reader truth table and two extra names over four coordinates and a fixed outside option. In all 3,600 combinations, preserving the stated summary of at most three bits preserves every read result, even when paid inputs are read again. There are 1,296 cases allowing substitution and 3,408 with distinct original output vectors giving the same summary. A third freely directed read defeats this specific savings test since $`(x\oplus y,u,v,x)`$ determines all four bits. The source comparison test separately flips the XOR polarities of two ordinary gates with arbitrary fixed operands and demands, checking 256 choices. These tests exercise local implications. They do not constrain the projection to realize any particular table or read pattern.
