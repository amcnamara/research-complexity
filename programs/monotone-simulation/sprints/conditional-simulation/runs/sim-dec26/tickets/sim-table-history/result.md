# Retained history and signed answers for native HALF-CLIQUE

**TABLE · reuse · candidate for independent checking.** At $`n=\binom v2`$ use all labelled edges and ask for a clique of order $`\lceil v/2\rceil`$. Assume eventual ordinary circuit size $`n^A`$ at one fixed exponent. Use exact nonuniform circuits with binary AND and OR, unary NOTs charged everywhere, free wires, constants and fan-out. A saving means $`\lceil\log_2 n\rceil-q(n)\to\infty`$ at a common polynomial size bound. This record gives structural criteria. It supplies **no numerical improvement** for HC or K3 under the ordinary assumption alone.

## What to count at the cut

Keep $q$ NOTs in a topological prefix with output word $u$. At the output AND put the one positive history conjunction $G$ on the left and the signed answer $H$ on the right, as in [TABLE's signed suffix construction](https://github.com/amcnamara/research-complexity/blob/80b2d1a3c5118b72ecb3f28e8094ff398ea0ec2d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-sharing/boundaries.md). The left occurrence has **one request**. Let $N$ be the raw labels appearing negatively on the right, $h$ the number of their endpoints, and $W$ the number of projections onto $N$ of enabled left proof supports. Allow even just one such support per true input. Formal tags cost a factor of at most $`2^q`$. All the following tests use one fixed labelled circuit per length.

| What is bounded by a polynomial? | Consequence |
|---|---|
| Raw keys $W$ at a central jump in a weight-only transcript | Equivalent to $`\lvert N\rvert=O(\log n)`$. Every present edge is forced on the jump layer. The [exact slice count (2)](history.md#a-jump-on-a-central-weight) survives thinning and counts distinct enablement bits. Enumerating the negative inputs gives a small positive continuation. |
| Raw keys $W$ for an arbitrary transcript | A polynomial positive continuation at that prefix exists exactly when $`h=O(\log n)`$, using the sparse matching premise for necessity. The [upper bound (4)](history.md#a-small-continuation-from-the-list) enumerates a history projection and the part of a clique on those endpoints. |
| Different restrictions of the answer proof list | One can use a rectangle per distinct restriction, or any compatible rectangles retaining one enabled pair per required input. A [guarded positive circuit (7)](merged.md#an-exact-test-using-sets-of-negative-labels) costs at most $`2B+2q+1`$ per rectangle besides the retained prefix for $B$ binary source gates when the history covers the required input. At weight jumps this coverage is automatic. Even three restrictions can fail with other transcripts. |
| Different restricted Boolean functions after fixing $N$ | A [four-pair example](merged.md#if-equality-means-equality-of-cofactors) has an exponentially expensive positive predicate for membership in one class. |

The second row is a conditional characterization **given small lists**. The [lower bound (5)](history.md#the-lower-bound-for-an-arbitrary-retained-prefix) tests any set $U$ of edges. Put $`r=\min(\lfloor h_U/48\rfloor,\lfloor\sqrt v/100\rfloor)`$ using its incident vertex count. For large $r$ either the projected count is at least $`2^{r+1}`$ or a positive continuation of size $p$ satisfies $`p+3r+2\ge 2^{\kappa r}`$. A prescribed set of links can encode a matching witness even after $r$ live links have been forced high. Hence each proof at the chosen tops must specify many of the paired choices, or its constant transcript leaves a hard positive restriction.

These are distinct from the number of requests at all gates or the price of constructing every table. For instance [the two suffixes in (8)](merged.md#a-block-and-a-product-give-opposite-costs) both have exponentially many raw keys. One has two restrictions and the other requires exponentially many compatible rectangles even after thinning. Both admit the same small positive redesign. The example under the ordinary assumption uses exact weight selection, with no growing saving.

## One jump suffices for an existence test

Here is a more local version of [the constant-interval implication](merged.md#when-the-history-rows-themselves-suffice). Under the ordinary hypothesis the following are equivalent, permitting redesign at a different fixed polynomial exponent. All properties hold at every sufficiently large native length. A weight-only transcript means that the whole vector of retained outputs is a function of the input weight.

1. HC has a polynomial circuit with a growing NOT saving in which **all** NOT outputs make up a weight-only transcript.
2. One polynomial positive circuit per length agrees with HC on a central interval of consecutive weights of length $`D(n)\to\infty`$.
3. One polynomial ordinary source per length has a prefix of just two NOTs with a weight-only transcript jumping at a central weight $w$ and constant for $`D(n)\to\infty`$ consecutive weights starting there. At $w$ a polynomial number of mutually compatible history versus answer rectangles cover one enabled pair per true input. Compatibility is required across each rectangle separately.

**From 1 to 2.** On comparable inputs, the first retained gate where the word changes must turn from one to zero by positivity of its input in the raw and earlier formal bits. Thus the words along weights are lexicographically nonincreasing. The central third has at most $`2^q`$ constant intervals. Its longest has length at least $`(\lfloor 2n/3\rfloor-\lceil n/3\rceil+1)/2^q`$, which diverges. Fix the NOT outputs to the word there.

**From 2 to 3.** For an interval $`[w,w+D-1]`$ and positive circuit $A$ there, form two retained gates and a signed suffix using the ordinary source $C$ in De Morgan form,

```math
u_1=\neg[|x|\ge w],\qquad
u_2=\neg\big(u_1\lor[|x|\ge w+D]\big),\qquad
H=(u_2\land A)\lor(\neg u_2\land C).
```

All thresholds have polynomial positive circuits. The negative formal leaf in $H$ is an additional suffix operation. The source is exact on the whole cube. At the first weight of the interval all enabled history proofs include $`u_2`$, so every proof using the ordinary branch conflicts and every proof through the positive branch is compatible. **One rectangle suffices.** The hypothesis of two retained NOTs in 3 concerns this cut only.

**From 3 to 1.** Apply (7) at that jump and freeze the constant formal word. All true inputs throughout the interval contain a true input at its start. The resulting positive circuit works for the entire interval. Use the [sevenfold vertex padding and selector](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/padding.md) at length $`n'=\binom{7v}2`$. With $`K=\lceil n/D(n')\rceil`$ copies the selector uses $`\lceil\log_2 K\rceil`$ NOTs. Each decision depends only on the original weight. Its overhead and the copies cost one polynomial since $`K\le n`$ and $`n'=\Theta(n)`$. The saving diverges. This step does not return the two-NOT prefix as a solution on the whole cube.

**Decision.** The proposed raw-key route at a central jump already demands an answer with very few negative labels. The alternative test in 3 asks for joint compatibility at a single weight. The missing implication is to obtain such a cover for a growing interval at a fixed degree from ordinary size, or obtain a suitable nonsymmetric representation by another route. A useful next test is to compare coverage by rectangles with agreement of the answer after fixing only those histories that can actually occur. Preserve the global cost of recognizing any input-dependent choice. First check the paired-link restriction and the one-jump implication independently. No general bound for unrestricted redesign follows.

[Checks, prior ingredients and limits](evidence.md)
