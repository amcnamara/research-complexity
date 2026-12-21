# Independent check of spectral pair addresses for the signed quartic

CHECK · `j20-check-quartic-spectral-pairs` · 21 December 2026 UTC · start `bf554e889`. **Confirmed** [DEPEND (1)](j20-depend-quartic-spectral-pairs.md) at signed `69a0d5500`. Removing the added comparison and controls restores the draft SHA256 `c63eb43d388442a3b575b99948c400ebed0d29363ee60cdb9af71174d7df5dc7`. I knew the board synopsis and [product check](j20-check-quartic-address.md) `d66efe4c2`. Before opening I challenged overlapping trims and rare residuals under exponential weighting. I give an incidence count and a shifted Gaussian rotation proof.

With the full iid standard normal disorder on unordered distinct quadruples given at design time, the visible log score is $`n^{-1/8} n^{-3/2}\sum_e G_e x_e`$ with $`x_e=\prod_{i\in e}x_i`$ on signs. Whole-word TV at most $`1/8`$ holds with high probability for some list costing

```math
O(ns^2)=O(n^{15/16-\eta})\quad\text{bits},\qquad s=n^{-1/(8(4-\delta))},\quad\delta=20^{-20},\quad\eta=\frac{\delta}{16(4-\delta)}.
```

Only a fixed-length private index is sent. The decoder draws from the named field-plus-pair law with independent coins. Design, storage, precision and sampling are free. The symmetric interaction in $`x^\top Jx/2`$ admits a diagonal shift into $`[0,I/2]`$ in semidefinite order. The [absolute row theorem](j20-depend-quartic-weak-pairs.md) `7d22d4c5f` has identical disorder, tolerance, free operations and arbitrary fields. Its zero-diagonal absolute row cap $`1/4`$ implies the spectral condition by adding $`I/4`$. Taking its lower bound as a premise gives a strict power saving in bits. The saving is extremely small.

## An incidence tree detects the exceptional terms

Use parent notation (2)–(6). Ordered entries are essential. Wick exponentials for each copy multiply into the joint Wick exponential times the exponential of all cross inner products. Differentiating labeled slots permits repeated coordinates and retains all multiplicities. First apply this identity to the auxiliary Gaussian with translation $`sx`$. The logarithm selects connected copy diagrams by partition inversion. Apply it again to disorder, now matching whole vertices from distinct copies slot by slot. To translate the remaining joint Wick product use a linear term in the generating exponent for each inserted mean. No independence between the tensor copies is assumed.

For $p$ matched pairs and $q$ insertions write $`m=p+q`$. One pair costs $`1/(24n^3)`$, and an insertion costs this times $`\beta=n^{-1/8}`$. Each creates four separate index positions. Each position has two incidences including external ends. Keep individual positions connected only along the original edges, and keep the live vertices intact. Components with no live vertex are free strands. A cycle sums to $n$ and an open free strand sums to $`\sum_i x_i^2=n`$. Thus $f$ free strands, $l$ of them open, give $`n^f`$ and leave $`L+4q-2l`$ ends from $L$ original ends. This uses the sign cube before any complex continuation in the word variable.

Build a bipartite multigraph. One side has the $m$ removed nodes, the other the $f$ free strands and $c$ components containing live vertices. Join each removed node to the piece containing each of its four positions, counting parallel edges. This graph is connected since restoring each node reconnects the original connected quotient. Its edge excess over a spanning tree is

```math
h=4m+1-(m+f+c)\ge0.
```

This also handles zero removals and the no-live case. With $j$ live vertices and $e$ live edges after suppressing paths, let $`d=e-j+c`$. In a second moment at fixed word, joint Wick ordering in centered disorder forces a matching to the second diagram. Each of at most $`j!`$ matchings leaves at most $`4j-e`$ indices since every second-copy index is pinned. A loop equates two different slots even at the same vertex. Including the pair and insertion factors, the exponent of $n$ in the bound is

```math
2(f-3m)+c-d=2-c-d-2h .
```

With live vertices this can be positive only if $`c=1`$ and $`d=h=0`$. Without live vertices the result is a scalar of size at most $`O(n)`$.

In that exceptional case delete the sole live piece from the incidence tree. Each branch has exactly one position on a strand touching live vertices. A single such strand can traverse several positions. Reassemble the original removed groups by joining branches that occur along the same such strand. This is exhaustive because every original edge between removed positions lies within either a free strand or one strand touching live vertices. Thus a group has one such strand, even when it contains several of its positions.

* An insertion has four new ends, at most one of which can be on that strand. This forces a free path and hence $`l\ge1`$.
* Suppose $`q=l=0`$. The group's entire boundary, including external ends, consists of at most two ends. A paired node spans two distinct input copies. Every copy touched uses at least one end, via a cut edge of that tree or both anchors for a whole copy. A neighboring removed vertex is in the same group. Consequently the group cuts exactly one edge of each of two copies, contains no anchor, and leaves no third exit. Within each tree the removed part for this group is a pendant subtree.

