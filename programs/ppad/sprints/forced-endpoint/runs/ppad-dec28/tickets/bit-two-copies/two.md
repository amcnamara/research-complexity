# Two printed copies still cost a logarithmic factor

**Candidate negative answer for lift.** Suppose a projection from ordered pairs of Boolean circuits to locality two preserves whether there is a red sink on **every** source-valid input. If at most two copies of each source bit are printed, then on a family of source lengths $L$ the target length satisfies

```math
N=\Omega(L\log L).
```

This rules out the proposed linear-length projection even without uniformity, without a vertex decoder and allowing complemented copies. Preserving the exact nonzero endpoints with incidence and colour, as required here, implies the red sink condition. The examples use mixed instances. This proof leaves open the two-copy question for **only** the common colour on promised inputs.

In fact allow arbitrary multiplicity and let $`U_2`$ count all positions used zero, one or two times. On the same family, if $N=O(L)$ then

```math
U_2=O\left(\frac{L}{\sqrt{\log L}}\right).
```

Thus almost every position must occur **at least three times**. The one-copy obstruction underestimated the required repetition for exact incidence. The minimum attainable maximum at linear length could still be larger.

## Format and idea

Use the [ordered format](../bit-map-cost/transfer.md#model-and-result) at `ac81f0bd320c741d73f37078f42ad467de25d822` and the [exact endpoint convention](../../../../../../CONTROL.md). Fix three input wires. A joint array on $`s=2^k`$ wires has $s-3$ ordered gates. Each has two $k$-bit names of earlier wires and four table bits. Equal arguments are allowed. The last six wires are $F,G$ in that order. Require $G(0)=0$, $`F(0)\ne0`$ and $G(F(0))=0$. The target has two lists of $m$ local records for $S,P$. Each record has two names of width $`w=\lceil\log_2 m\rceil`$ and a four-bit truth table. Call each name a field and the table a single field. The bit lengths are

```math
L=(s-3)(2k+4),\qquad N=2m(2w+4).
```

Each of the $N$ positions is fixed by the layout for that size to be a constant or a signed copy of one of the $L$ input positions. Count both signs, all padding and both lists. Names must be legal on the inputs used. There is no parsing or auxiliary advice depending on the data. The target must be source-valid there. A red sink has first bit one, an incoming mutual edge and no outgoing mutual edge.

The source will test the same printed names in three different contexts. A red sink requires a successful check in all three. A target red sink has a short description consisting of the endpoints of one mutual edge and a single failed composition test. Once the edge is fixed, each printed name reads just one bit of a fixed vertex, apart from three records for the failure. Here is how the argument handles arbitrary placement of address bits.

1. Restrict some source addresses to grids. A target field will either depend on one side of the grids, or be one of at most two special names per address.
2. Restrict the grids slightly further so these special names all read from a small common set of physical indices. This controls the number of possible tuples of tests, even when each selected address undergoes its own permutations.
3. Apply the [rectangle bound](filter.md). Two joint read bits per address plus a rectangle cannot certify all three-bit demands with so few witnesses.

## 1. Available positions and a three-context source

Call a position available when it is used at most twice. Write $`[r]=\{0,\ldots,r-1\}`$ and similarly for other sizes. For $`1\le p\le k`$ let $`M_p`$ be the number of gates with at least $p$ available positions in a single argument name. Either name may qualify, and each gate counts at most once. We prove the following estimate with absolute constants, simultaneously for all integer $`p\ge\sqrt{k}`$.

```math
M_p p^2=O((m+s)k). \qquad (1)
```

It is immediate for $`m>sk`$ or $`M_p\le s/k`$. Otherwise put $`M=M_p`$ and take the largest power of two $`r\le M/128`$. Thus $`M/256\lt r\le M/128`$, $`r>s/(256k)`$ and $`w\le2k`$ for large $k$. Write $`l=\log_2 r`$. In each selected name the $l$ low positions still contain at least $p/2$ positions used at most twice, since $`k-l\le\log_2 k+8`$. The omitted high positions can be fixed as part of choosing an aligned block.

**Reserve wires before setting any parameters.** Index from zero. Ignore the first $4r$ and last $16r$ wires when choosing from the $M$ gates. At least $108r$ candidates remain. Use the earliest $16r$ as a pool of control bits and the last $r$ as candidate query gates, choosing a qualifying name at each. The gap leaves space for a block of $r$ consecutive wires starting at a multiple of $r$, with at least $5r$ preparation wires just before that block. All these wires come after the pool and before the queries.

* Each pool wire can supply one independent bit **using only a single available position**. For every $`0\le j\lt l`$ set wire $`r+2^j`$ to constant one and wire $r$ to zero. If position $j$ is available, the pool gate copies its chosen argument, whose name is $r$ or $`r+2^j`$ according to that bit. The other argument is fixed. Thus the free position indeed has multiplicity at most two. Section 2 specifies which pool bits to use.
* For a subset of $t$ query gates, the chosen argument is the aligned block's start plus the $l$-bit word $`A_i`$. The gate copies that argument. We vary only chosen available positions in $`A_i`$, fixing all other low bits to zero. Unused gates can be fixed zeros.
* A table $`T:[r]\to\{0,1\}^3`$ has coordinates indexed in the order $4,2,3$. For label $x$ equal to any of these three, location $a$ in the block returns $`T(a)_x`$. Use one independent pool bit per table entry bit. With the first bit most significant, choose between entries 2 and 3 using the low bit of the label, then between entry 4 and this result using the middle bit. A multiplexer takes three binary gates. Use the $5r$ preparation positions and place the final ORs at the aligned positions.
* For each query use three more independent pool bits for its demand $`d_i\in\{0,1\}^3`$. On label $`x\in\{4,2,3\}`$ multiplex as above, compare with the copied block bit, and conjoin the tests over all active queries. This takes at most $8t$ gates. On the three labels the same result wire therefore supplies
  $`B_x=\bigwedge_{i=1}^t[T(A_i)_x=(d_i)_x]`$.
  The final proposals cost a constant number of further gates and fit in the suffix. Only $`3r+3t\le6r`$ pool bits are needed.

Define the non-default proposals by

```math
\begin{aligned}
 F(0)&=1,& F(4)&=3,& F(2)&=4B_2,\\[0pt]
 G(4)&=2B_4,& G(3)&=4(1-B_3).
\end{aligned}
```

All unlisted proposals are zero. The permanent edge $`0\to1`$ verifies the three source conditions. Only label four can be a red sink. It receives a mutual edge from two exactly if $`B_4=B_2=1`$, and sends one to three exactly if $`B_3=0`$. Hence

```math
\text{there is a red sink}\quad\Longleftrightarrow\quad
T(A_i)=d_i\ \text{for all }i. \qquad (2)
```

All choices of the table, words and demands are source-valid. For example with a single active query and demand $000$, changing just the selected entry to $100$ or $010$ kills the incoming edge in two different ways. Changing it to $001$ leaves the incoming edge and supplies the outgoing edge. Checking just the component of zero cannot distinguish any of these tests.

## 2. Getting many grids regardless of the placement

Consider only the positions of the projection layout, before assigning source values. The support of an available bit is the set of target fields containing it. Its size is at most two, even if a field contains the bit twice. Fix $`\theta=1/1024`$ and $`\alpha=\theta^2/2`$.

For each of the $r$ query candidates, start with its available low positions. If some field contains at least a $`\theta`$ fraction of these positions, designate that field and retain only the positions it contains. Try once more with a **different** field on the now retained positions, using the same threshold. Stop on the first unsuccessful try or after two designations. Let $`C_i`$ be the retained positions and $`H_i`$ the designated fields. Then

* $`|C_i|\ge\alpha p`$, and every member of $`H_i`$ contains every bit in $`C_i`$. Thus for large $k$ it is a name, since a truth table has just four positions.
* Removing $`H_i`$ from each retained bit's support leaves a residual support of size at most two. No field occurs in more than $`\theta |C_i|`$ such residual supports. This is the failed threshold test if fewer than two fields were designated. With two fields the residual supports are empty.

### One common cut

Colour all target fields independently left or right with equal probabilities. A retained bit is usable for a side when its entire residual support is on that side, with empty supports usable on both. For a fixed candidate with $`n=|C_i|`$, each side's count has expectation at least $n/4$ and variance at most $`2\theta n^2`$. Indeed the indicators are independent for disjoint supports. The number of ordered pairs of intersecting residual supports, including self-pairs, is at most $`\sum_f n_f^2\le(\theta n)(2n)`$ where $`n_f`$ counts these supports containing field $f$.

By Chebyshev the probability of a count below $n/8$ is at most $`128\theta`$ per side. Fix a common cut for which at least $r/2$ candidates meet both thresholds. Give each such candidate two **disjoint** sets of $`b=\lfloor\alpha p/16\rfloor`$ usable bits, one per side. Even after choosing the left set, the right side has at least $b$ positions left.

### Protecting the separate names and the controls

A field belongs to at most $`D=\lceil 2k/(\alpha p)\rceil`$ of the sets $`H_i`$. Indeed its width is at most $2k$ and these distinct words claim disjoint sets of at least $`\alpha p`$ positions there. Select each surviving candidate independently with probability $`\rho=1/(128D)`$. Call a pool bit spoiled if its support touches any selected designated field.

Condition on candidate $i$ being selected. The following bounds hold before any deletions.

* The chance that another selected candidate shares a designated field with $i$ is at most $`2D\rho`$.
* In each of the two $b$-sets of $i$, a bit touches a designated field of another selected candidate with probability at most $`2D\rho`$. By Markov and a union bound, the chance of losing more than half on either side is at most $`8D\rho`$.
* Its own fields can spoil at most $4k$ pool bits. The expected total spoiled is at most $`4k+16r\cdot2D\rho`$, since every pool bit has support of size at most two. The chance of spoiling more than $8r$ is at most $`k/(2r)+4D\rho`$.

The sum is less than $1/2$ for large $k$. Discard all candidates on the last bad event, and otherwise discard those failing either of the first two checks. By linearity of expectation there is a choice retaining

```math
t\ge \rho r/4=\Omega(Mp/k)
```

queries and at least $8r$ unspoiled controls. Keep $`e=\lfloor b/2\rfloor`$ unaffected bits per side in each active word. The designated fields of different active words are now disjoint. None contains an active bit of another word.

Choose the table and demand controls among the unspoiled bits. Fix **all** wires and entries in Section 1 except the $2et$ active bits and these table and demand bits. In particular all choices of which pool wires to copy are fixed now, and none uses a function of the future table. Filling fixed positions can alter the contents of designated fields, which is why the next step comes only after this one.

## 3. Restricting the indices read by the designated fields

Set $`q=2^e`$. The left and right bits of each word give a grid $`[q]^2`$ of possible addresses. Its map into $[r]$ is injective. Every designated name for word $i$ is also an injection of this grid into $[m]$, independent of every other word, the table and the demands. It contains every one of the $2e$ bits in distinct positions. Fixed permutations, extra copies inside the field and complemented literals preserve injectivity. All names are legal since every source in the construction is valid. Outside the designated fields, with table and demands fixed, each field depends only on left bits or only on right bits by the common cut.

Number the at most two designated fields per active query in any order. There are two sets $`Q_1,Q_2\subseteq[m]`$ with the following properties.

```math
\begin{aligned}
& |Q_1|+|Q_2|\le 8m/k^4,\\[0pt]
& |D_i|\ge q^2/(2k^8)\ge q^{31/16}\quad\text{for every }i,
\end{aligned}
```

where $`D_i`$ is the set of cells whose $j$-th designated name takes its value in $`Q_j`$ for every designation present. With no designations it is the full grid.

Indeed, sample each index independently in each set with probability $`k^{-4}`$, independently for the two sets even if the names use the same physical coordinates. For a fixed word, membership events across its $`q^2`$ cells are independent by injectivity for each name. Each event has probability at least $`k^{-8}`$. The probability of falling below the first size threshold on $`D_i`$ is at most $`\exp(-q^2/(8k^8))`$ by the binomial lower tail bound. This permits a union bound over $`t\le s`$, since $`e=\Theta(p)`$ and $`p\ge\sqrt{k}`$. The second size inequality follows for the same reason. The total set size exceeds its bound with probability at most $1/4$ by Markov. Fix a successful choice.

For a putative target edge $`u\to v`$, every designated name reads a bit of $u$ if in $S$ or of $v$ if in $P$. At each cell in $`D_i`$, take these at most two bits as $`h_i`$ (pad missing bits with zero). Even as $u,v$ range over the **whole** target cube, the number of possible tuples of functions $`(h_i)_{i=1}^t`$ is at most

```math
2^{2(|Q_1|+|Q_2|)}=2^{o(t)}.
```

In fact $`m/k^4\le s/k^3`$ whereas $`t=\Omega(Mp/k)=\Omega(s/k^{3/2})`$. This controls the tests available to a witness without treating any fixed vertex bit as independent advice per occurrence.

## 4. Why red sinks give a small cover

Apply the [rectangle result](filter.md#statement) to the domains $`D_i`$ with the injections into $[r]$ given by the source addresses. Its growth assumptions hold since $`\log t\le k`$ and $`\log q=\Theta(p)`$. Fix the resulting common table $T$, identifying its eight colours with the three-bit words. Only the address cells and demands are still free.

For **every** point in the product of the $`D_i`$, choose the demands $`d_i=T(A_i)`$. Equation (2) gives a red sink. Thus there must be a target red sink $v$, a vertex $u$ and a failed coordinate $j$ with

```math
v_1=1,\qquad S(u)=v,\qquad P(v)=u,\qquad P(S(v))_j\ne v_j . \qquad (3)
```

Subscript one here denotes the first physical bit. The use of $`d_i=T(A_i)`$ just chooses which inputs to cover. The projection receives explicit independent demand positions. Its correctness on **other** demands is essential below.

Record the following information for each such witness.

* Record $u,v,j$ and the $3t$ demand bits. In every record of both maps save the actual four table bits and the two **addressed values** read on $u$ for $S$ or on $v$ for $P$. This costs $12m$ additional bits. Saving every address instead would lose a logarithm.
* The last test in (3) uses just the record $`P_j`$ and the two records of $S$ named there, possibly equal. Pin the full cells of all active words with any position occurring in these **three entire records**. This takes at most $3(2w+4)$ pins, hence fewer than $t/4096$ eventually. Include the two names of $`P_j`$ for clarity. All pin labels and values and the two names cost $`O(k^2)`$ bits. Fixed demands, the table and these pins fix all three printed records. In particular the selected records cannot change when other cells vary.

On the remaining coordinates, require that every saved table bit and every saved addressed value agree with the new input. Each nondesignated field checks one side of the grids because $u,v$ are fixed. All such checks therefore specify one rectangle on the vectors of remaining rows and columns. A designated field of a pinned word is fixed. The others test exactly the indicated $`h_i`$ values. Restrict each cell as usual to $`D_i`$. This constructs a witness of the stated rectangle problem. Its rectangle is determined by the saved information, the fixed projection and the fixed experimental layout. No arbitrary rectangle description is being transmitted.

For every point accepted by this witness, use its **saved** demands. All record evaluations at the two fixed vertices in the mutual pair still give the same outputs. The three pinned records still certify failure at $j$. Hence (3) holds, and preservation of red sink existence in the reverse direction forces (2). Thus every accepted point has all the demanded colours. This proves soundness, including cases where a wrong demand would change a detached component. The original point is accepted, proving coverage.

There are at most $`2^{O(m+t+k^2)}`$ such witnesses. The rectangle result gives

```math
m+s=\Omega(t\log q)=\Omega(Mp^2/k),
```

where we used $`t\le s`$ and $`k^2=O(s)`$. This proves (1). The construction and estimates use only bounds uniform for $`\sqrt{k}\le p\le k`$. In particular they apply along a sequence of worst thresholds if these vary with $s$.

## 5. Counting the full source string

All $4(s-3)$ truth positions could be available. For each of the two argument names, count its available positions by summing the indicators that the count reaches threshold $p$. At most $`M_p`$ gates contribute at each threshold for either argument. Thus

```math
U_2\le 4(s-3)+2\sum_{p=1}^k M_p
=O\left(\sqrt{s(m+s)k}\right). \qquad (4)
```

Indeed sum the trivial bound $s$ through $`\lceil\sqrt{(m+s)k/s}\rceil`$ and (1) divided by $`p^2`$ beyond it. If that threshold exceeds $k$ the trivial bound suffices throughout.

* At $N=O(L)$ we have $m=O(s)$. Equation (4) gives $`U_2=O(s\sqrt{k})`$. Even counting just the positions occurring at least three times gives $`N\ge3(L-U_2)`$.
* If $`U_2\ge\delta L`$ for any fixed $`\delta>0`$, then (4) requires $`m=\Omega_\delta(sk)`$ for sufficiently large $k$. Hence $`N=\Omega_\delta(L\log L)`$. Taking $`\delta=1`$ rules out a two-copy linear projection.

This applies even if positions outside $`U_2`$ have no multiplicity cap. In particular making many copies of all truth bits does not by itself avoid the bound. The controls in Section 1 used available **name** bits to account for precisely this possibility.

## 6. What the argument decides

Trying to reuse a trace in both directions cannot solve the problem at this multiplicity. Equation (3) already permits arbitrary functions of the source in the **choice** of both target vertices. Each could carry trace values, guesses or helper bits. Their $2m$ bits have all been charged, as have the addressed values, tables and failure records. The test uses no restrictions on which target path contains the witness or how it was found. It permits isolated labels, loops, extra components and arbitrary path lengths.

The step from (3) back to (2) needs preservation on mixed inputs. In the constructed family label one is always a blue sink. Whenever a red sink exists the instance is mixed, and every promised member is blue. Thus a constant answer already works on its promised members. Dropping direction also changes the test, since a failed incoming edge and a present outgoing edge can make four a red source. The result establishes a restriction on the **description map**. It gives no lower bound for an unrestricted separator.

I previously derived the [bounded-repetition projection](../bit-map-cost/transfer.md) at `ac81f0bd320c741d73f37078f42ad467de25d822` and the [one-copy obstruction](../bit-single-copy/lower.md) and [one-copy upper bound](../bit-single-copy/upper.md) at `6070259f2c0cbedb3c290b356ac634733b23a7e6`. My starting prediction here was that the two vertices of a mutual pair could supply two sufficient traces. The red sink test exhibits the missing third context. The previous signed colour argument applies even to a purely promised family and forces almost all positions to occur at least twice at linear length. Here we strengthen the repetition count with a different hypothesis and proof.

The resulting choices are subject to review of the respective arguments.

| Required guarantee | Necessary price on the three-input family of lengths | Available construction for general ordered pairs |
|---|---|---|
| At most two copies and exact endpoint correspondence | $`\Omega(L\log L)`$ printed bits | $`O(L\log^2 L)`$ with just one occurrence |
| Linear length and exact endpoint correspondence | At least three copies of all but $`O(L/\sqrt{\log L})`$ positions | Some absolute constant copies per position |

For a target computation on these printed descriptions, projection substitutes literals or constants with the indicated multiplicity. A gate-count measure allowing free input reuse can still use the earlier bounded projection. A measure limiting how often an input occurs cannot assume a factor of just two for this general exact transfer. A different transfer for a particular computation model remains possible.

A precise next decision is whether **three** copies suffice at linear length. In the cover argument that would permit eight joint read values. The test $`h_i=T\circ\phi_i`$ would then fit into one tuple, as in [the boundary example](filter.md#statement). A lower bound there would have to exploit further constraints such as the consistency of those reads across adjacent witnesses. Another separate question is whether the two-copy obstruction already holds for just the common colour on promised descriptions.

## 7. Checks and provenance

The proof uses [filter.md](filter.md) in this directory. The resulting scientific claim is a candidate. The following are author checks.

* [Incidence.lean](Incidence.lean) checks `TwoCopies.source` for every label and all eight possible responses. `exact` characterizes a sink by a mutual pair and one failure. `preserved` proves that retaining the two lists of views (two addressed values and a table per record) and the three complete records suffices, including repeated names. The axioms are respectively `propext`, then `propext`, `Classical.choice`, `Quot.sound`, then `propext`, `Quot.sound`.
* [Lists.lean](Lists.lean) verifies the combinatorial implication in the matrix proof. For the 32 thresholded approximants it counts one error for a wrong one-against-all colour prediction within the specified fibre. `TwoCopies.Lists.unique` proves there is at most one listed colour per filter value. `failList` bounds the misses by 32 times a uniform pair error budget. In the application this budget is at most $`|D|/256+o(|D|)`$ by (1) of [the filter proof](filter.md#1-a-hard-fibre-for-every-filter) and the squared approximation estimate. The axiom lists are `propext` for uniqueness and `propext`, `Classical.choice`, `Quot.sound` for the count.
* For Lean 4.19.0, from `lean/` run `lean ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-copies/Incidence.lean` and repeat for `Lists.lean` and `Filter.lean`. The [signed sum check](filter.md#3-verification-and-comparison) explains the latter's hypotheses. The convex separation, random table, singular value estimates, group selection, placement and asymptotic count are handwritten.
* Run `python3 -B incidence_check.py` here. It builds padded 512-wire joint arrays using only variable names as parameters. The toy experiment has a four-entry lookup table, a permuted control pool, three active queries with both argument positions represented, and 32,768 assignments to the address and demand bits for each of three tables and two orientations. It checks all eight labels on 196,608 arrays. This exercises the source independently of the asymptotic spacing argument.
* A second test in that script changes one high name bit in each of three target records. On all eight variants the mutual pair and all views on its two ends are identical. Each change separately kills the next mutual edge. This demonstrates the need to account for the failed composition. The [separate filter replay](filter_check.py) checks the signed part. Neither finite experiment estimates the asymptotic constants.
* Run [layout_check.py](layout_check.py) with `python3 -B layout_check.py`. It checks all 8,008 multisets of six supports of size at most two on four fields, using a toy designation threshold of one half to exercise zero, one and two designations. It verifies the residual degree, expectation and variance bounds. It also compares the actual preimages of views against independently assembled rectangles and filter fibres on three small grids. The 16 layouts include two names on the same record, the same physical indices in different orders, residual names mixing words and truth bits across the cut from their arguments. The 4,368 preimages agree on all 27,264 sampled domain points. This tests the decomposition after selection. It gives no independent proof of the thinning or asymptotic estimates.

### Related work

[Bollig and Wegener, TR95-042, Definition 4 and Theorem 1](https://eccc.weizmann.ac.il/report/1995/042/download/#page=5) consider projection multiplicity and exhibit the effect of multiplicity two for decision diagrams. The model here asks whether such a projection exists between two explicit graph formats. The [earlier comparison](../bit-single-copy/lower.md#comparison-and-provenance) records the STACS and journal identifiers.

[Liao, Sotiraki and Zampetakis, v1, Definition 3.7 and Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=11) treat constant-locality exact search. [Lee, 16 December 2026, Theorem 4.1(1b)](https://zenodo.org/records/25293698/files/Main.pdf#page=10) gives an endpoint correspondence at locality two with a quadratic width guarantee for a general reduction. These search theorems do not impose a two-occurrence budget on the printed bits. The new lower bound uses none of their theorems as premises.

[Jain and Yao, Theorem 1](https://arxiv.org/pdf/1209.0263#page=2) give a strong direct product for two-way public-coin communication using a smooth rectangle bound. Here a witness can choose one of many tuples of arbitrary joint filters, then ask for an exact rectangle intersection. The [spectral comparison](filter.md#3-verification-and-comparison) describes the relation to Sherstov. All estimates for this model are proved in this ticket.

On 29 December 2026 UTC I searched the program, historical, semantic and academic indexes and external sources under bounded multiplicity, read-twice projection, exact endpoint, direct product, rank and rectangle bounds. The snapshot dates and stale historical index are recorded in [filter.md](filter.md#3-verification-and-comparison). I checked the local citation graph for both Bollig–Wegener DOIs, the Liao–Sotiraki–Zampetakis arXiv ID, the Lee DOI and the Jain–Yao preprint. The first two had no local citation neighbours, the December items lacked resolved neighbourhoods and Jain–Yao had five incoming matches each on S2AG and Crossref with possible overlap and no outgoing matches. No separate published identifier for that comparison was resolved in the title search. I checked Lee's primary statement via the cached page and used the ECCC report text for Bollig–Wegener. External access to these versions was intermittent. Priority remains open.
