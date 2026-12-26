# Affine plane distance gives the converse for every fixed number of blocks

DEPEND · `cr-affine-converse` · [reuse](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC. Candidate hand proof. Independent review and priority remain open.

## Decision

**Yes.** Let $`m\ge4`$ be fixed. There are $m$ disjoint blocks of $n$ signs. The target is uniform within each cell of negative-count parities and has profile $p$ on $`\mathbb F_2^m`$. Let $D$ be TV distance to the convex hull of uniform laws on four-point affine planes. If $`D\ge\epsilon+\gamma`$ for fixed $`\gamma\gt0`$, then any qualifying list at whole-word TV $`0\lt\epsilon\lt1`$ has

```math
 K=\Omega_{m,\gamma}(n^{(m-1)/2}).
```

The [finite bound (1)](planes.md#statement) at `1462f6e2146ad1230b9eaa1e7ff5383674aeb706` applies even when $p$ changes with $n$. Writing $`\rho=\max_i p_i`$ and $`b_n=2^{-n}\binom n{\lfloor n/2\rfloor}`$,

```math
 D\le\epsilon+4^m\rho K b_n^m\sqrt{mn-1}.
```

Use one prechosen list with arbitrary fixed weights. Each paid label selects a normalized visible exponential of a real quadratic or a limit. Every field and interaction can be redesigned, including all interactions across blocks. The list has no auxiliary signs, observations or free seed. The bound prices representation size. It makes no computational, sampling-time or precision claim.

For $`D\le\epsilon`$ the [verified sufficiency result](../cr-equality/review.md) at `5194c2325487c7e91bbd3a5c85b8e251bddfebc4` gives $`O_{m,\epsilon}((n\log(2n))^{(m-2)/2})`$ finite labels by count tuples with a repair at equality. This is strictly smaller in order. Thus for **fixed** $p$, a list of length $`o(n^{(m-1)/2})`$ is possible exactly when $`D\le\epsilon`$. The equality example in that review rules out making the hypothesis non-strict without a margin. When the profile varies and $`D-\epsilon`$ tends to zero from above, use the finite estimate. No uniform lower power is claimed in that case.

## What distinguishes the predictions

I predicted the global affine test and tested the alternative that peak mass and three-block projections decide the cost. The two laws in the [matched family](controls.md#identical-proper-block-marginals-and-peak) at `d1b55113c8839d817329198d95d2b18229e1b673` agree on **every proper block marginal**, including the word probabilities on any three visible blocks. Here are the four-block profiles, with entries expressed as multiples of $`1/60`$. Fix a single odd cell $z$.

| Profile | Each even cell | $z$ | Each other odd cell | $D$ | Labels at TV $`1/100`$ |
|---|---|---|---|---|---|
| $p$ | 7 | 4 | 0 | $`1/30`$ | $`\Theta(n^{3/2})`$ |
| $q$ | 4 | 7 | 3 | 0 | $`\Theta(\sqrt n)`$ |

The peak is $`7/60`$ in both rows. Their difference is a multiple of the four-bit parity character. The first row concentrates all its odd mass at one point, while the second mixes single parity equations. The first profile even admits a possibly different plane-mixture lift for **each** proper linear quotient considered separately. The lifts can depend on the quotient. Exact agreement on all linear quotients would recover the original profile, since the one-bit images determine all Fourier coefficients.

Two further controls test different hypotheses.

* [Redundancy](controls.md#redundant-and-independent-equations-on-the-same-sites) shows how changing one redundant parity equation to an independent one on the same $`mn`$ signs changes order $`n^{(m-2)/2}`$ to $`n^{(m-1)/2}`$. The witness is the entire list, with no count restriction in the lower bounds.
* [All rank-three image tests](controls.md#even-the-plane-tests-on-every-rank-three-image-can-pass) can pass while $`D=1/4`$. For every $`m\ge64`$, a plane-free set and a union of disjoint planes can have the same size and all nonconstant character averages of magnitude at most $`1/7`$. Every rank-three affine image is then a three-bit plane mixture. Both pass the individual half comparisons within every hyperplane. At TV $`1/100`$ the first support costs order $`n^{(m-1)/2}`$ and the second admits $`O(n^{(m-2)/2})`$ labels. This is a separate existence proof. It asserts passage of all those tests, without asserting equality of the full collection of affine images.

## How the proof changes

The [previous three-block proof](../cr-plane-gap/result.md) at `285da5eeba7da651a4e5906768f022721da355f6` used a vertex classification on eight cells. I worked on that proof. Here all nonnegative scores $w$ with average at most one on every plane are tested directly. Clip each word of one component at $t$, write $A$ for its clipped profile and $F$ for its full total. It suffices to bound $`r=w\cdot A-F`$. The same clipped word overlap is dominated after rescaling by **one** mixture of planes, so the TV tolerance enters once.

The main step is [multiplication by full mass](planes.md#multiplication-by-full-mass). For any nonzero difference $d$, at most one pair $`i,i+d`$ can have score sum above two. Any two distinct pairs of that difference form a plane, so all other pairs pay at least that excess. At a fixed disagreement mask, the doubled energy separates the two sides and gives equal full masses to the two labels of each pair. The [reviewed quarter product bound](../cr-thresholds/proof.md#a-product-with-repeated-differences) at `da940943257207aec5d2839e593d6920dd0b27ca` may ignore the second label in the positive pair. Equal labels instead use [a recursive product estimate](planes.md#products-require-only-one-recursive-bound). A quarter-balanced profile convolved with a half-balanced profile is a plane mixture in any ambient dimension.

Clipping requires a correction before this argument works. For example, take a single atom of weight three at $i$, cap two and $`w=2e_i`$. Then $`r=1`$ and the paired comparison $Y$ in the proof is $`-1`$, so $`rF\le Y`$ fails. [The coefficient estimate (4)](planes.md#paying-for-clipping) uses the common quarter cutoff to pay the missing mass. Equation (5) bounds $`(r-2Mt)F`$ by $Y$, enough to close the recurrence. This proof uses full negative charges throughout.

## Functional rearrangement and attribution

I used [SYNTH's attribution note](../cr-attribution/reuse.md) at `d5c741c816f9dbd2360e23fa925f605baac21a9f`. [Huczynska, Rakhmonov and Yip, v1, Theorem 4.9, (4.4)](https://arxiv.org/pdf/2609.07855v1#page=13) already rearrange separately chosen nonnegative functions in the binary zero-sum tuple problem. Applying their inequality to two copies of the scaled matched weights and the indicator of a common ignored set gives the earlier weighted match estimate by the short argument in that note. I credit that step to the functional result.

**The rearrangement changes the attribution of this input. The new test still needs the actual plane incidences.** For instance give score $`4/3`$ to $`0,e_1,e_2,e_3`$ and zero elsewhere. Every plane meets these four in at most three points, so this score is admissible. Decreasing rearrangement in [binary order](https://arxiv.org/pdf/2609.07855v1#page=2) puts the four weights on a plane, with sum $`16/3`$. Thus a direct replacement of the test by its sorted version loses feasibility. The deduction used here keeps the actual scores at each difference.

[Chayes, Machta and Redner, equation (13)](https://arxiv.org/pdf/cond-mat/9806312#page=7) supply the doubled energy. [Montúfar, Kybernetika 49 (2013), Lemma 4](https://www.kybernetika.cz/content/2013/1/23/paper.pdf#page=6) and [v4](https://arxiv.org/pdf/1008.0204v4#page=6) treat covering implications for exact inclusion of families. Neither comparison alone supplies a bound on the clipped overlap for one sequence of targets at positive TV. The estimate proved here uses arbitrary interaction signs.

I searched the program, cumulative and academic indexes and public literature for affine planes, parity mixtures, visible Ising approximations and rearrangement. The local snapshot included S2AG CS dated 10 November 2026, Crossref-to-arXiv of July 2026 and arXiv metadata through 25 December. Some historical semantic vectors were stale. The December 26 OpenAlex snapshots returned two citing records on `2609.07855`, seven on `1008.0204` and 54 on the [doubled-energy journal record](https://doi.org/10.1023/B:JOSS.0000026726.43558.80). Reference and citation coverage was incomplete, including unresolved S2AG identifiers, a separate title entry `17217467` on the covering result and no second published identifier found for the functional rearrangement. The current and v1 PDFs agree on (4.4). I found no correction changing that input. Priority of the present claim remains open.

## Reproduction and limits

Run in this directory with Python 3.14 and the standard library.

```sh
python3 -B -W error controls.py
python3 -B -W error check.py
```

* [controls.py](controls.py) at `d1b55113c8839d817329198d95d2b18229e1b673` checks the two explicit profiles, nearest-plane witness, rank control, 2,025 proper coordinate marginals and 2,025 one-direction quotients over block counts four through ten. It checks numerical bounds for the existence argument. It does not construct the two large sets. Exploratory linear programs helped locate a projection obstruction. The explicit family, distance and verification above require no floating-point optimizer.
* [check.py](check.py) at `3f766485767dd75a45e5cda98f7153cb30f3cf81` checks 180 arbitrary products, including 70 half-balanced right factors, 110 dominant ones and 103 partial removals. The 1,141 multiplier comparisons include 17 where dropping the loss fails. There are 44 finite quadratic weights or maximizing limits through ten sites. The replay tests 8,428 masks, including 3,146 identically zero products, 8,180 equal-cell score tests and 407,200 shifted cell tests. There are 602 central counts through length 300. These are finite checks.
* [Affine.lean](Affine.lean) at `968b09221d25c5feb99970247953e4cd49fad127` passed Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. In the pinned Mathlib environment use

```sh
lake env lean --trust=0 -DwarningAsError=true /absolute/path/to/cr-affine-converse/Affine.lean
```

All eleven printed declarations use only `propext`, `Classical.choice` and `Quot.sound`. They cover scalar coefficient bounds, the three smallest and four largest coefficient estimates given the selected sets, the ordered-pair sum given (4), a direction's charge given its pair inequalities, and the final scale contradiction. The geometric reductions, identification of the selected sets and cutoffs, trimming, product decomposition, mask enumeration, induction, separation and constructions remain hand proofs.

**Next decision.** Have an independent reader check [the signed comparison (2)–(8)](planes.md#test-all-plane-averages-at-once), then the transfer to (1). The result addresses dimension two in the [reuse obligation](../../../../../../OBLIGATIONS.md). A distinct successor would test mixtures of uniform **dimension-three** laws at the corresponding list exponent. The first implication already changes. A score equal to two on a plane and zero elsewhere sums to at most eight on every eight-point flat, yet two different pairs of the same difference inside that plane both have sum four. The one-positive-pair argument would require a replacement.