Choose the anchor path via a centroid and extend it into any exactly half-sized branch, as in (8). A pendant subtree missing both anchors avoids this path. It has strictly fewer than half the vertices. Different groups may trim the same copy but leave its anchor path and a connected core. Each group gives a distinct edge in the tree obtained by contracting these cores. On $r$ copies of size $k$ there are at most $`r-1`$ groups and hence $`j\ge rk-(r-1)(k-1)=k+r-1`$. This proves the strict ordering used by the cancellation.

### Adverse configurations

The [finite check](j20-check-quartic-spectral-pairs.py) includes 900 variations on three four-vertex stars. The middle star uses different leaves in two pairs. Exactly one case is leading with eight live vertices. Moving one pair onto leaves bearing anchors and keeping the anchor slots external produces a free path. On a four-vertex path with both anchors at one tip, pairing the other three vertices with their counterparts and matching all their spare slots leaves only two live vertices in two copies. Dropping the path rule really can reverse the ordering.

A second test uses four copies of a two-vertex tree, one anchor per vertex. Pair copies $A$ and $B$ completely, with one auxiliary edge between corresponding spare slots. Two other spare positions on their first vertices connect $A$ to $C$ and $B$ to $D$, leaving the respective opposite slots unpaired. The reduced $C$ and $D$ trees are separate, with $`m=2,f=5,c=2`$. Planting both vertices of $C$ frees seven additional indices, its internal edge and six external slots. Now $`m=4,f=12,c=1`$. $D$ is a leading tree. The open free paths make it affordable. A proof discarding the original disconnected term solely by its unshifted second moment would miss this event.

## Cancellation and exponential weighting

The positive-channel expansion is used only through order 20. On the complex disorder neighborhood of radius $`\sqrt n`$ about the real injective ball $`\mathcal B`$, scaled tensors have injective norm $`O(1/n)`$. Contracting a tree from its leaves returns vectors of norm $`O(\sqrt n)`$ and a scalar $`O(n)`$. Imaginary independent Gaussian displacements for Wick ordering preserve these estimates by fixed moments. In the finite log heat recursion each gradient costs $`O(n^{-1/2})`$ relative to the ball bound by directional Cauchy, each Laplacian costs a bounded factor, and polynomial degree stays fixed. Thus every log coefficient costs $`O(n)`$ also for complex disorder. For real inputs the differentiated cutoff heat integral has relative residual $`O(n|a|^{21})`$ plus exponentially small absolute boundary error, since the arguments in the cutoff annulus require a displacement of norm at least $`2\sqrt n`$ while the exponent there is $`o(n)`$. The starting integral is at least $`e^{-o(n)}`$. This justifies (4) without integrating an uncut exponential of a high-degree polynomial.

At stage $`k\le15`$ the exponent loss $`\delta_k=20^{k-1}\delta`$ allows $`|a|=O(s^{2-\delta_k})`$. Then $`n|a|^{21}=o(1)`$ since $`n=s^{-32+8\delta}`$. A connected term of order $`2\le r\le20`$ has multiplier bounded by $`C s^{L-r\delta_k}`$ with $`L\ge2r`$. First extract the leading trees at zero mean and translate only the remainder. For trees without free paths $`L=2j+2`$, so at $`j\ge16`$ even an $`O(n)`$ bound suffices. At smaller $j$ dividing by the new shift factor $`s^{2j}`$ is safe since $`j\gt k`$ and $`r\delta_k\le\delta_j`$.

For a newly leading tree in $`g'=g-\mu_x`$, selecting $t$ negative shifts adds $`4t`$ to the degree and $`\beta^t`$ to the coefficient. After factoring out that power the inserted tensor has injective norm $`O(1/n)`$ on the complex word ball. The power of $s$ exceeds the degree $`L+4q-2l+4t`$ by at least $`2l-r\delta_k-(q+t)\delta\gt0`$ since $`q+t\le300`$. The same estimate with $`q=t=0`$ treats original trees with a free path. All tree degrees are at least four. Thus the fixed-degree inverse heat result [checked earlier](j20-check-quartic-address.md) applies with field norm $`O(s\sqrt n)`$. Separate auxiliary integrals multiply and their logarithms add. No mixed cumulant between different stages is required.

For fixed sign word let $`Y(g)=D_g(x)/s`$ use only the unextracted terms of the formal expansion. It is a polynomial of bounded degree in disorder, including after substituting $`g-\mu_x`$. The second moment count gives $`\mathbb E Y^2=O(1)`$ at $`g=\mu_x+g'`$ by the triangle inequality for a fixed finite sum. Crucially one can bound $Y$ on the complex neighborhood by subtracting the extracted terms from the complete finite cumulants. Every summand in this difference is bounded by $`O(n)`$ after division by $s$. The identity holds for complex disorder at fixed sign word. It requires no injective bound for individual graphs with cycles. A circle of radius $`\sqrt n`$ along any real unit direction now bounds the real Hessian operator norm by a constant on $`\mathcal B`$.

