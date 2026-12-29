# How much of the old wiring has to remain accessible?

**Claim.** For all sufficiently large $m$, there is a fixed vector of essential two-input truth tables with the following property. A fixed literal projection of the names onto the two new maps, with the conditions below, requires

```math
                         n\gt2.525m .
```

The [old template](template.md) gives that vector. We allow the printer to know the entire vector in advance. We only require correctness on source-valid acyclic prints with **one or three old edges**, all endpoints blue and path lengths at most two. These prints even share the same distinguished edge. There is no computational task here for a separator.

Use the [source and mutual-edge convention](../../../../../../CONTROL.md). At the old width $m$ and new width $n$, each of the two maps has a record per output, including two binary names and a constant number of other bits. The old names in each record are distinct and sorted. Write $`\ell=\lceil\log_2 m\rceil`$ and $`w=\lceil\log_2 n\rceil`$ for their respective lengths, allowing a bounded number of extra high bits. The old index parameters in the template use the unpadded value of $`\ell`$. Take $w$ to include any target padding. Use fixed record boundaries and at most logarithmic fixed headers. Fix $n$ and every output bit as a constant or a positive or complemented copy of one old printed bit, before seeing the name values. Copies may be omitted or repeated arbitrarily. The target successor $F$ and predecessor $G$ have locality at most two, with no bound on how many records read a coordinate.

Require a legal target with source zero and exactly the old graph with edges subdivided, plus isolates. Use an injection preserving zero and the colours of **all** old words. Replacement paths are simple, with disjoint interiors avoiding the old images. The embedding itself may depend on the instance. Require a common total $`T\ge 2^{m-1}`$ of crossing edges at this old width. Either specified normalisation suffices. No condition on stretch, edge matching or layout generation is used.

