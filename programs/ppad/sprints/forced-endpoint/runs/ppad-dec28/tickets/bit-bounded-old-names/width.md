# A lower bound from the fixed reads of the successor

**Claim.** For every $`\eta\gt0`$ and all sufficiently large $m$, a fixed literal printer as below must have $`n\gt(8/3-\eta)m`$. This holds on one fixed choice of essential old tables with at most eight named references per old coordinate summed over **both** maps. The printer can see those tables first. It suffices to require correctness on old graphs having just one or three edges, all endpoints blue and the same edge out of zero.

## Conditions and proof idea

Use [the source convention](../../../../../../CONTROL.md), the [bounded controls](controls.md) and the [earlier projection model](../bit-essential-inputs/width.md) at `547f1e8f361a90463962eb286f2c8baf793c7a76`. The old maps are $`S,P`$, the new ones $`F,G`$. Each has a record per output with two binary name fields and $`O(1)`$ other bits. Allow fixed logarithmic headers. Old names are distinct and sorted. All four maps have locality at most two. The target name length is $`w=\lceil\log_2 n\rceil+O(1)`$, allowing bounded high padding at either width. Fix $n$, record boundaries and a constant or signed copy of one printed old bit at every printed new position before seeing old names. Repetition and omission are unrestricted. No target fan-out cap is assumed.

Require the entire directed mutual graph, except for extra isolates, to be a subdivision of the old graph. Replacement paths are simple with disjoint interiors avoiding all embedded words. The embedding preserves zero and the first bit of every old word. It can depend on the instance. The target has a valid zero source. Require a common total $T$ of crossings on these tests. For $`h=2^{m-1}`$, the counts in blue-to-red and red-to-blue order can in particular be $`(h+\delta,h)`$ or $`(3h/4+\delta,3h/4)`$ with $`\delta`$ the old signed difference, zero on these graphs. The proof only uses equality of the total across tested prints.

