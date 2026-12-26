# When two hidden states can share one orthogonal register

**VALUE · cr-joint · 26 December 2026 UTC · witness.** Hand proof with a checked matrix step and finite controls. For a two-state nonnegative train, a longest chain in an order on its support gives the **exact minimum dimension for the transformation below**. Each transition transports one register by an orthogonal matrix times the square root of its weight. Transport must work for all positive weights on this support and all incoming vectors. At logarithmic chain height we obtain a polynomial total-edge sum of real squares. The converse uses both uniformities. It leaves arbitrary redesigned amplitudes and trees open.

## Cost and quantifiers

At time $t$ and observed symbol $`x_t`$ take a nonnegative table $`w_t(i,j;x_t)`$ on adjacent hidden states. Start and end in a single specified state. Tables at different times have separate parameters. Delete transitions on no complete path for any word, using forward and backward reachability. Input symbols at different times are unconstrained. Write $`P(x)`$ for the sum of products of weights over paths. The support consists of the remaining allowed triples at every time. Use Boolean letters for circuit costs, or explicitly listed finite alphabets for the same rank statement.

Choose one real orthogonal $D$ by $D$ matrix $`U_t(i,j;x_t)`$ for each allowed entry, once for this support. For every assignment of positive weights and every vector $z$ require

```math
v_z(x)=\sum_{p}\sqrt{w(p;x)}\,U(p;x)z,\qquad
\|v_z(x)\|^2=P(x)\|z\|^2 . \qquad (1)
```

Here $`w(p;x)`$ multiplies the path weights and $`U(p;x)`$ composes the matrices in time order, acting first by the earliest. Continuity allows setting any weights to zero. For the final witness choose a single unit vector $z$. Carrying the hidden state and register gives **one** vector of $D$ outputs with every prefix-versus-(suffix,output) rank at most $rD$ for $r$ states. Single-letter leaf ranks are at most two on bits. The order is the source order. The register is neither sampled nor traced out at an intermediate position.

For two states, make one event $`(t,x_t)`$ for each table with a row containing two entries (split) or a column containing two entries (merge). Entries here mean supported entries. Put an earlier event below a later one if the first permits a split, the last permits a merge and **at every strictly intervening time some letter permits a permutation** of the two states. Both states must be present for a permutation. This is a strict partial order. A table permitting both split and merge contains three or four entries and hence a permutation, which proves transitivity.

Let $h$ be its height in vertices, zero for no events. Compute levels in one scan. Keep the greatest level among earlier splits still able to reach a merge, initially zero. A merge gets one plus this number. A split without a merge gets one. Process all symbols at the same time using the old number. If no letter permits a permutation, clear the number. Then include the levels of all splits at this time in the maximum. Induction gives the longest chain ending at each event, so comparable events have distinct levels. This costs linear time in the explicit support without expanding words.

**Theorem.** For $`D\ge1`$, (1) is achievable exactly when

```math
h\le \rho(D),\qquad
D=(2u+1)2^{4a+b},\quad 0\le b\lt4,\qquad \rho(D)=8a+2^b . \qquad (2)
```

Thus the least dimension is the least power of two passing (2), of order $`2^{h/2}`$ up to absolute factors. One can reuse the dimension across arbitrarily many successive regions separated by a cut with a single possible state. At such a cut the partial order has no links across it, and concatenation applies (1) to the actual output of the preceding region. More generally the scan composes by carrying the live maximum and the height so far.

## Why single intervals decide (1)

Call two path segments an excursion if they have common endpoints, disagree at every strictly internal hidden position and disagree somewhere. They must use the same observed letters. Only consider segments extendible by a common prefix and suffix. Write $`A,B`$ for their operator products. Call the excursion good if $`A^\top B`$ is skew-symmetric, equivalently $`\langle Ay,By\rangle=0`$ for every real $y$.

Necessity holds for any state count. Keep only these two segments and one common prefix and suffix by setting other weights to zero. There is no interior place to switch paths. The prefix maps arbitrary inputs onto all vectors and the common suffix is orthogonal. Thus (1) forces goodness.

For sufficiency, the following stronger bound also gives an error test for imperfect assignments. Fix a word and let $`E(x)`$ sum $`\sqrt{w(p;x)w(q;x)}`$ over **ordered distinct** pairs of full paths all of whose excursions are bad. Excursions are the maximal runs of different hidden states, including both boundary transitions. Then

```math
\big|\,\|v_z(x)\|^2-P(x)\|z\|^2\,\big|\le E(x)\|z\|^2 . \qquad (3)
```

Prove (3) at every prefix ending at a fixed live state, starting at the empty prefix. For the off-diagonal terms of its squared norm group ordered pairs by their **last** excursion, including both specific segments, and their common suffix. Before this excursion both paths can independently take any prefix ending at its start state. Sum those prefixes first to a single vector $y$. After factoring out the two segment square roots and the common suffix weight, the grouped contribution is $`\langle Ay,By\rangle`$. A good last excursion kills it. Otherwise use $`\|y\|^2`$ as upper bound in absolute value. By induction this is at most the incoming squared norm times the sum of the classical prefix mass and the all-bad prefix budget. These correspond exactly to identical earlier paths and distinct earlier paths with only bad excursions. After summation, each all-bad pair occurs once by its last excursion. This proves (3) without assuming pairwise cancellation inside a product of three or more excursions.