Here is a direct tail argument. Hermite expansion in centered $`g'`$ gives $`\mathbb E\|\nabla Y\|^2\le(\deg Y)\mathbb E Y^2`$ by orthogonality and the derivative formula. The closed subset of $`\mathcal B`$ with $`|Y|+\|\nabla Y\|\le C`$ therefore has planted probability at least half for large enough fixed $C$, using the net bound for $`\mathcal B`$. Write $d$ for distance to this subset. Rotate independent centered standard Gaussians $`U,V`$ along $`Z_\theta=\mu_x+U\cos\theta+V\sin\theta`$. For a smooth 1-Lipschitz approximation to $d$, Jensen applied to the derivative integral from zero to $`\pi/2`$ gives

```math
\mathbb E e^{t(d(Z_{\pi/2})-d(Z_0))}\le e^{\pi^2t^2/8}.
```

Indeed the velocity is standard Gaussian independent of the current position, and the directional coefficient has norm at most one. Mollify and pass by Fatou. The endpoints are independent with one at distance zero with probability at least half, giving $`\Pr(d\gt u)\le2 e^{-2u^2/\pi^2}`$. On the convex ball Taylor expansion from a nearest point gives $`|Y|\le C'(1+d^2)`$. Therefore the restricted expectation of $`|e^{sY}-1|`$ is $`O(s)`$ uniformly in the word, by integrating $`sC'(1+d^2)e^{sC'(1+d^2)}`$. This establishes the exponential step beyond (9).

## Normalization, price and scope

The ordered tensor has independent repeated-index score of bounded variance at each word, since only $`O(n^3)`$ entries repeat. Multiplying by its exponential at inverse temperature $`\beta`$ changes the normalized target by $`o_{\Pr}(1)`$ in TV by conditional first absolute moment. For the ordered planted weights the mean total is one. Their second moment tends to one since the overlap exponent is bounded by $`\beta^2 (x^\top y)^2/(24n)`$ for independent uniform words, whose normalized overlap has a uniform Gaussian tail. Completing the square gives exactly the shift (2). Thus integrating the restricted bound just proved under the unnormalized weights, applying Markov and dividing by their total gives vanishing absolute multiplier error in probability. The omitted uniform errors tend to zero, and renormalizing the multiplier costs vanishing TV.

At fixed auxiliary values each quadratic channel has operator norm $`O(|a|)`$ by testing its homogeneous quadratic on radius $`\sqrt n`$. Summing finitely many gives $`o(s)`$, so a scalar diagonal shift suffices. For a zero-diagonal representative, random fair splitting represents its quadratic form as four times the average cross form. Conditional on one side the coefficient vector has norm at most $`\sqrt n\|J\|_{\rm op}`$. Jensen, the sign moment bound and Cauchy–Schwarz with the field imply second moment at most $`B=\exp(Cns^2)`$ for the conditional density relative to uniform. Its unnormalized mean is at least one by centering. Drawing $`M\ge256B`$ independent tuples from the **joint auxiliary marginal** yields expected TV at most $`\sqrt{B/M}/2\le1/32`$ by integrated variance. Fixing such a list leaves ample margin for the earlier TV errors. The artificial disorder can also be fixed since joint success implies existence for the original disorder.

[Peccati–Taqqu, Corollary 7.1](https://arxiv.org/pdf/0811.1726#page=71) counts connected Gaussian diagrams with nonatomic control. The finite generating-function calculation here includes translated slots. [Tensorized stochastic localization, Theorem 3.1](https://arxiv.org/pdf/2412.12720#page=12) starts with a positive definite symmetric quartic tensor and retains a squared quadratic in the component log weight. [Eldan–Koehler–Zeitouni, Theorem 1](https://arxiv.org/pdf/2007.08200v2#page=4) controls within-component variance under the spectral hypothesis. Neither statement prices a finite index for this signed target. The point of the comparison is that controlling spectral width allows a shorter address than bounding the absolute row sums, even though both permit centered concentration.

The graph argument, analytic estimates and price are hand proofs. [Lean](j20-check-quartic-spectral-pairs.lean) checks the incidence arithmetic, forced equality, insertion count and promotion arithmetic with standard axioms at trust zero. I replayed the signed parent's Python and Lean controls. I used the earlier inverse heat proof and took the row lower bound as given. Reopen if a graph violates the single-strand argument or the inverse heat hypothesis fails for the corrected trees. Optimal spectral price, efficient construction and literature priority remain open here.

```sh
python3.13 -B metrics/information-dec20b/j20-check-quartic-spectral-pairs.py
file="$PWD/metrics/information-dec20b/j20-check-quartic-spectral-pairs.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
