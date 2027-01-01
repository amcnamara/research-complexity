# Different mixtures spend different inequalities

**SPLIT · author result for [faces](../../../../../../OBLIGATIONS.md).** In the [direct model](../../../../MODEL.md) at `8260d9f6d8e0fdb95caf9871c93a1034d85aece1`, the positive width alone satisfies

```math
 b\ \ge\ H=t\log_2(m!)=\Omega(D\log D),\qquad
 m=t=\lfloor r/2\rfloor,\quad r=\lfloor n/12\rfloor.                 \qquad (1)
```

This proves a floor for $B$ directly. The full-price floor does not imply (1). For $`b\le 2^{\delta n}`$ with sufficiently small absolute $`\delta\gt0`$, there are $`2^{\Omega(n)}`$ mixtures with **pairwise disjoint negative winning faces**. Between every two of them, each uses at least

```math
                     \Omega\left(\frac{H}{\log_2(2b/H)}\right)          \qquad (2)
```

positive factors absent from the other's multiplier. On either side of each comparison those factors have independent coordinate functionals on one common space of column differences. For $`b=O(D\log D)`$ even their rank on the hidden part is $`\Omega(D\log D)`$. Choose **any** full system of multipliers before selecting the mixtures. No continuity, sparsity, common kernel correction or low branchwidth is assumed. The two sets in a comparison are disjoint. Summing (2) over comparisons would be unjustified.

## Prices, losses and transfers

Take $`k=3r`$, with $n$ sufficiently large. In the notation of the model, substitution into each pure price gives the following loss, where $`j=|A\cap V|`$ and $`g(j)=(j-1)(j-2)/2`$.

```math
 -u_A(p(x))=t_{\rm bit}(1-s)+(s-t_{\rm bit})j+\binom j2
             =g(s+1-t_{\rm bit}+j).
```

For the four settings $`(s,t_{\rm bit})=(0,0),(0,1),(1,0),(1,1)`$ this gives respectively $`\binom j2,g(j),j+\binom j2,\binom j2`$. All are nonnegative, and the all-zero word always wins. Hence all mixtures have support zero. Only the second setting is needed for (1) and (2). To extend from that setting and the all-zero word, reuse the latter's columns at the same negative vertex to pay the offset, and use the $`k+\binom k2`$ single and pair inclusion probabilities with membership columns for the remaining terms. Unused bits just duplicate columns.

A lift of $`C_n+Q`$ supplies fixed inequality slacks at any one preimage per sum. The objective on its polyhedron has a finite attained maximum, since the image is the indicated nonempty polytope. Finite-dimensional linear programming duality gives nonnegative multipliers for each mixture with the exact support constant, and equation terms vanish on all columns. This works with unbounded fibers, ties, repeated sums and arbitrary redesign. Thus $`B(n)\le V(C_n)`$, charging the same $`\mathrm{xc}(Q)`$. Keeping all words and all vertices includes every losing column. At a point of $Q$ use any fixed convex decomposition into vertices. The mixture row is the average of pure rows minus the common difference of the average negative support and the mixed support. This difference equals the minimum entry of the average by the zero word. When positive, dividing the difference of averaged and actual multipliers by it gives exactly the signed correction in (3) of the model. The proofs below allow the entire affine solution set subject to nonnegativity of the final multipliers.

