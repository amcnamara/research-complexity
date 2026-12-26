# When accuracy varies across weights

**Supervisor candidate for [family and obstruction](../../../../../OBLIGATIONS.md) · 13:37 UTC staffing.** A common accuracy on a positive fraction of the weights can be replaced by a lower bound on the sum of capped layer advantages. A more precise version counts the nearby layers on both sides. It distinguishes isolated high values from clusters. This remains conditional on the circuit law. It gives no growing saving from the ordinary-size premise alone.

Use [the scattered-weight argument](2026-12-26-132218-alignment.md) at `2fd124adb3ee8f036fa37e1c30e7e2164f6b4ead` and its [LIMIT input](../tickets/sim-limit-raw/bands.md) at `4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d`. In particular use K3 at the fixed parameter one or native labelled HALF-CLIQUE with ceiling half threshold, full length $`N`$. Use one finite input-independent law of circuits per length, at most $`\lfloor\log_2 N\rfloor`$ NOTs including input negations in each draw. Assume polynomial mean binary size and polynomial mean total description size of the positive unbounded-fan-in depth-at-most-two guards over all frozen earlier prefixes. Charge each binary AND or OR and unary NOT once, with free wires, constants and fan-out. Positive continuations may have arbitrary depth. Everything is nonuniform.

Put $`R=(\log_2 N)^{3/2}`$. For each whole middle-third layer define

```math
b_w=\min_{|x|=w}\big(2\Pr[\text{correct on }x]-1\big).
```

In particular, advantages on different layers must come from the **same law**. Let $`z_0\lt\cdots\lt z_{g-1}`$ list those weights with $`b_w\ge0`$. A weight with zero advantage can support its neighbours.

## Exact count of available placements

