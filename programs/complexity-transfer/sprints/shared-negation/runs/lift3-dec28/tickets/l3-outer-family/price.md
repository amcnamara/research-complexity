# What is paid when fixing the outer trials

Use the [clean event and exceptions](obstruction.md), [weaker thresholds](thresholds.md), and one fixed mark. All choices are hardwired in the upper bounds. Within the positive supplier only the original mask is supplied. Count every physical binary AND and OR, including output gates, votes, index logic and shared producers, once. Constants, wires, input bits, fan-out and depth are free.

## Exceptional words and advice

Consider $A$ banks of $F$ trials each with surplus $`s=\Theta(\sqrt n)`$, from which an adviser selects a bank **after** seeing the mask. Suppose the selected bank must have a majority clean in (2), or even just one clean trial. By (4) applied to the union,

```math
        AF=\Omega(n/s),\qquad
        \text{advice bits}\ \ge
             \max\{0,\log_2(n/(sF))-O(1)\}.                          \qquad (17)
```

Use maximum length for fixed-length or padded advice. For the event alone this tradeoff is sharp. Take a list of independent trials as in (11), with length the smallest multiple of $F$ above a sufficiently large constant times $`n/s`$. Once fixed simultaneously, split it into equal banks. A strict overall majority implies a strict majority in at least one bank. Its index suffices. This is an existence assertion with advice. A physical circuit cannot use the unknown clean bank for free. For instance computing all banks separately at cost $B$ each and masking their answers by one-hot choice bits costs $`AB+O(A)`$ plus the cost of actually producing those bits. Nonconstant shared gates are charged once whenever they coincide. If an entire one-hot choice is produced by positive gates, two comparable masks with exactly one asserted choice must have the same choice, by monotonicity. Arbitrary advice need not have this property.

If a single fixed bank is patched by enumerating all its exceptions explicitly, (5) forces exponentially many distinct entries already for one fixed smaller word when $`F=o(n/s)`$. Even separately enumerating only the fixed normal tuples still has this problem. A direct test for equality to one specified mask within its own Hamming layer can use the AND over its enabled positions in $`O(n)`$ gates. This cannot certify equality across the interval. A separate word table or a separate bank per tuple gives no polynomial implementation by this accounting. Shared recognition or compressed correction could avoid this enumeration.

There is a stronger way to charge a shared correction. Pick any smaller instance before fixing the large matrix. Clamp the large permissions to one missed restriction given by (4). All still-varying gates of any correct decision, including exception detectors, the bank itself and raw bypasses, now form a positive circuit for that whole smaller problem. Constants can be folded and shared gates counted once. In particular if the bank's supplied signals are all constant on the restriction, the rest alone must solve that problem. A cost claim based only on a small fraction of exceptional masks leaves this obligation unmet. This reduction supplies no new general size lower bound for the smaller problem and does not require online recognition of a missed trial.

## A logarithmic saving in the sufficient trial count

The [common-laws fixing](../l3-common-laws/laws.md) at `0c3d11cfeba262dadb159f21d327160a1b84e977` already uses $`\Theta(n/s)`$ trials. In particular its full per-trial failure bound (3) is at most $`2^{-s/2}`$. Here the chosen $s$ in its first price is a power of $`\lceil\sqrt u\rceil`$ rounded down from $`\max(u^3,\sqrt{n/2^g})`$, where $`u=\lceil\log_2(n+2)\rceil`$. This need not be comparable to $`\sqrt n`$. The last assertion after (12) applies to the actual choice too.

