# What the boundary, the population and a witness each determine

Use the [fixed-exterior model](slots.md#board-and-sign) and the [relative margin](result.md#inputs-and-observations). The right sum is $d$, the total number of full triangles is $T$, and the vote difference is $`2d-1`$. Only the sign of this difference is requested.

## Reading the seam

The exterior determines total charge one. The seam determines the right sum because the other three sides of the right region contribute zero. Read the $`H-1`$ interior seam labels, with the endpoint labels known. Each ascending $`10`$ contributes one to $d$, each $`01`$ contributes minus one and all other edges contribute zero. The accumulator needs $`O(\log(H+2))`$ bits. With $N$ printed bits this costs $`O(H\,\mathrm{poly}(N))`$ deterministic time including all circuit evaluations. Polynomial height suffices even if the width is exponential. In particular polynomial geometric scale is easy regardless of the margin or supplied witness.

Polynomial width alone is insufficient for the same conclusion. In [the construction](slots.md#placement) one can set $`W=4`$ and retain $`H=72M`$. The two interior patch vertices are then at columns six and seven, strictly before column eight. All separations still hold. The general relative-margin hardness proof works in this strip, with the four-bit horizontal field and no box promise.

The total charge matters. With total charge $D$ instead of one, the signed vote difference becomes $`2d-D`$, so a majority need not test $`d\gt0`$. Moreover the right outer arc could now contribute to $d$. Even at total charge one, fixing both the exterior and the seam to given labels fixes the decision. Hardness here varies the seam while preserving the exterior rule. It does not require movable diagonals.

## The seam does not determine the denominator

Choose $`W=5`$, $`H=4m+3`$ for $`m\ge1`$ and use southwest-to-northeast diagonals. Set the seam label at height one to $2$ for decision zero or $0$ for decision one. This gives, respectively, just one left positive or one right positive face at the bottom. For decision one the bottom left face has labels $`010`$ and the bottom right upper face has $`120`$. At each height $`4j`$ for $`1\le j\le m`$ put the seam label $1$ between two seam labels $0$ at the preceding and following heights. Default to $2$ elsewhere in the interior.

* With these labels, each triple produces two active pairs, of opposite orientation. They give four full triangles, two votes of each type. Thus $`T=4m+1`$.
* In a second filling, set the two columns adjacent to each triple to $0$ on its three rows. Each new central $1$ is now surrounded by $0$ on all eight neighboring vertices. No triangle at it is full. There are no other new vertices of label $1$ and the bottom is unaffected. Thus $`T=1`$.

The two fillings have identical exterior and seam, with the same decision and respective margins $`1/(4m+1)`$ and one. Both have labellers of size polynomial in $`\log(m+2)`$ by comparisons and low-bit tests. In the second filling the seam still contains $`2m`$ opposite contributions in addition to any bottom contribution. Postselecting a crossing of the seam can therefore dilute the gap exponentially even at full-face unanimity.

## Rare populations and queries

Use [the selected slots](slots.md) for $n$ input bits with just one kept word and a constant answer bit on it. Let $C$ be a fixed power of two at least eight. Then $`T=2C+3`$, $`d=\pm C`$, and

```math
 \mu\ge\frac{2C-1}{2C+3},\qquad
 \frac{T}{4WH}=\frac{2C+3}{4(72C\,2^n)^2}.
```

The kept word can be tested by $n$ gates. Thus $`N=O((n+1)\log(n+2))`$. Uniform guessing of faces has exponentially small success in $n$, even though the relative margin can exceed any chosen constant below one. The fixed pair remains available for both decisions. If a uniform sampler of full triangles were supplied, independent voting with $`O(P(N)^2)`$ samples would give bounded error at margin $`1/P(N)`$ by the variance bound for a mean of signs. A uniform sampler of **all addresses** does not give that guarantee.

For a separate vertex-query test, hide the kept word uniformly and choose its bit uniformly and independently. Geometry, exterior and the neutral pair are public and the same triangle in that pair is supplied. Each word has its own disjoint set of $`2C`$ potentially changed seam labels. Run any deterministic strategy against the transcript with all words discarded, truncating at $Q$ probes even if this transcript is off promise. At most $Q$ words are touched on that transcript. For any untouched choice the replies stay identical for both bits by induction on probes. Thus its success on the hidden distribution is at most

```math
 \frac12+\frac{Q}{2\cdot2^n}.
```

The bound persists on averaging over the strategy's coins. Worst-case success at least $`2/3`$ needs $`Q\ge 2^n/3`$. This is $`\Omega(H)`$ for fixed $C$, matching the seam bound in order. One can also pad extra background rows. This lower bound counts label queries only. In the printed version the tester can inspect all wires.

## When enough addresses are full

There is a matching classification for a denser control. Add the promise $`T/(4WH)\ge1/576`$. With either an inverse-polynomial margin or a fixed margin $`0\lt\gamma\lt1`$, the problem is **Promise-BPP-complete**, with or without a supplied witness. Promise-BPP uses ordinary bounded-error random bits without conditioning. The same conclusion holds if the added lower bound is $`1/Q(N)`$ for a fixed polynomial $Q$ eventually at least $`576`$.

For containment, score a uniformly chosen padded address by $`+1`$ for a one vote, $`-1`$ for a zero vote, and zero when invalid or nonfull. With the [address widths](result.md#containment), $`2^{u+v+1}\le16WH`$. Thus the absolute mean is $`\mu T/2^{u+v+1}`$, at least $`1/(4P(N)Q(N))`$ using integer upper bounds on the inverse gaps. The variance is at most one. A polynomial number of independent draws determines the sign with bounded error by the variance bound on their mean. No count is supplied.

For hardness take the test circuit of an ordinary Promise-BPP computation, unrolled as in [the conditional case](result.md#a-conditional-count-test) with all words kept. Choose a constant integer $`L\ge2`$ so $`1-1/L`$ meets the desired threshold. Make the error at most $`1/(4L)`$ by majority on an odd number of independent words at least $`36L`$. Indeed the fraction correct has mean at least $`2/3`$ and variance at most one quarter divided by the number of words. The majority test is a fixed-size circuit for this $L$, on top of the repeated tests. Keep **every** resulting word. Use the width-four strip with $`C\ge4L`$ a constant power of two and $`H=72M`$ where $M$ counts all replicated words. At most $`e\le M/(4L)`$ words are wrong. Now

```math
 T=2M+3,\qquad
 \frac{T}{4WH}=\frac{2M+3}{1152M}\ge\frac1{576},\qquad
 L\cdot2(2e+2)\le 2M\lt T.
```

At most $`2e+2`$ faces vote against the source answer. Thus the sign is correct with margin at least $`1-1/L`$. The known pair survives. This comparison is possible with a narrow strip. In general $`|d|\le H`$ and $`T\le(2H+1)P(N)`$ under the signed margin promise. Consequently a polynomial density guarantee forces polynomial width. The main reduction instead allows a sparse population even when the margin is large.

## Literal half and unanimous voting

With **literal half agreement** every full triangle lies on the same side. Because total charge is one, $d$ is one for the right and zero for the left. The address of any supplied triangle immediately yields the decision, even with negative signs. Moreover $`|2d-1|=1`$. The relative margin promise forces $`T\le P(N)`$, or $`T\le1/\gamma`$ at a fixed margin $`\gamma`$. Although the side always works, the signed vote can be wrong on $`(T-1)/2`$ faces. For example, start with the single bottom right answer and add the right neutral pair without any variable slots. This gives three right answers and margin $`1/3`$.

With **unanimous signed votes**, equivalently $`\mu=1`$, either all faces are positive right or negative left, or all are positive left or negative right. Any supplied face yields the decision by reading orientation and side. Two vertex labels suffice given validity, because the remaining third label is forced. There is no bound on $T$ from unanimity. Use the bottom right answer and arbitrarily many $`10`$ seam pairs as in [the original example](https://github.com/amcnamara/research-complexity/blob/e71d3d57dbaef663bfa9eed7e290b913542a1a67/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-relative-boundary/flip.md#all-other-answers-on-both-sides-of-the-decision). Every pair has both a left negative and a right positive face. If both unanimity and literal agreement are required, $`T=1`$.

Without a supplied face these two restrictions both give polynomial certificates for both sides on the promise. Guess and verify a full face, then use its appropriate readout. They also each reduce to a single ordinary directed endpoint search by [the oriented crossing graph](https://github.com/amcnamara/research-complexity/blob/e71d3d57dbaef663bfa9eed7e290b913542a1a67/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-relative-boundary/decision.md#implication-to-ordinary-directed-search). No preferred endpoint or repeated-call consistency is needed. For literal half with the inverse-polynomial margin, every **total language** mapping into the problem even lies in $`\mathrm{FewP}\cap\mathrm{coFewP}`$ by the face bound and unique address encoding. The claims here about these subpromises are upper bounds. They do not classify every version of finding an unlisted face.

## Removing the relative gap

Every syntactically valid board has a PP decision by uniform padded guessing of a triangle address and one extra fair coin. On a valid full face return its vote, on any other address the coin. The accepting minus rejecting count is $`2(V_1-V_0)`$. Syntax errors can be rejected. This gives the total PP extension used in [the classification](result.md).

Conversely take a circuit on $n$ bits and keep every word with the circuit output as answer. Use [the same board](slots.md) with $`C=2`$. If $`a,b`$ count the two answers then $`d=2(a-b)`$. This tests strict majority, with ties rejected. The public triangle is available. At a tie $`T=4\cdot2^n+3`$ and the numerator is one. A margin guarantee for these images cannot be inferred from the size of the net count. Strict circuit majority is PP-complete directly by fixing an input and unrolling the polynomial-time fair-coin test. For the additional box promises use the three copies and bias of [the succinct seam comparison](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#from-a-circuit-to-two-occupied-boxes). That construction keeps both boxes charged including at ties. It too has a fixed supplied answer and allows an exponentially small relative gap. The two classifications give no unconditional separation of PostBPP from PP.

## Deterministic consequence for the printed decision

For the inverse-polynomial and fixed nonunanimous thresholds, a deterministic polynomial-time decision procedure exists **if and only if** $`\mathrm{P}=\mathrm{NP}`$. The same equivalence holds for an extractor correct on every supplied answer. This concerns the promise decision, with no time bound in terms of the density of full faces.

For necessity, every NP language reduces to the two-output postselection test. With $n$ witness bits, use a selector coin and two extra bits. On one branch keep all four extra-bit choices exactly for valid witnesses and answer one. On the other branch keep just the all-zero string of witness and extra bits and answer zero. The counts are four times the number of witnesses versus one. Swapping the answers gives the coNP test as well. The [reduction with a known face](result.md#hardness-with-a-fixed-pair) applies. In particular, encoding the decision by a polynomially verifiable nonempty set of answers with a polynomial-time decoder correct on **each** answer would put every NP language in coNP, by guessing an answer and checking for output zero. The same applies to a map to common endpoint colour. This is a conditional consequence, with no class separation inferred.

For sufficiency here is a direct small-set test, using the isolation argument in [Cai, Lecture 24, 17 April 2003, Lemmas 1 and 2](https://pages.cs.wisc.edu/~jyc/02-810notes/lecture24.pdf#page=1). Consider a set $S$ of $m$-bit strings with a polynomial-size membership test. For $`0\le j\le m+1`$, ask whether there exist $`m+1`$ binary linear maps to $j$ bits such that every member of $S$ has a unique image among members under at least one map. Different members can use different maps.

* If $`|S|\le 2^{j-1}`$ the answer is yes. For a fixed member, one random binary matrix fails to isolate it with probability at most $`(|S|-1)2^{-j}\le1/2`$ by a union bound. For distinct strings a uniform row separates them with probability one half. With $`m+1`$ independent matrices the probability of any failure is at most $`2^m/2^{m+1}`$.
* If the answer is yes, then $`|S|\le(m+1)2^j`$ by counting unique images.
* For a proposed list, failure has an NP certificate consisting of a member and one distinct colliding member for each map, with repetition allowed among the latter. Under $`\mathrm P=\mathrm{NP}`$, checking the list and then deciding existence of such a list both take polynomial time.

Test emptiness separately. For a nonempty set, the least successful $j$ gives a number $`2^j`$ between $`|S|/(m+1)`$ and $`4|S|`$, using $`j=\lceil\log_2|S|\rceil+1`$ for the upper bound. Now take the sets of kept one and kept zero words of the complete postselection circuit on $n$ bits. Raise each to a Cartesian power $`k=8(n+1)`$ so the membership test checks $k$ blocks and $`m=nk`$. For two nonempty sets, the larger power is at least $`2^k`$ times the smaller. This exceeds $`4(m+1)`$ as a ratio, since $`2^{8(n+1)}\gt4(8n(n+1)+1)`$. The two estimates therefore order them correctly. A single empty side is immediate. This proves sufficiency for the complete circuit promise and hence for the relative margin via the upper map in [the classification](result.md#containment). The isolation calculation is included to make the promise quantifiers explicit.
