# Sampling fresh inputs after earlier layers have been evaluated

Continue in the [exact hybrid model](reset.md). Here a **bin** is one of $J$ equal parts of a block of $B$ raw bits, indexed by the first $`\log J`$ suffix bits. Let $J$ be the largest power of two at most $s/4096$, put $D=B/J$ and take $r$ to be the largest power of two at most $`\log n`$. Thus $`D=\Theta(n^2\log n)`$, $`M=LJ=\Theta(T)`$ bins in total and $R=Mr$. One can first apply a different invertible affine relabeling of suffixes in each block, for $`O(m^2)`$ inner gates. This is a condition on the **physical positions of raw bits** when used to impose an order.

## Sequential test

Cut all query inputs. Take a fixed ordering into stages, each consisting of whole bins. Fix at least $`\alpha N`$ disjoint sets of at most three distinct raw positions each, called triples below, with each set entirely within one stage. Here $`\alpha\gt0`$ is constant. For every common formal answer string, suppose the following rule holds.

* After the raw inputs of earlier stages are known, designate one target per triple in the next stage, and prescribe values on up to two other positions of that triple. These choices can depend on the string and earlier inputs.
* At any complete word, if the prescriptions match its bits, the corresponding targets are invisible at the observations. Precisely, **any subset** of all matched targets over all stages can be toggled simultaneously with no change in the observations at that fixed string.

The second condition refers to targets identified on the original word. A path from an earlier raw position to a later test is allowed. The application will check joint invisibility in the actual network.

