# Charging one ambiguity bit after adaptive projections

Use [the affine lists of size at least four](four.md). As before let $`\ell=\log_2 P`$ and $`M=\Theta(P/(\log_2\ell)^2)`$ be the number of ordinary marks. The following two conclusions hold for every sufficiently large order on the same pinned host. Use the [original exact gate convention](price.md), including arbitrary shared producers.

* Fix a catalogue of at most $`2^{P^{4/5}}`$ linear projections of the form $`\Psi`$ in [the one-NOT test](quotients.md). Each may have global kernel dimension up to $M/8$. There are words with just one true odd pair on which **every** such projection, with **any** forest, leaves at least $`2^{\Omega(M)}`$ forest assignments. Any choice of the projected forest based on the word is allowed. The same conclusion holds for the minimum ordered sum of conditional dimensions. This defeats the small-count sufficient condition even at costs well above the literal cap.
* Even a circuit exposing just **one ambiguity bit per site** as specified below needs $`2^k=\Omega(M)`$, or $`m=\Omega(M)`$ in the joint model. Allow the same catalogue, and an independent catalogue of up to $`2^{P^{4/5}}`$ [block filters](barrier.md#output-requirement-of-the-method). The projection and filter can both change arbitrarily with the input. There is no charge per test or per alternate computation. One set of physical bits is used in this lower bound.

In particular this second method again needs $`k\ge\ell-2\log_2\log_2\ell-O(1)`$, exceeding the proposed packed budget by a diverging amount. Neither statement proves that a decision must use this method.

## The bit requirement

On each required unique negative, use some projection from the catalogue and some filter retaining its true witness. At site $u$ require the following.

1. Output one if two labels surviving the [small-domain strategy test](host.md#no-sound-supported-label-deletion-on-small-regions-can-recover-the-witness), with the chosen filter, have distinct projected slopes at $u$. Include idle when it survives. Even requiring the correct right sides and the actual primary slopes in the test on our examples is allowed.
2. Output zero whenever the [affine parity and pair pruning](quotients.md) on the raw word already leaves **one** label there, before projection or filtering.

The first rule only needs to hold at sites where the ambiguity is also present after the parity and pair pruning. Our exhibited labels satisfy this. Other bit values are free. Thus in particular reporting the true ambiguity of those locally surviving projected lists, after imposing both tests, suffices. The bits can be fixed wires of any ordinary circuit or increasing outputs on the attained rank of a joint implementation. There is no requirement to output which projection or which filter was used.

The fixed address tests can run first. The words pass [all the stated masks, templates and regional messages](four.md#labels-and-the-affine-lists), and the mask and matching preprocessing leaves the inputs unchanged. Rule 2 here is for the raw stars. The stronger allowance for tuple deletions in [the earlier label test](barrier.md) concerned specific label bits.

## One layout simultaneously for all projections

Each ordinary mark has its fixed physical cycle. Its indicator is a shared edge vector. All $M$ such vectors are independent by disjointness. For a fixed projection at most $M/8$ can be in its kernel. For each remaining cycle, designate one vertex at which its incident cycle vector has nonzero local image. This is done separately for each projection, before choosing any switches.

Choose independent fair switches, one per ordinary mark. Each designated vertex has probability at least one half of having auxiliary degree two. For a fixed projection these events are independent across cycles. With failure probability $`\exp(-\Omega(M))`$ or less, at least $M/4$ designated vertices qualify. Fix switches making this true for every projection by a union bound. We use only the elementary bounded-sum estimate stated below. Choose the even set $F$ as in [the host variant](four.md#where-to-carry-the-common-bit). Discard the bad pieces in counting qualified sites, losing at most $M/128$ since all pieces have equal numbers of marks.

Next draw $p$ independently by piece as in [equation (3)](four.md#labels-and-the-affine-lists). A qualified site in a good piece is called usable when it belongs to $B$ or $`p_u=0`$. Every such site is usable with probability at least one half. Indeed outside $B$ the allowed vector on that degree-two wire is a single bit repeated twice, and a uniform linear space gives zero there with probability one or one half. The counts per piece need have no internal independence. Dividing each count by $M/t$ gives $t$ independent variables in $[0,1]$. The expected total before division is at least $31M/256$. For a fixed projection the chance of fewer than $M/16$ usable sites is $`\exp(-\Omega(t))`$. This again permits the whole catalogue.

For both estimates, if $Z$ is a sum of independent $[0,1]$ variables, then $`\mathbb E[2^{-Z}]\le\exp(-\mathbb E[Z]/2)`$ by the chord between zero and one for each factor. Thus $`\Pr[Z\le a]\le 2^a\exp(-\mathbb E[Z]/2)`$. In the two applications the exponents are at most $`(\ln 2)M/4-7M/32`$ and $`(\ln 2)t/16-31t/512`$ respectively. Both are strictly negative linear bounds.

Use the same draws for the filters. With block size at most $`b_0=\lfloor\ell/40\rfloor`$, [the conditioning by color](barrier.md#simultaneous-choice-of-the-true-slopes) applies verbatim to the distribution (3). In particular the probability a given filter keeps the true assignment and restricts at least $t/128$ pieces is at most

```math
(D+1)\exp\left(-\frac{t2^{-4b_0}}{128(D+1)}\right),\qquad D=O(Lb_0).
```

All three failure bounds sum to less than one for large $P$, taking the switches first and the other two bounds conditional on those switches and $F$. Fix such an outcome. Against **any** chosen projection and successful filter, at least $7M/128$ ordinary marks now have a designated usable vertex in a good unrestricted piece. Whenever the mark is unpinned, the true assignment and the strategy flipping just this mark both survive there. Indeed a whole filter block on the varying piece is compatible with some setting of its original $p$ by [local freedom](four.md#local-freedom-under-the-new-distribution), and all other pieces retain the true labels. An unrestricted piece permits every such pattern. Hence the two projected slope choices are distinct after the local tests.

## What a pin changes

The ordinary pair calculation with the odd-total test keeps the displayed choices as well. The strategies extend across any third vertex, so their restrictions survive the pair updates. Their right sides are the true right sides everywhere, so no odd-total test loses them. Conversely all right sides except the one charged by $c'$ are necessarily zero in (4) of [the construction](four.md#labels-and-the-affine-lists). Odd total forces one at that remaining site. This forces the common bit one by the primary edges of $B$ and ordinary support propagation. A pin at a usable site in $B$ therefore leaves only the true label there. A pin outside $B$ with $`p_u=0`$ leaves just idle even before propagation.

### All forests fail the small-count condition

Consider a fixed projection and any one fixed forest, with the parity and pair pruning. Every further pin shrinks the projected tables weakly and at a usable designated site of a previously unpinned mark it shrinks the singleton strictly. Every pre-pin projected singleton value extends to the forest by the onto projections. Thus the affine forest set strictly shrinks, losing at least one dimension. Continue pinning one usable site of each remaining designated mark for that projection, hypothetically, solely to bound the **current** dimension. The true word remains throughout. In particular after fewer than $M/64$ pins the current forest dimension is at least $M/16-M/64$ for every projection, using no filter here. This argument applies to every forest individually even when the minimizing forest changes. The sum using a best earlier parent at each site of any order is the dimension for that particular forest, so the same lower bound holds.

A projection with larger kernel already has $`d\gt M/8`$. Thus even an arbitrary fixed catalogue of the stated length, with **no** kernel bound, has no test with both $d$ and $`\log_2|F(x)|`$ small on the constructed word. This concerns the price from enumerating all lifts in (1) of [the circuit](quotients.md). The large count itself does not lower-bound the gate complexity of an arbitrary function of these lifts.

### One decision and an adaptive chain

Start without pins. As long as fewer than $M/64$ sites have been pinned, some mark among the $7M/128$ for the selected projection and filter is still unpinned. At its designated site rule 1 forces one. Pin this site. Now rule 2 forces zero, **for every possible next projection and filter**. The word has increased. All choices of the circuit are made on the same nested chain. By the [transcript argument](barrier.md#charge-a-chain-in-the-same-implementation) each such step consumes a new rank or a new NOT-input vector. This proves the claimed bounds. The combinatorial step is formalized in [Chain.lean](Chain.lean), taking the indices to be eligible pin sites. If an arbitrary set pins two sites of the same cycle, the same true witness remains and at most the number of pins in marks have been used up. Thus the step hypothesis also holds on those sets.

With the [optional minor premise](barrier.md#optional-tighter-rate) one may again take $`M=\Theta(P/\log_2\ell)`$, since the additional fixed subdivisions only change the guest size by a fixed factor. The order of choices of $K$ and the routing constant remains the same. None of these lower bounds against the two methods uses the external full-rank hardness theorem.

The catalogue restriction matters. If a projection could be chosen freely after seeing the actual auxiliary graph, it could quotient by its unpinned $`L_u`$ at every site. Its matched kernel is zero. With the forced common bit, every local projection would then be a singleton. The remaining question concerns obtaining a useful decision from the input without enumerating a fixed menu or maintaining the indicated ambiguity bits.
