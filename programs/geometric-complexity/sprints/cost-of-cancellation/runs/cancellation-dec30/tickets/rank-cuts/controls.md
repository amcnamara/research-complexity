# Three ranks on cheap intervals

[Directional rank](proof.md) · [Overlapping readings](sketches.md) · TENSOR · author controls

A large span of aligned faces, a large ordinary matrix rank of sampled values, and a large rank of directional functions give different information. Here are tests with all substitutions made first. The examples are segments and sums of segments, hence affine images of boxes.

## 1. Simultaneous alignment can be free for two readings

Use the notation of [the reviewed alignment](https://github.com/amcnamara/research-complexity/blob/a208d6b6ea7b374b8d36865b1b12ebb089c6746e/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-span/review.md). Write $U$ for the aggregate coordinate and $D$ for that display dimension. Under its hypotheses on the aggregate, widths, and positive lift, the review gives

```math
 W=\sum_{u\in\mathcal N}(L_P(u)\cap L_Q(u)),\qquad
 \dim W\ge\binom h2+h(m-1),
```

where $`L_P(u)`$ spans differences in the entire exposed face, $h=s-2(q-1)$, and $`\mathcal N`$ uses all integer scores of infinity norm at most ten with $`u_U=4`$. Each intersection is at a common score. This result constrains a summand in a pair, while our gate bound concerns the scalar function.

Take [the earlier interval addition](https://github.com/amcnamara/research-complexity/blob/916648f8b8f3453f86e3ccb472c5aa48aba4cde7/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-ports/span.md#a-linear-size-adverse-addition) with support

```math
 T(w)=\sum_{i\ne U}\sum_{c=-10}^{10}[4w_i-cw_U]_+ .
```

For each $`u\in\mathcal N`$ the $D-1$ segments with $`c=u_i`$ tie and span $`u^\perp`$ by their nonaggregate coordinates. All exposed differences lie in that hyperplane. Adding this box image to both summands thus saturates every tested intersection to $`L_P(u)`$. This costs $21(D-1)$ maxima in parallel, or $42(D-1)$ inequalities for the extra box with free equations and sparse indexed length $`O(D\log(2D))`$. It supplies no upper bound for the original positive lift.

* **Overlapping readings.** Split the nonaggregate coordinates as evenly as possible and include $U$ in both readings. Their ranks are at most $`1+\lceil(D-1)/2\rceil`$. The entire function $T$ is now a sum of two free features. It needs zero joint comparisons in the model of (7) despite simultaneous saturation.
* **Shared substitution.** For any two linear scores $p,q$, route the same signal $T$ to both inputs of $`\max(T+p,T+q)`$ and also to the subtraction at the output. The scalar is $`\max(p,q)`$, preserving ties on every real input. A direction with $p=q$ keeps both choices even where many segments tie. If $p-q$ involves every coordinate, every nontrivial coordinate cut still needs one joint comparison, by the four-corner test below. The many interval gates all disappear upon redesign. Taking $p,q$ as the two objectives of a two-by-two perfect matching gives the same cancellation on its four raw coordinates.

## 2. The interval cost at a disjoint coordinate cut

On the side opposite $U$ let $a$ comprise $r$ coordinates. For the function $T$ itself the joint cost is between $r$ and $20r$ maxima, **even with free arbitrary separate features**, allowing any fixed finite absolute output error on all real prices. Only the nonzero $c$ on those $r$ coordinates require joints in the displayed formula. With smaller side size $k$, minimizing over disjoint coordinate cuts therefore gives order $k$.

Here is the lower bound. Take $`a_i`$ near $1+i/(100r)$, for $`1\le i\le r`$. On the other side set all nonaggregate prices to zero and vary $`w_U`$ through $r+1$ positive values, interleaving the $r$ strictly ordered thresholds $`4a_i`$ and just bracketing them. Fix these values, then take a small open box about the center of $a$ so all comparisons with them stay strict. All thresholds $`4a_i/c`$ for $`c\ge2`$ are below the tested interval and negative $c$ remains active. Successive output differences are affine there with respective gradients $`-4\mathbf e_i`$. Thus the vector of $r$ differences fills an open box.

Flatten any competing graph to increments

```math
 z_g=\left[f_g(a)+h_g(b)+\sum_{j\lt g}\lambda_{gj}z_j\right]_+ ,
 \qquad F=f_0(a)+h_0(b)+\sum_g\mu_g z_g ,
```

where $b$ denotes the other prices. This uses one increment per binary maximum and collects all shared paths by linearity. At the $r+1$ fixed other prices, resolve each gate by a binary winner with either choice at ties. For each joint record tuple the vector of successive output differences lies in an affine subspace of dimension at most $G$. Indeed $`f_0(a)`$ cancels and only the $G$ common numbers $`f_g(a)`$ remain. There are at most $`2^{(r+1)G}`$ such subspaces.

With error $E$, scale all test prices by $`\lambda\gt0`$ and divide outputs by $`\lambda`$. The target difference box stays fixed by homogeneity. The subspaces may change with $`\lambda`$ but the number is bounded and their $`2E/\lambda`$ neighborhoods in the maximum norm must cover the box. If $`G\lt r`$, each subspace lies in a hyperplane. Normalize its normal to maximum absolute coordinate one. Along that coordinate every section of the neighborhood has length at most $`4rE/\lambda`$. Integrating over the other box coordinates contradicts coverage as $`\lambda`$ grows. No feature regularity or price precision assumption enters.

This illustrates another cost witness, the rank of a simultaneous **affine variation**. It is at most the number of varied input coordinates. Its linear bound for the intervals is compatible with the much smaller logarithm of (2). For these disjoint cuts varying $a$, each derivative column for $T$ lies in the span of $`z_i,[z_i]_+`$ for $`1\le i\le r`$, including ties.

## 3. One maximum with exponential ordinary rank at every cut

For each $`m\ge2`$ there is **one** segment in $N=13m$ coordinates such that the following holds for every nontrivial coordinate split, with $k$ coordinates on the smaller side. Form the matrix of scalar answers for every binary price vector, arranging the two sides as rows and columns. Even after arbitrary entrywise errors of size at most one, its real rank is at least

```math
                        2^{k/1296}-1 .                                      \qquad (9)
```

The exact graph has one binary maximum, depth one, one linear input form with $N$ terms, and a zero slot. This defeats even a logarithmic charge from the ordinary sampled rank after optimizing the balanced cut. Nonnegative rank of the exact matrix is at least its real rank. The claim is about **values**, not the rank of signs or an approximate relative error.

### A fixed family of small sets

Use $d=12$ permutations of $m$ vertices so that every subset $S$ of size $`1\le s\le m/2`$ has at least $s/2$ vertices with some image outside $S$. For independent uniform permutations, failure requires a subset of $`\lceil s/2\rceil`$ vertices of $S$ mapped inside by all permutations. The chance for fixed subsets is at most $`(s/m)^{ds/2}`$ by sampling without replacement. The union bound over both subsets and sizes is at most

```math
 \sum_{s=1}^{\lfloor m/2\rfloor}
   \left[2e(s/m)^{d/2-1}\right]^s
 \le\sum_{s\ge1}(2e/32)^s\lt1 .
```

Fix such permutations once. This is nonuniform existence. Use one coordinate per vertex and one additional coordinate per directed edge occurrence, including repeats and loops. Each occurrence gives a set consisting of its own coordinate and its distinct endpoints. Call it split if it meets both sides.

For any cut, let $q$ be the number of split sets and $s$ the lesser count of vertex coordinates on a side. Then $`q\ge s/2`$ by expansion, also for $s=0$. The side with $s$ vertices has at most $(1+d)s+q$ coordinates since each unsplit occurrence there has its tail there. Thus $`k\le(2d+3)q`$. Each vertex meets at most $2d$ occurrences. Greedily selecting a split set removes at most $4d$ split sets meeting it, including itself. This yields $`j\ge k/1296`$ disjoint split sets.

### Numerical rank and all ties

Number vertices from zero. Put weight $`2^v`$ on vertex $v$ and minus the sum of its distinct endpoint weights on each occurrence. The segment runs from zero to this weight vector multiplied by $`K=8\cdot2^m`$. Its signed entries use $O(m)$ bits each. An ordinary lift takes two interval inequalities plus equations, with $`O(m^2)`$ bits for the indexed coefficients. No algorithmic problem beyond evaluating one linear form and a maximum is used.

For the selected sets, give all coordinates in each set on the first side a common binary value, independently per set. Do likewise on the second side. Fix all other coordinates to zero. In each set the unscaled weights sum to zero. The partial sum on the first side is a nonzero signed sum of **distinct** powers of two whose signs within that set agree. Different selected sets use disjoint powers. Thus the $`M=2^j`$ first-side subset sums are distinct integers by dominance of the largest differing power. Order these as $`s_1\lt\cdots\lt s_M`$ and use the corresponding order on the other side, whose sums are their negatives.

The submatrix is $`K[s_i-s_l]_+`$. Its diagonal consists of genuine ties, off-diagonal comparisons are strict. Keep rows $`2,\ldots,M`$ and columns $`1,\ldots,M-1`$. This square matrix equals

```math
                 K L\,\mathrm{diag}(s_{i+1}-s_i) L
```

with $L$ unit lower triangular filled with ones below the diagonal. Its inverse factor $`L^{-1}`$ takes first differences. Multiplying a perturbed matrix on both sides by $`L^{-1}`$ increases entrywise error to at most four. The resulting diagonal signal is at least $K$ and $`4(M-1)\lt K`$ since $`j\le m`$. Strict diagonal dominance gives full rank, proving (9).

A single mixed maximum really is necessary. With zero joint gates an additive answer has zero alternating sum on any rectangle. On two corresponding distinct sums the exact diagonal vanishes and the off-diagonal sum is at least $K$, still incompatible with unit errors. More generally this four-corner test applies to $`\max(p,q)`$ for linear $p,q$ when $p-q$ is nonconstant on each side, by setting the two contributions to opposite large values or zero. On the segment the columns (2) instead lie in the span of one linear form and its positive part. Under an unrestricted change of linear coordinates the segment's entire reading can even be placed on one side.

**First missing implication.** A proof pricing ordinary flattening rank must force a representation whose charged gate has controlled rank growth **after** the same substitution. An additive split takes one maximum to a triangular matrix of exponential rank here. A proof using (2) must instead limit the number of cuts served by a physical gate. An unpriced change of the interface to the full answer would also escape the test. No claim about general polynomial-time solvers or arbitrary lift pairs follows.

## Replay

Run `python3 -B controls.py` in this directory. [The script](controls.py) tests all 441 central price pairs on a three-coordinate display (21 outer ties), the affine increments up to twelve opposite coordinates, and the small-set guarantee on twelve cyclic permutations for each of three small orders. It checks 597 cut trials with triangular samples up to size 64, including unit sign errors and both first differences on the retained square minor. These are finite checks of the hand proofs. [Comparisons](comparison.md) credit the earlier endpoint weights and expansion arguments.