**Claim.** This forces $`Q=\Omega_\alpha(T\log\log n)`$. The test is related to [CHARGE's sampling argument](../mag-charge-hybrid/sampling.md) at `0345c16cba57bc4415808b39d9eb3345cea0df74`. The new feature is the dependence on the actual earlier stages, even though their raw bits may themselves be toggled in the second condition. A pairwise uniform sample suffices for this rate.

## A live distribution

In each bin draw an independent random background $U$ from a four-wise independent fair family. Evaluate a random polynomial of degree at most three over the field of size $D$ at each position and take one coordinate. Interpolation at up to four distinct positions gives the property. Independently sample $r$ positions per bin by applying $`v\mapsto Av+C`$ over that field to the first $r$ positions, with uniform nonzero $A$ and uniform $C$ independent in each bin. This sends two distinct points to a uniform ordered pair of distinct points. The probability of hitting any position is $p=r/D$ and the chance of hitting any two is at most $`p^2`$, also for positions in different bins.

Inside each stage suppress every sample in a triple containing two or more samples. The expected number suppressed over the whole graph is at most $`6Np^2=o(R)`$ by summing over pairs. Keep all remaining samples, also those outside triples. XOR an independent fair data bit into each retained position. Suppression and all earlier data are settled before the next stage. In the inner witness the suppressed entries simply have zero data.

Every resulting block is live. For that block ignore the prefix and look up the four polynomial coefficients, $A,C$ and the $r$ bits including any zeros. The lookup word has length $`6\log D+r\le20\log n`$ eventually. Generate the $J$ bin indicators by shared prefix conjunctions for at most $`2J+O(m)`$ gates. Split each lookup word into at most 22 chunks of length at most $`\lfloor\log n\rfloor`$. For each chunk group indicators by chunk value, OR within groups at cost at most $J$, and form the chunk outputs by ORs of these group indicators at cost $`O(n\log n)`$. A fixed binary representation of the field permits the evaluation by polynomial multiplication and reduction modulo a hardwired irreducible polynomial. These operations and computing all $r$ addresses, comparing with the suffix index and applying the data bit take $`(\log n)^{O(1)}`$ paid gates. An XOR costs at most four inner gates. Total cost is at most $`24J+O(n\log n)+(\log n)^{O(1)}\le s`$. Suppression is encoded in the lookup words and does not require an inner circuit for recognizing triples.

## Conditional counts

Fix one formal answer string. Reveal each stage in order, first backgrounds bin by bin, then the samples bin by bin, then the data. The designation and the required labels for the stage are fixed before any of these draws. Call a target eligible if all its prescriptions match the **background**. Every such target that is sampled and retained is matched on the actual data, because the other positions in its triple carry no data.

Here is the tail calculation across arbitrarily many stages. Within a stage keep the conditional expectation of its total eligible count. Its start value is at least one quarter of the number of triples there. At a background reveal the increment has mean zero, magnitude at most $D$ and conditional variance at most $D$. Indeed at most $D$ affected triples each contribute a previous fixed weight in $[0,1]$ times a centered indicator that their current prescriptions match. The indicators are pairwise independent since the prescriptions are disjoint and each has size at most two. This argument includes controls in different bins.

Once these backgrounds are known, the number of sampled eligible targets **before suppression** in any bin has mean $p$ times that bin's eligible count and variance at most $r$. This follows by pairwise nonpositive covariance. The deviation from its mean has magnitude at most $r$. These statements still hold conditional on all previous stages.

For either sequence of $M$ centered increments let $b$ denote the corresponding bound $D$ or $r$. For any fixed $`0\lt\epsilon\lt1`$, the chance of a drop greater than $`\epsilon b`$ at a step conditional on the past is at most $`1/(\epsilon^2 b)`$. A total drop greater than $`2\epsilon Mb`$ requires at least $`\epsilon M`$ such steps. Their joint probability on prescribed indices is bounded by multiplication of the conditional bounds. Thus the failure probability is at most

```math
 2^M(\epsilon^2 b)^{-\lceil\epsilon M\rceil}
 =\exp(-\Omega_\epsilon(M\log b)).
 \qquad (9)
```

All stages may use different designations. Only the deviation within each stage is summed, so later changes in the starting expectations introduce no unpriced martingale increment.

Take $`\epsilon=\alpha/64`$ in both bounds. Except for probability $`\exp(-\Omega_\alpha(M\log r))`$, the number of eligible targets is at least $`(\alpha/4-2\epsilon)N`$, and at least $`(\alpha/4-4\epsilon)R`$ are sampled before suppression. The event of suppressing more than $`\alpha R/16`$ positions has probability $o(1)$ and is **common to all strings**. For $Q$ below a sufficiently small constant times $M\log r$, take a union bound on (9) over all $`2^Q`$ strings. With probability tending to one the completed random input has at least $`\alpha R/8`$ matched retained targets for each string.

## Many inputs with the same observations

Fix backgrounds and samples for which at least half the data choices have this property. If $P$ samples were retained, they give a cube of $`2^P`$ distinct words, all in the product of the live sets. For each fixed string, an observation fiber containing a good word has size at least $`2^{\alpha R/8}`$ in this cube by joint invisibility. Good words may occupy different fibers for different strings. In particular there are at most $`2^{P-\alpha R/8}`$ such fibers per string. The true string and the observations must distinguish the good words, so

```math
 2^{P-1}\le 2^{Q+P-\alpha R/8}.
 \qquad (10)
```

This is impossible at the assumed price since $`\log r=o(r)`$. This proves the claim. Neither the earlier choices of targets nor the background are purchased as extra answers.

## An alternative for arbitrary address orders

There is also a test with **no bin order condition**. Suppose that at a fixed cheap background, for every formal answer string, at least $`\alpha N`$ owners with one private input ignore that bit at their current predecessor settings. Suppose the number of ordered pairs of candidate owners with a nonempty directed path from the first to the second in the cut graph is

```math
 o(ND/r)=o(N n^2).
 \qquad (11)
```

Then the same lower bound holds. Use the affine samples without random backgrounds. Instead of suppressing multiple hits in triples, suppress both ends of every sampled comparable pair. Expected deletions are $`o(ND/r)p^2=o(R)`$, up to a factor of two. For a fixed string the ignored positions are known before sampling, so the second bound in (9) gives a common choice hitting $`\Omega_\alpha(R)`$ of them for every string after deletions. Keep only sampled candidates. The remaining owners are pairwise incomparable. Whatever their data, no varied raw bit can change the predecessors at any of these owners. Consequently the ignored bits can vary jointly and (10) applies. Use a constant background or one costing $o(s)$ per block so the lookup fits. This argument tolerates growing ancestry and any assignment of positions to owners.

For example take $`y_i=(x_i\oplus y_{a(i)})\land\neg y_{b(i)}`$, with each state serving once in each predecessor role, away from $o(N)$ defects and their incident wires. At the all-ones raw word, every interior $i$ has at least one one among $`y_i,y_{a(i)},y_{b(i)}`$. Thus at least $`(N-o(N))/3`$ states are one and each such state in the second role erases its successor's private bit. This proves the premise regardless of actual answers. In particular even arbitrarily relabeled layers of depth at most $`\lfloor\log n\rfloor`$ with two exits per state meet (11) since each state reaches $O(n)$ others. The sign failure in [the local test](reset.md#long-dependencies-and-the-first-sign-failure) can therefore coexist with a global obstruction.
