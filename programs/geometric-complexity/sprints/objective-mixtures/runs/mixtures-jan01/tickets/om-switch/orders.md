# Independent orders and a full smaller table at fixed label frequencies

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · author result for the [mixture model](../../../../MODEL.md).

**Every $Q$ requires $`b=\Omega(D\log D)`$ on the mixture table itself.** This is a direct count. A second test puts an entire smaller mixture family in a single strict ordering of all pair frequencies. On the ordinary pair permutahedron the latter test forces $`b\ge(3/2)^{r-1}`$. Both tests can keep every individual label frequency fixed. Arbitrary changes of optimizer on other bodies remain possible. Neither bound improves the unrestricted order for the full sum.

## 1. Scope of the price comparison

Use $`r=\lfloor n/12\rfloor\ge4`$, $k=3r$, $`D=n(n+1)/2`$. At the [direct prices](../../../../MODEL.md#a-direct-realization-on-the-original-bits) the losses for $`(s,t)=(0,0),(0,1),(1,0),(1,1)`$, respectively, are

```math
 \binom j2,\quad 1-j+\binom j2,\quad j+\binom j2,\quad \binom j2,
 \qquad j=|A\cap V|.
```

They are nonnegative, including $`g(j)=1-j+\binom j2`$ at integers. The zero word wins throughout the probability simplex. Thus averaging prices averages the target losses. On each column the negative loss instead uses the actual support at the mixture. Affine interpolation in a negative point uses one convex decomposition fixed across rows. For a lift of $`C_n+Q`$, a fixed preimage per sum and dual multipliers for each attained finite maximum give the required nonnegative factorization. Equation residuals vanish and strong duality needs no boundedness of fibers. Charging the same negative lift gives $`B(n)\le V(C_n)`$. With or without such lifts, (2) and (3) of the model follow by subtracting the common support difference and dividing by it when positive. Nothing below imposes any restriction on this signed correction, its kernel, or the row coefficients beyond nonnegativity of the final factors. Dropping columns in a lower test still tests any exact factorization on all words and all negative vertices, including losing sums.

For the [old specified extensions](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-paired-stars.md#padded-prices) at **one fixed order array**, the two ambient reading maps have the same image. Both give quadratic functions on the mask layer, since the old extra exposing multiple can be fixed across that layer. Direct coordinates supply the constant, singles and pairs. Old differences of second-part words against a common tight word supply the direct readings on the binary moment vertices. These span the used moment coordinates by singletons and doubletons. Compose one map with a linear right inverse of the other on that image. Sending $Q$ through this composition preserves every support and every point reading on the simplex and costs no more inequalities. Every image vertex has a preimage. On the old first part one extra nonnegative term pays its fixed target loss and a common tight word pays its negative loss. This proves $`B\le\widetilde B\le B+1`$ for the specified comparison. The map matters for a supplied body. Unrelated ambient extensions or a simultaneous change of order arrays are outside this argument.

## 2. An order count for the smaller benchmark

Set $`p=r-2`$ and $`m=\lfloor(3r-2p)/2\rfloor`$. Allocate two labels per payload bit, valued $`x_i,1-x_i`$, and two per selector, valued $`e_a,0`$ where $e$ is one-hot. Set other labels to zero. Take $`(s,t)=(0,1)`$. Keep all these columns. Choose a separate strict order $`\pi_a`$ on the $m$ bits at each selector. Smaller rank means earlier.

For each $i\lt j$ take a mask containing the label for $`x_i`$, the one for $`1-x_j`$, and one label from every selector pair. Choose the first selector label exactly when $`\pi_a(j)\lt\pi_a(i)`$. Also take the mask obtained by exchanging the chosen member of every participating pair. Both have size $r$. Average all $`2\binom m2`$ masks equally. Each selector label occurs $`\binom m2`$ times and each payload label $`m-1`$ times independently of the orders.

At selector $a$ the two hit counts are $h$ and $3-h$ with

```math
 h=x_i+1-x_j+\mathbf1\{\pi_a(j)\lt\pi_a(i)\}.
```

They give the same loss. It is one exactly when the later bit is selected and the earlier one omitted. Hence the tied displayed words are precisely the prefixes of each order. These families distinguish all $`(m!)^p`$ arrays.

For any mixture the support of its positive coefficient vector determines the entire zero set on the fixed columns. Existence of a zero over the negative vertex index at a word is equivalent to that word tying, since the negative deficit is nonnegative and attains zero. The coefficient support therefore determines the array with no consistency assumption on the winning negative vertices. In particular

```math
                 2^b\ge(m!)^p,\qquad B(n)\ge b_{\min}\ge p\log_2(m!)
                          =\Omega(D\log D),                         \qquad (1)
```

where $`b_{\min}`$ minimizes the positive width alone. In fact the supports at distinct arrays are incomparable, since inclusion would give reverse inclusion of prefix families of the same size.

This adapts the selector orientation in [WALL, Section 1](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-alternative/corners.md) at `7aaae282c2e478c20d998702d4d56379bcb2670d` and the [prefix count](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at the level of zeros. Here **the orders themselves come from mixing the subset prices**, even at fixed first moments. No counting bound on the full model was assumed.

## 3. A single chamber containing every subset test on one cube

Use a different display, now with $`d=r-1`$ complementary pairs $`x_i,1-x_i`$, one pin valued one, and $`r+1`$ fillers valued zero. Keep $`(s,t)=(0,1)`$. Call a mask tight if every one of the $`2^d`$ words ties. Examples are the pin with at most one literal, or a complementary pair with at most one additional nonfiller, padded with fillers.

**The tight masks distinguish every pair of labels from every other pair.** Given a pair and an outside label to avoid, include the pair and avoid that label. With two noncomplementary literals add the complement of one of them, choosing which to avoid the forbidden label. A complementary pair or the pin with one literal needs no addition. For a literal and a filler add the pin, or the opposite literal if the pin is forbidden. For two fillers add the pin or, if forbidden, a complementary pair. The pin with a filler needs no addition. There is room even for two fillers and a complementary pair, and sufficient unused fillers to complete the mask while avoiding one label. Thus a generic positive average $`\lambda_0`$ of all tight masks gives strictly distinct pair probabilities. It may be arbitrarily close to a specified tight mask. This uses only finitely many proper hyperplanes of weights.

**The same tight masks allow independent marginal corrections.** Fix one filler $z$. For each label $`i\ne z`$ choose two tight masks differing by replacing $z$ by $i$. Retain the pin for a literal or another filler, and a complementary pair for the pin. Let $`E_i`$ be the signed difference of the two point masses, oriented to add $i$. Fix a tight mask $T$. For any other mask $A$, write

```math
       R_A=\delta_A-\delta_T-\sum_{i\ne z}
            (\mathbf1_{i\in A}-\mathbf1_{i\in T})E_i,
       \qquad \lambda_A=\lambda_0+\epsilon R_A .                    \qquad (2)
```

The mass and every marginal of $`R_A`$ vanish, including at $z$ by fixed size. Negative terms occur only at tight masks. For one sufficiently small positive $`\epsilon`$ all these mixtures are valid and preserve the **same strict pair order**. Their full convex hull does too. The displayed losses at $`\lambda_A`$ are precisely $`\epsilon`$ times the losses at $A$. For every $`J\subseteq[d]`$ take $A$ to consist of the positive literals of $J$ and fillers. The loss on the word of support $X$ is

```math
                         \epsilon g(|J\cap X|).                     \qquad (3)
```

Every mixture of these rows retains the corresponding averaged target loss. One may even repeat Section 2 inside (3) by using the $d$ free bits as the displayed labels of a smaller instance with $`3r'\le d`$. The size of the new orders is still linear in $n$. This gives the order floor in one strict chamber as well.

**Negative cone charge.** Take any $Q$. Write $F$ for its maximizing face at the anchor. Take the step small enough that no vertex outside $F$ wins anywhere in (2), by finite gaps. Within $F$ all comparisons are exactly those of the linear readings $`u_{R_A}`$. At any common point of the winning faces for a set of rows (3) the negative deficits vanish on those rows, regardless of ties. Let $N$ points of $F$ meet all their winning faces. One copy of the $b$ factors per point covers all disjoint pairs by rectangles avoiding singleton hits, choosing one winning point per row. [Kaibel and Weltge, proof of Theorem 1](https://arxiv.org/pdf/1307.3543#page=3) bounds each rectangle by $`2^d`$ disjoint pairs among the $`3^d`$ required. Hence

```math
                        Nb\ge (3/2)^d.                              \qquad (4)
```

No point is prescribed in advance. Taking every vertex gives a necessary condition on the face. The next issue is how one lift can supply this for many anchors.

**Pair permutahedron.** Use pair slots with readings $`-\mathbf1_{\{i,j\}\subseteq A}`$. Distinct pair scores make one fixed permutation optimal throughout the chamber by exchanging inversions. The conclusion $N=1$ also holds for any body in those slots all of whose edges are parallel to differences of coordinate vectors. There is no exposed edge at any of these prices, so the winning vertex cannot change on their convex hull. A further Minkowski summand with all differences additive in the labels has constant winning face since the marginals are fixed. This excludes both controls together. A plain pair permutahedron has a lift of size $`O(D\log D)`$ by [Goemans, Theorem 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) with the [AKS size premise](https://doi.org/10.1007/BF02579338). It can have exponentially many incompatible winners already at pure masks, since distinct $r$-sets require opposite strict rank comparisons between two pair slots. No number of those winners helps on (2).

**Older examples.** In their own ambient slots, [the original two sections](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-common-payment.md#two-sections-of-a-common-addition) at `df2bda53d9fc1ff293352cff7913c42c863e0332` have unique winners at a pure tight price. Each first-section slot has strictly positive loss $`M(h-j)^2/2`$ at a different index, and the competing section has support lower by $L\gt0$. Take the anchor sufficiently close to that price and then shrink the step. These unique winners persist, also when the pair and additive summands above are added. One must use the specified old prices, or map their readings as in Section 1. This establishes (4) with $N=1$ without retaining the particular step size from [the original balanced intervals](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-price-mixtures.md) at `5cb26f97436ee5a16be9c8e44627db583e8f5ff2`. The [complete-column bound](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-complete-columns.md) at `4da9a12d2695bc44a1b1b56aa968f02750b50a3a` concerns pure rows. The [paired-star test](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-paired-stars.md) at `19ff3ae9718fda1dc943a945b74c47ec05f5613e` already excludes the pair control and treats much more general edge lists. Here the elementary construction preserves all single frequencies, fixes a strict order of every pair, and keeps $`r-1`$ independent bits.

## 4. Verification

[Orders.lean](Orders.lean) checks the two opposite hit counts, identification of orders by inclusion of their initial sets, transfer of zeros under nested positive supports and the finite count in (1) assuming the stated prefix/zero equivalence. The geometry, passage to these hypotheses, asymptotics and normal cones are hand arguments. Lean 4.19.0 reported only standard axioms for the four statements. [Exact replay](replay.py) checked 2,088 arrays and 65,088 entries, then 1,344 entries at three anchors with all pair comparisons and individual frequencies. It uses integer numerators and checks no general factorization. From the repository root run

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch
python3 -B "$d/replay.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Orders.lean"
)
```

The local program and semantic comparisons included common optimizers, normal cones, prefix orders and permutahedra. I checked the primary rectangle and sorting statements above and sampled the academic graph for correlation-polytope extensions, references and citations of arXiv 1307.3543 and 2411.03006 and their journal identifiers 10.1007/s00454-014-9655-9 and 10.1137/25M180130X. The latter DOI lacked a local S2AG match. The arXiv 316 supplement ran through 29 December 2026, S2AG CS through 10 November and Crossref links through July. Limited citation coverage and unexamined editions leave priority open. These are author proofs without independent review.
