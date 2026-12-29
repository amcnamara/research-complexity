# Which common weights would certify the bit?

**TENSOR · bit-common-weight · sharing · candidate.** The universal yes-or-no question remains open. I proved an equivalence that raises the required rate, a positive result for a class of observation schemes and a counterexample to transferring the guarantee on a prescribed set of labels. The equivalence still holds after **all** separable frequency directions are removed on the final chosen square. The main result for the bit itself is a separate constraint on cancellations.

## Decision and quantifiers

On [the explicit selectable-path family](reduction.md#prints-and-admissible-choices), charge each receiving wire and physical product once up to a fixed linear budget. Dense final mixing is free and may take $`O(rt)`$ operations and coefficients. The complete trits alone choose the history and its tree. Take $`t=o(r)`$, any tree on the raw print positions, and any binary filling off reached promised cells. These are exact deterministic decisions. All random choices in the constructions are fixed before evaluation.

On a disjoint-linkage square with $K$ reached diagonal labels let $h$ be the minimum rank over four elements of a unit-diagonal matrix supported on the reached relation. Let $L$ be the least sum of actual frequency ranks for **one** common unit-diagonal weight, and $d$ the least binary rank of the bit with free completion. The zero restrictions of $h$ and $d$ are opposite off the diagonal. The basic inequalities are $`K\le hd`$ and $`h\le L\le3^t h`$.

1. [The reduction](reduction.md) proves that a universal superpolynomial saving in $`K/L`$ is equivalent to a universal **exponential** saving in $`K/h`$. For each sequence of banks one maximizes over admissible cuts, linkages, masks and diagonal subsets, with a positive lower limit for the logarithmic saving divided by $r$. Adding independent probes that vanish on every path product proves the hard direction for the full listed frequencies.
2. [The stronger reduction](stack.md) uses genuine mixed quadratics. It covers all disjoint-linkage masks and permits taking a basis of phases modulo any row and column functions **after choosing the labels**. A new bound for the image dimension of polar differences also improves the trit count sufficient for every constant-transcript rectangle to have a side smaller than $`2^u`$ from $`O(r/\log u)`$ to $`O(r/\sqrt u)`$ for $`u\to\infty`$ in the common range. This uses linear physical cost and free output mixing. No individual hidden symbol is revealed.
3. [Short changes](directions.md) give an actual common weight with exponential saving for every fixed number of trits, and whenever linearly many independent bounded-weight row changes have bounded mixed image dimension, even modulo a common subspace of sublinear dimension. Overlapping supports are allowed. [A growing example](plane.md) has many independent rows at every site and a plane of high-rank frequencies at every large block. Pair differences still certify the exponential bound.
4. [Exact costs under the same mask](choice.md) show why selecting the right square matters. For every balanced cut one bank supplies labels with $`K/h=d=2^{\lfloor t/2\rfloor}`$ yet $`L>K`$ even after passing to any nonempty subset, with its own label count in the inequality. All joint replies occur on the original crossed square and $`K\gg3^t`$. Even modulo separable terms its mixed span has dimension $t$. In each block take the two rows and columns for two singleton symbols, fixing all other symbols. The four-corner difference is $`-2=1`$ over the ternary field at just that block before the invertible mixing. The claim for arbitrary further subsets uses the fixed frequency list. A different set on exactly the same paths forces exponential bond with the all-ones weight. [The projection test](projection.md) generalizes the response-count argument to any independent family of rows.
5. [The large-span control](limits.md) and [the block expansion test](blocks.md) show why several upper estimates on the ranks can fail. [The incidence bound](sparse.md) forces dense factors for the projected matrix of any successful weight on a padded version. That control still requires $`\log_2 D=\Omega((\log_2 r)^{5/4})`$ for the actual binary bond for any tree and filling with the specified replies. A fresh list could read the whole special region with sublinear cost. None of the failures of estimates excludes unrestricted weights on all other squares.
6. [Cancellation after arbitrary redesign](cancellation.md) applies to **every** list of quadratic trits at sublinear depth. Every polynomial-width binary factorization on the chosen large square must cancel $`\Omega(r/\log r)`$ or more terms on exponentially many forced zeros in almost every row. The same argument forces large integer differences for any polynomial rational rank lift with the required parities, including signed sums with signs chosen per row. It permits high multiplicity, hence leaves open polynomial width.

A positive answer to the universal question would imply exponential bond for the specified model. A negative answer alone would give no inexpensive binary completion. The family has a linear-size ordinary Boolean circuit for the bit. Neither the list of answers nor the cut factors have to occur inside an arbitrary separator of the explicit print. No unrestricted circuit, uniform-time or search lower bound follows. The sharing obligation remains open.

**Next decision.** On the square mixtures of [the image-dimension construction](stack.md#image-dimension-of-the-polar-map) with $`s=\lceil n/(\log_2 n)^{1/3}\rceil`$, test whether one can obtain $`K/h\ge2^{\delta r}`$ at some admissible product for every tree, with $`\delta>0`$ fixed. A sufficient contrary witness would be one choice of banks and trees with [block representations of the opposite relation](projection.md#a-different-test-for-a-negative-answer) of rank divided by block size at most $`2^{o(r)}`$ uniformly over all such products. These tests concern actual ranks. They need not be exhaustive alternatives.

## Binary weights suffice up to a factor of two

There is one more simplification for the next test. Write $`z=a+b\omega`$ over the binary field and take $`\pi(z)=a=\omega^2 z+\omega z^2`$. Then $`\pi(0)=0`$ and $`\pi(1)=1`$. A single common weight $G$ can be replaced by its entrywise binary projection $`\pi(G)`$. Indeed, with $`M_\lambda=G\circ P_\lambda`$ and brackets denoting entrywise squaring,

```math
\pi(G)\circ P_\lambda=\omega^2 M_\lambda+\omega M_{-\lambda}^{[2]} .
```

This follows since the phases are cube roots of unity. Squaring permutes the four-element field and preserves rank by the minor test. Sum over frequencies and use the permutation $`\lambda\mapsto-\lambda`$. The sum of the actual ranks increases by at most a factor of two. The conclusion holds also with the separable directions removed, by [the exact ratio](stack.md#dropping-all-separable-combinations-on-the-final-square). The ranks of the phase matrices are still computed over four elements. This projection can change off-diagonal entries and is used only for the weight.

The same projection applies to a feasible support matrix $H$ with unit diagonal, giving a binary support matrix of rank at most $`2\mathrm{rank}_4 H`$. Binary rank and extension rank of a binary matrix coincide by minors. Consequently one can use the binary minimum rank for the support-deficit question with a loss of at most one bit in its logarithm. The argument also applies to the opposite zero pattern and to identity diagonal blocks. It does not interchange the two patterns.

## Exposure, earlier guarantees and priority

I produced the six earlier TENSOR investigations through `bit-linear-bank`, including the question here. Before fresh comparisons I predicted a possible failure of the common-weight criterion on a large mixed span despite a costly scalar. My first tests were the translation lift, simultaneous cancellations in its blocks, then an independent estimate of the scalar. The prediction remains undecided for arbitrary label choice. This is producer evidence throughout.

The following dependencies were compared byte for byte at the indicated revisions.

* [The price](../bit-linear-bank/price.md), [control](../bit-linear-bank/control.md), [encoder](../bit-linear-bank/rectangles.md), [joint example](../bit-linear-bank/joint.md) and [normalization](../bit-linear-bank/squares.md) at `6117baad0c91dedea147bdefa071f52f1bb01af0`. The earlier price forced a linear number of products at polynomial bond. Its directional term count and centered ternary ranks could permit unit bond at larger constants. The new short-change proof charges actual images of Boolean words.
* [Wiring](../bit-shared-transcripts/routing.md) and [capacity](../bit-shared-transcripts/capacity.md) at `7a930354fed7352b06bd7f8dafb15929da95c900`. The capacity condition tests the physical layout. It does not supply a cheap completion.
* [Earlier depth estimate](../bit-ternary-tests/proof.md#depth-and-bond) at `a34a57f52c2a23aeea7aa1a7c23c9fe5da57fadd`. Its post-mask doubling argument applies unchanged to a selectable linkage. For $`1\le t=o((r\log r)^{1/3})`$ it already yields a superpolynomial common-weight saving, since the logarithm of its fully reached square order is $`\Omega(\sqrt{(r/t)\log(r/t)})`$, dominating both $t$ and $`\log r`$. The all-ones weight costs $`3^\ell`$ there.
* [The isotropic-subspace argument](../bit-reached-rank/proof.md#one-bilinear-form) at `e34a0292db91d516237b1c41cb8b847b8d03a2b4` gives a better single-form constant. [The binomial calculation](../bit-reached-rank/Layers.lean) and [the row-profile restriction](../bit-reached-rank/tests.md) at `dfb324f053c5abc5e8a2c25ee075e914b1bb98f7` used symmetric rows on a common face for their depth consequence. The cancellation bound here permits arbitrary nonsymmetric rows.

Primary comparisons include the following.

* [Dalfó, Fiol and Širáň, Theorem 2.1](https://arxiv.org/pdf/1707.04463#page=4) and [journal record](https://doi.org/10.1007/s10801-018-0862-y) treat spectra of lifts. Here translation blocks share a scalar and the character decomposition gives ranks over four elements. [Haviv, Section 1](https://arxiv.org/pdf/1806.00638#page=1) and [Bukh and Cox, Section 2](https://arxiv.org/pdf/1802.00476v2#page=3) give the fitting-matrix and fractional comparisons. The direction of the forced zeros matters. The fractional test is a sufficient condition, with no conversion to a consistent binary scalar.
* [Feng, Hollmann and Xiang, Theorems 6.2 and 7.2](https://arxiv.org/pdf/1804.00367#page=10) and [journal record](https://doi.org/10.1109/TIT.2019.2906301) give support uncertainty for a function and its transform. The modulation bound here sums subspace membership probabilities for arbitrary vectors with separately designated coordinates.
* [Forbes and Guruswami, Proposition C.13](https://arxiv.org/pdf/1411.7455#page=44) uses unrestricted random bilinear coefficients. Our stacking proof uses one uniform row image at a time and charges a shared symmetric square bank. [Janzer, Jin, Sudakov and Wu, Theorem 1.4](https://arxiv.org/pdf/2504.15264v2#page=3) already gives the required order of the odd-intersection estimate. [Liu, Lemma 1](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v16i1n17/pdf/#page=2) compares two families with restricted residues. The changes of hypothesis for the two applications are detailed in [the sparse proof](sparse.md) and [the integer proof](cancellation.md).

I used the programs and cumulative semantic indexes, title searches and reference and citation lookups for lifts, Haemers bounds, restricted intersections, two-source rank condensers and finite-field uncertainty. The local history warned of staleness. Academic coverage was arXiv 316 through 25 December 2026, S2AG CS dated 10 November 2026 and the July 2026 Crossref-to-arXiv mapping. Queries included the linked preprints and available publication identifiers, including [Haviv's conference version](https://doi.org/10.4230/LIPIcs.APPROX-RANDOM.2018.42), [journal record](https://doi.org/10.1145/3322817), [Bukh and Cox](https://doi.org/10.1109/TIT.2018.2889108), [Janzer et al.](https://doi.org/10.1007/s00493-026-00222-1), [Forbes and Guruswami](https://doi.org/10.4230/LIPIcs.APPROX-RANDOM.2015.800), [Liu](https://doi.org/10.37236/255) and [Babai et al.](https://doi.org/10.1006/jcta.2000.3149). The citation graph had missing or incomplete endpoints, including conference identifiers, the lift and fractional journal records and preprint references. The source comparisons refer to the linked versions. Edition equivalence and priority remain open.

## Replay and scope of checks

From the checkout root use Lean 4.19.0 and sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e -o pipefail
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-common-weight
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
for file in Charge Stack Cube Boxes Peel Collapse Rows; do
    (cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/$file.lean")
done
python3 -B "$ticket/audit.py"
python3 -B "$ticket/choices.py"
python3 -B "$ticket/stack_checks.py"
node graph/github_math.cjs "$ticket"/*.md
```

The seven Lean files isolate the rank charge, sequential counting, quotient loss, frequency counting, projected dimension count, tuple compression and sparse-row bound. Their axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. Each accompanying proof states its remaining hypotheses and hand steps. The existence arguments, printed wiring, resource implications and asymptotics have no end-to-end formalization.

* [Finite field checks](audit.py) cover 144 two-label lifts and padded lifts. The triples $`(L,h,d)=(3,1,2)`$ and $`(3,2,1)`$ both occur. On eight quotients and 729 centers, aggregate phase rank is 68,169 against 80,817 images over all frequencies. The modulation test covers all 529 subspaces on a two-bit cube. The minimum hit count on 1,600 projective encoder products is 972. There are 1,032 no-loop arrow maps on three or five slots and 38,480 signed binomial checks. The two-block integer lift has 120 reached zeros per row.
* [Two mixed trits](choices.py) verify the attaining weight and all nine translated rank sums. The two tuples $`(K,h,d,L)`$ are $`(32,16,2,36)`$ and $`(32,1,32,9)`$.
* [Stack checks](stack_checks.py) test 729 symmetric matrices at 26 nonzero directions, ten exact prefix counts and 693 instances of the exponent inequality. These finite calculations illustrate the bounds and do not replace the proofs.
