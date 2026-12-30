# Sharp scale for listing the true labels

RED · Strengthening of [the all-price construction](rows.md) · [Checks](layers.py)

The two parameter regimes can be joined. With $`n\ge3`$, $a=2(n-1)$, $q=n(n+1)/2$ and $`k\ge k_0=(n+1)a+2q`$, a single deterministic rule gets the entire $q$-space at all exposing prices for every disjoint external list, fallback and switch. As before this specifies the remaining paths and ports. Its rational indecomposable addition has

```math
O(m^{13}G+m^4(p+1))\ \text{inequalities and sparse entries},\qquad G=m^{O(1)}2^{O(n^3/k)}.
```

With $p=m$ this is polynomial whenever $`n^3/k=O(\log(2m))`$. The same shallow removal, depth and integer precision tests apply. For the more restrictive task of **listing physical truth sets** in advance and hitting even one winning word per external list, the exponential dependence on $`n^3/k`$ is necessary up to constants in the exponent and polynomial factors. This does not lower bound arbitrary extended formulations.

## Avoiding external ports in blocks

Set $`b=\min(n,\lfloor k/k_0\rfloor)`$. Use the first $`b k_0`$ active labels in $b$ successive layers of length $`k_0`$. Block each layer separately into consecutive groups of $b$ labels with possibly a shorter last group.

Discard a whole block when a port of one of its labels occurs among the external rows. Total loss over the layers is at most $2qb$. In the first layer losing at most $2q$ labels, take the first $(n+1)a$ retained labels. There are enough by the choice of layer. This rule is set before the switches and depends only on the external rows.

Apply [the color sweep](rows.md#balancing-the-rows) on **all** $k$ active labels with this selected set. Every change still alters the balance by zero or one because a selected port is never external. Use exactly the same tournament, packing and ordered port assignment as before, measuring chunk endpoints **relative to this layer**. The first physical label remains either inactive or first in its path, with the required binding. All properties used to prove [isolation](rows.md#the-slice-lifts) persist.

## Encoding a path

Each path meets at most twenty chunks of length $4n$ in its layer. Within one chunk, for each of the two color types, the labels given to this path are a consecutive interval of the unspoiled order, or empty. To see this, selection took a prefix of the available labels. The color sweep separates a prefix from a suffix. Then each small chunk of a given type gives all its labels of that type to one path. Each other chunk of that type is read in order, and each path gets one consecutive part of the concatenation. The small cases $`3\le n\le5`$ use consecutive allocation within each type.

So the data in a touched chunk are at most $`\lceil4n/b\rceil+1`$ spoilage bits and two intervals specified by physical endpoints. Retain all unspoiled labels in those intervals. To encode a truth set arising from the root and at most two free paths, concatenate at most sixty such descriptions and take their union. The common layer is one more index. With padding, the count is at most

```math
G=b\left(1+(n+1)(4n+1)^4\,2^{\lceil4n/b\rceil+1}\right)^{60}.
```

Enumerate these strings, keep valid decoded sets of the required sizes and permit duplicates. There is no need to certify that a decoded set arose in an actual layout. Extra slices still use genuine configurations, and isolation uses only the truth count and the pins. The inequality $`n/b=O(1+n^3/k)`$ follows from $`k_0=O(n^2)`$ and rounding. This gives the claimed price after [the same lift accounting](rows.md#price), with at most $k+1$ colorings. Entries, substitutions and uniform printing have the same bit and time bounds with this $G$.

## The opposite bound for explicit lists

Fix any list of $L$ candidate sets of true physical bits, even nonuniformly, before choosing the external rows. Allow the path rule and the winning word to depend on the external rows. Test with the first port of each of $2q$ distinct uniformly sampled active labels, paired in any prescribed order. Every active path must avoid all of these labels. Any possible winning truth set is inside the active set and has at least $a$ true bits because the root is on. For each fixed candidate its success probability is at most

```math
\frac{\binom{k-a}{2q}}{\binom{k}{2q}}\le(1-a/k)^{2q}\le\exp(-2qa/k).
```

By the union bound, even hitting a fraction $`\delta`$ of these tests requires $`L\ge\delta\exp(2qa/k)`$. For constant positive coverage this gives the stated exponent. The same estimate holds for a randomized list independent of the test, using its expected length and averaging. The upper construction uses no randomness.

This test targets one possible resource in the supplied addition. Charging the number of different truth patterns **represented implicitly** would require another argument. The [permutation obstruction](permutations.md) instead charges ordinary lifts under a matching containment condition and arbitrary path permutations.

## Replay

Run `python3 -B layers.py` here. The check forces even the last layer by spoiling enough full blocks in all earlier layers. It tests loss, color balance, exact path sizes, available port counts, encoding and decoding each path without the external rows, and the binomial ratio estimate. Across 1,001 layouts through $n=50$ it checks 77 last-layer cases and recovers 16,081 paths. These are author tests of the additional allocation step. The rest of the proof uses [the original record checks](records.py).