For the [fixed extensions](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-paired-stars.md#padded-prices) at `19ff3ae9718fda1dc943a945b74c47ec05f5613e`, the only mask-dependent terms are the two indicated literal products and the subset pair products. The common exposing multiple introduces no further mask dependence. Both ambient reading maps into lists indexed by masks have image the degree-at-most-two functions on the slice. In the direct case read the constant, singles and pairs on unit coordinates. In the old case differences from the all-zero second-part display give the direct readings on every word, and words of weight one and two span the direct moment space on these bits. Taking a linear section of the common image therefore transports the negative polytope in either direction with no increase in lift cost. Readings and deficits agree at every mixture and every mapped point, including image vertices. Select a preimage with fixed interpolation weights if needed. The [two-part display](../../../../../cost-of-convolution/runs/convolution-dec31/tickets/cv-target-rows/rows.md#a-single-face-with-two-families-of-tests) at `ff430f959d0ae12418dff0878c044d5e1e95c549` has mask-independent first-part losses at this order. One extra factor pays them while the zero word supplies the deficits. Thus $`B\le\widetilde B\le B+1`$. This neither fixes a particular $Q$ under transport nor compares simultaneous order arrays.

## Orders using only allowed masks

Work more generally with a finite nonempty negative list $Z$, nonnegative deficits $`T_\lambda(z)`$ attaining minimum zero at each mixture, and fixed nonnegative factors for $`G_\lambda(V)+T_\lambda(z)`$. For the disjoint-optimizer step require affine differences between deficit columns. Physical vertices of $Q$ satisfy this. No bound on their number or negative lift cost enters.

Reserve $m$ disjoint pairs of labels, $t$ selectors, one pin, $`d=\lfloor r/2\rfloor-1`$ additional labels and $r$ fillers. These fit in $`3r`$. Every mask below is padded to size $r$ with distinct fillers. The tested words keep all fillers zero. For each array $`\pi`$ of $t$ permutations, use the following mixture $`P_\pi`$ of $`\binom m2`$ masks with equal positive weights.

* In a tested word $`w(a,x)`$ turn on selector $a$ alone among selectors, set the pin to one, the additional labels to zero and pair $i$ to $`(x_i,1-x_i)`$.
* For $`i\lt j`$ take the first label of pair $i$, the second of pair $j$, and **all** selectors $a$ for which $i$ comes after $j$ in order $`\pi_a`$. The size before padding is at most $`t+2\le r`$.

The hit count is $`x_i+1-x_j+1_{\{\pi_a(i)\gt\pi_a(j)\}}`$, writing permutations as positions. A missing predecessor makes it zero or three, contributing one. Every other comparison contributes zero. The losses are the counts of missing predecessors divided by $`\binom m2`$. Exactly the prefixes win, including the empty prefix for every selector. A differing order swaps the precedence of some pair, so some prefix wins at one array and loses at the other, in **each** direction. This implements the prefix test of the [four-bound review](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` using the smaller permitted cone.

For each array take its positive multiplier support. The zero entries are exactly the columns vanishing on that support. Projecting the zero entries onto the word list gives exactly the winning words because some $z$ attains zero and every deficit is nonnegative. Thus $`2^b\ge N=(m!)^t`$. In particular the argument does not follow from counting only pure masks.

## Making the negative winners incompatible

For $`S\subseteq[d]`$ use an extra mask consisting of the pin and labels in $S$, padded as above. All prefix test words, even nonprefix payloads, hit once. On separate words use the second label of every pair, no pin or selector, and arbitrary additional labels $Y$. Every order mask then hits once, and the extra mask has loss $`g(|S\cap Y|)`$.

Consider just the simplex on the extra masks. Outside finitely many proper tie hyperplanes in its relative interior, the entire minimizing list is locally constant. Any two such lists are equal or disjoint, since tied columns there have identical affine differences from a reference throughout this simplex. Every pure mask is in the closure of a region of this kind, by finiteness and density. Choose one representative per list. Every pure mask therefore has at least one winning representative, since the minimizing inequalities between columns are closed.

A representative wins at at most $`\sum_{j=0}^{\lfloor\log_{3/2}b\rfloor}\binom dj`$ pure masks. Indeed if their subsets shatter $l$ positions, keep one mask per trace there and all $Y$ confined there, at that representative. The $b$ supports of rank-one terms cover the $`3^l`$ disjoint entries avoiding singleton hits. Each covers at most $`2^l`$ by the [checked rectangle induction](../../../../../cost-of-convolution/runs/convolution-dec31/tickets/cv-check-target/review.md) at `495474b10c2286363154359abe58c33057adac47`. Thus $`l\le\log_{3/2} b`$. The subset count follows by splitting at the last position. The union of the traces has shattering dimension at most $l$, their intersection at most $`l-1`$, giving the binomial recurrence from one trace on zero positions. This is the same counting input as the [price-mixture comparison](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-price-mixtures.md) at `5cb26f97436ee5a16be9c8e44627db583e8f5ff2`.

Take $`\delta`$ small enough that $`\log_{3/2}b\le d/16`$ and $`b+1\le 2^{d/4}`$. The sum is at most $`16^{d/16}(1+1/16)^d\le2^{d/2}`$. Choose $`M=\lfloor2^{d/2}\rfloor`$ generic extra mixtures $`\mu_g`$ with disjoint lists. Form

```math
                   \lambda_{g,\pi}=(1-\epsilon)\mu_g+\epsilon P_\pi .
```

For one sufficiently small $`\epsilon\gt0`$ the strict gaps exclude all outsiders for all $`g,\pi`$ simultaneously. This uses only finitely many affine differences. Minimizers may change within each list. For physical $Q$ disjoint lists imply disjoint faces because a nonempty intersection of exposed faces contains a common vertex. Order losses are rescaled by $`\epsilon`$ on the prefix test words.

## Charging actual indices

For each order word and every $z$ take the difference of its factor column and the column for the same selector with empty payload at that $z$. Let $L$ span all these differences in $`\mathbb R^b`$. Let $K$ consist of vectors in $L$ read as zero by all mixtures. On $L$ the readings as functions of the mixture are spanned by the pure price evaluations of moment differences, so $`\dim L-\dim K\le D`$. This includes the usual hidden target dependencies, with the negative losses canceled by taking differences at fixed $z$.

For each tested mixture let $I$ be **its actual positive support**, and choose a basis $A$ of the coordinate functionals on $L$ indexed by $I$, retaining their original indices. For each array use any one winning $z$ at its mixture. Let $J$ be the union of supports of the differences for that array's prefixes at that $z$. Then $`I\cap J=\varnothing`$ since both columns in each difference are tight. For any two different arrays (in any groups) the first basis meets the second $J$. Some second prefix loses at the first, and the reading of its difference is strictly positive even though its $z$ may now lose too. Hence the first support sees that difference and some basis element sees it. In particular **the span on $L$ of the active functionals distinguishes all arrays within each group**.

Write $`R_b(h)=\sum_{i=0}^h\binom bi`$. In each group keep a most frequent active rank, giving at least $`N/(b+1)`$ arrays. Keep at least $`M/(b+1)`$ groups with the same resulting rank. For a fixed basis $A$ in one, at most $`R_b(h)^2`$ of the retained arrays in any other have $`|A\setminus I'|\le h`$. Indeed specify the at most $h$ indices of $A$ lost and complete the remaining independent subset to a basis of the primed active span with at most $h$ new indices. Equal ranks are essential. The span determines the array in that group.

Choose an array independently and uniformly in each retained group. A union bound over ordered pairs gives pairwise success if

```math
                   M^2(b+1)R_b(h)^2\lt N .                          \qquad (3)
```

For example take $`h=\lfloor H/(64\log_2(2b/H))\rfloor`$. For $`x=\log_2(2b/H)\ge1`$, monotonicity of $`u\log_2(\mathrm e b/u)`$ for $`0\lt u\le b`$ and the binomial estimate give $`\log_2 R_b(h)\le H\log_2(32\mathrm e x 2^x)/(64x)\le H/4`$ (trivial at zero). The other logs cost only $`O(n)`$. Thus (3) holds. Each pair has more than $h$ indices of $`A\setminus I'`$ and more than $h$ of $`A'\setminus I`$, two disjoint subsets of the paid coordinates. Each index is used with positive coefficient, varies on actual columns and so makes a positive payment somewhere. Each subset loses at most $D$ in rank when restricted to $K$. This proves (2). It never counts an index twice in one comparison.

## A second test with the opposite winning columns

For any one group, including the original unperturbed order mixtures, there are two arrays with **both** $`|A\cap J'|\gt h`$ and $`|A'\cap J|\gt h`$ whenever $`R_b(h)^2\lt N`$. In this version each charged row pays on some actual column winning at the other mixture, since a nonzero difference has a positive endpoint. These two sets are disjoint too. This version alone need not separate the two negative winning faces.

To prove it, index a square matrix by arrays and enter

```math
                M_{\pi\rho}=
      \sum_{\substack{E\subseteq A_\pi\cap J_\rho\\ |E|\le h}}(-1)^{|E|}.
```

Its rank is at most $`R_b(h)`$ by factoring through the sets $E$. Its diagonal is one. If no such pair exists, one entry in each transposed off-diagonal pair vanishes by inclusion-exclusion on a nonempty set of size at most $h$. The entrywise product with the transpose is then identity, of rank at most $`R_b(h)^2`$ by expanding the two rank decompositions. Contradiction. The argument uses the classical fooling-set rank bound and makes no priority claim.

## Coverage

[Charges.lean](Charges.lean) checks the pair test on bits, the squared-rank step, the truncated alternating sum and the resulting opposite intersections. The rank calculation adapts the independence test in [Width.lean](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/exceptional-width/Width.lean) at `1d14a55b9d9713a1f550cc3fdc8178675e3fda6a`. At Lean 4.19.0 with trust zero the bit test used no axioms and the other three only `propext`, `Classical.choice` and `Quot.sound`. [Finite checks](checks.py) covered 5,460 direct losses, 27,488 order evaluations, 916 different patterns across four fixtures, 340 extra-mask evaluations and 3,327 basis replacement codes on coordinate examples. The geometry, general order encoding, group selection and asymptotics are hand proofs. Independent review and priority remain open.

```sh
T=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-split
python3 -B "$T/checks.py"
node graph/github_math.cjs "$T/orders.md"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$T/Charges.lean"
)
```
