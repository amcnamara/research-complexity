# Keeping the frequent labels without learning the old choice

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · author construction.** In [the moving-set lift](moving.md) at `576babf1285f0a4ad9e58187ee1ba20808aba320` the fixed labels had to be frequent given the **entire old block**. This requirement can be removed even if the block determines the fixed set. The two sufficient conditions below have different merits. One allows any old block distribution. The other permits individual old labels to determine the fixed set.

## Scope and prices

Retain the setting of that note, with $`R=s^3`$, $`r=s+2`$, $`k=3R`$, $`n=2R-2r-1`$, $`h=3r`$, $`v=|V|\ge R`$. The fixed set $`F\subseteq U`$ has size $`R-r+1`$ and the old block $`O\subseteq V=[k]\setminus U`$ has size $h$. Draw $`F,O`$ jointly, then choose $i$ uniformly from $O$. Include $F$, $i$ and $s$ labels from the complement of $`F\cup O`$ at density within $`1/(64k^6)`$ of uniform conditional on $`F,O,i`$. Only the [registered fields](../../../../MODEL.md#the-registered-test) are given. Assume

```math
                    \Pr(x\in F)\ge 1/2 \qquad(x\in U).
```

Each of the following suffices for a polynomial lift, with no bound on the number of hidden contributions.

1. **Short exclusions.** The same inequality holds conditional on the choice of $i$ and on $O$ avoiding any specified set of at most 19 other labels, whenever the conditioning is possible.
2. **Spread of old labels.** For some fixed $`0\lt\delta\le1`$,
```math
                   M=\max_{y\in V}\Pr(y\in O)\le s^{-1-\delta}.
```
No conditional assumption on $F$ is needed in case 2. There is a quasipolynomial lift if the bound on $M$ is weakened to $`1/(s\log^6 s)`$.

For example take $`|U|=2(R-r+1)`$ and split it into halves. In case 1 choose $O$ by independent fair choices from $h$ disjoint pairs in $V$ and use parity to decide which half of $U$ is fixed. Any allowed short conditioning leaves a free bit. In case 2 choose a fair half of $V$ (two parts as equal as possible), draw $O$ uniformly within that half and fix the corresponding half of $U$. Then $`M=O(s^{-2})`$ but knowing even $i$ determines $F$. Both examples violate the earlier conditional hypothesis on the displayed law. The lift works whenever **some** law of the asserted kind supplies the pairs. The extra-label law may depend on all these choices.

As before, find $U$ by the singleton threshold $`1/2`$, since exterior singletons are at most $`1/h+2s/n`$. Use zero separately. All slots have singleton floor $`1/12`$, cost $`O(k^2+\sum_{j\le24}\binom kj)`$ inequalities each by [the safety proof](moving.md#safety-and-cost) with twelve replaced by twenty-four in the small tests, and a single sum to the actual input. The generation, coefficient precision, entry checks, gates and tie rules there apply. For case 1 use its list of degree 24 designs on $`V\setminus\{i\}`$ for every $i$. For case 2 take $`b=\lceil25/\delta\rceil`$ as a fixed integer, or $`b=\max(25,\lceil\log_2 s\rceil)`$ for the quasipolynomial version. For each $`1\le l\le s+1`$ generate **one** weighted design through degree $`2b`$ on $l$-sets of $V$ and use the supports $`U\cup T`$ for all samples $T$. This costs at most $`(s+1)\sum_{j\le2b}\binom kj`$ slots. Both lists can be used together by adding all slots to the same system. All designs have [deterministic generation](design.md#deterministic-lists) in polynomial time in their indicated budgets. The integer $b$ is a size parameter of the lift. The generator receives no probabilities or exclusions. Use all masks at the finitely many small sizes if necessary.

## What deleting a few samples costs

Use [the moment repair](design.md#exact-repair-after-filtering) with $`e=1/(64(v-1)^6)`$. Conditional on $`O,F,i`$, first count the number of extra labels outside $U$, then choose the inside extras, using the uniform reference law and carrying the density as a multiplier. The count probabilities depend only on sizes. Given count and inside extras the reference outside extras are uniform on $`V\setminus O`$.

For a design on the $`v-1`$ positions other than $i$, of strength at least 24 and sample size at most $s$, the error in each containment through four after avoiding $`O\setminus\{i\}`$ and dividing by its uniform avoidance probability $p$ is $`O(s^{-20})`$. This is the degree 20 truncation estimate since $`p\ge1-O(1/s)`$ and $`s(h-1)/(v-1)=O(1/s)`$. One may discard **any** further reference mass $`O(s^{-20})`$ before division. The error stays below $`e=\Theta(s^{-18})`$. Thus each needed outside pair vector within $e$ of uniform still has an exact representation, with surviving multipliers in $`[1/2,3/2]`$ relative to the reference weights divided by $p$. Mass and singletons are recovered as well. For zero or one extra use direct weights where these samples arise. All corrections are existence witnesses in the joint lift.

## Short exclusions

Fix the old choice $i$ for this argument. For an outside sample $T$ on the other positions call it bad if avoidance of $T$ by $O$ is possible but some $`x\in U`$ has

```math
                   \Pr(x\in F\mid i,\ O\cap T=\varnothing)\lt1/4.
```

For each prefix $`H\subseteq T`$ of size below 20, conditional on $i$ and avoidance of $H$ the chance to **hit** $T$ with $O$ is at least $`1/3`$. Indeed if avoidance of $T$ has conditional probability $a$, the frequency of that $x$ is at most $`a/4+1-a`$ and at least $`1/2`$.

Independently of the design draw a sequence of 20 distinct labels. Starting with empty $H$, resample $O$ conditional on $i$ and avoiding $H$, then append a uniform member of $`O\setminus\{i\}`$ to $H$. If a conditioning is impossible, complete the sequence arbitrarily without repetition. For every bad $T$ the chance the entire sequence lies in it is at least $`[3(h-1)]^{-20}`$ by the previous paragraph. In reverse order, the chance the design contains any fixed such sequence is at most $`(s/(v-1))^{20}`$ by its strength. Averaging shows that the design mass of **all** bad samples is at most

```math
                  \left(\frac{3(h-1)s}{v-1}\right)^{20}=O(s^{-20}).
```

This has no factor for the number of possible deficient labels. There are no bad samples of size below 20. Discard the bad samples and apply the repair for every $O$ on the same remaining list. In a surviving slot with nonzero mass, the reference distribution on $`O,F`$ is exactly conditional on $i$ and avoidance of $T$, since the reference count probability and $p$ are common. Averaging the multipliers over inside extras can change the lower frequency by a factor of at most three. This gives the claimed floor through $F$ alone. All exterior members of the support are certain.

## Spread of old labels

Here even fixing $i$ can permanently lose half the fixed labels. Instead let $T$ include that choice and all outside extras together. To do this we first ensure the outside sample is large, and then control the bias of the **one-hit event** rather than conditioning on which position was the hit.

**Removing short samples.** For each $`O,F,i`$ independently in the proof, start with the actual distribution on the $n$ pool labels. Under the uniform law the number $J$ of inside extras satisfies

```math
            \mathbb E\,2^J
              =\sum_{j=0}^s\binom sj\frac{(|U|-|F|)_j}{(n)_j}
              \le 1.51^s
```

for large $s$, using falling factorials and $`v\ge R`$. Thus the mass with fewer than $`s/4`$ exterior extras is exponentially small, also after the stated tilt. Delete it. On the remaining **actual** weights use the same pair Gram correction on the whole pool, targeting their original pre-deletion moments. The Gram entries differ from uniform by at most $`1/(64k^6)`$ plus exponentially small error, so the inverse norm is at most $`2n^4`$ as in [the repair](design.md#exact-repair-after-filtering). The moment discrepancy is exponentially small, hence the correcting factors differ from one by exponentially little. The resulting law has exactly the old mass, singletons and pairs. On every remaining sample the density is now within $e$ of one, since $`v\le 2R+O(s)`$ and $`k=3R`$. We can therefore still use reference count and inside probabilities as above, with small density multipliers and only the retained counts. No tiny positive mass is silently dropped from the output.

**One-hit estimate on a common list.** Write $`s/4\le l-1\le s`$ for the count of exterior extras. Set $`\alpha=l/v`$, $`\mu=\alpha h=\Theta(1/s)`$ and $`J_T=|O\cap T|`$. For each $T$ form in the proof only

```math
 \begin{aligned}
      Z(T)&=\mathbb E J_T, &
      Z_x(T)&=\mathbb E[\mathbf1_{x\in F}J_T], &
      B(T)&=\mathbb E[J_T(J_T-1)] .
 \end{aligned}
```

Here expectations are in the joint hidden law. Exclude a sample if $Z$ differs from $`\mu`$ by more than $`\mu/16`$, if some $`Z_x`$ differs from $`\mu\Pr(x\in F)`$ by more than $`\mu/16`$, or if $`B\gt\mu/16`$. For every other sample

```math
 \Pr(J_T=1)\le 17\mu/16,\qquad
 \Pr(x\in F,\ J_T=1)\ge Z_x-B\ge6\mu/16 .
```

The subtraction handles multiple hits including correlated groups. Hence each fixed label has conditional frequency at least $`1/4`$ given exactly one hit.

**Cost of the exclusions.** All moments used next have degree at most $`2b`$ on inclusion bits, so the uniform calculation holds for the generated design. Each $Z$ or $`Z_x`$ is the sum on $T$ of weights $`\theta_y\in[0,M]`$ of total at most $h$. For the centered $`2b`$-th moment we can upper bound sampling without replacement by $l$ independent uniform draws. Indeed draw the repeat pattern of the independent draws, then place its distinct symbols uniformly without replacement into a uniform $l$-set. Unconditionally these are exactly the independent draws. Given the set the conditional mean of their weighted sum is its original sum. Apply convexity.

For one independent centered draw the absolute moment of order $`j\ge2`$ is at most $`M^{j-1}h/v`$ by bounding the variance first. In the expansion only partitions into $`a\le b`$ groups of repetitions without singletons contribute. Each partition including its assignments to positions costs at most $`l^a M^{2b-a}(h/v)^a`$. Dividing by $`\mu^{2b}`$ and counting partitions gives a tail at $`\mu/16`$ of at most

```math
                          (32b)^{2b}(M/\mu)^b .
```

For $B$ use its $b$-th moment. Its coefficients on ordered distinct pairs are $`p_{yz}=\Pr(y,z\in O)`$, of total at most $`h^2`$, row sums at most $`hM`$ and individual values at most $M$. A tuple using $a$ distinct labels has inclusion probability at most $`\alpha^a`$. Sum over its ordered edges in sequence, paying $`\alpha`$ for each newly encountered label. At each step both new endpoints cost at most $`\mu^2`$ in total, one new costs at most $`4b\mu M`$, and none costs at most $`4b^2 M`$. Thus the tail for $B$ is at most

```math
                   [16(\mu+4bM+4b^2M/\mu)]^b .
```

For fixed $`\delta`$ the two bounds are $`O_\delta(s^{-25})`$ each. With the stated logarithmic choice they are smaller than every inverse polynomial since the bases are $`O(1/\log^4 s)`$. Taking a union over $`O(s^3)`$ labels gives excluded design weight $`O(s^{-22})`$.

**Restoring every pair.** For a given $i$ keep the design samples containing $i$ and remove $i$ from each. Dividing weights by $`\alpha`$ gives a design on the other $`v-1`$ positions of strength at least $`2b-1`$. Even in the worst case the discarded weight there is $`O(s^{-22}/\alpha)=O(s^{-20})`$. Apply the repair after exclusion of $`O\setminus\{i\}`$ separately for each count, inside configuration and $`O,F,i`$. Each allowed $T$ of original weight $`w_T`$ has reference multiplier $`w_T/(\alpha p)`$ independent of $`i,O,F`$. For fixed $T$ a contributing block has exactly one hit and the probability of choosing that member is always $`1/h`$. Thus when we combine all choices in **one slot** the reference frequencies are exactly conditional on the one-hit event. Relative factors in $`[1/2,3/2]`$ give final floor $`1/12`$. The individual corrections preserve even the joint pairs with $i$ and each inside label, because these were fixed in the corrected slice.

## Checks

[Frequency.lean](Frequency.lean) checks the next-hit inequality, two-order averaging, collision subtraction, frequency estimate and floor transfer. Use [the command](probe.md#checks-and-comparison) with `Frequency.lean`. Five trust-zero reports use only `propext`, `Classical.choice` and `Quot.sound` or subsets. The design, conditioning and high moment proofs are by hand.

Run `python3 -B frequency.py`. [The finite replay](frequency.py) checks 6,305 balanced parity restrictions and 256 adverse completions in a reduced example. With two disjoint fixed sets it removes samples confined to one half, repairs 2,700 conditional pair entries and checks 465 shared slots of minimum frequency $`1/3`$ and all 174 nonzero aggregate pairs. It also finds 666 failures of an estimate omitting the collision term in 2,970 tests. These examples test the mechanisms at small parameters outside the sufficient asymptotic ranges. [The comparisons for the design](design.md#verification-and-sources) apply. The without-replacement comparison is the convex-order principle of [Hoeffding, Theorem 4](https://www.cs.rpi.edu/academics/courses/spring06/random/hoefding.pdf#page=17), with the coupling given above. The improvements here concern the hidden old choice and payment for deletions. Priority and independent review are open.
