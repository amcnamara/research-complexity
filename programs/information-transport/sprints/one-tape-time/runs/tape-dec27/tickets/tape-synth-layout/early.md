# Why an early choice can still need more than linear time

SYNTH · Candidate lower bound from blank · [Graph example](layout.md) · [Affine cut lemma](cuts.md)

A graph with two cheap arrangements does not supply a cheap uniform machine for either arrangement. Here is a converse for the exact fixed comparison model. It uses correctness **across lengths**, even on the inputs obtained by splicing accepting computations.

## Claim and assumptions

Fix a nonempty finite set of ports, indexed by $`j\in[q]`$ with $q$ fixed. At each permitted positive integer $p$ fix permutations $`\pi_{j,p}`$ of $`[p]`$. Data $D$ consist of one bundle of $q$ bits per index in order, then the $p$ bits of $y$ in the same order. Put $`m=(q+1)p`$. For each selector $b$ test a nonempty subset of the ports by requiring

```math
z_j(i)=y(\pi_{j,p}(i)) \quad\text{for all }i
```

on every selected port. The subset can depend on $p$. There are no further tests of the data. The sampled words $`D(u)`$ have $`y=u`$ and **all** ports filled by their permutations. The bits of $u$ are independent and fair. Suppose for some $`\beta\gt0`$ and all sufficiently large permitted $p$, every bisection of the $m$ data positions cuts at least $`\beta m`$ edges in the union of the comparison graphs with the ordinary input path. A bisection has sides differing in size by at most one.

For each $b$ allow even a separate fixed nondeterministic recognizer of the language $`1^p0D`$ for that selector. It starts with a blank local work tape, one work head and a separate pausable one-way input with permanent marker. Each step changes only the old work cell and moves by at most one. There is no length announcement, external clock, advice, reset or position query. An accepting path must give its one answer at halt. Soundness includes malformed strings and all forbidden lengths. Count **all** unit work displacements from blank through halt, including pauses and marker work. Write $`T_b(u)`$ for the minimum such count over accepting paths on the sampled word, with infinity if there is none.

There exist constants $`\alpha,\kappa\gt0`$ such that for every sufficiently large permitted $p$,

```math
\min_b \Pr_u\{T_b(u)\le \alpha p\log_2 p\}\le 2^{-\kappa p}. \qquad (6)
```

