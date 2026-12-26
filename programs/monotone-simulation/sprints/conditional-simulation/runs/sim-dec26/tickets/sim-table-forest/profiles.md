# Which degrees are available?

Compare [SYNTH at c7c803965, (10)–(11) and (18)](https://github.com/amcnamara/research-complexity/blob/c7c80396562a122d7daeecb4c1be98ed8f85a1b6/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-carriers/degrees.md) with [the early star comparison at 7dec1e54f](incidence.md). Keep the one-forest decision in [TABLE at 9d3a41d80, (16)](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/forest.md#the-condition).

**The TABLE test does not preserve the labelled degree profile.** Three degree counts occur in different places.

* The input vector $`d(Y)`$ gives every vertex degree in the labelled graph. SYNTH (11) requires one winning entry for **all** low true graphs with this vector. The accepting proof in that entry may depend on the individual graph.
* The degree $`\deg_E(c)`$ in (25) counts fixed priced positions at a center. It is independent of every input. The prefix classification concerns what is legal for **every** reply string.
* The degree in (20)–(22) counts actual negative replies so far. Whether another probe is admissible depends on this individual trace. Computing it does not require learning the rest of the input.

The one-forest adverse laws permit the entry to depend on the **whole** low graph. They also apply when selection is restricted to $`j(d(Y))`$ within the same fixed polynomial list and one-forest method. A fixed polynomial menu suffices for the union bound. There is no conclusion here for a menu on incompatible forests. In particular no common law of labelled degrees across different center placements is obtained.

## Same degree vector, different next probe

Here is a concrete test even at the densities of SYNTH (10). Outside a fixed $K$-clique choose four labels $`c,v,s,t`$ and five more $`f_1,\ldots,f_5`$. In one graph include $`cv,st`$ and omit $`cs,vt`$. In the other reverse these four choices. Keep every $`cf_i`$ absent. Fill the two graphs identically elsewhere to any allowed central weight, possible at large order since the clique occupies about a quarter of the positions and only constantly many other labels are fixed. Both graphs are true with the same labelled degree vector.

Use a single priced star at $c$. Read $`cv,cf_1,\ldots,cf_4`$. These five addresses are legal in both graphs for the factor-16 rule by (21), with $`H_0-t_{\mathrm{read}}\ge5`$ for the unread threshold $`t_{\mathrm{read}}`$. The next address $`cf_5`$ is admissible in the first graph and forbidden in the second. There are four and five prior misses respectively. The choice of which entry must win in SYNTH (11) is still allowed to be the same. Its internal proof and reads can differ. This switch only tests trace information.

## Conditioning issue for the low laws

If the entire graph outside $F$ is already known, then at any oriented leaf $u$ of the forest the unknown incident bit is exactly

```math
 d_u(Y)-\deg_{Y\setminus F}(u).
\qquad (28)
```

Consequently revealing $`d(Y)`$ as extra **free input** to an arbitrary read rule can reveal every hidden bit used in (9). In (10)–(13) an active swap preserves both rail counts on each pair but changes the labelled degrees of its two distinct leaves. Conditioning the orientation law on the labelled degrees would invalidate the independence argument. Giving a single choice among a fixed polynomial number of rules according to $`d(Y)`$ remains covered. A signed circuit that derives a degree vector from paid reads must be tested with their actual costs. Nothing here requires computing the index in SYNTH's nonuniform transfer.

## The guarantee in the minimum-degree control

Write $`\delta=w/N-1/2\ge0`$. With the notation of SYNTH (18),

```math
J=V(V-1)\delta+
\begin{cases}
V/2 & V\text{ even},\\[0pt]
0 & V\text{ odd}.
\end{cases}
\qquad
\frac{\lfloor J/(K-1)\rfloor}{V-1}
=2\delta+O(1/V).
\qquad (29)
```

For $`\delta\ge cN^{-\sigma}`$ and $`\sigma\lt\min(\gamma,1/2)`$ the displayed upper guarantee is at least $`(2c-o(1))N^{-\sigma}`$, larger than $`N^{-\gamma}`$. Thus the low-density estimate alone does not certify (11) at (10). This is **no lower bound** on the actual price of its best proof. The comparison supplies no new profile construction.

[Degree switch and rounding controls](profiles.py)
