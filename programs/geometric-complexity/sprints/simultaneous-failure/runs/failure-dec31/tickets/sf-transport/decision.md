# The cost of reversing a split when all subdivisions are allowed

**TRANSPORT · [Slack obligation](../../../../../../OBLIGATIONS.md) · Author result.** [Price refinements](refinement.md) at `c473c4dac3500d3fd5d0a7b1c1b066c455eb4465` exclude adaptive partitions built from pairs of recorded readings. Here **all** fractional partitions are allowed and all lifts used in the reply can change. If every challenge can be answered, one finite average of actual replies forces a large nonnegative rank even when choosing a new representation **after** taking the average.

For the assigned [decision](../../../../SPRINT.md), a direct reverse allocation is impossible for **every** profitable split by the support inequality. This includes unrelated optimal splits on different panels. For subdivided prices the result below charges the description of a family of replies. Whether the original pair must pay that cost remains **open**.

## 1. What a reply has to pay

Use [the definitions of Section 1](refinement.md#1-readings-and-the-order-of-choices). In dimension $D=n(n+1)/2$, $C$ is the binary singles and pair hull, $Q$ any nonempty polytope and $R=C+Q$. Fix one panel with $m=4k$, $`k=\lceil24\log_2 D\rceil`$ and $`N=2^m-1`$ nonempty rows. The price $`w_A`$ scores $`-(z-\sum_{i\in A}x_i)^2`$. Set $`h_A=h_Q(w_A)=h_R(w_A)`$ and $`H_B(A)=-w_A\cdot c_B`$ for the selector-one columns of size at most $k$ and the separate origin. Write $`\langle f,T\rangle=\sum_{A,B} f_B(A)T_B(A)`$.

Fix a nonnegative reading array $U$ of width $`O(D^{3/2})`$, including one and spanning nonnegatively all positive slacks on these rows as in [the first proof](refinement.md). The physical lists of the two lifts can be disjoint. A challenge is any signed array satisfying

```math
 \sum_B f_B=\pi,\qquad U^\top f_B\ge0,\qquad J(f)=-\langle f,H\rangle\gt1 .
```

Use the uniform law $`\pi`$ first. The second result also allows every probability law with $`\max_A\pi_A\le D/N`$ for this same $U$. In either case the challenge set is convex. The [reviewed dual](../sf-check/review.md) at `b1bf8cbb3f80c021e0587c32aba64319b0f11f85` allows the panel-supported choices by extending them by zero. This test covers all these high gains, including nonoptimal ones.

After seeing $f$, choose any finite nonnegative weights $`g_{B j}(A)`$ summing over $j$ to one at each $A,B$. There is no restriction on how they depend on the data. Split the price of $B$ into $`p_{B j}=\sum_A f_B(A)g_{B j}(A)w_A`$. Take any $`q_{B j}\in Q`$ maximizing each piece, including at ties. For a reverse allocation in any new negative lift, [centering at a feasible point](refinement.md#2-paying-for-all-refinements) requires

```math
 \sum_{B,j} h_Q(p_{B j})\ge\sum_A \pi_A h_A .                         \qquad (5)
```

In fact the proof allows any reply satisfying (5), regardless of the feasibility of its forward or reverse multipliers. Associate with it one table of translated points and their actual positive slacks,

```math
 y_B(A)=c_B+\sum_j g_{B j}(A)q_{B j}\in R,\qquad
 T_B(A)=h_A-w_A\cdot y_B(A)\ge0 .
```

This reads each winner at **all input prices**, including rows of zero mass. The cancellation that matters is

```math
 \langle f,T-H\rangle
 =\sum_A\pi_A h_A-\sum_{B,j}p_{B j}\cdot q_{B j}\le0 .                \qquad (6)
```

The identity uses the signed masses as given. Without subdivision the support comparison in [the first proof, (1)](refinement.md) forces the difference in (6) to be at least $J(f)$. For the unsubdivided prices this obstruction holds already for $`J(f)\gt0`$. Equation (4) in the brief gives it even when the signed masses extend to the full set of prices.

## 2. A single average chosen from actual answers

Suppose each challenge has a reply satisfying (5). Fix **any** selection of one such reply per challenge. Each may use its own subdivision and its own lift. For every fixed $`K\gt0`$ and all sufficiently large $n$ there is a finite convex combination of these replies, averaging their points and hence their tables with the same weights, with the following properties.

* For either family of challenges its table $`\widehat T`$ has $`\mathrm{rank}_+(\widehat T)\gt K D^{9/2}`$.
* If the challenges include all the capped laws, the **same** average also has the following property. Keep any set of at least $N/D$ rows. Use the columns of size $`\ell=\lfloor8k/15\rfloor`$ only. No nonnegative table of nonnegative rank at most $`K D^3`$ on this restriction agrees with $`\widehat T`$ within additive $1/3$ on all cells with $`|A\cap B|\in\{0,1\}`$. All higher intersections are free.

The second assertion uses the author estimate of [EXTRACT, (1)–(3)](../sf-extract/density.md) at `6891fcc44604931ef43fd57941594af83d857e72`. The first assertion is independent of that estimate. Neither assertion requires a common set of refined prices. The average need not itself be a reply to a particular split.

**Interchanging the choices.** The closed convex hull of the chosen tables is compact, since every entry is bounded for this fixed $Q$ and panel. It contains a table $`T^*`$ satisfying

```math
           \langle f,T^*\rangle\le -J(f)
           \quad\text{for every challenge } f .                       \qquad (7)
```

Indeed, first impose finitely many conditions with challenges $`f^i`$. The image of the hull under $`T\mapsto(\langle f^i,T-H\rangle)_i`$ must meet the closed nonpositive orthant. Otherwise strict separation gives nonnegative weights, normalized to sum to one, with strictly positive weighted value on the whole image. Their convex combination of the $`f^i`$ is itself a challenge. Its chosen reply contradicts strict positivity by (6). Compactness gives (7) by the finite intersection property. This argument needs no bound on the signed masses and no continuity of the selection.

**Uniform law.** If $`T^*`$ had nonnegative rank at most $`K D^{9/2}`$, adjoin its left factors to $U$. The combined width is $`O(D^{9/2})`$. [Equations (2)–(3) of the first proof](refinement.md#2-paying-for-all-refinements) apply directly to this enlarged array in place of $G$. The proof there only needs the original slacks for primal feasibility and the width for the entropy comparison. Thus there is a uniform challenge nonnegative against all the new factors, in particular $`\langle f,T^*\rangle\ge0`$. This contradicts (7). The same argument applied to $U$ alone guarantees the challenges exist.

**Dense restrictions.** Suppose a nonnegative $W$ of nonnegative rank at most $`K D^3`$ on one of the stated restrictions approximates $`T^*`$ on the promised cells within $103/300$. Extend its left factors by zero outside that row set. Use those factors and $U$ as the $`O(D^3)`$ tests in EXTRACT with the uniform law on the retained rows.

EXTRACT's simultaneous conclusion supplies a single challenge with positive masses on single hits, negative masses on disjointness, and residual nonnegative mass on the origin. Its retained mass $`\rho`$ is at least $`1-D^{-1/8}`$. The two absolute masses off the origin are $`19\rho/9`$ and $`10\rho/9`$, respectively, and $`J(f)=10\rho/9\gt1`$. All tests are passed for every column. [BALANCE](../sf-balance/orders.md) at `22c7ba44392c98c4e143d6642b008a3209c584f4` treats the prefix comparisons. Here one needs EXTRACT's bounds on the full physical layers for the enlarged array, including the factors of the proposed approximation.

On the columns of size $`\ell`$ alone, pairing with $W$ is nonnegative by the tests. Pairing with $`T^*`$ is at most $`-10\rho/9`$ by (7), since the discarded origin contributes nonnegatively. But the difference of the two pairings is at most

```math
              \frac{103}{300}\frac{29\rho}{9}
                \lt \frac{10\rho}{9} .
```

This proves the contradiction. Only upper error on single hits and lower error on disjointness were used.

**Finite averages.** Matrices of nonnegative rank at most a fixed integer form a closed set. In a converging sequence normalize each nonzero left factor to sum to one. Its right factor is bounded entrywise by the corresponding column sums. Pad with zero terms and take a convergent subsequence of all factors. Thus we can choose a finite convex combination of replies sufficiently near $`T^*`$ to retain the uniform rank bound and have maximum entrywise error below $1/100$. Since $`1/3+1/100=103/300`$, the dense restriction conclusion holds for that combination simultaneously on every stated row set. No rank estimate was passed through an average by convexity.

## 3. What a fresh presentation must pay

Take the resulting mean points $`\widehat y_B(A)`$. After choosing the average and the row restriction, allow a fresh positive lift of $R$ with $`b'`$ physical inequalities. Choose any optimal support multipliers $`u_i(A)`$ and any preimage of each mean point. Write its slacks as $`s_{iB}(A)`$. These preimages need not be related to those of the constituent replies. Suppose the nonnegative table of all these slacks, with rows $A$ and columns $`(i,B)`$, has nonnegative rank $t$. Then

```math
 \widehat T_B(A)=\sum_i u_i(A)s_{iB}(A)
       =\sum_{i,j} u_i(A)v_j(A)z_{ijB},
 \qquad s_{iB}(A)=\sum_{j=1}^t v_j(A)z_{ijB}.                          \qquad (8)
```

Here all factors are nonnegative by LP duality and the definition of $t$. Hence **every** such choice has $`b't\gt K D^{9/2}`$ on the full uniform test. For the capped laws, $`b't\gt K D^3`$ even on the indicated restrictions and even if different feasible points reproduce just the promised positive slacks to error $1/3$. The latter conclusion uses (8) on the approximating table. Only positions appearing in the support multipliers need to be retained in (8).

In particular suppose a polyhedron with $d$ inequalities supplies one point per input row and an affine map per column into the fresh lift. Each map must be feasible on that polyhedron and give the required preimages at the supplied points. The polyhedron, inputs and maps can all be chosen after the average. Each physical slack pulled back by a map is nonnegative on the source, hence by Farkas a nonnegative combination of its slacks and one, allowing free equations. Therefore $`t\le d+1`$. For two lists of $`d_1,d_2`$ slacks, representations by nonnegative sums of products with one factor from each list, including constants, instead give $`t\le(d_1+1)(d_2+1)`$. No assertion that arbitrary bilinear forms admit such representations is needed.

For a hypothetical $`a+b=o(D^{3/2})`$, take the two original lists and the constant one in $U$. [Padding](refinement.md#4-what-this-rules-out) changes the bound to $`a+2b+1`$. If the full geometry supplied a successful selection for which every finite average admitted $`b',d=O(a+2b+1)`$, it would give $`b'(d+1)=o(D^3)`$, impossible even with the dense restriction and error above. With two lists of the same order the uniform test rules out the composed cost $`b'(d_1+1)(d_2+1)=o(D^{9/2})`$. This comparison permits unrelated lift designs for different averages. All rank thresholds concern **one panel**. Reusing an inequality across panels incurs no further charge.

## 4. Why the charge stops here

* The selection hypothesis concerns **every** challenge at the stated gains. A theorem about one specially chosen optimum alone would not supply it. Conversely the direct impossibility of reversal of an unsubdivided price does apply to each optimum with positive gain.
* Even at the level of (6), take a maximizing point of $Q$ at each input and translate every column by that point on its row. The table is exactly $H$ and the left side of (6) vanishes for every challenge. The untranslated negative points have preimages in the given negative lift. The same proof starting at (7) forces (8)'s cost for the translated preimages. This comparison concerns the scalar condition alone. The ability to lift each point separately says nothing about the cost of the simultaneous affine maps. Also, low rank of each reply individually would give no uniform bound on the rank of convex averages. Even the average of the diagonal matrix units has full rank.
* [RED, Sections 1 and 4–6](../sf-red/localization.md) at `e56f70aaa9361bd97f44c40083a4b5fa7a625ded` gives a sharper test in actual presentations. With the point start, at most $400D$ coordinates can be active on the two sides combined, with at most $288D$ for the price differences, despite the expense elsewhere. Apply (8) to the preceding $H$ example in that presentation, deleting inactive coordinates. The nonnegative rank of the table of **preimage slacks** on the active positive coordinates alone then exceeds $`(K/400) D^{7/2}`$ for large sizes, while the number of such coordinates remains at most $400D$. No bound here converts that variation into extra physical inequalities. A full replacement gets its own readings and new challenges. The estimate applies afresh and makes no claim about the active set of the replacement.
* [SYNTH, (10)–(14)](../sf-synth/small-sets.md) at `fbc6f18fc2a3dd9f57fb6b88c322f3b53d7e3224` protects sets of at most $`\lfloor D^{1/8}\rfloor`$ selector rows under a paid redesign. The laws here use at least $N/D$ rows. Finite separation combines **challenges**, without thinning their input laws. No step needs a common price ray or sparse failure across designs.

The missing implication for a cubic bound is that full, all-price subcubic lifts would enforce the simultaneous cost bound for the replies, or otherwise have to pay for its failure. The [restricted support control](refinement.md#4-what-this-rules-out) refutes a deduction of reversal by the recorded products from small panel width, even allowing fresh negative optimization. Neither that control nor the cost of representing an averaged answer resolves the unrestricted question.

## 5. Comparison and checks

[The shared-domain calculation R2](../../../../../../SECOND-LOOK.md#2-ask-a-control-theorists-question-about-the-two-lifts) at `7640c81f7cd1f9186b8feccc37c0f4814f85907b` uses affine maps covering the whole addition for all vertices. [DUAL](../sf-dual/defect.md) at `acf620323f55b72e0a7ed621503951e82cf54574` measures nonlinear variation for individual probes. Here the inputs to the fresh representation can be chosen for one average of adaptive price replies and only their stated entries are tested. [Sadraddini and Tedrake, v1, Theorems 1–2](https://arxiv.org/pdf/1903.05214v1#page=4) compare sufficient affine containment conditions with necessity under an extra range hypothesis. We use only elementary LP duality, compactness and separation in addition to the two stated rank inputs. The containment paper supplies no necessity premise here.

In addition to the [first search](refinement.md#5-comparison-and-verification), I compared the program, semantic paper search and academic graph under affine recourse, slack rank and polytope containment. I checked the preprint statement and the reference and citation indexes for `arxiv:1903.05214` and `doi:10.1109/CDC40024.2019.9029363`. Local coverage used S2AG CS v2 of 10 November 2026, arXiv 316 through 29 December 2026 and July 2026 Crossref links with selected updates. Outgoing links were missing. The published edition, later coverage and priority remain unresolved.

[Replies.lean](Replies.lean) checks the scalar identity and inequality for (6), the weighted pairing used for separation, the signed error calculation and the product factorization (8). All four printed axiom sets contain only `propext`, `Classical.choice` and `Quot.sound`. Compactness, separation itself, the rank deductions and the geometric premises are hand arguments. The dense part relies on EXTRACT's stated author inputs. No independent verdict on these new implications.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-transport
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Replies.lean")
node graph/github_math.cjs "$d/decision.md" "$d/refinement.md"
```
