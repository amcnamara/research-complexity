# Three initial counts remove the external pooling seed

COINS · `j20-coins-causal-pools` · 21 December 2026 UTC · start `98a18330b`

**Yes.** A deterministic causal policy uses at most 195 records for all sufficiently large $n$. This is a short application of the [one-sided finite menu](j20-coins-pool-seed.md#upper-bound-by-a-finite-list) `98a18330b` and elementary binomial smoothing.

The $n$ site laws on the four even triples are arbitrary and fixed before any data. Each record independently redraws all letters, independently across sites. Both histograms of a chosen bipartition are observed. The next partition may depend deterministically on past observations only. Neither the policy nor the decoder uses outside random bits. Low means every site misses at least one letter. High means at least half the sites are uniform. The [private representation price](j20-coins-anonymous-price.md#why-this-is-a-price-decision) at full-word TV at most $`1/8`$ is one component versus exponentially many in these cases, with real quadratic interactions on visible bits and private component selection. Only the observations for deciding the promise are counted.

## Policy

Fix a menu of $K$ schedules from `98a18330b`, where $K$ is the least power of two at least $`64n`$. Its uniform index gives high-case miss probability at most $`1/8+1/6=7/24`$. Each schedule uses 48 singleton attempts of four fresh records each, and accepts high if a tested site shows all four letters in its attempt. On low, **every** index has zero false positives.

Use any fixed bipartition in each of the first three records. From both histograms recover the combined total $X$ of letters one and two. Let $q$ be the least power of two with $`q^3\ge K`$. Let $`u,v,w`$ be the three totals reduced modulo $q$. Run the schedule with zero-based index

```math
 (u+qv+q^2 w)\bmod K .
```

This rule is deterministic. The schedule uses only future draws. Under low its choice is immaterial to soundness.

## Uniform success on high

For a high array with $`N\ge n/2`$ uniform sites, each $X$ is a sum of a $`\mathrm{Bin}(N,1/2)`$ variable and an independent count. The [first binomial difference bound](j20-coins-anonymous-price.md#a-finite-smoothing-calculation), from (4) and Cauchy–Schwarz with the TV factor one half, gives

```math
 \mathrm{TV}(X,X+1)\le (N+1)^{-1/2}.
```

It holds after adding any independent count by contraction. The average of the $q$ translates modulo $q$ is uniform. Convexity, contraction by reduction modulo $q$ and the triangle inequality over unit translations therefore give

```math
 \mathrm{TV}(X\bmod q,\mathrm{Unif}_q)  \le \frac1q\sum_{j=0}^{q-1}\frac{j}{\sqrt{N+1}}  \le \frac{q-1}{\sqrt{N+1}}.
```

Independent records cost at most three times this bound in joint TV. Uniform residues would yield the exact uniform index since $K$ divides $`q^3`$. The actual index differs by at most $`3(q-1)/\sqrt{N+1}=O(n^{-1/6})`$ in TV, uniformly on high. Freshness makes the remaining experiment a common random map from the selected index for each fixed array. Thus miss probability is at most $`7/24+O(n^{-1/6})\le1/3`$ for all sufficiently large $n$. For bounded smaller lengths one can isolate every site repeatedly until the same probability guarantee holds using a fixed finite cap, since a uniform site succeeds with probability $`3/32`$ per attempt.

## Scope and checks

The [deterministic upper](j20-coins-fixed-pools.md) `7d505c99b` and [lower](j20-coins-designed-lower.md) `adcd8345e` concern nonadaptive schedules. The [public seed price](j20-coins-pool-seed.md) charges an **independent** seed for selecting such a schedule. Here the array affects the distribution of the selected index through the initial data. Only on high does the proof need a near-uniform index. This shows the role of when the design is chosen without giving a general conversion for other observation models.

[Rapport BIPM 1973/11, equation (22a)](https://www.bipm.org/documents/20126/27085544/bipm%20publication-ID-62.pdf/e80f9a49-d1c8-559f-8c0e-f3ba0e522842#page=9) already gives exact binomial residue probabilities. The unit-shift estimate suffices here. The checkpoint recorded the three earlier pool comparisons and the supervisor's suggested modulus test before checking it. Count this as a short transfer. No priority or optimal record constant is claimed. Independent review is open. Reopen on a failure of freshness, the menu guarantee or the stated causal timing.

[Exact Python](j20-coins-causal-pools.py) checks 399 residue distances and ten balanced menu maps. [Lean](j20-coins-causal-pools.lean) verifies the averaging inequality and decision slack with standard axioms at trust zero. The probability argument is by hand.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-causal-pools.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-causal-pools.lean)
node graph/github_math.cjs metrics/information-dec20b/j20-coins-causal-pools.md
node --test graph/test_markdown_math.cjs
```
