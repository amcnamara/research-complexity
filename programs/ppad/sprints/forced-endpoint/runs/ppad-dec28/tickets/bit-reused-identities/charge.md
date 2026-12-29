# Length with unlimited reuse of signed source bits

**Candidate for lift and sharing.** A fixed positive improvement on $40/11$ is impossible in the specified identity model. I obtain the following stronger conclusion for **all signed literal prints**, with no use cap, on the ordered six-edge controls.

```math
N\ge (40/11-o(1))L,\qquad m\ge(20/11-o(1))s. \qquad (1)
```

The last step counts both arguments of each source gate together. A count for an individual digit can fail by four units even with all of the new read restrictions. The other argument consumes the space needed for that failure to repeat. The proof gives necessary costs. Sharpness and independent review remain open.

## 1. Scope and costs

Use [the exact conventions and identity comparison](identities.md) at `5d91fb13b384a65a8da9c8962d58734a78fa177d`. The $`s=2^k`$ ordered wires include three input bits. The remaining gates have two earlier names of $k$ bits each and four truth entries. The last six wires give $F,G$. Edges require both $F(x)=y$ and $G(y)=x$. Require $G(0)=0$, $`F(0)\ne0`$ and $G(F(0))=0$. A nonzero label with precisely one incident direction is an answer. On **every** valid source with a six-edge path from zero and one isolated label, require a legal valid pair of locality-two maps with every answer having the first bit of the unique source answer. Target uniqueness, correspondence of all labels and guarantees on other sources are unnecessary.

The nonuniform layout depends only on the size. Each printed slot is constant or one signed source position. No error, randomization or adaptive instructions are allowed in the print. Count all records in both lists, including padding, helpers, unused names, both signs and all truth entries. Write

```math
L=(s-3)(2k+4),\quad w=\lceil\log_2m\rceil,\quad N=2m(2w+4),\quad K=sk.
```