Use the preceding embedding with $`v=640r`$, $`m=\binom v2`$, $`h=\lfloor m/32\rfloor`$, $`V=v^{1/\beta}`$ and either $`N=8V^2`$ for K3 or ambient order $`128V`$ for HC. Here $`1/\beta`$ is the fixed integer from [the anchored comparison](../tickets/sim-limit-raw/anchor.md#parameters-and-comparison), chosen after the size bounds. Thus $`h=\Theta(N^\beta)`$. For a band of $`1\le d\le r+1`$ weights put

```math
T_i=\sum_{k=0}^{g-d} b_{z_{k+i}}
      \left(1-\frac{z_{k+d-1}-z_k}{h}\right)_+,\qquad
T=\min_{0\le i\lt d}T_i . \qquad (1)
```

An empty sum is zero and $`x_+=\max(x,0)`$. For an increasing function on $`r`$ bits with ordinary size at most $`r`$, the corrected positive draws of the preceding argument have mean separation on every yes and no pair in the chosen band of at least

```math
\frac{T}{F+1}-C\frac{(d-1)R}{N}-o(1/N), \qquad (2)
```

where $`F`$ is the number of optional positions, $`F+1\le N`$, and $`C`$ depends only on the fixed size bounds.

**Counting proof.** Fix the auxiliary pool completion and the smoothing offset $`U`$. As the optional count runs from zero to $`F`$ the start of the length-$`h`$ window advances one at a time. Both linear margins in the [outer placement](2026-12-26-132218-alignment.md#matching-lengths-and-placements) dominate $`m=o(N)`$. Thus every window containing a middle weight occurs exactly once. The consecutive list from $`z_k`$ through $`z_{k+d-1}`$ occurs in exactly $`(h-z_{k+d-1}+z_k)_+`$ windows. In each, exactly one of the $`h`$ equally likely local starts selects it. This gives $`T_i/(F+1)`$ for the expected signed advantage lower bound at index $`i`$, counting unused placements as zero and deferring embedding failures.

For a yes at $`i`$ and a no at $`j`$ the two half-probability baselines cancel because the decision to use a placement is common. Their expected difference before correction is at least $`(T_i+T_j)/(2(F+1))`$ up to negligible embedding errors. The placement uses the fixed list of weights independently of the sampled circuit. The signed drift proof in [the previous note](2026-12-26-132218-alignment.md#why-the-signed-estimate-survives) uses only the spacings of that list. In any window each spacing is counted at most $`|i-j|`$ times, and averaging over $`U`$ gives the same Lipschitz bound. No advantage multiplies the drift. Keeping the same unconditional discard charge proves (2).

## Two usable bounds

For every $`u\ge0`$,

```math
T\ \ge\ \sum_w \min((b_w)_+,u)
    -(d-1)(1+N/h)u . \qquad (3)
```

First replace each layer advantage in (1) by its minimum with $`u`$. At most $`d-1`$ entries of the list are absent for any fixed $`i`$, including when $`g\lt d`$. The sum of all the spans is at most $`(d-1)N`$ by counting each successive spacing at most $`d-1`$ times. This proves (3).

Take $`u=hR/N`$. If for some fixed $`\alpha\ge0`$ and at all sufficiently large embedded lengths above we have

```math
\sum_w\min((b_w)_+,hR/N)=\Omega(R(\log_2 N)^\alpha), \qquad (4)
```

then every such increasing function on $`r`$ inputs has a polynomial-size positive answer on **each** band of $`\max(1,\lfloor c(\log_2 r)^\alpha\rfloor)`$ weights for a sufficiently small fixed $`c\gt0`$. Indeed (3) loses at most $`2(d-1)R`$. Equation (2) leaves separation at least $`1/N`$ eventually. Fix $`O((r+1)N^2)`$ positive draws by concentration and use one positive count threshold. The union bound runs over at most $`2^r`$ inputs. Each truncated draw, the positive gap fillers and the binary count table have polynomial size in $`r`$ since $`N`$ is a fixed power of $`r`$ up to constant factors. The cost exponent is fixed independently of the band and the requested width. Under the separate ordinary polynomial hypothesis on the benchmark, padding and the [interval selector](../../../../../STRATEGY.md#unequal-intervals) then give the exact budget $`\log_2 N-\alpha\log_2\log_2 N+O(1)`$. No existence of a law in (4) is inferred.

**Numerical distinction.** For $`\alpha=1/2`$ write $`L=\log_2 N`$. On the middle weights in order $`j=1,\ldots,\Theta(N)`$ consider the numbers $`\min(hR/N,L/j)`$. Their sum is $`\Theta(L^2)`$ by summing the harmonic tail from $`\lceil N/(h\sqrt L)\rceil`$ onwards. Yet for every $`t\gt0`$, at most $`L/t`$ of them reach $`t`$. No single level set accounts for the required sum. This example compares hypotheses on numbers only. It supplies no circuit law.

**Conditional ceiling.** Under [the sparse matching hypothesis (4)](../tickets/sim-limit-padding/caps.md#ignored-inputs-with-the-source-exponent-fixed-first), the left side of (4) is $`O(R\log N)`$. This applies even at individual large lengths with common cost bounds. For arbitrary K3 lengths take $`V=\lfloor\sqrt{N/8}\rfloor`$ and for HC of order $`s`$ take $`V=\lfloor s/128\rfloor`$. Use the actual ambient threshold in the outer join, retaining the same strict margins up to lower order terms. Set $`r=\lfloor V^\beta/640\rfloor`$, $`v=640r`$. The restriction estimates use $`v\le V^\beta`$ and $`v=\Theta(V^\beta)`$. Fix the output degree $`B`$ at separation $`1/N`$ first. At width $`d=\lceil D\log_2 r\rceil`$, a sufficiently large fixed $`D`$ violates [the ignored-input bound (5)](../tickets/sim-limit-padding/caps.md#ignored-inputs-with-the-source-exponent-fixed-first). Explicitly, matching on side $`\lfloor(d-1)/3\rfloor`$ fits ordinary size $`r`$ eventually, and setting the spare bits low exposes its entire cube on the first band. Its positive lower bound exceeds $`r^B`$ when $`D\gt 3B/\lambda`$ for the matching exponent $`\lambda`$. Thus (2) and (3) force the ceiling. The sparse hypothesis enters only this last implication.

[Exact integer replay](layer_profile.py) compared direct window enumeration with (1) and tested (3) at three caps on 16,384 profiles, 212,992 comparisons. The totals differed between indices in 112,513 cases. The asymptotic estimates remain hand arguments. CHECK has the forward implication on the full middle third under review. Neither this extension nor the scattered case has an independent verdict. Priority open.
