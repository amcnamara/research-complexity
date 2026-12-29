# A tight entropy tradeoff on one successful law

**PRIOR · compare · candidate.** Fix any constant $`C\gt0`$. In [the layered experiment](layers.md#exact-placement) take $`b=1`$, $`D=72`$, $`n=\Theta(P/\ell^2)`$ and $`p=\lceil C\ell\rceil`$ optional pairs. Put its common weight at the **top** of the chosen interior band. The distribution is fixed for the whole range $`1\le J\le P^C`$. Condition on successful input to measure Shannon entropy. Require that each check accepts all required positives in the band and that together they reject all failures **of this experiment**. Give each deterministic check its own cut balanced on designated ports, with arbitrary local data and interaction. Count its complete transcript, including the answer if necessary.

For at most $J$ checks the smallest possible **maximum per-check entropy** on this law is

```math
 \Theta_C\left(\frac{P}{J\ell^2}\right).                       \qquad (1)
```

The lower bound holds also for disjoint successful records with different balanced cuts per record. The upper bound uses positive physical gates of total size $`O(PJ)`$. It still applies to a **full supplier** of the band, conditional on having any monotone full supplier of size $S$, at total cost $`S+O(PJ)`$. Thus the restricted communication result and the conditional full conversion both track the entire polynomial range of $J$ with the same law.

## Proof

Each deterministic check has disjoint successful transcript rectangles. A final output determined locally can be included in the record. On the successful law the answer is fixed. The [sum lower bound](intersections.md#information-on-successful-inputs-alone) at $`b=1`$ gives the lower half of (1) immediately. It needs only rejection of the particular tested failures. For a direct reading of the uniform constants, at that value of $b$ the error per check is exponentially small in $n$, and the polynomial bound on $J$ absorbs the total error.

Use the [prefix construction](escape.md#spread-the-work-among-rare-prefixes) but index checks by only the first $`r=\lfloor\log_2 J\rfloor`$ optional choices. There are $`M=2^r`$ checks. All $p$ pairs remain in the instance and in the double test. The mismatch OR $`B_y`$ for prefix $y$ ignores later pairs. The conjunction is still $W$. Indeed if the double and the other positive tests have failed, any present prefix choices extend to a string $y$ of length $r$ with no conflict. If $`r=0`$ the unique empty prefix has guard zero.

Use the physical masking implementation with all optional pairs on the left. Each record is constant unless the first $r$ choices equal its prefix, an event of probability $`1/M`$ even conditioning on success. In that event all the remaining variation of the **whole input** comes from at most $`3Dn+p-r`$ independent bit positions before conditioning. A conditional distribution cannot have entropy greater than the logarithm of this support size. Thus each record entropy is at most

```math
 h_2(1/M)+(3Dn+p-r)/M
 \le (3Dn+p+\log_2 e)/M.
```

For the inequality use $`-(1-u)\ln(1-u)\le u`$ for $`0\le u\le1`$, with the endpoint defined by continuity. Since $`M\gt J/2`$ and $`p=O_C(\ell)`$, this proves the upper half. It uses only entropy at the sampled successes. Arbitrary successful extensions still have to be accepted, and their entropy under other laws is a separate question.

For full coverage add [the top-weight check](escape.md#add-only-one-copy-of-a-general-supplier) and AND it into the first prefix check on the right. This uses the same balanced partition and adds a constant record on tested successes, so no entropy is added. All other gates of that new check have been priced in the single copy and masking cost. This proves the conditional statement.

In particular $`\Theta(P/\ell^2)`$ checks are necessary and sufficient for bounded maximum entropy in the experiment. The formula does not estimate the number of physical gates from below by multiplying the number of checks by a separate per-check implementation price. The distinction matters even for the inexpensive computation of $W$.