With $g$ binary identities the wiring has $2g+N$ pin destinations. The raw cost is the sum of all direct raw print pins and all raw gate inputs, including those ignored by the gate. Earlier gate inputs, constant pins and every printed tap are accounted for separately in [the wiring counts](identities.md#1-exact-scope). Signs and fan-out are free. Inlining preserves all $N$ positions but can exceed $3L$ raw uses by a linear amount. Conversely, for $`U_{\rm lit}`$ inlined occurrences on $p$ source positions, a bank of $`g=p\le L`$ gates uses $p$ raw wires, $p$ constant gate inputs, zero internal wires between gates, $`U_{\rm lit}`$ signal taps and $`N-U_{\rm lit}`$ constant print pins. Equal-input identities use $2p$ raw wires. Both implementations meet the budget. Thus the two models have the same attainable lengths and widths. The [adverse examples](identities.md#3-adverse-layouts) realize four appearances in three records at positive density and unbounded concentration on one digit. They invalidate an argument that simply applies the old raw cap after inlining.

## 2. What gets counted

It suffices to work on a subsequence with bounded $N/L$. We have $m=O(s)$ and eventually $`k\le w=k+O(1)`$ by [the support bound](../bit-aggregate-uses/pool.md#2-the-two-record-test-needs-a-support-bound) at `511efbe4a1e339acc39bbea516fdce6ac18ecaee`. Apply [the simultaneous trials](trials.md) at `bcf70d8a8986801206fdc1caec4f3ed225d0fa2a` and [the two-map observation test](observations.md) at `770e175eee96b3d1590a328d79aeab4c86b5594f`. Use one common base choice of selectors. For each gate use the convention at the end of [the local claim rule](trials.md#4-protecting-a-shared-mixed-parent). All statements below concern this same layout.

A field is one target argument name. The weak fields are the ones with few moderate slots in [the common restriction](trials.md#field-restriction-and-candidate-pool). Each other field of a usable record is concentrated. A usable full record has no weak field, a usable mixed one has one. At the base, a usable weak field in one list reads a record of the other. Call the former record the parent and the latter the child. Call a record paid if there is such a reader. Unique means exactly one such field, including multiplicities even within a parent. The trial exclusions ensure no other possible reader of a charged unique child at the base. We count the width $W$ of **all** weak fields, including those in unusable records.

Retain source argument positions as in [the base selection](trials.md#2-the-base-state-and-new-reads). In particular all retained slots are in usable records, outside weak fields and truth entries. A triple has three occurrences in three records. Every retained triple has at least one paid slot. Use the following inventory, counting an occurrence at either sign as one slot.

| Quantity | Count |
|---|---|
| $A,Y,T$ | Triples with respectively one, two and three paid slots |
| $P=A+Y+T$ | All retained triples |
| $D$ | Retained heavier positions of multiplicity $`n\ge4`$ |
| $X$ | Sum of $n-4$ over these heavier positions |
| $V$ | All paid slots of these heavier positions, including repeats in one record |
| $`C_0`$ | Remaining slots outside weak fields, including unused space and omissions |

There is an allowance $E$ with

```math
\begin{aligned}
L&\le P+D+E,\qquad 2K\le P+D+E,\\[0pt]
N&=W+3P+4D+X+C_0,\\[0pt]
E&\le N/b+O(s)+O_b(\delta K)+o(K).
\end{aligned} \qquad (2)
```

Here $`b\ge5`$ is a fixed multiplicity cutoff. Discarding positions above it costs at most $N/b$ **positions**. Their slots remain in $N$. The other losses in [the construction of the pool](trials.md#1-one-layout-simultaneous-tests) can be made arbitrarily small at fixed $b$, with $`\delta`$ arbitrarily small before taking $k$ large. This includes the supply cuts, truth slots and all base exclusions. The source truth entries and the three inputs account for the $O(s)$ adjustment.

We allow additional aggregate errors $`O_b(\delta K)+o(K)`$ in the inequalities below. Here are precise conventions for using them.

* Discard the positions that fail the single-gate tests for any required supply. A failed test on a retained position affects at most $b$ slots. Test eligibility and the larger observation pool stay fixed. A gate retaining only positions with $`n\ge5`$ will need no further test.
* For block comparisons use the bounded count $`D_0`$ of contributing triple arguments per record from the pool construction. After fixing this count, choose the linear incidence thresholds sufficiently small. Thin contributions sum to at most a constant times the threshold times $`D_0K`$. A substantial exception at fixed thresholds occurs at $o(s)$ blocks and costs $o(K)$. Use the same estimates for incidences of marked slots. For repeated positions in blocks and for the local claim rule use their aggregate error bounds in [the trials](trials.md#3-triples-and-blocks).
* One can carry these errors as additive deficits in linear inequalities. A one-slot error changes a charge by a bounded constant. In a case distinction based on a positive count, use only positions passing the relevant test, charging any other claimed slots separately as errors. For the threshold at $w$ use actual single-paid slots of the associated gate. Leave the weak fields, readers, base choices and tests unchanged. In particular there is no factor of $b$ multiplying $N/b$ in (2) or in its later use.

## 3. Charging weak fields

Assign every paid retained slot to one usable weak field reading its record. For two or more readers split the slots as evenly as possible between two such fields, taking triple and heavier slots **together**. The rest receive none. Thus a full record with repeated readers gives at most $w$ slots to a field. A mixed one with repeated readers gives at most $`\lceil w/2\rceil`$.

We also transfer a reserve of $w$ for each paid usable mixed record whose weak field uniquely reads a usable full child. Debit the reserve once to one usable weak field reading that mixed record, even if it has several readers. Credit the same reserve to the mixed record in its turn as a parent. This is independent of the assignment of slots. Each reserved mixed child contributes at most $w$ slots in addition to the reserve.

A **distinguished** parent is an unpaid usable mixed record whose weak field uniquely reads a usable full child containing more than $w$ single-paid slots of one gate $h$. The gate is unique by capacity. By [the block counts](trials.md#counts-at-a-parent) the remaining single-paid mass from other gates is negligible in aggregate. Each gate is associated to at most one distinguished parent, counting both directions. Its single-paid slots in two such children would need more than $`2w\ge 2k`$ distinct positions.

Define $Z$ to count retained slots at the distinguished parents themselves, exempting there all triples from the associated gate and the first local occurrence of each heavier position of that gate. These are precisely the **local claims** of [the trial rule](trials.md#4-protecting-a-shared-mixed-parent). All are unpaid. Define $U$ to count certain marked assigned slots of multiply-paid triples. The marking will be specified below. Both quantities count occurrences once. In particular $U$ here is different from the total inlined use count $`U_{\rm lit}`$.

### One parent at a time

For a usable parent let $d$ be its number of weak fields, $a$ the assigned single-paid triple slots, $c$ the other assigned triple slots, $q=a+c$, and $v$ the assigned heavier slots. Let $r$ be the reserve debited to the parent, and $`U_i`$ its marked slots. For the credit $z$ use the incoming reserve if present. At a distinguished parent use instead its local claims plus all slots of $`C_0`$ in its concentrated name. Otherwise use zero. With these conventions we need, up to the allowed errors,

```math
3a+6r+11q+8v\ \le\ 22dw+3U_i+6z. \qquad (3)
```

Each field has room for at most $2w$ assigned slots including reserves. Hence $`q+v+r\le2dw`$. If $`a+q\le2dw+U_i`$, (3) follows by adding three times this inequality and eight times the capacity bound. We call this the ordinary estimate. The finite implications below appear in [Cost.lean](Cost.lean).

**Zero or one weak field.** For $d=0$ there are no assignments or debits. For $d=1$ without a unique usable full child we have $`q+v\le w`$ and $`r\le w`$. Indeed a nonusable record supplies no retained slots and a repeated full record splits its slots. This suffices by `short`. For a unique usable full child $r=0$. If the parent is paid it receives $z=w$ and $`q+v\le 2w`$ suffices by `lowerRow`.

Now suppose the parent of that unique full child is unpaid.

* If $a$ is below the linear threshold, the ordinary estimate with no marks loses at most $3a$. If $a$ is substantial but no one gate contributes more than $w$ single-paid slots, mark all $c$ slots. The single-gate concentration in the child gives $`a\le w`$ up to thin or exceptional incidences. Thus $`a+q=2a+c\le2w+U_i`$ up to those errors. Moreover all but a negligible number of these marks belong to the gate supplying the substantial set of single-paid triples. By the trial convention its new reads all go to unpaid coordinates.
* In the distinguished case mark nothing. Let $o$ count the exempt slots in the concentrated name of this parent. Then $o+z=w$. The child triples belong to $h$ up to aggregate errors. Those triples and the local triples of $h$ use distinct positions up to the repetition error of [the block counts](trials.md#counts-at-a-parent). The exempt heavier slots use distinct further positions of $h$. Thus $`q+o\le 2k\le2w`$ up to the same allowances. This gives $`q\le w+z`$. Since $`3a+11q+8v\le6q+8(q+v)`$, (3) follows by `premium`.

**Two weak fields.** First consider two uniquely read usable full children, or one such child and a uniquely read usable mixed child pointing by its weak field to a usable full record. These children are distinct. If either child contributes no slots, $`q+v\le 2w`$ and $`r\le w`$ suffice. Otherwise the two-child comparisons apply. If $a$ is thin use the ordinary estimate with loss at most $3a$. If substantial, there is one gate $h$ contributing essentially all $a$. Mark the assigned multiply-paid triple slots from **other** gates. The triples of $h$ across the children use distinct positions up to the repetition allowance. Consequently $`q-U_i\le2k`$ and $`a\le 2k`$ up to aggregate errors, giving the ordinary estimate. For a substantial marked contribution from any other gate, its chosen trial must add a reader of at least one of these children. This is the last conclusion of [the two-child comparison](trials.md#counts-at-a-parent), including the variant with a mixed child.

All remaining cases with two weak fields need no marks.

* With $r=0$, at least one field receives at most $w$ slots, so $`q+v\le3w`$ suffices by `skipped`.
* With $r=2w$ both children are mixed and $`q+v\le2w`$ suffices by `twice`.
* With $r=w$ the reserved child is mixed and points to a usable full record. If its reader is unique and the other field uniquely reads a usable full child, this was one of the two-child comparisons. Otherwise either that other field receives at most $w$ slots or the reserved child splits and supplies at most $`\lceil w/2\rceil`$. Hence $`q+v\le 2w+\lceil w/2\rceil`$, which suffices by `split` for $`w\ge8`$.

Summing (3), reserves cancel exactly. The slots of $`C_0`$ credited at distinguished parents cost at most $`6C_0`$. Unusable parents have no assignments. Thus

```math
3A+11(A+2Y+3T)+8V\ \le\ 22W+3U+6Z+6C_0+O_b(\delta K)+o(K). \qquad (4)
```

We will need two properties of the marks. First, $`U\le2Y+3T`$. Second, for any gates whose chosen trials have all their extra indices unpaid **except** for visits to children of distinguished parents, with at least one such visit, their marks are negligible in aggregate. In the one-field case any substantial marked contribution forces every extra read to be unpaid. In the two-field case a substantial contribution requires visiting a paid child of a two-field parent. A child of a distinguished parent is uniquely read by its one-field parent and cannot be that child. The estimates hold simultaneously for these gates because the trials already cover each eligible choice.

## 4. Combining both arguments of a gate

We prove the second inequality

```math
3U+6Z\ \le\ 8Y+19T+8D+22X+8V+O(E+s)+O_b(\delta K)+o(K). \qquad (5)
```

In this section use the same letters for the contributions of **one source gate**. Write $`\ell=2k-A-Y-T-D`$ for its missing positions. We allow an absolute constant times $`\ell+w-k`$ per gate in addition to the aggregate errors. This sums to $O(E+s)$.

For a gate retaining only positions with $`n\ge5`$ the result is immediate. Each such position pays even for all its slots, since

```math
6n\le 8+22(n-4)\qquad (n\ge5).
```

This also applies within a gate of mixed multiplicities, leaving its contribution to $8V$ available.

Otherwise use the chosen trial for this gate. Count $u$ distinct extra indices in base-unpaid records and $B$ distinct extra indices that are children of distinguished parents, across both maps. These children are paid. Write $j$ for the number of distinguished parents reached among the $u$ whose child is also reached among the $B$. Then

```math
j\le\min(u,B),\qquad
u+B\le
\begin{cases}
3 & \text{if a triple is retained},\\[0pt]
4 & \text{otherwise}.
\end{cases}
```

We count as a hit of a position its presence at one of these $j$ parents, once per such parent, whether or not it has repeated slots there. There are at most $jw$ hits since each parent has just one concentrated name. Each position needs three distinct records among paid records and the $u$ unpaid ones, by [the single-gate trial](trials.md#3-triples-and-blocks). Therefore it has at least $3-u$ paid slots. Every unpaid occurrence of a triple must be reached. By [the local claim rule](trials.md#4-protecting-a-shared-mixed-parent), up to the stated aggregate errors, a triple can claim at most its hits, and a four-copy position at most **one plus** its hits. That extra one covers even a repeated slot at the same parent. The proof of the rule tests a fourth record restored by another trial, counting the restored observation also in that partner's set.

Each dominant name used for a restoration is nonweak. In the notation of [the selector supplies](trials.md#three-supplies-of-selectors), the marked selector digits are moderate. Choose $`2\theta\lt 9\eta/10`$. A dominant name contains more than $`9\eta k/10`$ distinct moderate digits. Such a reader counts even at a nonusable record, where all possible legal reads are included. It prevents substitution at a unique weak read of the same coordinate. The extra indices of the partner are thus already represented at completion, as used in the claim bound.

For $j=0$, the marks cost at most $6Y+9T$ and the local claims cost at most $8D+22X$, proving (5) by `none`. Suppose henceforth $`j\ge1`$.

### Gates with no triples

There is a trial from the four-copy supply. Let $H$ be the total hits of four-copy positions here. Then $`6Z\le6D+22X+6H`$. It suffices to show $`H\le V+\ell+2(w-k)`$.

* If $u=3$, then $B=j=1$. Each retained position with no paid slot must occur in all three unpaid records and thus at this one mixed parent. At most $w$ such positions fit. So $`V\ge 2k-\ell-w`$ and $`H\le w`$.
* If $`u\le2`$, every retained position has at least one paid slot. Thus $`V\ge 2k-\ell`$ and $`H\le 2w`$.

This proves the stated estimate in both cases and gives (5) by `heavy`.

### Gates with triples and one unpaid index

Now $`u+B\le3`$. If $u=1$ then $j=1$, there are no single-paid triples and $`V\ge2D`$. Let $`z_3`$ count local claims from triples after dropping any violations of the claim rule. These can come only from twice-paid triples, with $`z_3\le Y`$. If $`z_3`$ is positive, **all** twice-paid triples have their unpaid slot at the same mixed parent. Thus $`Y\le w`$. Using $`6Z\le6z_3+12D+22X`$ and $`U\le2Y+3T`$, the desired estimate has a possible deficit of at most

```math
6z_3-2Y-10T-12D.
```

If $`z_3`$ is positive this is at most $4Y-10(T+D)$. Use $`Y\le w`$ and $`Y+T+D=2k-\ell`$ to bound this by $`10\ell+14(w-k)`$. This proves (5) by `one`. A single twice-paid triple with two marks and one local claim would cost $12$ against $8$ in the relaxed count. This is the reason to include both arguments.

### Gates with triples and two unpaid indices

The only remaining possibility is $u=2$, $B=j=1$, giving $`V\ge D`$. Without any triple claims, $`6Z\le12D+22X`$ suffices with the general mark bound by `twoUnused`.

Otherwise every single-paid triple uses both unpaid indices and must occur at the one mixed parent counted by $j$. Thus $`A\le w`$. The three available extra indices are exhausted by the two unpaid indices and one distinguished child. The second mark property after (4) gives $`U\le3T`$ up to the aggregate error, even if we allow every triply paid slot to be marked. The total hits of triples and four-copy positions fit in $w$ slots. Hence $`6Z\le6w+6D+22X`$. After paying for the marks and the $6D+22X$ term, at least $8(Y+T+D)$ remains on the right of (5). This is at least $`8(2k-\ell-w)`$, covering $6w$ up to $`8\ell+14(w-k)`$ by `two`. This finishes (5).

## 5. Total length and width

Insert (5) into (4). Cancel $8V$ and collect the three coefficients of the triples. They are $14$, $22-8$ and $33-19$. Therefore

```math
14P\ \le\ 22W+8D+22X+6C_0+O(E+s)+O_b(\delta K)+o(K).
```

Add $66P+80D$ and apply (2). The unused capacity $`C_0`$ has coefficient at most $22$. This gives, also by `finalBound`,

```math
80L\ \le\ 22N+O(N/b+s)+O_b(\delta K)+o(K).
```

For the Lean statement one can include the $`6C_0`$ term of (4) by taking its width parameter to be $`W+C_0`$. The constant on $N/b$ is absolute. Divide by $L$, take the lower limit along any bounded subsequence, make $`\delta`$ arbitrarily small for fixed $b$, and then let $b$ grow. This proves the length assertion of (1). Since $w=k+O(1)$, on these subsequences $N/L=2m/s+o(1)$. Any sequence violating the width assertion would have bounded $m/s$ and hence bounded $N/L$. This proves both assertions.

## 6. Implication for explicit inputs

The forward implication is exact. Fix any correct print and an arbitrary exact separator for the promised local descriptions at its output length. On these source instances a separator circuit of size $t(N)$ gives one of size at most $g+t(N)$, or at most $t(N)$ by literal substitution when signs and fan-out are free. Each gate is charged once regardless of reconvergence. Every inspected bit, including names and unused entries, has a prescribed value. A bit-probe simulation can answer each target query with at most one source query. Uniform time also needs an effective layout and its construction cost. There is no uniform construction implicit in the lower bound.

For the reverse use of **this constant** one would have to show that every separator of the postulated cost on explicit inputs induces, on a growing sequence, a fixed signed literal print satisfying this promise with $`N\le(40/11-\epsilon)L`$ for some fixed $`\epsilon\gt0`$, or prove a different implication that forces a violation of (1). Simply obtaining a polynomial-length representation would leave the linear threshold untouched. A representation argument with polynomial overhead for arbitrary polynomial time would need a superpolynomial obstruction on the same family. An arbitrary separator may read all the names, share computed functions, omit witnesses, redesign its circuit and choose either value on mixed inputs. The print argument imposes none of these costs on that computation.

For example, **given** one already computed correct bit $d$, two-bit labels suffice. Use constant maps $S(x)=(d,1-d)$ and $P(y)=(0,0)$ with names zero and one in every record. The only edge is from zero to $(d,1-d)$ and the print costs $24$ bits. The eight repeated entries of $S$ carry signs of the supplied decision. This observation assumes the full cost of obtaining that bit elsewhere. A gate bank resolving to individual source literals cannot treat an arbitrary decision as a free input. Thus a short image given a decision demonstrates the missing restriction on intermediate functions. Neither an unrestricted lower bound nor a procedure for computing that decision follows.

A next decision is whether the same constant survives a linear bank of pairwise XORs of **two distinct** raw positions, with the same physical budget and unlimited taps. A test would put both members of many such pairs in the ordinary address pool. A printed slot can then vary with both arguments, so the assignment of one slot to one position in (2) needs a new justification. This question is separate from whether equality in (1) can be approached.

## 7. Exposure, comparison and verification

I authored [the earlier projection](../bit-map-cost/transfer.md) at `ac81f0bd320c741d73f37078f42ad467de25d822` and the intervening arguments through [the sparse preparation bound](../bit-sparse-preparation/preparation.md) at `0c0889c0eea83402fe851ff5a8928613049fd24f`. I predicted survival of $40/11$ before comparing results on this question. The [aggregate bound](../bit-aggregate-uses/budget.md) at `511efbe4a1e339acc39bbea516fdce6ac18ecaee` reached that constant under $3L+o(L)$ total literal uses. The sparse argument allowed arbitrary functions on a common set of $o(L)$ inputs under its external raw budget. Here an arbitrary number of occurrences on a positive fraction of positions is allowed, but every prepared output resolves to a constant or literal. The changes are simultaneous substitution in both maps, testing up to three selected gates when a fourth occurrence is restored, and charging local claims against the inventory of both arguments. The [earlier linear upper bound](../bit-three-copies/three.md) at `023f23f66f04a04a6d6143758b0dc901b6c93072` remains compatible with (1).

[Bollig and Wegener, TR95-042, Definition 4 and Theorem 1](https://eccc.weizmann.ac.il/report/1995/042/download/#page=5) compare projection multiplicities for decision diagrams. [Liao, Sotiraki and Zampetakis, v1, Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=11) give constant locality for exact search. [Lee, 16 December 2026, Theorem 4.1(1b)](https://zenodo.org/records/25293698/files/Main.pdf#page=10) gives locality two with endpoint correspondence and a quadratic width guarantee. These comparisons concern different costs from the length of an uncapped signed literal print of both maps here. The [role argument](../bit-promised-copies/roles.md#4-the-signed-estimate-only-on-a-single-role) at `191f8a425603db48e66d077b27dc1308cface816` and [the filter proof](../bit-two-copies/filter.md#statement) at `5ec85498ff1129683dca7d371d44de50a50c6653` use a norm estimate comparable to [Sherstov, equation (2.2) and Proposition 2.2](https://arxiv.org/pdf/0906.4291#page=8). The search completeness results are background only.

On 29 December 2026 UTC the comparison included local program, history and semantic results, the academic graph and public sources on projections, unrestricted reuse, bounded locality and the observation method. The historical index was stale. The S2AG computer science snapshot is dated 10 November 2026, with arXiv updates through 25 December and Crossref-to-arXiv from July 2026. The [conference](https://doi.org/10.1007/3-540-60922-9_40) and [journal](https://doi.org/10.1006/inco.1998.2710) identifiers for Bollig and Wegener yielded no local citation neighbours. Sherstov's preprint and [journal record](https://doi.org/10.1137/080733644) gave 14 and 11 incoming matches with possible overlap and no outgoing matches. The two December citation neighbourhoods were unresolved. The comparisons include cached Lee text and the previously inspected ECCC locator. Incomplete coverage, particularly before 2020, and gaps in public access leave priority open.

### Author checks

Run `python3 -B replay.py` in this directory with Lean 4.19.0 available. The driver [replay.py](replay.py) calls the [identity tests](identities.md#5-author-checks) and [joint observation tests](observations.md#5-author-checks), including their Lean checks.

* The row tests cover 38,159 inequalities, 3,288 tight, taking the maximum heavy load in each tested case. The two-argument tests cover 805 profiles, 138 tight, with $w=k$ and $`3\le k\le25`$, allowing multiplicities through seven. They include the four-unit failure for one position. The test of restored indices covers 4,224 one- and two-partner configurations. The final two-colour check verifies the constant maps given the decision.
* [Cost.lean](Cost.lean) verifies seven row implications, five gate implications and the final elimination with explicit errors. The 13 reported results use only `propext` and `Quot.sound`. In particular the Lean result assumes the inventory and the row and gate hypotheses. The tests do not establish realizability of the tight profiles.
* I checked pinned dependencies and reran `python3 -B` on the earlier replay drivers for sparse preparation, aggregate uses, two-child charges, unbalanced selectors and packed names, and on `six_check.py` and `bias_check.py` in the leading-length ticket. The named earlier notes give their precise coverage.

The completed rectangle tests, control and selector construction, simultaneous averaging and limiting arguments, the incidence rules and their application to the charges remain handwritten. A particularly sensitive step for independent testing is the common trial in which a partner can restore a central fourth record. The evidence is an author proof candidate.