Thus at least one selector at each such length is expensive on almost all common positives, even on the cheapest accepting path. This also bounds the probability that **both** are cheap on the same seed. A fixed early selector can be inserted by the control after the delimiter, holding the real input. A fixed last bit can be inserted on first exposure of the marker. This covers one checked guess as well. These simulations only require constant control and can drain after an early decision without work motion. In [the example](layout.md#paid-routes-when-the-bit-is-known-early) the paid early upper bound therefore has the right order for the maximum over selectors. The proof does not require the exhibited implementation to be used.

## A class of paths with fixed visits

Use a product state that tracks the regular phases before and after consuming the first zero. Record that state even on pauses. Use a stationary drain through the endmarker before a final halt. This changes no work displacement. All logarithms below are binary.

Let $g$ bits suffice for one tape symbol, with $`g\ge1`$. A crossing of a work edge has a **short record entry** consisting of its direction, post-transition state and the newly exposed input symbol, possibly the marker. Let $`K\ge2`$ bound the number of entries. The short record of an edge is the chronological list of those entries. It omits times and input positions.

Fix a small $`\eta\gt0`$. Suppose for a given selector that more than $`2^{(1-\eta/2)p}`$ seeds have accepting paths of at most $`\alpha p\log p`$ moves. Choose one such path per seed. Tile the line at width $`w=\lceil\sqrt p\rceil`$, choosing for each path an offset with at most $`V=\lfloor\alpha p\log p/w\rfloor`$ boundary crossings. This follows by summing over offsets. A ray starting at a wall may have a shorter first tile.

Save a **full record** consisting of the offset and all boundary crossings in time order with their short entries and the number of input symbols consumed so far. Also mark the cut just after the last bundle advance, including the state, head position, next symbol and order relative to crossings. Split any active visit there. A crossing step belongs to its departing tile, including its write and any advance. If the cut coincides with a crossing take it just after that transition. Record the terminal state. Entry positions are determined by the crossing directions and start. Each path has $`O(V+1)`$ visits, so this description uses $`O((V+1)\log p)=o(p)`$ bits. Work locations are within the move budget from home.

For large $p$ there is a class $E$ of at least $`2^{(1-\eta)p}`$ different seeds with the same record. The input intervals consumed in each visit are fixed, including empty intervals. At a crossing the saved symbol controls repeated reads of a held symbol. A tile keeping its own earlier writes can replay all of its visits from one donor. A change of donor at the extra cut is also valid if its snapshot agrees there. In detail, concatenate the consumed intervals from the assigned visits. An advance supplies the old symbol of that step. Reads leading up to the next advance agree within a visit, and the recorded exposed symbols agree across every intervening boundary, including visits without an advance. The marker persists. States and entry positions match, so the local nondeterministic choices give a valid path on the assembled input. This is the [REUSE visit argument](../tape-reuse-joint/joint.md#one-pair-of-records) applied to one selector.

## Finding a strip with many variable data bits

On each side of the home tile orient the crossed boundaries outwards. Put $`h=\lfloor(\log p)/(4\log K)\rfloor`$. Start at the nearest boundary. If its list has length at most $h$ and the same list occurs farther out on this side, take the strip through that farther boundary, i.e. the cells **between** the two boundaries. Resume at its far boundary. Otherwise leave the next tile uncovered and advance one boundary. This selects disjoint strips. Each uncovered tile except home has a long inward list or the last occurrence of a short nonempty list on this side. Thus the number $U$ of uncovered visited tiles satisfies

```math
U\le 1+ V/(h+1)+4K^h,\qquad
gwU\le 4g\alpha(\log K)p+o(p).
```

Choose $`\alpha`$ small enough that $`gwU\le p/4`$ eventually, for both machines. Let $t$ be the number of $y$ advances in selected strips. Within $E$ encode the $t$ corresponding bits and the cut snapshots of the uncovered visited tiles. This is injective. Given equal codes, take the first donor everywhere through the cut and throughout on selected strips. On uncovered tiles use the second donor after the cut. By replay, the first donor's entire bundle stream is accepted with the second donor's $y$. The selected $y$ bits agree by the code. One tested permutation suffices to force equality of the two seeds. Hence

```math
(1-\eta)p\le\log |E|\le t+gwU,\qquad t\ge p/2
```

when $`\eta\le1/4`$. This use of a snapshot on the **uncovered** region complements the [earlier active tile bound](../tape-reuse-joint/controls.md#why-the-strict-format-costs-more).

Call a data position frozen if constant on $E$. At most $`\eta p`$ seed coordinates are frozen, since the others must index all of $E$. Each has $`q+1`$ occurrences. The strips consume at least $`p/2`$ data bits, so some strip with $`d\gt0`$ data advances has at most $`2(q+1)\eta d`$ frozen data positions. Its two short records agree, with positive common length $k$. The full record fixes the visits to the strip, their order and consumed intervals on every donor.

## Independent copies and the actual header

Use the [work-edge splice](../tape-synth-image/two.md#which-tiles-can-advance-the-input) at `e8cbc48e85d8e037f7a3e2b7866b9411e94225e5`. At equal short lists on one side of home, join the home-side history at one edge to the outer history at the other, translating the outer cells to be adjacent. The histories alternate at their successive listed crossings, starting inside, and the parity determines which side finishes. The old cell is written before leaving. All cells start blank, and each half sees its own earlier writes. The crossing states and exposed symbols match. Concatenating the actual consumed strings gives a valid input even with zero-advance visits, by the same held-symbol check as above. The cursor values are deliberately omitted for this splice.

In particular, keep fixed histories inward and outward of our strip and insert any number $`s\ge1`$ of copies between them. For **each** copy choose independently any donor from $E$ for the entire strip history. To see this, start with a fixed outer history beyond the far edge. Attach a donor's inside history through its far edge. The near edge of that donor still has the common short list. Use everything outward of this near edge as the next outer history. Repeat, and finally splice in the fixed inside history through the near edge. Splicing preserves the chronological order of each piece's own events. The resulting path uses every visit of every copy. No assumption is made that a contiguous substring is being duplicated.

The strip cannot contain the delimiter advance. Otherwise two copies would replay two transitions from the before phase into the after phase, impossible in the product control. All its nondata advances therefore consume header ones. Let $a$ be their number. Every assembled path accepts. Exact format soundness with two copies forces $`d=(q+1)a`$, so $`a\gt0`$. For $s$ copies the new header and data lengths are

```math
p_s=p+(s-1)a,\qquad m_s=(q+1)p_s. \qquad (7)
```

All these lengths are permitted. The fixed outer and inner pieces consume only $`O_p(1)`$ symbols, where the base length is now fixed. Keeping the phase in the record ensures every consumed bit remains in its proper phase. It is **unnecessary** for the split between the bundles and $y$ to be at a corresponding place in the repeated strips.

For fixed $s$, the visit order and lengths are independent of the donor chosen per strip. This follows from the fixed full records and the splice construction. A nonfrozen data bit within one copy can therefore change with every other copy held fixed. If an equality tested at $`p_s`$ touches such a position, its other endpoint must be inside the very same copy. Otherwise some accepted assembly would falsify that equality. There are at most

```math
q\bigl(2(q+1)\eta s d+O_p(1)\bigr)
```

exceptional comparison edges, since every position has comparison degree at most $q$. No independence between different bits of one copy is used.

## Why arbitrary reversals give only finitely many slopes

Fix the strip and let $s$ grow. A scan is a maximal segment of steps in one copy, starting after its entry crossing and ending with its exit crossing. No path can halt inside the strip, since its end lies on the same relative side of both boundaries by equal crossing parity. The same holds for every repeated copy. At either boundary, odd crossings point outwards and even crossings inwards. Thus for each index $`i\in\{1,\ldots,k\}`$ there is exactly one entry of index $i$ into a copy, from the near edge for odd $i$ and the far edge for even $i$. There is also exactly one exit of index $i$, to the opposite side from that index's entry. The scan begun by entry $i$ need not take exit $i$.

Let $`f(i)`$ be the exit index of the scan begun at $i$, and $`l_i`$ its number of consumed symbols, possibly zero. These are fixed by the full record. The function $f$ is a permutation because scans pair every entry with exactly one exit and exhaust the exits. From copy $j$, entry $i$, the next scan, if still in the chain, begins at

```math
\bigl(j+\delta(f(i)), f(i)\bigr),\qquad
\delta(t)=\begin{cases}1 & t\text{ odd},\\[0pt]-1 & t\text{ even}.\end{cases}
```

The intervening boundary is shared, so its crossing index agrees on both sides. This description permits immediate returns through the entry boundary as well as full sweeps. It does not impose a work-motion schedule within a scan.

Partition the history into maximal excursions in the chain of copies. There are at most $`2k`$, since each starts with a crossing from one of the two exterior pieces. During one excursion the indices follow a cycle of $f$. Let $H$ be its net signed displacement and $L$ the sum of its $`l_i`$ over one full cycle. If $`H=0`$, completing the cycle within the chain would repeat the identical copy and entry index, which is impossible. Such an excursion uses at most $k$ scans. If $`L=0`$ it contributes no data.

For every other excursion, fix an entry index and one offset of a consumed bit in that scan. The occurrences along this excursion have the form

```math
(\text{copy},\text{input ordinal})=(j_0+Ht,\ x_0+Lt)
```

for consecutive integers $t$ starting at zero, by adding the steps and consumptions around the cycle. Initial and terminal partial cycles cause no problem since the formula starts at the first occurrence. In data coordinates subtract the header and delimiter from the ordinal. Thus there are boundedly many types, each giving an affine dependence of input position on copy number with fixed nonzero rational slope $`L/H`$. The bound depends on the fixed initial path length and the finite record, never on $s$. Intercepts may vary with $s$. The short excursions with zero drift contribute only $`O_p(1)`$ positions.

Eliminating the copy index between two types gives a rule (5) of [the common cut lemma](cuts.md). In particular, two positions from different scans of a given copy may be arbitrarily far apart in the input. Only their affine relation across copies is used. All but at most

```math
2q(q+1)\eta m_s+O_p(1) \qquad (8)
```

comparison edges for this selector lie on a fixed finite list of rational slopes with an offset per rule. The list can include multiple rules with the same slope. A bounded number of slots for the excursions suffices, using empty domains when a slot is absent.

## Comparing the two answers

Assume at the same sufficiently large base $p$ both selectors have the hypothesized fast mass. Use separate classes, records, strips, donors and even machines. Nothing requires their short lists or their fast seeds to agree. Let the two strictly positive header increments be $`a_0,a_1`$. At

```math
p'=p+t a_0 a_1 \qquad (t=1,2,\ldots)
```

both conclusions (8) hold using $`1+t a_1`$ and $`1+t a_0`$ copies respectively. Take the union of the two finite lists and include the consecutive input edges. For $`m'=(q+1)p'`$ this gives a bisection cutting at most

```math
4q(q+1)\eta m'+O_p(1)+o_{t\to\infty}(m').
```

Fix $`\eta\le1/4`$ so that $`4q(q+1)\eta\lt\beta/2`$. First fix the base length and its strips, then take $t$ large. The list need not have a bound uniform in the base length. This contradicts the bisection hypothesis. Taking $`\kappa=\eta/2`$ proves (6).

**Scope.** The contradiction needs a bisection bound at the common pumped lengths. It applies in particular to the full family $`p=dn`$ of [the expanding construction](layout.md#expansion-survives-completion-and-bundling). It would be invalid simply to assume that an arbitrary infinite set of good lengths meets the progression. A machine given length-dependent tape contents at no cost is also outside the argument. The joint late proof has a different role. It uses common pre-selector behavior at one length and can charge quadratic motion even when common preparation is free.
