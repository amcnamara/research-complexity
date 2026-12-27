# Preserving a joint accepting history through many erasures

ONLINE · Candidate hand argument · [Checked counting step](Capture.lean) · [Finite test](mix.py)

## Model

Take $n$ independent fair pairs $`(x_i,z_i)`$, starting at index zero. The requested bit over the binary field is

```math
F=z^{\mathsf T}A x,\qquad A_{it}={\bf1}\{i-t=2^j\text{ for some integer }j\ge0\}.
\qquad (1)
```

Use the [local model](../tape-online-replies/visits.md#computation) at `c5d406f07184d9442e08a01a52454af20279c827` with **private binary choices**. A fixed control reads the current symbol on a pausable one-way input and one symbol on an initially blank doubly infinite work tape. It may write this old work cell, move by at most one and advance the input by at most one, with a permanent marker. On each step it may also append a bit to an initially empty invisible word, submit that word for a stateless Boolean reply and erase it, or do neither. A reply can affect the submitting transition. The pending word and its length cannot be read. No clock, call index, externally accessible choice string, reset of the work tape or other channel is provided. Only the verdict at halt is observed. Every positive has an accepting path and every accepting path on any input is sound. We use only the latter property in the mass bound. Neither ambiguity nor the number of choices has a bound.

Write $D$ for unit work displacements through the decision, $L$ for the sum of the lengths of **all** submitted words, counting repeats. Both are bounded by elapsed steps, even with simultaneous motion and appends. There is no charge in $L$ for a never-submitted final word. Input pauses, empty submissions, calls after the marker and arbitrarily many local submissions are allowed. Drain any remaining input silently after a decision, without changing either count. Keep $q$ states after this normalization and use $`g=\max(1,\lceil\log_2|\Gamma|\rceil)`$ bits per work cell. All logarithms are binary.

## Rectangles on the input

On a split $`S,T`$ of the pair positions, with both bits of a pair together, write $`u=(z_S,x_S)`$, $`v=(x_T,z_T)`$. Then

```math
F=f(u)+h(v)+u^{\mathsf T} M v,\qquad
M=\mathrm{diag}(A[S,T],A[T,S]^{\mathsf T}).
```

If $`r=\mathrm{rank}(M)`$, a rectangle containing only positives has uniform mass at most $`2^{-r}`$. Indeed taking mixed differences kills both local terms. The two spans of differences of points in the projections must be orthogonal under $M$. Mapping the left span by $`M^{\mathsf T}`$ gives dimension at least $r$ minus its codimension, bounded above by the right codimension. Their codimensions therefore sum to at least $r$. Each side fits in one translate of its span.

We recall the [rank estimates](../tape-online-mask/rank.md#two-ways-to-get-rank) at `1bf3bfb56edb6797f34d62b24c02155bc8231bd6`. Put $`p=\lfloor\log n\rfloor`$, $`k=2^{p-1}`$, $`t=\lceil n/64\rceil`$ for sufficiently large $n$.

* If both sides contain at least $t$ of the first $k$ positions, then $`r\ge n/(256\sqrt p)`$.
* If $`S\subseteq[0,k)`$, then $`r\ge |S|`$. Use rows $`k+S`$ and columns $S$. The block is unit upper triangular since the next larger lag is $`2k`$.

For the first estimate, mask $A$ to keep only entries between the two sides. This matrix has rank $r$ by the two disjoint blocks. On a dyadic square of order $`m=2^a`$ along its diagonal let the restricted rank be $b$ and the first-side fraction be $v$. Then $`2(v(1-v))^2\le a(b/m)^2`$. At order one both sides vanish. At the next step write $`v_0,v_1`$ for the half fractions, $`d=(v_0-v_1)^2/4`$ and $`s=v(1-v)-d`$. Block triangularity gives at least the sum of the two child ranks. The induction applied to the average of the two child variances therefore gives $`2s^2\le(a-1)(b/m)^2`$. The block across halves, restricted to indices whose two colors differ, is unit upper triangular, giving $`d\le(b/m)^2`$. Now $`2(s+d)^2\le2s^2+d`$ because $`s+d\le1/4`$. On the leading $`2^p`$ square both side fractions are at least $`1/64`$, giving the stated constant. This follows the induction in [Cam, Gavoille, Le Borgne and Martiel, v2, Theorem 3](https://arxiv.org/pdf/2606.07110v2#page=9) with triangular minors for the lag matrix.

## Choosing one split on a path

We use the [two cases of the earlier visit log](../tape-online-replies/visits.md#geometry-and-ordinary-fields). Fix a move count $D$, a positive integer width $w$, and $`c=\lfloor D/w\rfloor`$. Any set of $w$ distinct boundaries contains one with at most $c$ crossings, also on any prefix. A step belongs to its departing cell for work, consumption and buffer operations alike. Sort the departing cells of the first $k$ input advances with repetitions. Let $a,b$ be the entries at ranks $t$ and $`k-t+1`$.

* **Wide.** If $`b-a\ge w`$, take one such cheap boundary in $`[a,b)`$ for the whole path. Its two sides are the owners. End visits at each crossing and at halt. There are at most $c$ junctions. The first rank bound applies to the split by consumed positions.
* **Narrow.** Otherwise stop just after the advance reaching cursor $k$. For the prefix through this stop take cheap boundaries in $`[a-w,a)`$ and $`[b,b+w)`$. A boundary at $j$ separates $j$ from $`j+1`$. The intervening strip has at most $`3w`$ cells. End prefix visits at crossings and the stop, combining simultaneous events. The whole suffix is one further visit. Assign interior prefix visits to owner one and both exteriors and **the entire suffix** to owner two. There are at most $`2c+1`$ junctions. The first side consumes $`S\subseteq[0,k)`$ of size at least $`k-2(t-1)\ge7n/32`$. Use the second rank bound.

Record the case, boundaries and initial region. At each crossing save the oriented edge, resulting state, new input cursor and new held symbol. Save the narrow strip contents at the stop and, if interior, the resulting work head and state. An exterior head and state are inherited by owner two or recorded on a crossing. Flag the stop, including any coincidence with a crossing. The prefix ends on an advance, before inspecting the new held symbol. With no crossing there, the suffix owner supplies that symbol. A final empty visit is allowed. Each visit consumes exactly the half-open interval between its input cursors. These intervals determine the input split.

## One name per spanning submission

Use the [pending fields](../tape-online-replies/visits.md#pending-words-across-visits) from the same revision. At every junction record the buffer **after** the departing transition.

| Situation | Fields |
| --- | --- |
| Empty | Empty flag |
| Nonempty and never submitted | Tail flag, no length or bits |
| Nonempty and eventually submitted | Live flag, current length $j$, total length $m$, actual reply |

For a nonempty entry also record whether it continues the immediately preceding nonempty junction entry without erasure, requiring those junctions to be consecutive. A live entry with this bit clear starts a new name. Each name describes exactly one submission. Its recorded lengths, bookended by $0$ and $m$, assign consecutive intervals of positions to successive visits. Equal endpoints give empty intervals. Uniting all intervals from each owner gives **one** split of this word. This works with returns to the same owner, different splits for different words, a submit on a crossing step and a long delay after the last append.

A visit entered with a live name either keeps it or ends it at its first submit. It can end one name, make many local calls, then leave with a different name. Even a rebuild with the very same bits, lengths and reply gets a new name. For example, carry the one-bit word zero through a visit, or erase by submitting and append zero anew. If the eventual submission is also of zero, both junctions give identical triples in both histories. Only the continuation bit separates the layouts. Empty calls and all other submissions with no nonempty prefix carried across a junction are local. A pending permanent tail cannot be submitted.

Let $h$ be the number of submitted names. Then

```math
h\le\#\{\text{junctions}\},\qquad
\sum_{i=1}^h m_i\le L .
\qquad (2)
```

The second inequality is on each actual path. At a fixed $D$ with $`D\le n^2`$, $`w\le n`$, and all submitted lengths bounded by a fixed polynomial in $n$, the logarithm of the number of records is bounded by

```math
\begin{cases}
O((1+c)\log n) &\text{wide},\\[0pt]
3wg+O((1+c)\log n)&\text{narrow}.
\end{cases}
\qquad (3)
```

Indeed absolute coordinates are bounded by $`D+w+1`$ from the origin. Each junction takes a constant number of bounded fields. The strip is saved once. No times, guess counts, total number of calls, private choices, or contents or length of the final tail occur here.

## Sound pasting

Fix a record, and for each submitted name choose a rectangle of **word fragments** on its recorded split, wholly within the recorded reply. Keep the actual accepting paths whose words lie in all the chosen rectangles. Then the product of the two **input** projections of these paths contains only positives.

Take any two retained donors. Use the first one's visits for owner one, the second one's visits for owner two, and the corresponding input projections. Each owner uses a single donor throughout, including its private choices. Rectangularity gives the logged reply on every recombined named word. To see that these are the words actually submitted, induct on the visits.

1. Before a visit, the ordinary state and head position agree with its donor by the crossing fields, the fixed start or the narrow stop rule. Work writes are to departing cells. Each owner retains its own work regions between visits, initially blank. At the start of the narrow continuation the exterior contents are already those of the second donor. Its interior contents agree by the strip snapshot.
2. A visit reads its own consumed positions and possibly the unconsumed symbol at its exit. Crossing fields fix that symbol all the way to the eventual consumer through any intervening pauses. The marker is permanent. The stop without a crossing needs no held-symbol transfer since its last step advances. This also handles a sequence of crossings at the very first cursor.
3. A pending prefix can influence the computation only upon submission. Follow the donor's finite sequence of choices, using its own appended interval on each name. Until the first submission in the visit there is no reply to disturb this sequence. If that submission finishes an incoming name, the preceding visits supplied exactly their prescribed intervals by induction, so this last interval gives the recombined word and the promised reply. Every subsequent submission before the end of the visit is local and sees the donor's word verbatim. With no incoming live name, calls are local from the start or the incoming tail is never submitted. These facts also preserve adaptive choices of the next length, an outgoing new prefix and the leaving transition itself.
4. Therefore the visits concatenate to an accepting path. Finite donor visits suffice even if they have unequal durations and the mixed path has a different total write count. All-input soundness proves the assertion.

In particular the mixed path need not satisfy the budgets or select the same cut on recomputation. We use no uniqueness of local fragments at a fixed input projection. That property drove the [earlier deterministic factorization](../tape-online-replies/visits.md#exact-form-of-a-class) and fails with private choices. Selecting the visits for different words from unrelated donors would also invalidate this argument.

## Charging the actual words

For a realized record, fix a distribution on safe rectangles for each submitted name. The choices of distributions may use the record but are shared by all donors of that record. For a word $y$ let $`p_i(y)`$ be its probability of containment under the distribution for name $i$. On a path with named words $`y_i`$, charge

```math
J=\sum_{i=1}^h -\log p_i(y_i)
\qquad (4)
```

with infinite cost at probability zero. Empty sums have cost zero. For any real $j$, the uniform mass of inputs admitting **some** accepting path with that record and $`J\le j`$ is at most

```math
2^{j-r}.
\qquad (5)
```

Choose one such path for each distinct input counted. Draw the rectangles independently across names. Each chosen path survives with probability at least $`2^{-j}`$, even with arbitrarily correlated words, since its words were fixed before the draws. For each outcome the retained inputs fit in a positive rectangle by sound pasting, so have mass at most $`2^{-r}`$. Take expectations. This uses neither disjoint records nor independence of the machine's actions. With uniform draws from integral covers it is just the product of cover sizes times $`2^{-r}`$. Normalizing fractional covers gives the same conclusion with total weights in place of sizes, in the convention of [Karchmer, Kushilevitz and Nisan, §2.1, Definitions 2.1–2.3](https://web.vu.lt/mif/s.jukna/Knizka/KKN95.pdf#page=3). The draws are a counting device outside the machine.

## Sparse and common replies

At each positive word length designate either reply as rare, with $K$ words of that color. On any split these are $K$ matrix entries. For the rare reply take singletons. For the common reply take, for each occupied row, that row times all its common columns. Add the empty rows together times all columns. Either way **at most** $`K+1`$ rectangles suffice, including the constant case. Equivalently, at a fixed reply, record the row if occupied and one default otherwise. Two rows with the same label agree on every column. One-sided words need only one rectangle for the realized reply. There is no requirement that the same polarity be rare across lengths.

There is a sharper option for the common reply. Suppose $`K\ge1`$ and set $`d=\lceil\sqrt K\rceil`$. A row with at least $d$ rare entries is heavy. There are at most $d$ heavy rows.

* With probability one half, take a uniformly chosen heavy row times its common columns, or the empty rectangle if none exists.
* Otherwise sample each column independently with probability $`1/(2d)`$. Take those columns times **all** light rows with no rare entry on any sampled column, in row-column order.

A common entry on a heavy row has probability at least $`1/(2d)`$ of capture. On a light row, conditional on choosing its column in the second experiment, the chance of selecting any forbidden column is less than one half by a union bound. Thus every common entry is captured with probability at least $`1/(8d)`$. The common charge is at most $`\frac12\log K+4`$. If the common entries instead all have one of $B$ local violation certificates, each specifying a product contained in the reply, use $`\log B`$. It is even enough that just the particular words under study have these witnesses, provided the list is fixed for the record before selecting donors. Both kinds of cost can be combined by mixing the draws with equal weights, paying at most one extra bit per name.

## Verification scope

[Capture.lean](Capture.lean) proves `sparse_preserves` for the occupied-row label, using an optional representative rare entry. It proves `capture`, the finite averaging and projection step of (5) from injectivity of selected inputs, soundness of every retained pair and a rectangle cardinality cap. Instantiate the cap by $`2^{2n-r}`$ and the hit probability by $`2^{-j}`$. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports only `propext`, `Classical.choice` and `Quot.sound`. From the root with the adjacent library built, run

```sh
F="$PWD/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-online-sparse/Capture.lean"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
 "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$F")
```

Run `python3 -B mix.py` here. It uses the fixed [alternating visits](../tape-online-replies/histories.py) at `c5d406f07184d9442e08a01a52454af20279c827`. Of each owner's five private bits two are visible input and three are choices. The test changes the rare polarity with length. Over 4,096 paths it checks 14,336 submitted names across 23,552 live junctions, 796,672 local submissions and 2,048 long tails. Of 327,168 ordered donor pairs sharing a record, all 41,216 sharing the row labels replayed the donors' actions and replies, including 30,464 with different local call counts. There were 352 record and visible input combinations with multiple label tuples. Ignoring just NO would miss 75,936 incompatible pairs of fragments, and ignoring just YES would miss 28,928. The test also checks the two common-reply bounds on 39,202 four-by-four matrices with one through eight rare entries.

The separate [geometry test](../tape-online-mask/walks.py) at the rank revision, rerun with `python3 -B ../tape-online-mask/walks.py`, checks 19,292 wide and 90,364 narrow pastes with constant work symbols. These audits concern finite transcripts, labels and counting. The tape induction, the rank inputs, the general sampling argument and the asymptotics are hand proofs.
