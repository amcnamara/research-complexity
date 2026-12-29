# Two copies cost a logarithmic factor even on the colour promise

**Candidate for lift.** A projection that prints each source bit at most twice requires $`\Omega(L\log L)`$ printed bits on a family of ordered circuit pairs of length $L$, already for carrying just the common colour to locality two. It suffices to require correctness on graphs consisting of a single path from zero of **one, two or three edges** and isolated vertices. No hypothesis on the image of any mixed input is needed.

The previous [incidence test](../bit-two-copies/two.md) at `5ec85498ff1129683dca7d371d44de50a50c6653` has a permanent blue answer. Its red sink appears only on mixed instances. I change the graph so that the blue sink can become an internal vertex and a red sink can in turn become internal. A detached component can still give a mixed instance. To handle the resulting freedom, each source word tests a common bit and just one of two other bits. The projection has to commit to which positions it copies before seeing which of these two tests will be requested.

## Model and quantitative statement

Use the [joint ordered format](../bit-map-cost/transfer.md#model-and-result) at `ac81f0bd320c741d73f37078f42ad467de25d822` and the [endpoint convention](../../../../../../CONTROL.md). Take $`s=2^k`$ total wires with three input bits and $s-3$ binary gates, each with two $k$-bit zero-based names of earlier wires and a four-bit table. Arguments may repeat. The last six wires give the three bits of $F$ and then the three bits of $G$. The target has two lists of $m$ records for $S,P$. Each record has $K$ names of width $`w=\lceil\log_2 m\rceil`$ and a table of $`2^K`$ bits, with unused arguments padded. A **field** is one name or one whole table. We take $K=2$. The proof works for any fixed $`K\ge1`$. The costs are

```math
L=(s-3)(2k+4),\qquad N=2m(Kw+2^K).
```

For each size allow an arbitrary fixed projection. Each output position is a constant or a copy of one source position, possibly negated. Count all occurrences in both lists, including padding. Neither layout nor parsing can depend on the input.

Edges are exactly $`x\to y`$ with $F(x)=y$ and $G(y)=x$. Require $G(0)=0$, $`F(0)\ne0`$ and $G(F(0))=0$. An answer is a nonzero vertex with exactly one incident direction. Its first bit is its colour, one for red and zero for blue. On the indicated single paths require a legal target satisfying the same source conditions with $S,P$ in place of $F,G$, and require **every** target answer to have the source answer's colour. Even invalid printed names are allowed off this family.

Let $`U_2`$ count source positions with zero, one or two occurrences. With no cap on the others, I claim

```math
U_2=O_K\left(\sqrt{s(m+s)k}\right). \qquad (1)
```

Thus for $N=O(L)$ all but $`O_K(L/\sqrt{\log L})`$ source positions must occur **at least three times**. Even a fixed positive fraction used at most twice forces $`N=\Omega_K(L\log L)`$, with the constant also depending on that fraction.

### Where the logarithm comes from

A mutual pair of target vertices reveals just one addressed bit per printed name. The proof splits each of many source addresses into row and column bits. After fixing some positions, at most two names per address can still read a function of both parts. All other fields impose separate conditions on rows and columns. The two joint reads could in principle reveal the requested pair of bits exactly. Section 4 limits the collection of possible joint reads **across all vertices** before choosing the requests. The [rectangle estimate](roles.md) then forces the cost per address to grow with the number of bits in its name. The target witness in Section 5 pays only constant cost per record, which forces many more records.

## 1. Changing the colour on the path from zero

Write $`[r]=\{0,\ldots,r-1\}`$. A table $`T:[r]\to\{0,1\}^3`$ supplies a triple $`(b_i,u_i,v_i)=T(A_i)`$ for each of $t$ address words $`A_i`$. Give each word a role $`\sigma_i\in\{0,1\}`$ and a demanded pair $`d_i=(c_i,a_i)`$. The correct pair is the value of the request

```math
\pi_0(b,u,v)=(b,u),\qquad \pi_1(b,u,v)=(b,v)
```

with index $`\sigma_i`$. Define three flags. An empty conjunction passes.

```math
 C=\bigwedge_i[b_i=c_i],\qquad
 B_0=\bigwedge_{i:\sigma_i=0}[u_i=a_i],\qquad
 B_1=\bigwedge_{i:\sigma_i=1}[v_i=a_i].
```

Read labels as three-bit strings with the most significant bit first. Use just the following proposals, setting every other output to zero.

```math
 F(0)=2,\quad F(2)=4B_0,\quad G(4)=2C,\quad
 F(4)=3C,\quad G(3)=4(1-B_1).
```

The known edge $`0\to2`$ is permanent. The edge $`2\to4`$ exists exactly when $`C B_0=1`$, and $`4\to3`$ exactly when $`C(1-B_1)=1`$. There are no other edges. In particular no vertex can enter zero since $G(0)=0$ and $`F(0)\ne0`$.

| Condition | All nontrivial components | Answers |
|---|---|---|
| $C=0$ | $`0\to2`$ | Blue $2$ |
| $C=1$, $`(B_0,B_1)=(1,1)`$ | $`0\to2\to4`$ | Red $4$ |
| $C=1$, $`(B_0,B_1)=(0,1)`$ | $`0\to2`$ | Blue $2$ |
| $C=1$, $`(B_0,B_1)=(1,0)`$ | $`0\to2\to4\to3`$ | Blue $3$ |
| $C=1$, $`(B_0,B_1)=(0,0)`$ | $`0\to2`$ and $`4\to3`$ | Blue $2,3$ and red $4$ |

Consequently the correct demands always give a red path. A nonempty set of incorrect demands confined to **one role** always gives a blue path, because the opposite neighbour passes. I impose no check in the proof when errors involve both roles, even in the cases where the path is blue.

### Why give each word a choice?

Consider first using the graph above but demanding the entire triple at every address and checking both neighbours at every word. A joint test with two output bits can report $`(b,u\mathbin{\mathrm{xor}}v)`$. On any false match to these bits the common bit is correct and **both** neighbour bits are wrong at some word. This always gives the mixed row. In the [rectangle model](roles.md#1-cover-problem), one fixed tuple of such tests, full rectangles and the $`8^t`$ demand vectors therefore cover all the hits without accepting a forbidden point. This defeats a direct use of the earlier three-bit counting argument. It gives no projection.

With roles, revealing just the requested pair would also work if the tests could adapt freely. The important restriction proved below is that a collection of only $`2^{o(t)}`$ tuples has to serve **all** role vectors. The [two-request bound](roles.md) defeats such collections by first selecting roles, then applying a signed estimate to a single role with all other cells fixed at a hit.

## 2. Realizing the switch with available positions

Call a source position available if it has at most two occurrences. Let $`M_p`$ count gates with at least $p$ available positions in **a single** argument name. Count such a gate once and choose one qualifying name. For every integer $`\sqrt{k}\le p\le k`$ I will show

```math
 M_p p^2=O_K((m+s)k). \qquad (2)
```

When $`m\gt sk`$ or $`M_p\le s/k`$, this follows from $`M_p\le s`$ and $`p\le k`$. Otherwise $`w\le2k`$ for large $k$. Let $r$ be the largest power of two at most $`M_p/128`$, so $`r\gt M_p/256\gt s/(256k)`$. Set $`\ell=\log_2 r`$. Each qualifying name has at least $p/2$ available low bits among its $`\ell`$ low positions, since $`k-\ell\le8+\log_2 k`$.

As in [the previous placement argument](../bit-two-copies/two.md#1-available-positions-and-a-three-context-source), ignore the first $4r$ and last $16r$ wires. Of at least $108r$ remaining qualifying gates, reserve the earliest $16r$ for controls and the latest $r$ for possible address words. There are at least $91r$ intervening gates. In this gap place a block of $r$ wires beginning at a multiple of $r$ with room for $5r$ gates immediately before it.

* Put constant zero at wire $r$ and constant one at $`r+2^j`$ for $`0\le j\lt\ell`$. Each control gate copies its chosen argument. Toggling a single available low bit $j$ of that name between the two indices $r$ and $`r+2^j`$ supplies an independent bit. Choose this position once per pool gate.
* After the selection below, $`t\le r`$ address gates are active. Use $`3r+3t\le6r`$ controls for the table triples, demand pairs and roles. On label $x$ write $y,z$ for its middle and low bits. For each entry of the block select the second or third bit of its triple by $z$, then select the first bit if $y=0$ or the selected result if $y=1$. Two binary multiplexers of three gates each suffice. Put the first five gates in the preparation region and the final OR in the block.
* Each active address gate copies its chosen name pointing into that block with low bits $`A_i`$. The alignment makes each selected low bit a separate free position. On labels $4,2,3$ the gate supplies $`b_i,u_i,v_i`$ respectively.
* In the last $16r$ wires form one conjunction on the current label. For each active gate select $`c_i`$ or $`a_i`$ by $y$ and compare it to the gate value. Require equality if $y=0$ or $`z=\sigma_i`$. This costs at most eight gates per word, including the three for the demand selector, two equalities, the enable condition, implication and conjunction. The result on labels $4,2,3$ is respectively $`C,B_0,B_1`$. A constant number of label tests and gates now implements the six output bits in Section 1, with copies in the final six positions.

All names used here point backwards, including when a query points to the last entry. Fix all unused gates to constants with legal names. Only the selected positions of address names and the one chosen position of each used control gate vary. In particular **no** truth table positions need to be available. We choose the routing to the controls before assigning their values.

## 3. Keeping the joint tests independent of the controls

I give the selection details because the projection could otherwise copy role bits directly into the names used for the joint tests. This is the [field restriction](../bit-two-copies/two.md#2-getting-many-grids-regardless-of-the-placement) with the role controls protected along with the other controls.

The support of an available position consists of at most two target fields. For a possible word start with all available low positions. If some field contains at least a $`\theta=1/1024`$ fraction of them, designate it and retain just the positions it contains. Repeat once on the retained positions with a different field. Stop on failure or after two designations. Write $`\alpha=\theta^2/2`$. The number $n$ retained for this word is at least $`\alpha p`$, and **each** designation contains all of them. For large $k$ such a field must be a name since $`2^K`$ is fixed. After deleting these designated fields from the supports for this word, each field appears in at most $`\theta n`$ residual supports. This follows from the failed test, or from emptiness of the residual supports after two designations.

Assign every field independently to the left or right with equal probability. A retained position is usable on a side if its residual support lies entirely there, allowing the empty support on both sides. For a fixed word and side the expected usable count is at least $n/4$. If $`n_f`$ residual supports contain field $f$, the variance is at most

```math
 \sum_f n_f^2\le(\theta n)(2n),
```

since indicators on disjoint supports are independent. By Chebyshev the chance of fewer than $n/8$ usable bits is at most $`128\theta`$ per side. Fix a cut with at least $r/2$ words meeting both thresholds. In each such word choose disjoint groups of $`d=\lfloor\alpha p/16\rfloor`$ usable positions per side. Choosing the first group removes at most $d$ from the other side.

Each designated name has at most $2k$ slots, so at most $`D=\lceil 2k/(\alpha p)\rceil`$ different words designate the same field. Select each of the good words independently with probability $`\rho=1/(128D)`$. A pool position is spoiled if its support meets any selected designation. Conditional on selecting a given word $i$, consider the following events before discarding any words.

1. Another selected word shares a designation with $i$. Its probability is at most $`2D\rho`$.
2. On either side more than half the group of $i$ touches designations of other selected words. A position has at most two supporting fields. Its chance of touching such a designation is at most $`2D\rho`$. Markov's inequality and a union bound over the sides give probability at most $`8D\rho`$.
3. More than $8r$ pool positions are spoiled. The designations of $i$ can affect at most $4k$ such positions. The total expected number spoiled is at most $`4k+16r\cdot2D\rho`$. Thus the probability is at most $`k/(2r)+4D\rho`$.

The sum is less than $1/2$ for large $k$. Discard all selected words if the third event occurs. Otherwise discard words failing either of the first two tests. By expectation some choice keeps at least $8r$ unspoiled controls and

```math
 t\ge \rho r/4=\Omega(M_p p/k)
```

active words. Keep $`e=\lfloor d/2\rfloor`$ unaffected bits on each side of each active word. Assign the controls of Section 2 from the unspoiled pool and fix all other positions. The remaining designated fields are disjoint across active words. Each depends only on its own word's $2e$ bits. Every other field depends on at most one side of the word bits once the controls are fixed. This follows from the common cut, even for a field used by several different words.

## 4. Limiting the collection before choosing roles

Set $`q=2^e`$. The bits of each word give a grid $`[q]^2`$ with the left bits indexing rows and right bits indexing columns. Each grid injects into the table addresses $[r]$. Each designated name of that word also gives an injection into $[m]$. In fact it contains all $2e$ free positions of the word in distinct slots, possibly complemented or repeated. To see that the name is **legal**, take any grid cell, complete the other words arbitrarily and use the correct demands for any table and roles. This gives a red path, so the projected names are legal. The designated name has the same value on every completion of its cell, including mixed cases. This argument requires no global promise about the output format.

Number the designations of each word starting at one. Choose two sets $`Q_1,Q_2\subseteq[m]`$. Keep a cell of word $i$ in $`D_i`$ if each designation numbered $j$ takes its index in $`Q_j`$. A word with no designations keeps all cells. We can arrange

```math
 |Q_1|+|Q_2|\le 8m/k^4,\qquad
 |D_i|\ge q^2/(2k^8)\ge q^{31/16}\quad\text{for every }i.
```

Indeed include each physical index in each set with probability $`k^{-4}`$, independently across indices and sets. For each fixed word membership in $`D_i`$ is independent across cells by injectivity, even if the two names can read the same index. The success probability is at least $`k^{-8}`$. A binomial lower tail bound gives failure probability at most $`\exp(-q^2/(8k^8))`$ per word. This permits a union bound over $`t\le s`$, and $`q^{1/16}\ge2k^8`$ eventually, since $`\log_2 q=\Theta(p)`$ with $`p\ge\sqrt{k}`$. Markov's inequality bounds the chance of too many indices by $1/4$.

For any two target vertices $u,v$, a designated name reads one bit of $u$ if it belongs to $S$ and one bit of $v$ if it belongs to $P$ when evaluating $S(u),P(v)$. At each cell take these at most two bits in designation order, padding by zeros to obtain $`h_i:D_i\to[4]`$. A tuple of all these functions is completely determined by the restrictions of $u,v$ to $`Q_1\cup Q_2`$. Thus **over all choices of both vertices** the collection size is at most

```math
 2^{2(|Q_1|+|Q_2|)}=2^{o(t)}.
```

Here $`m/k^4\le s/k^3`$, whereas $`t=\Omega(s/k^{3/2})`$. In particular, even vertices chosen with full knowledge of the roles yield a tuple from this same collection.

Use the [cover claim](roles.md#1-cover-problem) with the injections $`D_i\to[r]`$ supplied by the source addresses. Its growth condition holds because $`\log_2 t\le k`$ and $`\log_2 q=\Theta(p)`$. Fix its table $T$ and then its role vector $`\sigma`$. For these choices a cover by rectangles with one tuple per witness and at most $t/8192$ pinned cells per witness requires $`2^{\Omega(t\log q)}`$ witnesses, even with free acceptance of all errors involving both roles. A witness fixes a demand vector, pins, a rectangle on the remaining row and column vectors and a required value for each remaining filter. A hit means that the point passes these tests and the demands are correct. Every point needs a hit, and no witness may accept a nonempty set of errors confined to one role.

## 5. A small cover from a projected red sink

On any legal promised target with a valid source, there is at least one sink. For a direct proof, let $`H=\{u:P(S(u))=u\}`$. This set contains zero. The map $S$ is injective on $H$, with inverse on its image given by $P$. Every image vertex has an incoming edge, and none is zero by the source conditions. In the absence of a sink we would have $`S(H)\subseteq H\setminus\{0\}`$, impossible by finiteness. Every sink is an answer. Hence the target's common bit is red exactly if there is a red sink. A witness for such a sink is

```math
 v_1=1,\qquad S(u)=v,\qquad P(v)=u,\qquad P(S(v))_j\ne v_j \qquad (3)
```

for some vertices $u,v$ and some coordinate $j$, writing $`v_1`$ for the first bit. The target may have many components. This derivation uses no decoder or incidence correspondence.

Take any point in $`\prod_i D_i`$. Choose **input** demand bits $`d_i=\pi_{\sigma_i}(T(A_i))`$ at this point, giving a red source path. Choose any witness (3) on its promised target. Save the following information.

* Save $u,v,j$ and the $2t$ demand bits. For every record in the two lists save the actual $`2^K`$ table bits and the $K$ addressed **bit values** read on $u$ for $S$ and on $v$ for $P$. These views cost $`2m(2^K+K)`$ bits.
* Save the $K$ names of $`P_j`$. For this entire record and each entire $S$ record it names, pin every word with a free bit occurring anywhere in these records. A pin saves the word index and its whole cell. This takes at most $`(K+1)(Kw+2^K)=O_K(k)`$ pins, fewer than $t/8192$ eventually. The extra names and the list of pins cost $`O_K(k^2)`$ bits. The pins and fixed controls, including the saved demands, keep all these records identical. In particular the records used for the last inequality of (3) cannot switch when the other cells vary.

Define acceptance at a new point using the **saved** demands. Require the pins, the saved truth tables and all saved addressed values to match. For an illegal name let its check fail. On the unpinned coordinates a nondesignated field gives a constraint on just the row vector or just the column vector, since $u,v$ and all controls are now fixed. Their conjunction is one rectangle. Designations of pinned words are fixed. The others give exactly the filter tests for the tuple from $u,v$, with the specified two-bit values. All checks are relative to the domains $`D_i`$. Thus the saved data determine a witness of the cover problem without a separate cost for describing an arbitrary rectangle.

The original point is a hit. Suppose a new accepted point has at least one wrong demand and all its wrong demands have the same role. Section 1 gives a promised blue path on this input. Thus the projected target is legal and has only blue answers. Yet the views retain the mutual pair of (3) and the pinned records retain its last inequality. This gives a red answer, a contradiction. That is the entire soundness requirement. We never infer anything from a mixed source's image.

The number of witnesses is at most $`2^{O_K(m+t+k^2)}`$. Comparing with Section 4, using $`t\le s`$ and $`k^2=O(s)`$, gives

```math
 m+s=\Omega_K(t\log q)=\Omega_K(M_p p^2/k).
```

This proves (2). The estimates are uniform over the stated range of $p$, since even along a sequence of worst thresholds $`p\ge\sqrt{k}`$ all the growth conditions hold.

## 6. From address thresholds to full length

There are $4(s-3)$ table positions. For each of the two argument slots, sum the indicators for having at least $p$ available positions. At every threshold at most $`M_p`$ gates contribute in that slot. Thus

```math
 U_2\le 4(s-3)+2\sum_{p=1}^k M_p
     =O_K\left(\sqrt{s(m+s)k}\right).
```

For the last bound use $s$ through $`p_0=\lceil\sqrt{(m+s)k/s}\rceil`$ and then (2) divided by $`p^2`$, whose tail sums to $`O_K((m+s)k/p_0)`$. If $`p_0\ge k`$ the first estimate suffices.

* If $N=O(L)$ then $m=O(s)$, so (1) gives $`U_2=O_K(s\sqrt{k})=O_K(L/\sqrt{\log L})`$. In particular $`N\ge3(L-U_2)`$.
* If $`U_2\ge\delta L`$ for fixed $`\delta\gt0`$, squaring (1) gives $`m+s=\Omega_{K,\delta}(sk)`$ and hence $`m=\Omega_{K,\delta}(sk)`$ for large $k$. Therefore $`N=\Omega_{K,\delta}(L\log L)`$. Taking $`\delta=1`$ rules out the requested two-copy projection.

### Width, labels and occurrences under uniqueness

The promised sources in the proof have **three label bits** and exactly one answer besides the distinguished source. Only labels $0,2,4,3$ can lie on the path. The other endpoint is $4$ on red inputs and $2$ or $3$ on blue inputs. Thus increasing the circuit description length never increases the number of source labels used or the maximum path length. The bound holds if the projection is required to work only on unique-answer sources. It continues to hold if one additionally insists on unique-answer targets. The proof itself allows many target answers of that same colour.

For $K=2$ one can read off the following separate costs.

* With at most two copies per source position, $`m=\Omega(sk)=\Omega(L)`$ **bits per target label**, so even one name has width $`w\ge k+\log_2 k-O(1)`$. The earlier $N$ bound charges both the label width and these printed names.
* Without any use cap, $`m\ge(3/2-O(1/\sqrt{k}))s`$. This is immediate when $`m\gt2s`$. Otherwise $`w\le k+1`$ and (1) gives $`U_2=O(s\sqrt{k})`$. Counting slots gives

```math
 2m(2k+6)\ \ge\ N\ \ge\ 3(L-U_2)
 \ \ge\ 3(s-3)(2k+4)-O(s\sqrt{k}),
```

which gives the claimed coefficient on division. In particular even unlimited reuse cannot keep the target label width comparable to the three source label bits in this model.

* At $N=O(L)$ the $8m$ truth slots of the target can touch at most $8m=O(s)$ distinct source positions. Discard these positions as well as those counted by $`U_2`$. Each remaining source bit occurs at least three times **in printed target names alone**. The total exception count is still $`O(L/\sqrt{\log L})`$.

Occurrences here count literal slots in the description across both maps. Three slots may lie in the same name. There is no inferred lower bound on the number of distinct target coordinates using one vertex bit, or on the width or number of reads of an arbitrary separator given the printed instance. The argument needs an exact projection into a graph with the right answers. A separator has no obligation to supply such a graph.

### Comparison and next decision

My earlier [one-copy bound](../bit-single-copy/lower.md) at `6070259f2c0cbedb3c290b356ac634733b23a7e6` already used promised graphs with a single two-edge path. It forced at least two occurrences of almost every position at linear length. The [two-copy result for incidence](../bit-two-copies/two.md) increased this to three using behaviour on mixed instances. The present proof gives the latter count with only promised colours, at the price of allowing three path lengths. It leaves open requiring exactly two edges in every example for this stronger count.

There are two quantitative gaps for the general ordered format.

* With two copies allowed the necessary printed length here is $`\Omega(L\log L)`$, while the [one-copy construction](../bit-single-copy/upper.md) at `6070259f2c0cbedb3c290b356ac634733b23a7e6` uses $`O(L\log^2 L)`$.
* For linear length, [the bounded-repetition construction](../bit-map-cost/transfer.md) at `ac81f0bd320c741d73f37078f42ad467de25d822` gives a constant bound per position. A next test is whether **three** suffice on promised pairs. The rectangle argument alone cannot exclude this. Three read bits permit a filter to return the entire table triple, answering either request with a single tuple fixed before the roles. A stronger bound would need additional constraints on the possible reads, or a different family.

The [single circuit-value restriction](../bit-map-cost/projection.md) at the same revision has a different source, with just one evaluation to carry. No proof here excludes that restriction. A separator on explicit targets could still be pulled back by a bounded-repetition projection if the cost model permits those repetitions. We exclude a general substitution with the stated two-copy budget. No bound on unrestricted separators follows.

## 7. Verification and provenance

These are author checks on a candidate proof. Run `python3 -B replay.py` in this directory. [The replay](replay.py) runs both finite checks and builds the four Lean files with the checkout's Lean 4.19.0, putting compiled modules in a temporary directory.

* [Switch.lean](Switch.lean) proves `graph` for every label pair and all three flags, `statuses` for the answer sets, `red` for all correct demands and `one_role` for arbitrary index sets assuming only exclusion on blue paths with a unique answer. Each reports only `propext`.
* [Target.lean](Target.lean) proves the counting step `capacity` and `transfer` for any finite enumeration with no repeats, valid source and full agreement. Both report `propext`, `Classical.choice` and `Quot.sound`.
* [Bridge.lean](Bridge.lean) joins these arguments to the [cover definition](Roles.lean). For arbitrary arity, `keep` proves preservation of (3) by the saved views and complete failure records, generalizing [the two-input check](../bit-two-copies/Incidence.lean). It reports `propext` and `Quot.sound`. The theorem `cover` allows a partial printing map, with no legality or colour requirement on mixed images. Given the flag equations and guarantees on red and blue paths, it obtains a witness for a seed with correct demands. Any acceptance test that retains the views and failure records on accepted **blue** paths then satisfies `Promised.Sound`. It reports `propext`, `Classical.choice` and `Quot.sound`. Showing that the particular test accepts the seed and has the asserted rectangle form and encoding cost is handwritten.
* [Roles.lean](Roles.lean) and [the cover proof](roles.md#5-verification-and-comparison) give the formal coverage of the rectangle argument. The field selection, asymptotic placement, random restrictions, matrix estimates and length count are handwritten.
* From this directory run `python3 -B switch_check.py` and `python3 -B role_check.py`. The first uses 512-wire arrays with a four-entry table, a permuted control pool, three queries and both argument orientations. It checks all eight input labels on 524,288 arrays, varying all 15 bits of the addresses, demand pairs and roles for eight tables and two orientations. There were 478,208 short blue paths, 8,192 red paths, 19,456 long blue paths and 18,432 mixed cases. The separate control with all three bits demanded and no roles accepts 3,584 wrong triple vectors on three words, each with both neighbour checks failing. The second script checks the list and rectangle examples in [the cover proof](roles.md#5-verification-and-comparison). These small checks do not certify the asymptotics.

### Related work and limits of the search

[Bollig and Wegener, TR95-042, Definition 4 and Theorem 1](https://eccc.weizmann.ac.il/report/1995/042/download/#page=5) study the effect of projection multiplicity two for decision diagrams. Here we ask whether a low-multiplicity map exists between two printed graph formats. [Liao, Sotiraki and Zampetakis, v1, Definition 3.7 and Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=11) concern constant-locality exact search. [Lee, 16 December 2026, Theorem 4.1(1b)](https://zenodo.org/records/25293698/files/Main.pdf#page=10) gives a locality-two endpoint correspondence with a quadratic width guarantee in a general reduction. Neither exact search comparison imposes our two-occurrence restriction. No external search theorem is assumed here.

On 29 December 2026 UTC I checked internal and academic indexes and primary statements for bounded multiplicity, promise projections, exact search and direct products. The [cover comparison](roles.md#5-verification-and-comparison) records the matrix and rectangle references, snapshot dates and stale historical index. Neither the [conference](https://doi.org/10.1007/3-540-60922-9_40) nor [journal](https://doi.org/10.1006/inco.1998.2710) identifier for Bollig and Wegener gave local citation neighbours. The December records had no resolved neighbourhoods. I used the ECCC statement from the previous comparison and Lee's cached primary page. External access was intermittent. The proposed advance over my earlier results is the pair of requests with a role chosen after restricting the read collection, together with the one-role restriction permitting arbitrary mixed behaviour. Priority remains open.