We adapt the [field count](../bit-live-digits/capacity.md), [simultaneous placement](../bit-live-digits/selection.md), [two-region test](../bit-live-digits/arms.md#separating-the-effects-of-different-arms) and [sparse refinement](../bit-live-digits/result.md#reducing-the-test-to-one-or-three-old-edges) at `5b7a7298b5c918b3cc38992efcabe36fd978db87`. The major changes are the fixed essential tables in all comparisons, independently changing **actual** endpoint labels, different block sizes, and separate accounting for reciprocal and helper names. Here is the full argument.

## 1. Choose the helper positions before the printer

Use $`k,s,a,m_0,U`$ as in [the template](template.md#coordinates), with $U$ determined by the following choice. In each of the first $2a$ blocks of size $s$ put $`h=\lceil12\log_2\ell\rceil`$. Label a sparse set of coordinates as helpers of types $`0,t,r,t\oplus r`$. Require these two properties.

1. When all except any $h$ low digits are fixed, the resulting subcube contains each helper type.
2. Given $h$ free digits and two further designated digits, fix the rest arbitrarily. Some common choice of the $h$ digits makes the four corners in order $`00,10,01,11`$ carry the first square in [the switch test](switch.md#which-records-can-vary). Some choice gives the second square.

For existence, independently label each nonspecial coordinate with probability $`\ell^{-2}`$ per type and otherwise leave it unlabelled. For any one square request, at least $`2^h-6`$ disjoint trials avoid the six special positions, each succeeding with probability $`\ell^{-8}`$. Its failure probability is at most $`\exp(-(2^h-6)\ell^{-8})`$. Single-type failure is even smaller. The number of requests is $`\exp(O(\ell))`$, so with probability tending to one all succeed. The expected number labelled is $`O(m/\ell^2)`$, so a choice with that size bound exists by Markov. Fix it. The truth vectors and special coordinates are now fixed independently of $n$.

Assume towards a contradiction that $`m\le n\le2.525m`$. The lower inequality follows from the embedding. We have $`w=\ell+O(1)`$ and $`k/w\to1`$. In particular $`k\ge0.999w`$ eventually. All subsequent choices are legal settings of the names against this one fixed projection. Random assignments below only show that deterministic settings exist.

## 2. Force digits and concentrate many fields

Call the $k$ low name positions in the four slots at every $`i\in U`$ the digits. A slot is one of the two name positions of a record. There are $`4|U|k=(4-o(1))mw`$ digits. Each varies independently in [the four-block test](template.md#four-independently-addressed-blocks). Each can also control a detached path in [a two-digit comparison](template.md#two-chosen-digits-any-two-rows).

If two digits at different old indices are absent from the whole successor print, some predecessor record must contain both. Otherwise, in their comparison $F$ is fixed. From the two diagonal settings select whole predecessor rows to realise one off-diagonal setting, by taking all rows carrying the first digit from one diagonal and the remaining rows from the other. Both diagonals spend all $T$ crossings on the path from zero. On their common successor orbit, every arrival through the shorter diagonal segment returns correctly in both predecessor maps and therefore also in the selection. This leaves no crossings for the off-diagonal detached path, which must visit red and return to blue. This is impossible.

For $u$ omitted digits and record length $`C=2w+O(1)`$, counting ordered pairs gives $`u^2\le4ku+nC^2`$. Thus $`u=O(\sqrt m\log m)`$. At most $`O(m)`$ additional digits occur only outside the name fields of $F$. Hence $`4|U|k-O(m)`$ distinct digits occur in successor names.

Count each digit's multiplicity by the number of distinct successor name **fields** containing it. Freeze digits of multiplicity greater than $`w^{1/8}`$, losing only $`o(mw)`$ distinct digits by total capacity $2nw$. Call a field large if at least $`w^{7/8}`$ different remaining digits occur there. Let $H$ be the number of large fields.

On one input to the four-block test, all but $`o(m)`$ large fields can be made to read only $`o(m)`$ codes **in total**. To see this, assign each remaining digit independently to a uniform field containing it. Match one of its occurrences there. A large field receives at least $`w^{3/4}`$ matches in expectation, with variance at most its mean. By Chebyshev and averaging, fix the assignments so all but $`o(m)`$ large fields receive at least $`w^{3/4}/2`$ matches.

Greedily colour the graph of fields sharing any remaining digit with at most $`1+w^{9/8}`$ colours. Give each colour a uniform independent $w$-bit target. Set every assigned digit to match its chosen position, accounting for its sign. For a field, condition on all the other colours and on the target bits in its matched positions. Its unmatched printed bits are then fixed. In particular, any repeat of a matched digit is already determined, and a shared digit assigned elsewhere is assigned to a different colour. The unmatched **target** bits remain independent and fair. The distance from the field to its target therefore has conditional variance at most $`w/4`$ and conditional mean at most $`w/2-w^{3/4}/4`$ when the field received enough matches. Again by Chebyshev and averaging, only $`o(m)`$ large fields need fall outside distance $`w/2-w^{3/4}/8`$.

The union of the balls has size at most $`(1+w^{9/8})2^w\exp(-\sqrt w/32)=o(m)`$. We use the elementary fair-bit tail bound $`\exp(-2b^2/w)`$ for deviation $b$ on either specified side. It follows by multiplying the centred moments $`\cosh(x/2)\le\exp(x^2/8)`$ and applying Markov with $`x=4b/w`$. This establishes the simultaneous choice even with repetitions within and across fields.

Every setting has a valid image with at least $T$ distinct heads, since mutual indegree is at most one. If $F$ reads $j$ different coordinates its image has at most $`2^j`$ words. Hence $`j\ge m-1`$. The concentration just proved gives

```math
                   H\le 2n-m+o(m)\le(4.05+o(1))m .
```

The number of legal heads applies to the actual essential test, regardless of which blue end labels changed.

## 3. Charge the two uses of a name differently

Discard digits occurring in any nonlarge field or any non-name position of $F$. After freezing high multiplicities, these further losses are at most $`2nw^{7/8}+O(m)`$. Discard here means exclude from the count, with their values available to fix later. Let $d$ count the remaining different digits in $F$ and $p$ count those occurring there exactly once, in any position. Occurrences in $G$ are unrestricted. Keep only the large fields with at least $`0.01w`$ such private digits. Let $Q$ count kept fields and $`q_*`$ their total number of private digits, the **adjustable** digits from now on. Then

```math
\begin{aligned}
 d&\ge3.99999mw,& Hw&\le4.05001mw,\\[0pt]
 2d&\le Hw+p,& 99(p-q_*)&\le Hw-p,\\[0pt]
 Qw&\ge q_* \ge 3.9489mw .
\end{aligned}
```

The fourth inequality charges each discarded private digit to at least $99$ nonprivate positions on average in its discarded large field. The first inequality includes the entire loss outside $U$ and the loss from shortening the low blocks, both $`o(mw)`$.

Each old slot has $k$ low positions. Treat positions outside $U$ as unadjustable. Use two tests on the remaining supply.

- An ordinary record is **eligible** if each slot has at least $`0.02w`$ adjustable digits. This suffices to read helpers. Let $E$ count ineligible and reserved records together, across both maps.
- In eligible records deny a slot as a **port**, meaning the reciprocal argument of a switch pair, only if it loses more than $`0.4w`$ digits. It remains available as a helper argument. Let $B$ count denied slots of eligible records.

An unavailable record costs at least $`0.979w`$ lost positions in one slot. Every denied port costs at least $`0.4w`$ more, disjointly. Thus

```math
    (0.979E+0.4B)w\le 4mk-q_*\le0.0511mw,\qquad 3E+B\le0.157m .
```

The factor three pays for both port choices and a possible missing return at an unavailable record. Charging both names as unavailable whenever either cannot be a port would exceed the loss budget used below.

## 4. Sample before computing the read set

Use $`i,j\lt m_0`$ as the two sides of a bipartite graph of possible pairs $`(S_i,P_j)`$. A slot in column zero points into the first half, one in column one into the second. Mark $`b_0=\lfloor0.4w\rfloor`$ low positions in every permissible port including all its unadjustable ones. For counting only, mark any $`b_0`$ positions in every other slot. For each slot independently sample a uniform block of its half and fair marked bits. An edge is possible when $`S_i`$ and $`P_j`$ can point to one another under the two corresponding samples. For now include equal indices and all unavailable slots.

The number of incident edges using any one slot as port has mean

```math
            D=\frac{s}{a2^{2b_0}}=\Theta(m^{1/5}/\sqrt\ell).
```

Indeed, condition on its sample. There are $`s/2^{b_0}`$ opposite indices and the reverse tests are independent with probability $`1/(a2^{b_0})`$. With positive probability every such degree lies in $`[0.999D,1.001D]`$. For a sum of independent indicators of mean $D$, the exponential moment at $x$ is at most $`\exp(D(e^x-1))`$. Markov with $`x=\ln(1\pm0.001)`$ gives tails $`\exp(-\Omega(D))`$, enough for the union bound. An offset, meaning the non-port slot of an edge, has the degree of the opposite slot in its own row.

Fix such a sample. For eligible slots commit to the high block and unadjustable positions only, using the sample for these on permissible ports. On other eligible slots choose a block in the prescribed half and any unadjustable bits. On ineligible ordinary records choose the prescribed parity blocks and fix only the unadjustable bits. Fix the auxiliary rules of [the switch test](switch.md). Reserved and inactive samples used in the degree count impose no restrictions on these settings. An adjustable marked position is committed to its sample only if we later use that slot as a port.

Only adjustable digits may now vary. Let $`\mathcal P`$ consist of all $w$-bit words at weight distance at least $`10^{-5}w/4`$ from $`w/2`$. By the same tail bound $`|\mathcal P|=o(m)`$. Let $R$ include the colour index, all legal addresses in $`\mathcal P`$ and the legal addresses of all nonkept successor fields, and nothing else. This is fixed because adjustable digits are private to kept fields in $F$. Thus

```math
                   |R|+Q\le2n+o(m).
```

We do not assume that $R$ is independent of the samples. All degree bounds hold before any deletions using $R$.

## 5. Simultaneous helper requests and one temporary pair

Here is the assignment rule used twice. For any kept field to be concentrated assume that at least $`\kappa w`$ adjustable positions remain available in it, where $`\kappa=10^{-5}`$. For each eligible non-port slot needing a helper assume at least $`0.017w`$ available adjustable digits whose successor positions are in fields to be concentrated. An ineligible record needs no correction. Every low assignment in its two blocks works by [the endpoint calculation](switch.md#whole-graph-including-the-two-red-incidences). Allow at most two designated switching digits per field.

First set all available positions of each such field to the same bit, choosing the extreme farther from weight $`w/2`$. Privacy makes these independent settings, even with complemented copies. The weight distance is at least $`\kappa w/2`$. For each helper request choose $h$ correction positions uniformly without replacement, independently across slots. With designated digits excluded there are at least $`0.016w`$ choices per position before sampling. For any $u$ specified positions in one field the probability of selecting all of them is at most $`(h/(0.016w))^u`$, by grouping by slot and multiplying successive sampling ratios. With $`u=\lceil w/\sqrt{\log_2 w}\rceil`$ the probability that a field has at least $u$ corrections is at most

```math
          \binom wu \left(\frac{h}{0.016w}\right)^u
          \le \left(\frac{eh}{0.016u}\right)^u=\exp(-\omega(w)).
```

There are only $2n$ fields. Fix choices with at most $`o(w)`$ changes per field, including the designated digits, and fulfil all requests by Section 1. Each field being concentrated remains in $`\mathcal P`$ simultaneously under all switch settings. A designated digit can participate in the initial extreme setting and then be overwritten.

Apply this rule first with no ports. All kept fields have at least $`0.01w`$ adjustable positions and eligible slots have at least $`0.02w`$. Use their default helpers. This is just a bit assignment. To invoke correctness on **three** edges, take any possible pair with two eligible records, permissible ports and distinct indices. The initial count is at least $`2m_0(0.999D)\ge1.995mD`$ for large $m$. Ineligibility and denied ports cost at most $`(2E+B)1.001D`$ edges, and equal indices at most $m$.

For this pair overwrite only the adjustable positions of its four names, making reciprocal pointers and choosing $`A=t\oplus r`$, $`B=t`$ in [the arm equations](switch.md#which-records-can-vary). The port samples allow this and each offset has enough adjustable digits to choose its helper. Only witness zero passes at tag one. The print now has exactly the source edge and one detached path. Its target has at least $`2^{m-1}`$ distinct heads. All except possibly the first on each of its two paths are in the image of $`F^2`$.

Let $V$ count kept fields whose **output row index** lies in $R$. At most $4k$ successor fields changed since the first assignment. If $J$ is the set of legal names they now read, $F$ reads only $`R\cup J`$. Within rows of $R$ the $V$ kept fields read only $`\mathcal P\cup J`$. The extra rows of $J$ cost at most $`2|J|`$ more inputs. Therefore $`F^2`$ uses at most $`2|R|-V+|\mathcal P|+12k`$ different coordinates. The image size is at least $`2^{m-1}-2\ge2^{m-2}`$. Hence

```math
   |R|\le1.1012m,\qquad
   m-2\le 2|R|-V+|\mathcal P|+12k,\qquad V\le1.2025m .
```

For these constants absorb $`|R|+Q-2n`$ and $`|\mathcal P|+12k+2`$ separately into $`0.0001m`$. Undo the temporary assignment. The bound on $V$ persists since it involves only fixed positions and $R$. The [finite perturbation lemma](../bit-live-digits/Sparse.lean) and [image lemma](../bit-live-digits/Images.lean) at the pin above use just these hypotheses.

## 6. Enough pairs remain after deleting visible slots

A slot dominates a kept field if fewer than $`\kappa w`$ of the field's adjustable positions come from other slots. Each field has at least $`0.01w`$ such positions in total, so two distinct slots cannot both dominate it. A slot dominates at most $101$ fields since each takes more than $`(0.01-\kappa)w`$ of its digits.

Forbid using a port that dominates a field with output in $R$. This costs at most $V$ slots. Forbid switching on an offset with fewer than $`0.003w`$ adjustable positions whose output rows are outside $R$. If $Z$ is the number of such offsets, their lost positions and those in rows of $R$ together give

```math
           0.996wZ\le Vw+4mk-q_*,\qquad Z\le1.259m .
```

Count all losses in units of $`1.001D`$.

| Cause | Upper bound |
|---|---:|
| Unavailable record or denied port | $`2E+B`$ |
| Port dominating a field in a row of $R$ | $V$ |
| Neither switch orientation possible | $`(Z+2E)/2`$ |

The last row uses two incidences per lost edge. The successor offset must be forbidden. The predecessor offset must also be forbidden or the extra return $`P_i`$ unavailable. A missing $`P_i`$ prevents at most two slot degrees at $`S_i`$. A denied **port** in $`P_i`$ still permits that record to read the two tag helpers when eligible. This is why the extra loss charges only $E$.

The remaining number of pairs in units of $mD$ is at least

```math
           1.995-1.001\left(0.157+1.2025+1.259/2\right)
                   =0.004011 .
```

Choose one permitted switching orientation per remaining edge. In particular both offsets are helper slots in eligible records even if one could never have been a port.

## 7. Isolate simultaneous changes

Join two distinct old indices when their adjustable digits occur in a common successor **record** of the target. This graph has maximum degree $`O(w^2)`$ since an index supplies at most $4k$ digits, each occurring in only one such record, and a record holds at most $2w$ adjustable positions. Delete pairs with equal or adjacent endpoints. This costs $`O(mw^2)=o(mD)`$ edges since $`D=\Theta(m^{1/5}/\sqrt{\ell})`$. Greedily retain pairs whose endpoints have distance at least three from the endpoints of every other retained pair. Each step removes $`O(w^4D)`$ candidates, using the degree bound in both directions of the bipartite graph. This leaves $`\Omega(m/w^4)`$ pairs with disjoint radius-one neighbourhoods across pairs.

Tentatively plant both ports of each pair. In each field dominated by one of its ports, called exceptional, set all other adjustable source digits to zero. Its address is now determined. No field can contain adjustable digits of two planted ports because the endpoints were separated. At most $202$ fields are exceptional per pair. Every exceptional field has output outside $R$.

Any unplanted slot loses at most $`202\kappa w`$ positions to these extra zeros, since its index is at distance at most one from an endpoint of any pair charging it. It keeps at least $`(0.02-202\kappa)w\gt0.017w`$ positions when eligible. Each selected switching offset has at least $`(0.003-202\kappa)w`$ adjustable digits left in rows outside $R$. Designate two of them for the square.

Define each pair's region to be the target output indices of its exceptional fields and its two designated digits. These regions are disjoint, avoid $R$ and thus avoid the colour bit. Draw an arrow from one pair to a **different** pair when an exceptional address of the first hits the region of the second. At most $202$ arrows leave any vertex. Repeatedly choose a vertex of total degree at most $404$ in the remaining graph and discard its neighbours, retaining that vertex. Such a choice exists by averaging. At least a $`1/405`$ fraction survives, with no arrows in either direction.

Undo the tentative settings of discarded pairs. This leaves the exceptional addresses and designated positions of the survivors unchanged by the radius-one separation. Each remaining nonexceptional kept field contains adjustable positions of at most one planted port and is not dominated by it. At least $`\kappa w`$ adjustable positions are still available there. The assignments to exceptional fields use up no digits elsewhere because of privacy in $F$. Each field contains designated positions of at most one pair.

Apply the helper rule of Section 5 to the remaining kept fields with all requests of [the switch construction](switch.md). Ineligible names use the full free ranges. Every nonexceptional read is in $R$ when used. Exceptional reads can hit only their own region or the complement of all regions. Switching an arm changes just the designated digits, whose unique successor occurrences are inside its own region. It follows that for two tested prints differing only at that arm, inputs agreeing outside its region have successors still agreeing outside that region. This statement holds for any number of iterations from zero.

## 8. Price the return map on the actual addresses

Let $A$ count surviving arms. For each predecessor output $j$ make a list of arms.

- Include the owner of $j$ if any, all arms with designated digits copied in the record, and owners of its two input addresses with all arms idle.
- For every arm with a designated digit in the record, include owners of both addresses under either active choice for that arm alone.

There are at most $`3+5C`$ entries after removing duplicates, where $`C=2w+O(1)`$ is the full record length. Idle and single changes can be inspected as raw bits, ignoring invalid codes. Since $`A=\Omega(m/w^4)`$ we have $`A(A-1)\gt n(3+5C)^2`$ eventually. Some pair is on no common list. Use only those two arms actively, the rest idle. At most one of the chosen arms can affect any one predecessor record. Its possible addresses on the four tested inputs are therefore covered by the list whenever they have an owner. This accounts for changing input names as well as the returned coordinate.

Use the [opposite requirements](switch.md#a-comparison-on-promised-inputs) on this pair. Take the two diagonal prints and one off-diagonal print. The off-diagonal successor iterates from zero agree with each diagonal's iterates outside the region of the one arm in which they differ. Thus all colours coincide. At every step through the shorter diagonal source path, each diagonal predecessor returns the previous word. For each coordinate $j$ of the off-diagonal predecessor choose the diagonal differing at an arm absent from its list. The row is then identical, its inputs agree and the previous coordinate $j$ agrees. Every return succeeds, even though different coordinates may use different diagonals. By source validity and mutual indegree at most one the segment cannot repeat.

Thus the off-diagonal path from zero also uses at least $T$ crossings, leaving none for the detached path through red. This contradiction proves the claim.

## Verification scope

[Placement.lean](Placement.lean) checks the new retention, per-row losses, combined cost, visibility and switch bounds, surviving fraction and remaining positions. Its seven reports use at most `propext`, `Classical.choice` and `Quot.sound`. [Template.lean](Template.lean) and [Join.lean](Join.lean) check the new Boolean conditions. The pinned [footprint](../bit-live-digits/Footprints.lean) and [segment](../bit-live-digits/Segments.lean) lemmas cover the final counts and return argument under their explicit premises. The sampling, assignment order, incidence interpretations and asymptotic deductions are hand proofs.
