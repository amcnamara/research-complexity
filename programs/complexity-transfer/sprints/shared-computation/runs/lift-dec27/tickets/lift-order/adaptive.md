# A short certificate can still require a long adaptive search

This test concerns an attempted extension of [the order argument](bound.md). At a vertex one could try to let the next memory depend on both row and table. To find that memory from a source word, query only its decoded bits. Even finding a piece with a limited projection guarantee this way can require many queries. There is a quantitative difference between the existence of a short certificate and a procedure to locate one.

## A column side with many possible certificates

Reuse the exact construction in [clusters.md](clusters.md) with modified parameters. Use binary logarithms and set

```math
g=\lfloor k/4\rfloor,\qquad
L=\lceil(\log m)^2\rceil,\qquad
h=gL,\qquad
a=\lceil(\log m)^4\rceil.
```

All estimates in that construction still apply. In particular $`\log(ah/k)=O(\log\log m)`$, $`h\log m=o(k\log n)`$ and $`h=o(n)`$. For fixed cluster $c$, on each of the $h$ positions there are $`b'=\lfloor m/a\rfloor+(m\bmod a)=O(m/(\log m)^4)`$ available cells. Write $U$ for that row cluster. The ambient row mass of $U$ is $`2^{-o(m)}`$. Split the positions into $L$ groups of $g$ each.

Let $V$ consist of the tables for which in **every** group at least one position has all its available cells zero. Fixing one such position per group gives density at least $`2^{-Lb'}=2^{-o(m)}`$. For each fixed $`x\in U`$, the attainable words on $V$ are exactly the words with at least one zero in every group. Necessity holds simultaneously for all rows. For sufficiency, make one zero position per group all zero and set the other selected cells to the desired bits. All suffix bits are unrestricted.

In particular every pair has a certificate of just $L$ decoded zeros. The corresponding subcube lies in the image of this very row on $V$. No subcube contained in the image can omit fixing a zero in any group.

## What a query procedure would need to guarantee

Fix $`x\in U`$. Allow any deterministic decision tree on decoded bits for this row. It may inspect the public sets and branch in any order. At each reached leaf it returns a subcube containing the incoming word, with fixed coordinates $J$. Require just that on **each** set of at most $g$ coordinates outside $J$ the image of $V$ with the remembered values realizes every bit pattern. It suffices even to allow the witnessing row to vary in $U$. The leaf need not supply a whole subcube of attainable words.

Every such leaf must fix at least one zero per group. Otherwise prescribe ones on the remaining positions of that group. This uses at most $g$ coordinates and contradicts the image condition. A group fixed to all ones would already exclude the incoming word.

On the original product the worst case requires at least $`L(g-1)`$ probes. Answer one to the first $`g-1`$ distinct probes in each group, then zero to the last. Until at least $`g-1`$ distinct probes of a group have occurred there are two possible completions with different unique zero positions in it, so no single returned subcube can serve both. This bound is attained by looking for the first zero in each group and inferring the last if necessary. It grows faster than $m$, although the local test has rank just $g$.

## Robust version

Permit arbitrary row and column deletions of ambient mass at most $`2^{-\delta m}`$ on each side for fixed $`\delta\gt0`$. Some row survives. For **each** surviving row the worst case still costs $`\Omega_\delta(m)`$ queries.

Indeed stop the adversary above after at most $`\lfloor\delta m/3\rfloor`$ queries and answer one on any suffix probes. Some group has two unprobed positions. For each of those possible zero positions make all available cells there zero and set the selected cells in the same group elsewhere to one. Pick one consistent all-zero position in each other group and enforce the transcript. This costs at most

```math
\lfloor\delta m/3\rfloor + Lb'+g\lt \delta m
```

prescribed table bits. Each of the two resulting cylinders is in $V$ and retains a table after deletion. They still require different certificates. This proves the robust bound even if the tree knows the surviving sets. A tree may also depend on the chosen row, which was fixed before the adversary started.

One can expose the cluster at the start by a binary row split and then split columns by membership in $V$. This is legal with arbitrary overlaps allowed. The construction rules out uniform $`o(m)`$ decoded-query bounds for the stated local guarantee, even with small deletions and with the exact original projections. It does not rule out a larger query budget, a different simulation, or the desired lower bound for all graphs. The hard-suffix argument in [clusters.md](clusters.md) still gives $`2^{\Omega(m)}`$ physical nodes on this example with the full Bob domain. The column side $V$ serves as an internal test.