In the [joint-operand uniform calculation](../l3-joint-operands/uniform.md#scaling-the-same-equations) at `bd2be159b5ffb268ebbd1239cb7f2c99da0397fe`, keep [the error estimate before its last relaxation](../l3-joint-operands/width.md#fixed-circuit). For logarithmic widths use

```math
 s=2^{\lceil\log_2\sqrt n\rceil},\quad c_0=2^{64},\quad
 p=c_0s,\quad H=\log_2 p,\qquad
 B=\left\lfloor\frac{s^2}{256p(H+1)}\right\rfloor .
```

Here $B$ denotes the [network budget (29)](../l3-joint-operands/network.md) and $p$ counts versions per trial. Fix a mask. Given the good common event, at most $`n^2`$ possible version failures are independent with individual bounds $`n^{-10}`$. Given the versions, at most $`n^2`$ changes between good endpoints have the same conditional bounds and independence. The estimates concern the static requirements, irrespective of actual reply values. A union over $B$ failures in either class gives $`n^{-8B}`$ in each. The bad-trial bound is therefore

```math
               5(n+1)2^{-s}+2n^{-8B}
                    \le 2^{-\alpha s},\qquad
               \alpha=\frac1{512c_0}.                               \qquad (18)
```

Indeed $`B\ge1`$, $`H+1\le2u`$ and $`u\le2\log_2 n`$ eventually. The floor gives $`s\le1024c_0 uB`$, hence $`8B\log_2 n\ge s/(256c_0)`$. This retains the factor $`\log_2 n`$ in the exponent of the inner tail. No strengthening of the individual version or change guarantee is needed.

Use the least odd $`F\ge16 n/(\alpha s)`$ independent trials. The probability of losing the majority at a fixed mask is at most $`2^{F-\alpha s F/2}\le2^{-4n}`$ eventually. Fix all trials by union over the $`2^n`$ words. Thus $`F=\Theta(n/s)`$ and $`Fp=\Theta(n)`$ suffice for the full good-trial argument, conditional on the cited version, routing and decoding lemmas. This saves a factor $`\Theta(\log n)`$ in actual repetitions compared to the least odd integer at least $`16n/B`$ used there. The saving compares two sufficient counts. Factors already absorbed into the width overhead can conceal it in an exponent bound. It is unrelated to the weaker coverage-only gain in (14).

The outer restriction alone proves optimality **in order** for a proof insisting on clean trials. The individual version and edge estimates do not require a nonuniform mask-by-mask choice of graph. The graph with the sampler guarantee is fixed universally before these trials. An increased constant in $F$ suffices for a failure fraction smaller than one half or a union over an additional linear number of bits indexing a mark, when the inner hypotheses apply.

## Physical circuit charge

For the joint construction keep the [physical counts](../l3-joint-operands/uniform.md#physical-count) with $`R=2^{O(\sqrt u)}`$ for $`16\le g\le\log_2 n`$. This includes all polynomial factors in $u$, the list and label overhead, changes along paths and the code. Per ordinary position per version the upper charge is $`R2^g n(s+n/s)`$. Per renewal per trial it is $`R2^g p n s^2`$. There are $n$ positions and at most $`\lceil n/s\rceil`$ renewals per trial. Including the one-time thresholds, terminal processing, and both levels of output majorities yields

```math
 \begin{aligned}
 S(n,g)&\le R2^g Fp\left(n^2(s+n/s)+\lceil n/s\rceil n s^2\right)
                         +O(n^2+Fp^2+F^2)\\[0pt]
       &\le n^{7/2}2^{g+O(\sqrt u)} .                               \qquad (19)
 \end{aligned}
```

At $`s=\Theta(\sqrt n)`$ each full trial in this accounting costs at most $`n^3 2^{g+O(\sqrt u)}`$. Reducing $F$ by $`n^\epsilon`$ alone with all other guarantees intact would replace $`7/2`$ by $`7/2-\epsilon`$ in (19) for fixed $`0\lt\epsilon\le1/2`$. In particular $`g=\lfloor c\log_2 n\rfloor`$ with fixed $`0\lt c\lt\epsilon`$ would fit a degree strictly below $`7/2`$. Equations (4), (9) and (10) exclude this change for the corresponding universal certificate classes. They do not lower-bound the gate count of producing those certificates, and do not address sharing additional work across the full number of trials.

For comparison, [the common producer and its single decision](../l3-common-laws/record.md) charge their common gates once and $`O(n)`$ private samples plus a positive sorting vote. Their two choices give

```math
 2^{O(u/\log_2 u)}\min\{n^{7/2}2^{3g/2},n^{11/3}2^g\}.              \qquad (20)
```

The small marginal price of a sample cannot be charged in isolation. Both (19) and (20) concern both answers on a full interval with arbitrary nullity. The repetition calculation is a deduction at those candidate pins, without an independent review of either circuit.
