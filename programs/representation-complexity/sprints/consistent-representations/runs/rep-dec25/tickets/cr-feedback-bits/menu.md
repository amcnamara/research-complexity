# A finite menu rules out subpolynomial feedback

MIX · cr-feedback-bits · candidate hand proof

Use [the early experiment](../cr-rounds/moments.md#model-and-physical-inputs) at `7ffde1e5db965ea69be7d7b0c58b1a3478b3367e`. Write $`N=n^{1/4}`$, $`d=10`$, $`T=n`$, $`\varepsilon=1/N`$. Let $D$ bound worst expected **total** duration. Fix the partition. Conditional on the entire independent tape (including all fresh coins), the message selects one second list, including its length. At most $`2^{b+1}-1`$ strings have length at most $b$, even allowing the length to be observed for free. The decoder may use **all** observations in both batches.

I get the necessary condition

```math
 D(1+b)\ge c nN^3. \qquad (1)
```

Consequently $`D=O(nN^2)`$ forces $`b=\Omega(N)`$. This is the obstruction from the very smallest relevant masses. It also gives a diagnostic for any stronger lower bound.

## Reusing the small-mass test

Use [the paired-cell prior and (11)–(12)](../cr-rounds/lower.md#a-fixed-partition-with-concealed-heterogeneous-blocks) at the same revision. Each of five fair signs orders types A and B in a cell pair. Each cell has $`\lfloor n/180\rfloor`$ active nine-site blocks with an independent uniform five-subset. Let $S$ denote all these subsets. The total active mass is $`4096/N`$. Each sign reversal preserves every active site's leading efficiency times mass and preserves each whole block's mean at every time. Use the parent's block units, efficiencies, damping and uniform filler. We may separate filler counts and include $S$ in the testing record while keeping them hidden from the original protocol.

For squared Hellinger distance $`h^2=\sum(\sqrt P-\sqrt Q)^2`$ compare neighbors with one sign reversed. In one pool with $k$ active sites and $`k_j`$ of them in the reversed pair, let $V_j$ be the sum of scores $4,-5$ for selected and remaining positions of that pair, negating in its second cell. At fixed $S$ the charge is at most

```math
 C\left(\frac{t}{nN}\right)^3
 \frac{k_j}{k}\left(1+\frac{V_j^2}{k_j}\right)
 \le \frac{Ct}{nN^3}\left(1+\frac{V_j^2}{k_j}\right).
```

Omit zero contributions. This uses the count law including the two-deletion remainder in (11). There are two pools per shot. Under the prior, for **each fixed pool** the independent centered block contributions are bounded by an absolute constant, with at most $`k_j`$ nonzero. Thus $`\mathbb E\exp(V_j^2/(C k_j))\le 3`$ for a large absolute $C$ by Hoeffding and integration. The fixed first list costs at most $`CD/(nN^3)`$ in expected squared distance.

## Length and selection

For each nonempty fixed second list $L$ form the average $`U_{j,L}`$ of $`V_j^2/k_j`$ over its pool occurrences weighted by $`t/(2\,\mathrm{duration}(L))`$, using zero for missing terms. Take zero also for the empty list. Jensen first within a list and then over the prior gives, for every tape,

```math
 \mathbb E_S\max_L U_{j,L}
 \le C\log\left(\sum_L\mathbb E_S e^{U_{j,L}/C}\right)
 \le C'(1+b).
```

We only need lists of duration at most $KD$ for a large constant $K$. The maximum is over this part of the menu, including a dummy empty list. In particular this calculation does not require a union bound over individual shots or a bound on the entropy of the record.

Indeed the affinity chain identity charges the conditional squared distance of the second experiments at each common **full** first record times the geometric mean of the endpoint probabilities of that record. Bound this by their arithmetic mean and average over fair signs and the reversed index. In each endpoint expectation, charge two on the event that the selected list exceeds $KD$. This adds at most $`2/K`$ by Markov. Otherwise use the product bound for a fixed list and the displayed maximum. First-record dependence on $S$ is harmless because the maximum already dominates every possible selection at the given $S$ and tape. Integrating gives

```math
 \overline h^2\le 2/K+C_K D(1+b)/(nN^3).
```

The [neighbor testing reduction](../cr-rounds/lower.md#from-tests-to-duration) requires $`\overline h^2\gt1/64`$. In brief, nearest-list decoding on success makes at most $`198/4096`$ fractional sign errors. Even adding $`1/3`$ on failure gives less than $`7/16`$, whereas mean neighbor TV at most $`1/8`$ would give at least $`7/16`$. Taking $K$ large proves (1). The same proof works at zero duration by charging zero to the second experiment.

This bound complements the parent's $`D\ge c nN^2`$ with unrestricted feedback. Replacing a full transcript by its message in the **testing** distance itself could discard information used at decoding and would not prove (1).
