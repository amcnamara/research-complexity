# Can a colour decision bypass a hit?

In the [support model](observations.md#model-and-realization), the requirement to hit a word also follows from the following two-sided decision specification.

* There is one unknown print in $U$. Only two interfaces are exposed. Query the specified red prefix columns on a colour-fixing coordinate permutation of it, or verify a proposed **red** word on the original graph, receiving just its answer bit.
* A given permutation acts on the whole print as in the [gate comparison](three.md#gates-and-completions). On $R$ the columns must have their true values. On blue rows they come from **one fixed total extension**, reused across all calls. The decoder must work for every such extension. It never sees the print or the chosen extension's gates. There is no upper bound on the size of the extension in this lower-bound model.
* Output the colour, with the same probe and proposal budgets. Exact deterministic correctness is required. In particular there is no expectation over permutations.

## A blue print with all permutations distinct

At any $m\ge3$, take the unary proposals

```math
\begin{aligned}
S(x)&=(0,1,x_3,x_3,x_4,\ldots,x_{m-1}),\\[0pt]
P(x)&=(0,0,x_3,0,\ldots,0).
\end{aligned}
```

The first three slots of $S$ are $0,1,x_3$, and slot $i\ge4$ reads $x_{i-1}$. In particular there is no fourth slot at width three. The two fixed points of $P\circ S$ are $s$ and the unit vector in slot three. Their heads are distinct, have second bit one and are blue. Also $P(s)=s$. This is a valid exact-three blue row.

A permutation fixing slot one and preserving $S$ must fix the unique constant-one slot two and the unique self-reading slot three. Among other positions only slot four reads slot three when it exists. Induct along the remaining chain. Thus every colour-fixing permutation gives a **different** print, even with only essential names. Equality of two permuted prints would give a symmetry by composing with one inverse.

## A single completion can match all replies

Suppose a decoder can finish on some red triple with no positive verification. On the orbit of the blue print just constructed, define the extension at the print permuted by $\pi$ to give the supports of the same red triple permuted by $\pi$. This is well-defined by rigidity and does not conflict with any required value on $R$. It is even consistent across all red prefixes and depths. Use the true values on $R$ and complete elsewhere arbitrarily. At fixed width such a table is a total Boolean function, so a finite circuit exists.

Now replay the red transcript on this one blue print. Every query gets the same support entries, and every red word test is negative on both. Determinism forces the same decision. Hence exact colour requires at least one successful test on every red row. Conversely a hitting rule on red gives colour by testing its proposals and accepting on the first hit. Use fixed worst-case caps and defaults for arbitrary replies on blue. Thus the support and list counts apply to this decision model, even if a decoder only needs to output a bit.

The upper bounds can plug in **any** optimal red circuits. The adversary here quantifies over **all** extensions and does not prove that one with these particular off-slice replies is optimal. An unrestricted circuit can also inspect the original proposals, choose a different representation, share gates across calls or avoid the interfaces entirely. These distinctions prevent a lower bound on unrestricted colour size.

## Two proposals really can be necessary with only the mixed entry

For $n=3$ use the three unit words as one hidden set and their three bitwise complements as a second. For $`n>3`$ repeat the first coordinate to fill the extra positions. They are disjoint, all individual positions vary, and each ordered pair of positions from different original coordinates supports $01$ in both sets. For duplicates neither supports it. Thus every $101$ reply is identical on the two sets. Both are realizable by the [unary construction](observations.md#model-and-realization). One proposal cannot hit both. By the blue completion argument one test cannot decide colour either in this model. The [chain bound](refinements.md#a-shorter-comparison-using-only-prefix-101) attains two tests with linearly many mixed probes.
