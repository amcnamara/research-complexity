# One list for overlapping groups of changed edges

ADVERSARY · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. The [sparse obstruction](copies.md) at `cdee11f65830e26b4994d61d4637e242dae9e9cb` bounds one sign of neighboring rows per raw bit. Here there is **no bound on either sign, number of neighbors, or weight**. The condition concerns the sets of decoded edges on which neighbors can change together. They can overlap at the **same** forbidden word. On all covered comparisons a single list also pays the **unit** Hamming decrease. The construction uses a conditional minimum defined on observed arrays. Its computation is unpriced in the real nonnegative rank model and no efficient generator for that minimum is assumed.

## Covered comparisons

Use the [full grid](../../../../MODEL.md#the-registered-test). For a forbidden word $y$ choose a witnessing reading $L$, either an entry or a homogeneous cut with the integral scaling of [the first obstruction](copies.md#statement). Thus $`L(y)\le-1`$ and $`L(x)\ge0`$ at every genuine word. Write $`c_e`$ for the coefficient of a decoded edge. For a group $A$ of edges set
```math
         T_A(x)=\sum_{e\in A} c_e\,\mathrm{decode}(x)_e .
```
Allow any ordered collection of nonempty groups at $y$. Cover a genuine word $x$ if its set of changed **decoded** edges is contained in **one** of those groups. Either name of each edge may vary anywhere, including outside every group. Use the intersection graph of the groups, joining two when they share an edge. Let $h$ bound the number of groups within graph distance two of any group, including itself. Write $`U_A`$ for the union of $A$ and all groups meeting it.

Fix just a library of $B$ records, each a group of edges with specified local coefficients. Use any of the choices above with both $`(A,c|_A)`$ and $`(U_A,c|_{U_A})`$ in this library. A single construction works for all these choices, even when the particular collections and witnessing readings are chosen **after** the row features. The covered neighbors at $y$ use one such collection and one such reading together. There is no need for a signal position, ordering, full cut, or grouping common to different columns.

1. There is a common nonnegative list of width $`(2NB)^{O(h)}`$ whose total on every covered pair equals $H-1$. At all pairs it is between zero and $H$. By combining with the $2N$ standard products for $H$ this works at **every** decrease between zero and one. All positive decreases admissible on the registered table are included. For example zero and an array with one negative unit are one bit apart.
2. A refinement of the entire cube using $`(2NB)^{O(h)}`$ inequalities excludes **every** signed assembly at $y$ using the common preimages of any covered genuine neighbors and any feasible copies that decode to the array of $y$ without projecting to $y$. As in [the first obstruction](copies.md), require just that copies of **opposite** coefficient signs never move the same raw bit. Copies need not be constructed from the covered rows, or lie in the chosen groups. The refinement specifies one simultaneous choice of genuine preimages. Copies can use arbitrary preimages. It can be appended to any other observation list or lift, with no change in the projection or the original payments.

In particular prepay all groups of size at most $t$ and all unions of size at most $ht$ with all local coefficient patterns. One may take $`B\le(6d+1)^{ht}`$, since each coefficient belongs to a fixed alphabet of at most five values at a given $r$. This works for arbitrary overlapping groups at bounded $t,h$ with polynomial width. For disjoint groups $h=1$. Using all singletons covers every change of one decoded field, with all carries and **all** ways to change the other names. Larger groups work whenever the library is small. Even a long chain of successively overlapping groups has $h\le5$ provided nonconsecutive groups are disjoint. The number of possible collections and cuts is not a multiplier.

The full table is not asserted covered. The menu must be bounded **before** the word-dependent selections. With a separate record for every cut the cost can be exponential.

## Producing one actual disagreement

For each record set
```math
 \theta_A(z)=\min\{T_A(x'):\ x'\text{ genuine},\space
           \mathrm{decode}(x')_{\bar A}=\mathrm{decode}(z)_{\bar A}\}.
```
Use $`T_A(z)+1`$ in the empty case. For any genuine $x$ and the selected $y$,
```math
            T_A(x)\ge\theta_A(x),\qquad T_A(y)\lt\theta_A(y).
```
The second inequality follows by holding the remaining loss fixed, also for $`U_A`$. At matched exteriors both thresholds coincide. They have $`O(w+\log(dr))`$ bits. These are functions on words, independent of any presentation of a hidden distribution.

Use the Boolean comparison of the weighted sum on $A$ with a supplied threshold. Its other inputs are the binary digits of the decoded edges on $A$, offset by $2^w$ to be unsigned. The two sides supply their own threshold digits. There is a polynomial-size binary formula for this comparison. Expand the small integer coefficients by signed powers, move negative contributions to the other side and include any fixed offsets. In parallel on each side replace triples of numbers by two with the same sum using the parity and shifted majority of each digit triple. After logarithmically many constant-depth layers there are only two left. For the last addition compute the carry into each position by a balanced OR over earlier generating positions with a balanced AND of the intervening propagations. Compare the two sums by another such test of the most significant differing digit. The length stays polynomial, depth is $`O(\log N)`$ with fan-in two, so unrolling gives the claimed size. The individual decoded digits likewise have such formulas in their own two fields by offset subtraction.

Apply the ordinary [Karchmer–Wigderson descent](https://arxiv.org/pdf/2107.05128#page=9) to the opposite comparison results. With negations pushed to the leaves, the row side picks a true child at OR and the column side a false child at AND, breaking ties consistently. Every transcript is a rectangle since each successive decision restricts just one side. At a threshold leaf declare inactivity. At a decoded digit leaf we have differing decoded entries. Descend through its decoding formula to a differing **raw bit** with the prescribed orientation. Each group thus has a deterministic partition into polynomially many leaves giving inactivity or one raw mismatch. Include the two outcomes for a comparison input failing its prescribed sign if needed outside the selected columns.

A group is active only if the decoded changes intersect it. It is necessarily active if all decoded changes lie inside it, because the thresholds then agree. The decoded stage matters. An immediate descent on signed raw fields could select just a change of name outside the true support.

## Overlap and the positive gap

Elect an active group if **no earlier active group within distance two** exists. On a covered pair choose any group $S$ containing the changed set. The group $S$ is active. Every active group meets $S$, hence all active groups are pairwise within distance two. Exactly the first is elected. If this is $A$, then $`S\subseteq U_A`$. In particular the exteriors for $`U_A`$ agree on this pair. Write $`D(x)=L(x)-L(y)`$. We have the **positive split**
```math
 D(x)=1+\big(T_{U_A}(x)-\theta_{U_A}(x)\big)
         +\big(\theta_{U_A}(y)-T_{U_A}(y)-1\big).                    \qquad (2)
```
Both parentheses are nonnegative on their respective complete sides for the specified records and selected columns. Using just $A$ in (2) could omit changed edges.

Let $`P_i(x,y)`$ indicate election with output raw bit $i$. Even outside the covered pairs there cannot be two elected groups using the same bit because such groups intersect. Thus $`P_i\le m_i`$, the raw mismatch. On covered pairs $`\sum_i P_i=1`$. There are simultaneous nonnegative products for each of
```math
       P_i,\qquad m_i-P_i,\qquad (D-1)P_i                              \qquad (3)
```
on the covered pairs. The first two formulas are exact everywhere. The third uses (2) on elected leaves and merely extends nonnegatively elsewhere.

Here is the physical count. Let $R$ bound the polynomial leaf count per record. An election at a group with output $i$ is a conjunction of one local outcome test and at most $h-1$ inactivity tests. Each test and its complement have at most $R$ rectangles. For every tuple of records concatenate the resulting products and restrict the right side to columns using those choices. This costs $`(2BR)^{O(h)}`$ products per bit with the enlarged record included. Each product can be multiplied on either side by the corresponding parenthesis of (2) for the third part of (3). For the complement, at a column there are at most $h$ groups containing the given bit's edge. To avoid every such election take a product of their failure indicators. A failed conjunction is a disjoint sum of first failed tests. Each failure costs $`(2BR)^{O(h)}`$ products including its possible record choices, giving the safe bound $`(2BR)^{O(h^2)}`$ this way.

One can keep the stated linear exponent in $h$ by sharing the relevant outcomes. For a fixed bit all groups containing its edge form a clique. First find their earliest active member by a conjunction of at most $h$ tests. If none, the bit is unused. Otherwise **only that member** could be elected with the bit. Test its output and the earlier members within distance two by at most another $h$ tests. Restrict column factors to the specified ordered lists as above, and partition the outcomes among all transcripts. Multiply the unused cases by the two raw orientations for $`m_i`$. This proves the stated count and pays the first claim by summing $`m_i-P_i`$. No absorption at a tiny shift is necessary.

## Arbitrary signed combinations with fractional copies

The following step uses only (3), the partition and the affine reading. For the first and third lists refine each product on its designated mismatch $i$. Bound its row factor by a finite upper bound and normalize into $[0,1]$, multiplying that bound into the column factor. For each orientation use a nonnegative variable bounded by the corresponding raw bit literal on the row side. At the chosen genuine preimages use the normalized row factor times that literal. The associated column factor vanishes unless $y$ has the opposite value. For the first list split each of these variables for each further bit $k$ into two nonnegative parts summing to it, bounded by the two literals of $k$. At the genuine preimages these are the deterministic splits. Also impose the cube bounds. All of this costs $O(N)$ inequalities per product, with unit coefficients. All-zero added variables are possible over the entire cube. This establishes the projection assertion. The intended readings at actual rows are fixed once, before the attack.

Assume such an affine combination reaches $y$. Use $`a_x,b_j,z_j,e_i`$ as in [the orientation proof](copies.md#why-the-signs-cannot-cancel), with **no** blocker count. Fix the chosen column and put
```math
 u_i=\sum_x a_xP_i(x,y),\qquad
 p_{ik}=\sum_x a_x P_i(x,y)m_k(x),\qquad
         D(x)=\sum_k c'_k m_k(x).
```
The last expansion uses signed raw coefficients, with powers of two, field signs and the orientation away from $y$ included. Evaluate a product by multiplying its added variable by its nonnegative column factor. At the assembled point over $y$ every tested variable for $i$ has zero contribution. At any copy with nonzero contribution the coefficient sign agrees with $`e_i`$. At a contribution requiring a second mismatch $k$ the bit $k$ must also move, so a contributing copy of nonzero weight requires $`e_i=e_k`$.

Apply this to the first list, its two parts for $k$, and the excess list. Since the genuine neighbors are covered, we obtain
```math
 \begin{aligned}
   p_{ik}&=0\quad\text{if }e_i\ne e_k,\\[0pt]
   e_i\sum_k c'_k p_{ik}&\le e_i u_i\le e_i p_{ik}\le 0 .
 \end{aligned}                                                         \qquad (4)
```
The orientation on a selected bit can now be transferred to the bit in the loss itself. This avoids assuming one sign per group.
```math
 \begin{aligned}
    \sum_i e_i\sum_k c'_k p_{ik}
       &=\sum_k e_k c'_k\sum_i p_{ik}\\[0pt]
       &=\sum_k e_k c'_k\sum_x a_x m_k(x)\\[0pt]
       &=-\sum_j |b_j|\sum_k c'_k m_k(z_j)=0 .
 \end{aligned}                                                         \qquad (5)
```
The second step uses the partition, the third the raw affine equations. The last equality holds because each copy has exactly the forbidden decoding. By (4) every $`u_i`$ and $`p_{ik}`$ vanishes. Thus all genuine coefficients sum to zero and their mismatch sums are zero. The raw equations now force every copy with nonzero coefficient to have no movement, by alignment at each bit. This contradicts the sum of coefficients being one.

This is an obstruction for actual observations in [the signed criterion](../cc-adversary-canonical/criterion.md) at `698b34f3469531f467ef6c76fd45b7273eb7938b`. Arbitrary preimages of the **new** lift at genuine words need not realize the chosen observations. The earlier sparse obstruction instead forces its tags at every binary word. There is no assumption about a lower bound on the shift, the hidden law, earlier common slacks or real precision.

## Instances and limits

In [the fixed interactions](../cc-adversary-canonical/fields.md) at `040aa28b0dd568ca367edad2baab4edc6623bdeb` one can take the designated groups and **all** genuine rows changing any one group, whether or not they use the marked correction. In a block with $q$ data axes the local pattern of a witnessing transversal uses only those $q$ choices because the pair axes are their products. Thus the records for these groups number at most $`b2^q`$ for $b$ groups. At $`q=O(\log r)`$ the price is polynomial, even though global transversals vary independently across the blocks.

For a more adverse example, in each block add an edge of the following block to its group, with no wrap at the end. Consecutive groups now overlap. Each enlarged record sees at most four consecutive blocks and there are at most $`O(b2^{4q})`$ records. One can take a union of polynomially many such libraries under incompatible permutations, even with different witnessing cuts and orderings selected at different columns. The conclusion covers arbitrary mixtures satisfying the incidence condition, including ties and strict repairs and even rows differing in all the unused raw names. It does not ask that a particular correction bit be used anywhere. For this particular original family [the literal control](../cc-adversary-canonical/fields.md#how-the-prescribed-violations-can-escape) already covers every genuine row at a small positive shift. The present construction gives a unit decrease on the incidences and applies without any hypothesis recovering a violation from literal bits.

All rank counts are existential and charge every physical product. Integer factors before normalization use $`O(w+\log(dr))`$ bits, since tests use indicators and (2) uses one scalar on each side. Formula trees and bounded tuples are explicitly enumerable in polynomial work in their size given the records. Computing the minima at arbitrary exteriors and selecting witnessing cuts are **not** claimed efficient. The additional lift alone uses small rational coefficients. It is not an acceptance test. It preserves the complete original projection, all hidden laws giving the same words, zero and cancellations, the free gap and the original common winner, ties and strict losses. The positive split may be expensive or unavailable on comparisons outside the incidence. Neither a payment on the incidence nor (4) forces the global outcome.

## Checks and prior work

[Interlock.lean](Interlock.lean) verifies the orientation transfer and vanishing from (4)–(5), the integral excess split and the local priority rule. The strict check uses only `propext`, `Classical.choice` and `Quot.sound`. [interlock.py](interlock.py) checks 20,800 orientation instances and 186,138 pairs on a chain of triangles with duplicate signed names. Of 7,252 covered pairs, 4,167 have multiple active groups and 1,965 use a first group missing part of the changed set. It uses minima on the finite genuine list and a direct finite transcript for activation. The polynomial formula and factor counts, lift and asymptotic scope are by hand. See [the pinned commands](../cc-adversary-canonical/parity.md#provenance-and-checks) with this directory and these file names.

The formula descent is due to [Karchmer and Wigderson](https://doi.org/10.1137/0403021), see the ordinary Boolean statement in [Theorem 4.3](https://arxiv.org/pdf/2107.05128#page=9). The [carry construction](https://www.ccs.neu.edu/home/viola/classes/gems-08/lectures/le8.pdf) is standard. I checked the Boolean statement and publication metadata, searched both research indexes for threshold disagreement and partial shifted products, and checked references and citations under the conference DOI, journal DOI, `2107.05128` and its ITCS edition. The journal and ITCS lookups did not resolve citation edges locally. The [same snapshot limits](../cc-adversary-canonical/parity.md#provenance-and-checks) apply. The proposed steps are the common exterior thresholds, simultaneous overlap accounting and (4)–(5). No independent review or priority claim.
