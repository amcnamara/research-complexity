# A matching bound when input progress is predictable

The [layout](layout.md) has a stronger property than its total time bound. On well-formed inputs at fixed $`m,b`$, the sequence of work moves and input advances is independent of the data. Values are read and parities update the control, with no branch on them needed before the final answer. A common schedule of physical moves therefore suffices for the upper bound.

For this subclass the optimal order of worst-case motion is **exactly** $`\Theta(m^2/\log m)`$. More generally the obstruction concerns the list of input cursor positions at work crossings, even when many data-dependent schedules are allowed.

## A list test

Use $`d,W,q,g`$ from [the lower bound](bit.md). Fix $`m`$, selector $`b`$ and tile offset $`u`$. Let $`C_{b,u}`$ count the crossings. Write $`Z_{b,u}`$ for the answer and the ordered sequence of directions, post-states and exposed symbols at all crossings. Its length determines $`C_{b,u}`$. Let $`G_{b,u}`$ be the omitted vector of cumulative input counts. Together the two parts specify the original record with no snapshot. We do not give either vector to the machine.

For each fixed $`b,u,Z`$ supply a list $`\mathcal L_{b,u,Z}`$ of at most $`2^{\lambda m/d}`$ possible vectors $`G`$, where $`\lambda=1/512`$. The lists may depend on the machine, length, free preparation and distribution, fixed before drawing the data. There is a constant $`a'_M\gt0`$ such that, outside a fraction $`2^{-\Omega(m/d)}`$ of uniform data pairs, either

```math
\max_b M_b\ge a'_M m^2/d
```

or, for at least half the offsets, some selector has $`G_{b,u}\notin\mathcal L_{b,u,Z_{b,u}}`$. The exceptional sets need not work simultaneously for different list systems.

Indeed set $`c'=\lfloor\gamma m/d\rfloor`$ for a sufficiently small fixed $`\gamma\gt0`$. For either selector the number of short records on the lists across all offsets is at most

```math
U'=2W(c'+1)(6q)^{c'}2^{\lambda m/d}.
```

Choose $`\gamma`$ such that $`\gamma\log(6q)\lt 1/512`$. Then $`\log U'\le m/(128d)`$ eventually and $`c'\le m/(16d)`$. Use the same two tests as in [equation (4)](bit.md#one-exceptional-set-and-one-paid-run), with $`U',c'`$ in place of $`U,c`$. The cost of a concentrated tile is still allowed only in that case. We obtain an exceptional fraction $`2^{-\Omega(m/d)}`$. For remaining data no offset with both crossing counts at most $`c'`$ can have both records on their lists, by (2). If $`\max_b M_b\lt W(c'+1)/4`$, fewer than half the offsets can have even one crossing count above $`c'`$, by summing both costs. This proves the claim since $`W(c'+1)/4=\Omega_M(m^2/d)`$.

For any fixed schedule one vector per offset and selector suffices. Even if the schedule changes, the same conclusion holds if there are at most $`2^{\lambda m/d}`$ possible count vectors per short $`Z`$. The [uniform upper bound](layout.md#uniform-implementation-and-total-cost) meets the first condition and counts total time. Thus a proof demanding an unconditional logarithmic improvement over $`m^2/\log m`$ would already fail on this machine.

## How much variability would a speedup need?

Choose the list of all vectors of conditional probability at least $`2^{-\lambda m/d}`$ given $`Z`$, with arbitrary empty lists at null events. This respects the size bound. Under the uniform data law, let $`P`$ be the probability of $`\max_b M_b\lt a'_M m^2/d`$. Every missed list on a possible record costs at least $`\lambda m/d`$ in negative log conditional probability. Average the list test over the data, both selectors and offsets to get the Shannon entropy condition

```math
\frac{1}{2W}\sum_{b,u} H(G_{b,u}\mid Z_{b,u})
\ \ge\ \frac{\lambda m}{4d}\left(P-2^{-\Omega(m/d)}\right).
```

In particular a uniform speedup by an unbounded factor on a positive fraction of pairs requires order $`m/d`$ bits of variation even after revealing the crossing fields. This condition alone gives no method for using variable input consumption to reduce physical movement. The gap in the unrestricted model is whether accuracy on every input prevents that variation from being useful.