If $P$ has mass one and $`\delta=\sum_x E(x)\lt1`$, a single unit input gives a nonzero squared law. Normalization changes its absolute sum by at most $`\delta`$, hence whole-word TV from $P$ is at most $`\delta`$. For total mass $`Z\gt0`$ divide the budget by $Z$. These are representation bounds. The accuracy guarantee concerns the whole word, with zero error in (2).

## Proof of the height theorem

Use the classical real Hurwitz–Radon theorem in matrix form. There are $h$ real orthogonal matrices $`G_c`$ of size $D$ with $`G_c^\top G_d`$ skew for all distinct colors exactly under (2). Indeed the bilinear map $`\sum_c y_cG_c z`$ has squared norm $`\|y\|^2\|z\|^2`$ exactly under these matrix identities. A common left multiplication makes the first matrix the identity. The others are skew, square to minus the identity and pairwise anticommute. See [Lenzhen, Morier-Genoud and Ovsienko v2, pp. 1–2](https://arxiv.org/pdf/1007.2337v2#page=2) for the real theorem, formula and integer constructions, and [Leopardi v5, Lemma 2](https://arxiv.org/pdf/1504.02827v5#page=7) for the bound on skew generators. This is an established input.

**Upper bound.** At a table of level $c$, use $`G_c`$ on state changes and the identity on stays. At other tables use the identity throughout. Number states locally by zero and one. In an excursion the first and last tables have distinct levels by comparability. Exactly one alternative switches at each of these two times. At every intervening time both alternatives switch or both stay, because the two states before and the two states after are distinct. Thus they have a common interior operator $W$. Each generator commutes or anticommutes with every factor of $W$. Conjugating a generator by $W$ therefore preserves it up to sign.

Explicitly, let $`S,T`$ send the common state into alternatives zero and one, and $`M,N`$ merge those alternatives, labeled in their propagated order. The relative operator is

```math
(MWS)^\top(NWT)
= S^\top (W^\top (N^\top M) W)^\top(TS^\top)S . \qquad (4)
```

The two endpoint matrices $`TS^\top,N^\top M`$ are their respective generators up to sign, including a possible transpose. Thus (4) is skew by the distinct colors. This proves goodness even when the interior contains other potential endpoints. With no events there is no excursion.

**Lower bound.** Take a longest chain of at least two events. Fix its letters and, between the first and last, choose supported permutations at every time. At internal chain events choose a permutation in the specified table. Relabel hidden states along these permutations so they are stays. Change orthogonal frames independently on both wires, propagating frames forward so that all chosen stays act by identity. This replaces a transition by its matrix in the new input and output bases. Common-endpoint skew tests are preserved by orthogonal conjugation.

At the first event choose a splitting row, at the last a merging column. Associate $`TS^\top`$ to the first and $`N^\top M`$ to the last in (4). At each internal event use one additional transition besides the two chosen stays. It defines a split and a merge. Both give **the same** associated matrix, namely that transition for zero to one and its transpose for one to zero. In fact for zero to one the split pair is identity then the extra operator, and the merge pair is the extra operator then identity, listed by input wire.

For any two events in the chain, take their split and merge and follow the chosen stays in between. Pruning gives a common prefix to that split and a common suffix from that merge. The exterior words may change with the pair. The matrices and the interior frames do not. Necessity applied to (4) with $`W=I`$ shows the associated matrices satisfy every Hurwitz–Radon comparison. This proves (2). Heights zero and one already satisfy the bound.

## The prediction for a second investigation

The private checkpoint at 04:26:52 UTC preceded disclosure of any receiving case. Prior exposure included the sprint, historical scheduled source and compiler. The following was the prediction, with a signed shift written as a matrix. This is separate from the subsequent two-state height argument.

Give transitions $k$-bit tags $a$ and fix any binary bilinear form $B$. With coordinates indexed by binary vectors use $`U_a e_s=(-1)^{B(a,s)}e_{s+a}`$. Products add the tags up to a sign. A single excursion is good exactly when the XOR $d$ of its two lists of tags has $`B(d,d)=1`$, since the relative operator is up to sign $`U_d`$ and $`U_d^2=(-1)^{B(d,d)}I`$. Thus for any state count $r$ this one test predicts $`2^k`$ real outputs and joint width at most $`r2^k`$ in the given order. Reading tags in the opposite multiplication convention transposes $B$ and preserves the test. For a mixture concatenate scaled vectors and add widths. For a fixed tag assignment all goodness constraints are linear equations in the entries of $B$ over the binary field.

Both the possible single-excursion differences and the all-bad bound can be computed from the source. Propagate pairs of states on one shared letter at each step. XOR the two tags into an accumulator from divergence through the very transition of reconvergence. At a return to equality, record that difference and reset. For the single-excursion test start from reachable common states and keep only returns with a possible continuation. For (3) instead multiply the two square roots of weights, discard pairs as soon as a good excursion closes, and remember whether the paths have ever differed. Sum the accepted pairs over letters. This takes $`O(nq r^4 2^k)`$ arithmetic operations for $n$ explicit layers with alphabet at most $q$, given lookup tables for the tag test and XOR in word operations. No general polynomial bit bound for exact sums of radicals is needed here.

**Failed premise.** Tag the two successive hidden binary sites by their arriving bits with $`k=1`$ and $`B(a,b)=ab`$. Force equality between those sites. The two paths on one word are $`00,11`$, each of weight one. Testing only one-site differences misses a two-site excursion. Their maps are $`I,-I`$. Mass two becomes zero. Applying the height construction to these same supports works. No independent receiving verdict is asserted here.

## Separate fits, common cost and limits

A single cut of the two-state train factors into at most two nonnegative terms. Square root each term separately for a two-coordinate local fit of rank at most two. On a length $`n\ge2`$ binary-letter train take the first and last tables fully supported on their respective endpoint shapes. In one source allow just the two stays at every interior letter. In the other allow all four entries. Both have the same local upper bounds, and both can attain probability rank two at every proper prefix cut. For example take the two first-row choices and last-column choices from the rows and columns of the matrix with diagonal two and off-diagonal one. Use this invertible matrix in the full interiors and the identity in the other interiors, independently of the letter. The first and last symbol submatrix then has rank two. Heights are two and $n$. The latter can require exponential register dimension for (1), even though **those particular weights** ignore the middle symbols and admit a tiny direct table. This separates the uniform transformation from a per-instance lower bound.

In the other direction, at each layer permit letters for a split from state zero, a merge to zero and a permutation of stays, with scalar ends. Every split can interact with any later merge through the intervening stays. The height is two and alternating split and merge letters admit exponentially many paths. A two-dimensional register suffices even for this set of overlapping possible intervals. Two-bit encoding of the three letters, if wanted, can split each constant-size letter table across its bits at constant extra rank.

On bits one vector train of width $rD$ uses $`O(n(rD)^2)`$ edges, by forming weighted products of previous coordinates with singleton tables and summing. Every scalar coordinate uses the same prefix tree. Squaring each coordinate explicitly by paired transitions costs at most $`O(n(rD)^4)`$ edges per coordinate, including all products of singleton tables. The total with the output sum is $`O(Dn(rD)^4+D)`$, even copying shared work across squares. The number of coordinates is charged regardless of output rank. These are exact real edge counts. Deterministic tables of signs and real square roots suffice. There is no sample, learning or simulation-time claim.

## Attribution and reproduction

* [Loconte, Mengel and Vergari v3, Definitions 1–4, Section 6](https://arxiv.org/pdf/2408.11778v3#page=6) set the target. [Quist et al., Theorems 3–4](https://arxiv.org/pdf/2605.00106v1#page=6) supply the established circuit correspondence. The [local interval test](../../../../../../../../metrics/information-dec20b/j20-coins-monotone.md) at `c2bc923ad874277db32fc9a3329ed97e755e965a` requires orthogonality under a degree cap. Here the extra assumptions are a path operator per transition and uniformity in incoming vector and weights. The [quaternion comparison](../../../../../../../../metrics/information-dec20b/j20-rank-fixed-puri.md) at `a4489ee5042ca5b3663dfa14db6a0461db615451` multiplies already separated four-coordinate blocks. The level rule handles overlapping potential excursions. The [approximate compiler](../../../../../../../../metrics/information-dec20b/j20-check-compile.md) at `7fbf968abb31f7498260d9241f6df7fcc66a9c5c` works for every fixed state count at positive error.
* The classical identities and sign rules predate this test. Compare [Lenzhen et al., Propositions 3.4–3.5](https://arxiv.org/pdf/1007.2337v2#page=6) on multiplicative pairs, and [Leopardi, pp. 5–7](https://arxiv.org/pdf/1504.02827v5#page=6) on signed matrices. The reduction of an entire two-state support to the height and the all-bad inequality are deductions here. Priority and independent review are open.
* Run `python3 -B train.py` in this directory. [The exact controls](train.py) compare path enumeration with the order, squared outputs and error recurrence on 10,504 words, a separate 80-layer example with $`2^{40}`$ paths, the two-site failure and 600 perturbations. Of those perturbations 87 have positive budget and 64 have positive budget below mass. One unequal-weight example attains (3).
* [Transport.lean](Transport.lean) proves skew equivalence in (4), the conjugation step and its closure under composition. It does not formalize path decomposition, chain selection, Hurwitz–Radon or costs. Run in the pinned Lean 4.19.0 environment with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` using `lean --trust=0 -DwarningAsError=true` and this file. The three printed declarations use only `propext`, `Classical.choice` and `Quot.sound`.