The [independent cube and global concentration](controls.md#what-remains-independent-under-the-cap) fail as proof devices here. Instead we protect a **bounded** set of target rows for one switch at a time. We charge the rows that would propagate changes too widely through fixed reads. At the remaining reads we can correct the few hits to the protected set using a bounded number of digit changes. Only then do we select switches to use simultaneously. Throughout, bounded means independent of $m$, with constants permitted to depend on the proposed gap.

## 1. How many fields can be fixed?

Fix $`0\lt\rho\lt1/100`$ and put $`b=\lfloor\rho m\rfloor`$. Suppose

```math
                         3n+30b\le8m .
```

The embedding gives $`n\ge m`$, so $`w=\ell+O(1)`$ for $`\ell=\lceil\log_2 m\rceil`$. Use the layer construction with $`k/w\to1`$. The digits under consideration are the $k$ low positions at both slots of both maps at each ordinary interior index. These are $`(4-o(1))mw`$ different printed positions. A simultaneous free cube is unnecessary.

If two digits at different indices are absent from the successor print, some whole predecessor record must contain both. Indeed, use [their comparison](controls.md#a-comparison-for-any-two-digits). The successor is fixed in the four settings. On both diagonals the path from zero uses all $T$ crossings. If no predecessor record contains both digits, every record of the off-diagonal equals one of its two diagonal versions, so it returns the right bit throughout the shorter diagonal path. Both paths follow the same successor from zero. This forces all $T$ crossings on the off-diagonal path from zero, impossible because it also needs a detached path visiting red between blue endpoints.

Thus $u$ omitted positions satisfy $`u^2\le4ku+n(2w+O(1))^2`$, by counting ordered pairs. We have $`u=O(\sqrt m\log m)`$. Freeze these and all digits used at any non-name position of $F$, costing only $`O(m)`$ additional digits. Freeze also every digit appearing more than $`D=\lceil100/\rho\rceil`$ times in $F$. This costs at most $`2nw/D`$ different digits.

Choose base values as in [the controls](controls.md#blocks-and-gates), with witness enabled and default flag, using the following freedom. Between each two consecutive layers take a perfect matching of ordinary positions, the same in both maps. Use its upward image in the lower negative slots and its downward inverse in the upper positive slots. Keep the outer guard references unchanged. Thus $j$ at a switch is now the matched upper neighbour of $i$. This simply permutes the ordinary positions within each layer, leaving helper positions in place. Every table and high block stays the same. The [switch equations](controls.md#reciprocal-switches) and their proof use only the paired incidence, layer order and avoidance of planted indices by new ordinary reads. The comparison to force digits can still use the original vertical base.

Choose the matchings **after** the printer, before any further freezing. For every successor name field and every old ordinary destination, at most $12$ different counted slots contributing digits to that field shall have base names at Hamming distance one from this destination in its layer. To prove this, use independent uniform matchings. For one destination layer there are at most four classes of such slots by map and side. In each class the base names are a uniform permutation of $`s-o(s)`$ positions. For four different slots of that class in the field, the probability that all four names lie among the at most $k$ neighbours is $`O((k/s)^4)`$. Union over $2n$ fields, $m$ destinations, four classes and at most $`w^4`$ choices gives $`o(1)`$. This proof requires no independence between classes. Fix the matchings. We can inspect raw projected words even when this base is outside the required domain.

Freeze also every counted digit whose single flip at its base name would hit a helper, losing $`o(mw)`$ digits by the uniform neighbour property.

Put $`\tau=\rho/100`$. While a remaining successor field has fewer than $`\tau w`$ **distinct** unfrozen digits, remove the field and freeze all its digits. There are at most $2n$ removals. Call removed fields fixed, the rest active and the remaining digits light. Every light digit occurs in one to $D$ positions of active fields and nowhere else in $F$. Let $J$ be the number of fixed fields. For large $m$ the total loss from $4mw$ to the number of light digits is at most $bw$, since the two explicit losses are at most $`2nw(1/D+\tau)`$ and the others are $`o(mw)`$. Therefore

```math
        (4m-b)w\le (2n-J)w,\qquad 4m+J\le 2n+b .
```

In particular the number of **nonlight** low digits among all the counted slots is at most $bw$. The target predecessor has had no role in freezing.

## 2. Stop the propagation through fixed fields

Each fixed field reading a legal name $x$ in output row $y$ gives an arrow $`x\to y`$. Ignore invalid addresses here and below, representing them by their actual raw words when testing equality to a legal code. Validity of both printed maps will be used only on the tested instances. The graph of these fixed arrows has indegree at most two. Use three counts at a row $x$.

1. Its number of outgoing fixed arrows.
2. The number of active fields reading $x$ at base.
3. The number of pairs of an active field and a light digit **in it** such that flipping just that digit at base makes the field read $x$.

The sums are at most $`2n,2n,2nw`$ respectively. Mark the colour coordinate and all rows where one of these counts exceeds $`M,M,Mw`$ respectively, using $`M=\lceil100/\rho\rceil`$. The marked set has size at most $b$ eventually. The last count includes flips changing several copies at once.

Start with all rows $`U_0`$. In each round retain in $`U_{a+1}`$ just the rows of $`U_a`$ that are marked or have a fixed arrow into $`U_a`$. For a constant $K$ with $`Kb\ge n`$, some $`a\lt K`$ has $`|U_a|-|U_{a+1}|\le b`$. Write $`U=U_a`$ and call its complement safe. A safe row is unmarked and every row reached by a fixed arrow from it is safe and was removed at least one round earlier. Thus its full set of reachable rows, including itself, is safe, has size at most $`1+M+\cdots+M^K`$, and contains no colour coordinate. Conversely a given row can be in at most $`1+2+\cdots+2^K`$ such sets by indegree.

Let $j$ be the number of fixed fields with output row in $U$ and $H$ the number of active fields with output row in $U$. Every unmarked survivor of the next round pays a different fixed field counted in $j$, since each such field reads just one address. Hence

```math
           |U|\le j+2b,\qquad H=2|U|-j\le J+4b,\qquad
           H+4m\le2n+5b .
```

This internal charge is essential. Paying for two active slots at every row ever named by a fixed field would lose the bound.

## 3. Find many possible switches

Take all [reciprocal switches](controls.md#reciprocal-switches) between neighbouring interior layers, in both orientations of the maps. We may omit a further constant number of boundary layers. There are at least $`2m-b`$ candidates for large $m$. The name slots that constitute their **pairs of ports** are disjoint across candidates. The primary offsets likewise occur once each in their role. A slot may also be a port in a different candidate. The four helper requests per candidate consist of the two primary offsets and the two analogous slots in the other records. Each slot participates in at most two candidates as a helper request.

Set $`r_0=\lfloor\rho w/2\rfloor`$. We have $`w\le k+r_0`$ and $`mr_0\le bw`$ eventually. Use the following deletions.

1. Remove any candidate with fewer than $`r_0`$ light digits at any of its four requested slots. Each such slot costs at least $`w-2r_0`$ nonlight digits, hence at most $2b$ slots and $4b$ candidates are lost.
2. An active field is dominated by a candidate if fewer than $`\tau w/3`$ of its light digits come from **outside** the two ports. Only one candidate can dominate it, since each field has at least $`\tau w`$ light digits and the port pairs are disjoint. One candidate dominates at most $`2kD/(2\tau w/3)`$ fields by multiplicity. Remove candidates dominating any active field in a row of $U$, costing at most $H$.
3. Call a light digit safe if **all** of its successor occurrences have safe output rows. Let $Z$ count the slots with fewer than $`r_0`$ safe light digits. Charge at least one position in $U$ for each light digit excluded for this reason. Distinct digits pay different positions. Thus

```math
             Zk\le Hw+bw+Zr_0,\qquad Z\le H+9b ,
```

using $`Z\le4m`$ and $`w-k\le r_0`$. Remove a candidate only when **both** primary offsets have this deficiency. Losing one orientation leaves the other available. This costs at most $`Z/2`$.

The number $`L_0`$ left satisfies

```math
 \begin{aligned}
  2L_0&\ge 2(2m-b)-8b-2H-Z\\[0pt]
      &\ge 16m-6n-34b\ge26b .
 \end{aligned}
```

For each survivor choose a primary offset with at least $`r_0`$ safe light digits. This specifies which orientation $p$ to use. Choose two such digits as the square coordinates. Start its protected set $R$ with every output row of a field dominated by its ports or containing a chosen digit. Close under all fixed arrows. By construction all rows in $R$ are safe. Its size is bounded by a constant independent of $m$. Each row belongs to at most $`O(w)`$ candidates' protected sets. Indeed a field is dominated at most once and contains at most $w$ chosen positions, each from a slot used only once as primary offset. Take the bounded reverse reachability set from Section 2 to get this multiplicity after closure.

## 4. Prepare one switch

We now work separately from the base for **each** survivor. We will make the four helper requests and ensure that no active field with output outside $R$ reads into $R$. The ports keep their base values. Throughout this construction only light digits change.

Call the two ports and the four helper slots reserved for this candidate. An active field with output outside $R$ has neither square digit, and at least $`\tau w/3`$ of its light digits are outside the ports. If fewer than $`\tau w/6`$ light digits are outside all six reserved slots, then at least $`\tau w/6`$ are in helper slots. There are only a bounded number of these latter fields by the $4kD$ available incidences. For each such field and each address of $R$ choose a fresh one of these helper digits and set one of its printed positions to **disagree** with that address, allowing for its sign. This uses only constantly many light digits and none is a square digit. These fixed disagreements prevent all hits from these fields, permanently.

Each helper slot still has $`\Omega_\rho(w)`$ editable light positions. Apply [the sparse helper property](controls.md#sparse-helpers-in-every-layer) from the current values, excluding the fixed disagreements. Use the square on the chosen slot and a single type on each of the other three. This requires only a bounded number of changes, counting the disagreement settings too. Freeze the four requests locally, allowing the square to vary. Every successor field outside $R$ is identical across its settings. The remaining active fields outside $R$ that may need repair have at least $`\tau w/6`$ distinct light digits outside the six slots.

## 5. Repair the other reads

Call an active field outside $R$ dirty if its current address is in $R$. Initially there are only a bounded number. At base this follows from the second count in Section 2. Each helper edit affects at most $D$ fields. Track as touched every field containing any digit changed since base, even if subsequently restored.

A light digit is dangerous if flipping it at base makes **any field containing it** read an address of $R$. There are $`O(w)`$ such digits by the third count in Section 2. Call a field difficult if it contains at least $`\tau w/12`$ dangerous digits. There are only a bounded number $B$ of difficult fields, since each digit occurs at most $D$ times.

For a dirty field flip a light digit in it outside the reserved slots. Unless the field is difficult, insist on a nondangerous digit. There are at least $`\tau w/12`$ candidate digits before the following exclusions.

- Require the chosen field to miss $R$ afterwards. Also require every previously touched field outside $R$ **affected by the flip** to miss $R$ afterwards. A field already dirty but unaffected may wait. For any one field and address, at most one digit occurring in the field would turn it into that address. Indeed, distinct digits toggle nonempty disjoint sets of positions in the current word. Exclude at most $`|R|`$ digits per field.
- Keep the old name in its ordinary part of the same layer, away from the two switch indices and away from the new ordinary destinations of other edited slots. Only $`o(w)`$ possible flips per **slot** would hit a helper. To see why this does not remove all choices when one field meets many slots, apply the precaution in the next paragraph.

For unedited slots the preliminary freezing in Section 1 rules out all helper hits. Each forbidden ordinary destination costs at most $12$ choices **in the entire field** on unedited slots by the matching property. At each already edited slot the uniform helper bound and the bounded list of forbidden destinations exclude $`o(w)`$ choices. When performing at most a fixed number of steps this leaves a positive number of legal flips.

Here is a uniform bound justifying that proviso. A repair always clears the chosen field. It can create dirty fields only among previously untouched ones, and then only on a difficult step. Once a field has been cleared it cannot become dirty again. A difficult field is therefore selected at most once. If there are initially $C$ dirty fields, the total number of steps is at most $`C+DB`$, since even a difficult step creates at most $D$ new hits. Formally, the number still dirty plus $D$ times the number of difficult fields never selected decreases strictly. Use this constant bound from the start in the exclusions above. At most $D$ fields and one ordinary destination are added per step. The procedure ends with no hits outside $R$. It never changes a reserved slot. It works for all three switch settings at once.

## 6. Choose simultaneous repairs

For each candidate keep one local solution. It touches a bounded number of old slots and successor fields, counting the six reserved slots and each slot edited in a repair. Count as touched fields just those containing a digit changed during the construction or in any square setting. Only constantly many digits change and each has at most $D$ such incidences. A bounded radius in the following graph therefore suffices to locate every touched slot or field from its possible starting points.

Join a counted slot to an active field when it supplies that field with a light digit. Degrees are at most $kD$ and $w$. The starting points are the reserved slots and the fields reading $R$ at base. Initially a dirty field either read $R$ at base or touches a changed helper slot. Each repair moves from a dirty field to a supplying slot and then to fields at this slot. Thus a constant radius works even if some corrected fields were dirty from the beginning. Each reserved slot is used in this role a bounded number of times. Each field starts for at most $`O(w)`$ candidates by the multiplicity of its base address in protected sets. Consequently any slot or field is touched by at most $`w^{O(1)}`$ local solutions.

Each old destination used by a changed slot is also used by at most $`w^{O(1)}`$ solutions. Its original slot name must be within a bounded Hamming distance, which gives $`w^{O(1)}`$ possible base names, each with at most four uses in the layers. This includes helpers in every switch setting, since reaching them required only constantly many changes. The same bound holds for original destinations and the switched indices themselves.

Select candidates greedily with disjoint protected sets, disjoint touched slots and fields, and disjoint old positions used for switch indices or for changed destinations across candidates. Each selection costs at most $`w^{O(1)}`$ candidates by the preceding bounds. In this selection draw an arrow to any different candidate whose protected set is read by one of the first candidate's touched successor fields under **any** of its three settings. Each candidate has bounded outdegree because the protected sets are now disjoint. Keep a constant fraction with no such arrows, by repeatedly taking a vertex of at most twice the original maximum outdegree in total degree and removing it and its neighbours. At least $`m/w^{O(1)}`$ switches remain.

Superimpose these local choices on the base, with arbitrary idle or active settings. The old controls satisfy every stated restriction. In particular an edited ordinary name has a unique new destination among edited names and misses all switched indices. A primary port stays paired. Helpers of different switches are disjoint. Two different local edits cannot combine inside one active field. A field not touched by a surviving solution keeps its base value. For every surviving $R$ we conclude the following.

- Every fixed field reading $R$ outputs inside $R$, by closure.
- Every active field outside $R$ misses it. For the local edits this follows from repair. For other edits this follows from the last arrow deletion. All unchanged fields outside $R$ miss it by the same local solution.
- Changing the square affects only successor records in $R$, including when a digit has many copies. The colour coordinate lies outside $R$.

Thus inputs agreeing outside that region still agree there after applying their respective successors when only that switch differs. This conclusion applies to every iteration from zero on the prints to be compared.

## 7. Use the actual predecessor addresses

For each predecessor record list the owner of its output coordinate if any, every switch with a square digit copied into any part of the record, and the owners of the two addresses with all switches idle. For each listed digit source also include the owners of both input addresses under either of its active settings alone. Use the raw print for this enumeration. At most $`3+5(2w+O(1))`$ different switches occur on a list. This includes both signs, all repeated positions and changes of the addressed coordinates.

Among $`A\ge m/w^{O(1)}`$ switches some pair occurs on no common list, since $`A(A-1)\gt n(3+5(2w+O(1)))^2`$ eventually. Activate just this pair. In each predecessor row at most one can affect the printed bits. Therefore the addresses actually read in each of the four settings are covered by the enumeration whenever they have owners.

Use the [opposite requirements](controls.md#reciprocal-switches). Compare an off-diagonal setting with both diagonals. Each diagonal differs from it at just one of the two switches. The two successor iterates from zero agree outside the differing region at every time, hence on colour. At each step through the shorter diagonal source path both diagonals have correct predecessor returns. For an off-diagonal output coordinate choose the diagonal differing at a switch absent from its list. The record agrees, its actual arguments agree, and the coordinate of the preceding word agrees. Thus this return too is correct.

The common segment from zero cannot repeat, since zero has no incoming edge and mutual indegrees are at most one. It carries all $T$ crossings of the shorter diagonal path. There are none left for the detached blue–red–blue path that must remain separate in the subdivision. This is impossible. Since $`\rho`$ can be arbitrarily small the claim follows.

## Verification scope

[Closure.lean](Closure.lean) proves the nested removal, earlier removal of dependants, flat round, charge, slot bound and final margin. [Repairs.lean](Repairs.lean) proves the distinct changes and forbidden-word count with repetitions, and termination under the finite repair conditions. Their eleven axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The [earlier footprint](../bit-live-digits/Footprints.lean) and [path](../bit-live-digits/Segments.lean) lemmas at `5b7a7298b5c918b3cc38992efcabe36fd978db87` cover the final combinatorial selection and segment inference under their stated hypotheses. The choice of base matchings, application of the finite charges, helper allocation, feasibility of each repair, simultaneous placement and asymptotic deductions are hand arguments.
