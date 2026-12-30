# A binary carry still costs height after deleting validation gates

Consider a variant of [the height obstruction](height.md) which omits every explicit check of $\min(b',1-b')$ from the height. Even granting a table with that addition on the same retained set, the transfer still fails if the height includes the actual clipping maxima in the usual high-to-low integer search. This tests a change of computation. The [comparison under general redesign](redesign.md) has no assumption that such maxima survive.

Use [step 1 of the threshold rule](../dense-mixtures/thresholds.md#a-short-certificate-for-all-selectors-together). Shift the desired signed integer range by a fixed integer so that the greedy search starts at zero. At bit $i$, count the units place as zero. Test the higher prefix plus $2^i$. For raw gap $x$ to this candidate times the step in original price units, take

```math
        r=(x+\gamma)/(2\gamma),\qquad\space
        p=\max(0,r),\qquad b'=p-\max(0,p-1),\qquad 0\lt\gamma\le\mu .
```

The integer shift is included in the raw input too. These are two physical maxima. The following bound only charges the **first**.

Choose the cells in [the diagonal test](height.md#forcing-simultaneous-changes-at-tied-prices) so the upper answer $q$ after shifting is a multiple of $2^k$, with $k=\lfloor\log_2 N\rfloor\ge2$. At opposite retained choices the raw inputs in shifted units of price are in $[(q-1)\eta+\mu,q\eta-\mu]$ and $[q\eta+\mu,(q+1)\eta-\mu]$. At each $1\le i\lt k$, the smaller answer $q-1$ tests $q-2^i$ and accepts. The larger answer $q$ tests $q+2^i$ and rejects. This follows by clearing the $i+1$ lowest bits before adding $2^i$. Put $g_i=(2^i-1)\eta$. The accepting gap is at least $g_i+\mu$ and the rejecting gap is at most $-g_i-\mu$.

Write $r_1,r_0$ for the respective normalized arguments. At the **average of the traces**, the first maximum has assigned output $r_1/2$ and arguments zero and $(r_1+r_0)/2$. Its smaller slack is

```math
                \min(r_1/2,-r_0/2)\ \ge\ g_i/(4\gamma).
```

The arguments interpolate linearly in the entire trace even though the two trials use different higher prefixes. With the dual masses of (5), every such maximum contributes at least this much to the unscaled midpoint drop. Thus at some price every good completion has excess at least

```math
           \frac{M d\eta}{4\gamma}\,(2^k-k-1)                          \qquad (23)
```

by the same two-closed-sets proof, summing the geometric series. Use the largest ramp half-width if varying across tests. The units bit was omitted since its change could use the entire linear part of the ramp. With $\gamma\le\mu\le\eta/2$, (23) is at least $Md(2^k-k-1)/2$ for this implementation. Coefficient normalization affects the magnitude of the estimate. This is a **support gap**, with no implied lower bound on the number of inequalities in a new representation.

Even just the strict obstruction extends to any exact-height computation in which these bits are realized as clips of the stated linear arguments in the earlier trace, everywhere on feasible segments. On a tied minimizing segment all gate traces would be affine. Indeed their interpolated trace is feasible for the gate inequalities and has cost equal to the support by affinity of the height there. Equation (5) then forces exact evaluation throughout. But a bit at $i\ge1$ above is constant in a neighborhood of an endpoint and changes at the other endpoint, contradicting affinity. This observation requires the actual behavior between good points. Merely computing the same bits on the retained set need not have this property.
