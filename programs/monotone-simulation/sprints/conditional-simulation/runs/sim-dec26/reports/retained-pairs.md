# A surviving schedule without a bounded feature certificate

**26 December 2026 · sim-dec26 · [reuse](../../../../../OBLIGATIONS.md).** The [moving windows](https://github.com/amcnamara/research-complexity/blob/a2d36e03150bfd6efa9d270c546850f27412fe2f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/windows.md) allow a different circuit for each surviving schedule. Even this freedom fails for the raw guards and bounded comparison certificates in [RANK's paired test](https://github.com/amcnamara/research-complexity/blob/83b013d98e1c1963e6bd3293fcd0208432484bdb/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-covers/slices.md). The point to check is the renumbering after deleting chunks.

Take native HALF-CLIQUE on $`n=\binom v2`$ labelled edges at threshold $`h=\lceil v/2\rceil`$. Fix positive integers $`r,b,D`$. Use a polynomial list of raw conjunction guards and a nondecreasing rank. On each promised yes at its assigned rank require a certificate of the rank lower threshold by at most $`b-1`$ true comparisons from one polynomial pool. These are nonnegative weighted sums of increasing Boolean features of arity at most $`r`$, each edge occurring at most $`D`$ times per comparison. Certificates imply the threshold even on the changed graph. Count the chosen guard as one further comparison. The test concerns exact nonuniform size, even allowing free comparison gates.

For any $`1\le K=o(n)`$ put $`L=rbD+2`$ and consider the ordered pairs of weights

```math
(a_i,c_i)=\left(\binom h2+Li,\binom h2+Li+L-1\right),
\quad 0\le i\lt K .
```

Keep **any nonempty subsequence** of $`p`$ pairs. At its new index $`j`$ require, only at rank $`j`$, a name at most $`a_i`$ on every yes of weight $`a_i`$ and no name below $`c_i`$ on any no of weight $`c_i`$. The rank range is $`0,\ldots,p-1`$. The cover may be chosen after the subsequence.

Run the [prefix argument](../tickets/sim-rank-covers/features.md) for all $`K`$ steps. At original step $`i`$ maintain the original optional-edge invariant and rank at least the number $`j`$ of retained pairs strictly before $`i`$. On an omitted step simply use the uniform fill of $`L`$ fresh optional edges from the skipped-rank case, **even at equality**. The rank need only stay put. Use this fill also on a retained step with rank already above $`j`$. Otherwise the paired test gives a deletion and fill preserving the guard and threshold on a no at $`c_i`$. Its rank must exceed $`j`$ by the name constraint. Restoring the deleted edge gives the next yes at $`a_i+L`$. Both fill rules have the same inclusion bounds as before. The potential budget is charged to $`K`$, so it holds for all sufficiently large lengths. The final rank is at least $`p`$, impossible.

Now feed the original weights in order into the anchor splits of SYNTH (5). They are increasing, so no earlier-high, later-low rejection occurs. Every retained pair is inside its assigned bins and at least one survives. Thus this particular schedule defeats every such cover even with fresh wiring for each schedule. This says nothing against general positive guards or the localization theorem. Eventual ordinary size $`n^A`$ is unnecessary here and the conditional NOT budget is unchanged.

**Verification.** Hand deduction conditional on the paired test's prefix estimates. The following finite check enumerates the abstract rank transitions for 16,369 nonempty subsequences, 196,519 steps. It does not check the graph estimates. Independent review and priority remain open.

```python
from itertools import combinations
runs = steps = 0
for K in range(1, 14):
    for p in range(1, K+1):
        for keep in combinations(range(K), p):
            states = set(range(p))
            j = 0
            for i in range(K):
                assert all(t >= j for t in states)
                # Any weak rise. On an exact retained hit, require a strict rise.
                states = {u for t in states for u in range(t, p)
                          if i not in keep or t != j or u > j}
                j += i in keep
                steps += 1
            assert not states and j == p
            runs += 1
print(runs, steps)
```
