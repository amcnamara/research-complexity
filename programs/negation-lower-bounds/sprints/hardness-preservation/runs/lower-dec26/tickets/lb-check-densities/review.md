# A common restriction for one Hall test

**Confirmed under the stated matching premise.** I checked [equation (14)](https://github.com/amcnamara/research-complexity/blob/a075c507bbb04c33ac311aee4ecfab34b13e9121/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-rectangles/channels.md) of `lb-global-rectangles` at `a075c507bbb04c33ac311aee4ecfab34b13e9121`. All 17 pinned digests matched the bytes obtained with `git show`. The assignment concerns one positive output on all $`r^2`$ independent bits of a square board. With $`r=2h-1`$, let $A$ be the accepted plants and $B$ the permutations whose complements are rejected. A plant has ones precisely on the product of two independent uniform sets of $h$ rows and $h$ columns. Write $a,b$ for their respective uniform densities. Fix $`0\lt\gamma\lt1`$ and assume exact perfect matching on every sufficiently large full $`l\times l`$ board requires strictly more than $`2^{\gamma l}`$ positive binary gates. Then eventually, uniformly over the circuits,

```math
S+2\le 2^{\gamma h/1000}
\quad\Longrightarrow\quad
\min(a,b)\le\theta,\qquad \theta=(\log_2 h)^{-1/24}.
```

Both models charge distinct binary AND and OR gates once, with free inputs, constants, wires and fan-out, arbitrary depth, sharing, nonuniformity and redesign. The proof uses the same circuit on both laws and on padded boards off the plant support. There is no verdict here on other outputs, entropy, rare-event bounds, edge growth, native transfers or budgets for negations.

**Prior exposure.** I returned from earlier CHECK work on matching, its dual, restrictions, Hall rectangles, native density and slack, and other questions listed in the freeze. I had seen the space-density discussion for repeated pins while checking a local path lemma. This is related exposure in the same session. I froze the challenge below from the statement before opening new evidence for this ticket. I used the disclosed revision throughout.

## The frozen obstruction

A direct gap argument only sees $`a+b-1`$. The single wire at cell $`(0,0)`$ has $`a=(h/r)^2`$ and $`b=1/r`$. For an arbitrary fixed plant containing this cell, condition a uniform permutation on meeting the plant in exactly one edge. There are $`h^2((h-1)!)^2`$ choices, by choosing the meeting edge and then two bijections. For a set $D$ of destination columns and plant columns $C$ this gives

```math
\Pr[\pi(0)\in D\mid\text{one meeting edge}]
=\frac{|D\cap C|}{h^2}+\frac{|D\setminus C|}{h}.
```

In particular the single-cell probability falls to $`1/h^2`$. Taking the conjunction of row-zero cells in $D$ realizes exactly this rejection event without any condition on the permutation. For $`1\le d=|D|\le h`$, it gives $`b=d/r`$ and $`a=(h/r)\binom{h}{d}/\binom{r}{d}\le(2/3)^{d+1}`$. Larger sets have zero plant acceptance. Raising $b$ to $`\theta`$ forces $`d\ge r\theta`$, and hence $`a=o(\theta)`$ in this family.

There is a real pitfall even with a free wire. Put that cell entirely outside a side-three core in a side-five board. Pad with ones off the core except for a missing outside bijection. Matching row zero to column zero makes the wire constantly zero, and crossing the two outside pairs makes it constantly one. Choosing pads separately creates a fictitious gap of one. With a common pad the gap is zero for either choice.

## An independent check of the sampling error

I used a dimension bound that bypasses the precise multiplicities in [the slice argument](https://github.com/amcnamara/research-complexity/blob/a075c507bbb04c33ac311aee4ecfab34b13e9121/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-rectangles/slices.md). It also bounds the obstruction for **arbitrary** events $A,B$.

On the $k$-sets of $n$ points, $`0\lt k\lt n`$, let $`K_t`$ average uniformly over sets meeting the input in $t$ points. Write $`\mu_t`$ for the probability of that overlap for independent uniform sets. The matrices commute. Their products are invariant under point permutations and hence depend only on overlap, so are symmetric. Use simultaneous orthogonal eigenspaces, each invariant under relabelling. The constants split off since the unconditional average is a linear combination of the matrices.

For a nonconstant joint space let $P$ be its projector and $d$ its dimension. Project the coordinate vectors of all sets containing some fixed $`k-1`$ points. These $`n-k+1`$ vectors have equal norms and common pairwise inner product. Their pairwise distances are positive. Otherwise all projected adjacent differences vanish by symmetry, hence so do all differences by connectivity, contrary to the space being nonzero and centered. The Gram matrix is positive definite on the coefficient hyperplane of sum zero. This gives $`d\ge n-k`$, and complementation gives $`d\ge k`$.

The matrices $`\sqrt{\mu_t}K_t`$ are orthonormal in Frobenius inner product by disjoint supports and uniform row counts. Apply Bessel to $P$ with eigenvalues $`\lambda_t`$ of the kernels on its image. Since $`\mathrm{tr}(PK_t)=d\lambda_t`$,

```math
\sum_t\mu_t\lambda_t^2\le 1/d,\qquad d\ge\max(k,n-k).
```

* For $`TF(\pi)=\mathbb E_I F(I,\pi I)`$, the adjoint conditions on $`\pi I=J`$. Two row samples and their images have the same overlap, with independent uniform positions given the first pair and that overlap. Thus $`T^*T=\sum_t\mu_t K_t\otimes K_t`$. Mixed constant and centered spaces have eigenvalue zero. Cauchy–Schwarz on the other centered products bounds the squared centered norms of both maps by $`1/\max(k,n-k)`$. This suffices everywhere (7) is used. The sharper parent denominator follows from its dimension formula for large $n$.
* For $`n=2k-1`$, two independent transversals of a common random singleton and pairing have overlap weights $`p_t=2^{1-k}\binom{k-1}{t-1}`$ by counting equal choices. They are uniform given overlap. The centered eigenvalues of $`\sum_t p_t K_t`$ have squares at most $`d^{-1}\sum_t p_t^2/\mu_t`$. The weighted sum before division by $d$ equals $`\binom{2k-1}{k}(k+1)/(2\cdot4^{k-1})=O(\sqrt k)`$ since the binomial ratio simplifies to $`t/k`$. Independent shores give the tensor square, so the variance of a paired average of any indicator is $`O(k^{-1/4})`$ as in (8).

For the frozen check choose uniform $`\pi,R`$ independently, then take $C$ to be the complement of $`\pi R`$ plus a uniform element of $`\pi R`$. This is the uniform law on pairs with one meeting edge, with uniform marginals. Apply $T$ at $`(n,k)=(r,h)`$ to the conditional average of the plant indicator over that last element. Its variance before applying $T$ is at most $`a(1-a)`$. Consequently under this law,

```math
|\Pr[A\cap B]-ab|\le\sqrt{a(1-a)b(1-b)/h}.
```

The relative error tends to zero for $`a,b\ge\theta`$. Compatible pairs alone still give no separator. The proof needs a whole free board and a common choice outside it.

## Getting enough accepted extensions

Suppose $`a,b\ge\theta`$. I checked the [quantitative replacement](https://github.com/amcnamara/research-complexity/blob/a075c507bbb04c33ac311aee4ecfab34b13e9121/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-rectangles/channels.md#full-support) directly. This version needs no Gaussian comparison. Independently partition each shore into one singleton and $`h-1`$ indexed pairs. Include the singleton and one endpoint per pair. A uniform four-letter variable at each index makes the two endpoint choices independently. Averaging the partitions gives a uniform plant. With probability at least $`\theta/2`$ the resulting indicator $F$ of acceptance has product mean at least $`p=\theta/2`$.

Compare observation $E$ revealing each letter with probability $`1/64`$ and erasing otherwise, with $R$ keeping it with probability $`1/8`$ and resampling otherwise without a flag. Use posterior means under these observations.

1. For $R$ and nonnegative functions $f,g$ of the true and reported words, the joint product mean dominates $`(\mathbb E\sqrt f)^2(\mathbb E\sqrt g)^2`$. On one letter the zero cases are immediate, so normalize both means to one. The square-root variances $u,v$ lie in $[0,1]$. The original variances are at most $`8u,8v`$ respectively, by factoring pairwise differences and using the sum of two distinct entries at most four. The covariance contribution is at least $`-\sqrt{uv}`$ since only the kept branch contributes. Now $`\sqrt{uv}+uv\le u+v`$. Integrating out one pair replaces each function by the square of its own mean square root on that letter, giving the product result by induction. Apply this to $F$ and the indicator of posterior below $`2\kappa`$. If that event has mass $q$, then $`p^2q^2\le 2\kappa q`$.
2. Let $H$ average over a fresh sample of each letter except when it is kept with probability $`3/4`$ independently, and $`I_i=\|H(F-\mathbb E_i F)\|_2^2`$ where $`\mathbb E_i`$ averages just letter $i$. Factor either observation operator as smoothing followed by a map fixing constants and multiplying the original action on centered functions by $`4/3`$. For a centered input of $`L^2`$ norm $s$, the absolute moments of orders two through four after this latter map are bounded by $`s^2/36,2s^3/27,16s^4/81`$. Indeed the input has magnitude at most $2s$, and the effective multipliers are $`4/3`$ on a reveal and zero on erasure, or $`1/6`$ for the noisy report. Adding a constant $m$ and expanding gives fourth moment at most $`(m^2+s^2)^2`$ by $`2|m|s^3\le m^2s^2+s^4`$. The order-two to order-four contraction tensorizes by the triangle inequality applied to squares when interchanging the two norms. Positivity of the factored map is unnecessary.
3. Conditional on the other observations, both versions of the centered change have mean zero and variance equal to the variance over the remaining letter divided by 64. For $`\phi(z)=(2\kappa-z)_+^3`$ the quadratic expansions thus agree in expectation. The absolute remainder is bounded by the absolute cube of the change. Each centered change is the mixed observation operator applied to $`F-\mathbb E_i F`$, so its $`L^4`$ norm is at most $`\sqrt{I_i}`$. Summing costs at most $`2\sum_i I_i^{3/2}`$. Each degree-$`j`$ squared coefficient of $F$ contributes with weight $`j(9/16)^j`$ to total influence, whence $`\sum_i I_i\le144/49\lt3`$. Averaging any letters away deletes coefficients.

Use the parameters in the pinned proof

```math
\zeta=\theta/64,\quad \kappa=p^2\zeta/32,\quad
\tau=(\kappa^3\zeta/12)^2,\quad
c_0=(63/64)^{3/\tau},\quad \delta=\theta c_0/8,\quad
\xi=\kappa\zeta\delta/4 .
```

Erasing all indices with $`I_i\gt\tau`$ has probability at least $`c_0`$. Average over them. For the remaining product the replacement cost is at most $`6\sqrt\tau=\kappa^3\zeta/2`$. The noisy posterior contributes at most $`8\kappa^3(2\kappa/p^2)=\kappa^3\zeta/2`$ to the expectation of $`\phi`$. Thus in the erasure experiment conditional on the forced erasures, posterior below $`\kappa`$ has mass at most $`\zeta`$. Markov gives at least $`c_0/2`$ probability in the original subset law of having at most $`2\zeta`$ bad assignments. Crucially $`1/\tau=O((\log_2 h)^{5/6})`$, so $`\delta,\xi=h^{-o(1)}`$.

## Intersecting the events before fixing the pad

Use the [balanced sampling step](https://github.com/amcnamara/research-complexity/blob/a075c507bbb04c33ac311aee4ecfab34b13e9121/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-rectangles/projection.md#returning-from-independent-letters-to-balanced-rectangles) with the new keep probability. Retain the singletons and **both** endpoints of revealed pairs. With $l$ one plus the number revealed, the core shore sets $I,J$ have size $`2l-1`$. Unconditionally $`l-1`$ is binomial with mean $`(h-1)/64`$, so by Chebyshev the probability that $l$ falls outside $`[h/128,h/32]`$ is $`O(1/h)`$. This leaves at least $`\delta`$ good contexts from mass $`\theta c_0/4`$.

For a core plant $x$, let $`w(x)`$ be its probability of extension into $A$ over independent uniform outside sets of size $`h-l`$. All following error probabilities use the **original** sampling law.

* Given the revealed index set, $I,J$ and the inner pairings and choices, the outer pairings are uniform. Thus the mean paired extension density is $`w(x)`$. The event that $`w(x)\lt\xi`$ yet paired density is at least $`\kappa`$ has mass at most $`\xi/\kappa`$. Bounding its fraction among paired choices by $`\zeta`$ loses at most $`\delta/4`$ of all contexts. There remain at most $`3\zeta`$ bad paired choices in each surviving good context.
* Given the indices and $I,J$, the bad event $`w(x)\lt\xi`$ on all core plants is fixed independently of the inner pairings. The transversal variance bound loses $`O(h^{-1/4}/\zeta^2)=o(\delta)`$ contexts to get at most $`4\zeta`$ bad plants in the full core.
* Given just the indices, $I,J$ are independent uniform sets of the required sizes. The adjoint variance bound loses $`O(1/(h\zeta^2))=o(\delta)`$ contexts to ensure $`\Pr[B\mid\pi I=J]\ge b-\zeta`$.

Subtracting these losses leaves a context satisfying all three demands. Conditioning on acceptance or forced erasures **before** applying the slice estimates would have needed a further argument.

Choose one uniform bijection $`\sigma`$ on the outside shores. [Free padding](https://github.com/amcnamara/research-complexity/blob/a075c507bbb04c33ac311aee4ecfab34b13e9121/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-rectangles/tails.md#free-padding) keeps core wires, sets its outside matching to zero and all other noncore entries to one. For each plant $x$, let $`u(x,\sigma)`$ count the fraction of accepted extensions using half the outside rows and the images of the remaining rows as columns. Its mean is $`w(x)`$. The forward variance bound with columns complemented gives variance $`O(1/h)\le\xi^2\zeta`$ eventually, since the outside board has side $`2(h-l)`$. A rejected padded plant forces $`u=0`$ by monotonicity. For every good plant the miss probability is therefore at most $`\zeta`$. The overall miss rate averages at most $`5\zeta`$.

For a uniform core permutation, padding its complement gives exactly the complement of its union with $`\sigma`$. These two uniform bijections realize precisely the conditional permutation law above. Hence the mean negative rejection is at least $`\theta-\zeta`$. By subtraction one fixed $`\sigma`$ gives directed acceptance gap at least $`\theta-6\zeta\ge\theta/2`$. This step uses neither independence of the successes nor a simultaneous guarantee for every core plant. [Common.lean](Common.lean) proves this finite selection from the stated bounds.

## Circuit price and polarity

The core is smaller than the range of the exponential-gap corollary following [price (1)](https://github.com/amcnamara/research-complexity/blob/a075c507bbb04c33ac311aee4ecfab34b13e9121/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-rectangles/patterns.md#price-and-hardness-throughout-this-ticket). Use [amplification (2)](https://github.com/amcnamara/research-complexity/blob/038ca8bd99a02aeace2cfa2a1eee0880dc72d097/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-single/support.md#from-one-bad-pair-to-a-cut-of-the-relation) directly. Take $`L=\lceil 8(2r^2+1)/(\theta/2)^2\rceil`$ independently relabelled copies of the padded test. For any fixed plant and permutation complement the differences are independent across copies, in $[-1,1]$, with mean at least $`\theta/2`$ by separate transitivity. Hoeffding bounds failure of strict count ordering by $`\exp(-L\theta^2/8)`$. A union bound over at most $`2^{2r^2}`$ pairs fixes one list for every input. Hardwire the threshold one above the largest negative count. Each prefix count predicate uses the old predicate OR the conjunction of the previous lower threshold with the new bit, with constant boundary values. Free padding and relabelling use wires alone. The whole separator therefore costs at most

```math
LS+2L^2\le 2^{(\gamma/1000+o(1))h}
\lt 2^{\gamma h/128}\le 2^{\gamma l}.
```

[Dualizing the separator](https://github.com/amcnamara/research-complexity/blob/038ca8bd99a02aeace2cfa2a1eee0880dc72d097/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-single/native.md#a-balanced-pair-of-orbits-from-matching) exchanges gates and constants with inputs unchanged. The dual accepts matrices containing a permutation and rejects matrices zero on an entire $`l\times l`$ rectangle by monotonicity. Embed a side-$`l`$ matching input with $`l-1`$ isolated dummy diagonal edges. A perfect matching extends. Otherwise Hall gives $j$ rows missing $`l+1-j`$ columns. Use $`l-j`$ dummy rows and the complementary $`j-1`$ dummy columns to enlarge the empty rectangle. This would decide exact matching at the displayed price. For fixed $`\gamma\gt0`$, $`l\ge h/128`$ eventually crosses the assumed cutoff, uniformly in every circuit choice. This proves the implication.

## Verification coverage

From the checkout root, with Lean 4.19.0 and the sibling mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, the following reproduce the checks.

```sh
base=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets
here=$base/lb-check-densities
src=a075c507bbb04c33ac311aee4ecfab34b13e9121:$base/lb-global-rectangles
python3 -B "$here/controls.py"
for file in channels.py slices.py; do git show "$src/$file" | python3 -B -; done
export LEAN_PATH="$(python3 -c 'from pathlib import Path; print(":".join(str(d.resolve()) for d in Path("../math/.lake/packages").glob("*/.lake/build/lib/lean") if d.is_dir()))')"
(cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true "../$here/Common.lean")
git show "$src/Channels.lean" | (cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true --stdin)
{
  git show "$src/Tails.lean" | sed '/^theorem clones/,$d'
  printf '\n#print axioms rectangle\n#print axioms complement\nend HallTails\n'
} | (cd lean && LEAN_PATH='' ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true --stdin)
```

* [Independent controls](controls.py) passed 680 destination events through $h=5$, all 32,768 event pairs at $h=2$, the split-padding example and 131,072 individual cubic comparisons. The last check uses all two-letter indicators, both replacements in sequence, integer posteriors scaled by 1,024 and $`\kappa=1/8`$. It compares the squared change with $`4I_i^3`$ at each step.
* [Pinned channel checks](https://github.com/amcnamara/research-complexity/blob/a075c507bbb04c33ac311aee4ecfab34b13e9121/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-rectangles/channels.py) passed 65,536 function pairs, 4,802 moment checks and 1,048,576 two-letter minima. [Slice checks](https://github.com/amcnamara/research-complexity/blob/a075c507bbb04c33ac311aee4ecfab34b13e9121/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-rectangles/slices.py) passed 10,234 spectral entries and 1,262 conditional counts.
* The new selection theorem, the [three scalar inequalities](https://github.com/amcnamara/research-complexity/blob/a075c507bbb04c33ac311aee4ecfab34b13e9121/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-rectangles/Channels.lean) and the [two padding lemmas](https://github.com/amcnamara/research-complexity/blob/a075c507bbb04c33ac311aee4ecfab34b13e9121/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-rectangles/Tails.lean) passed with printed axioms contained in `propext`, `Classical.choice` and `Quot.sound`. The product comparison, slice estimates, asymptotics and circuit reduction remain hand proofs.

## External premise and prior work

The matching premise is supplied. I checked the [complete-board declaration](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L107-L113) and [size quantifiers](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Definitions.lean#L51-L89) against the cached December 25 Frontier archive. That external Lean statement would give some admissible exponent after absorbing $`l^2+2`$ nodes and lowering the exponent strictly. I did not rebuild the library or infer a particular value of $`\gamma`$. [Cavalar et al., v2, Theorem 1](https://arxiv.org/pdf/2507.16105v2#page=1) gives $`2^{n^{1/3-o(1)}}`$, insufficient on its own for the price comparison.

The full-support step (15) also follows from [Mossel, Oleszkiewicz and Sen, v5, Corollaries 1.9 and 6.4](https://arxiv.org/pdf/1108.1210v5#page=15) at both exponents one half and time $`\ln 8\ge\ln 4`$. Erasures require a separate comparison. See [Mossel, O’Donnell and Oleszkiewicz](https://annals.math.princeton.edu/2010/171-1/p05) on low-influence replacement and [Filmus, v2, Lemma 4.3](https://arxiv.org/pdf/1406.0142v2#page=12) on the common slice eigenspaces. These are comparisons. The quantitative proof above uses elementary estimates in their place.

On December 26, 2026 I searched the program, historical and public indexes for Hall rectangles, monotone matching, erasures and reverse hypercontractivity, and compared primary statements. The local history and some vectors were stale. The academic graph covers the November 10 CS snapshot (citing years from 2020, abstracts from 2018), July Crossref links and arXiv metadata through December 25. I checked preprint and DOI links in both directions, including the [matching publication](https://doi.org/10.1145/3798129.3800824). The reverse hypercontractivity records lacked a CS citation ID and the invariance preprint resolved to a conference record. Priority remains open.

**Decision for global.** The single-output implication can be used under its matching hypothesis. For an aggregate application, (14) alone leaves the combined contribution of many rare outputs uncontrolled. Any estimate of that contribution needs its own review.
