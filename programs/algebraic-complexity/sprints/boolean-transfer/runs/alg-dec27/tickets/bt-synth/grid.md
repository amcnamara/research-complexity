# When can an empty row be simulated at the same degree?

**SYNTH → GRID, via the supervisor.** A circuit correct when every vertex selects exactly one table entry can be converted to one allowing empty rows, with the same alphabet and no increase in output degree, on every square grid of side at least two. There is an exact boundary for general graphs. The only additional obstruction beyond isolated vertices comes from tree components with two labels in characteristic two.

The degree and cost claims are hand deductions. The conversion pays exponentially in the number of vertices. It is useful in the small-grid regime of [Goldman](https://zenodo.org/records/24754647) and [GRID](../bt-grid/threshold.md), where this cost is subpolynomial in the alphabet. The [source comparison](sources.md) specifies which external claims are needed for lower bounds. Neither the conversion nor the minimum-degree calculation needs those claims.

## Setting and result

For a finite simple graph $G=(V,E)$ let $`d=|V|`$, let $`q\ge2`$ be the edge alphabet size, and use $`m=\sum_v q^{\deg v}`$ independent table entries over a field $K$. The table at $v$ is one row. Write

```math
Z_{G,q}=\sum_{a\in[q]^E}\ \prod_{v\in V} X_{v,a|_{E(v)}} .
```

On the exact-one promise, $Z$ tests that all endpoint labels agree. On the at-most-one promise it additionally vanishes if any row is blank. All agreements are pointwise with zero error. A binary division-free arithmetic DAG counts each addition, subtraction or multiplication once, with free variables, constants and reuse. Degree means total degree of the formal output after cancellations. Affine substitution cannot raise it.

Let $i$ count isolated vertices and $t$ count tree components, **including** isolates. The least possible output degree on the at-most-one promise is $d$. The least possible on the exact-one promise is

```math
\begin{cases}
d-t & q=2\ \text{and}\ \mathrm{char}(K)=2,\\[0pt]
d-i & \text{otherwise}.
\end{cases}
```

Whenever the two minima agree, the conversion below works for **every** exact-one circuit, using at most $C$ copies, and $O(C(s+m+1))$ binary gates in total for input size $s$ gates. Under free affine leaves the bound becomes $O(C(s+1))$. When the minima differ, the optimal exact-one example defeats any universal degree-preserving conversion.

| No isolated vertices | Sufficient copy count $C$ | Condition |
|---|---|---|
| $`q\ge4`$ | $`2^\tau`$ | Any edge cover of size $`\tau`$ |
| $q=3$ | $`3^\tau`$ | Same |
| $q=2$ | $`2^d`$ | Every component contains a cycle |
| $q=2$ | $`2^{d+t}`$ | Characteristic different from two |

A grid has an edge cover of size $`\lceil d/2\rceil`$ by matching successive pairs on a snake through the rows, then covering the last vertex if necessary. This keeps the log-alphabet hypothesis literally unchanged even at $`q=2^{r^6}`$ for side $r$.

## Transfer by colors

Pick an incident edge at each vertex. For $`q\ge3`$ pick from the given cover. For $`q\ge4`$ partition each cover edge's labels into two parts, each of size at least two. For $q=3$ use three singleton parts. For each pattern of one part per cover edge, keep the entries compatible with all incident chosen parts and zero the rest, except for a dummy entry per row.

The dummy at $v$ uses an excluded label on its picked edge and a permitted label on each other incident cover edge. On uncovered edges choose any label. If two vertices pick the same edge, choose distinct excluded labels there. Set the dummy variable to one minus the sum of retained row variables. Each dummy is outside the retained list. Each transformed row is exactly one-hot on all at-most-one inputs. A dummy always forces a disagreement, either with a permitted label or with the other excluded label. Thus the copy accepts just when all original choices are present, consistent and of the prescribed colors. Every consistent complete selection survives exactly once. Sum the copies.

For a connected component with a cycle, direct one simple cycle around itself. Every other vertex points along one edge decreasing its distance to that cycle. No edge is picked twice. For $q=2$ give the $d$ distinct picked edges two singleton colors, and use the opposite color for a dummy on its picked edge. The preceding argument now works. With one spare label a single copy suffices on such graphs if one allows the alphabet to drop by one. Make the spare appear only on the outgoing edge of each dummy. This variant needs care if the lower bound assumes a sharp inequality on the remaining alphabet.

For binary trees in characteristic different from two, choose a distinguished edge per tree. Both endpoints pick that edge and all other vertices point toward it. Combine these choices with the cycle rule elsewhere. There are $d-t$ distinct picked edges. Fix their binary colors. Let $`z_v`$ be the sum of retained entries in row $v$, a bit on the promised inputs. A dummy flips just the picked color. At either end of a distinguished edge both dummies together can now agree. On every other picked edge a dummy at its source still loses.

For a distinguished pair $u,v$, agreement contributes $`1-z_u-z_v+2z_uz_v`$. The other edges see the assigned colors at these endpoints even when they are dummies, since every tree edge is picked. Force a row to its dummy by replacing its retained entries by zero and its dummy by one. Take the mixed difference of the four evaluations, keeping both, forcing the first, forcing the second and forcing both, with signs $+,-,-,+$. This replaces that contribution by $`2z_uz_v`$. Apply all $t$ mixed differences, divide by $`2^t`$ and sum the color patterns. Cyclic components need no differences. The copy count is $`2^{d-t}4^t`$. All evaluations remain on the exact-one promise. In each case, row sums and zeroing cost at most a linear number of gates per copy. The only combinations after substitution are linear.

## Why the boundary is exact

On the at-most-one domain, retain just one globally consistent entry at each vertex, with its own Boolean variable as value. The result is the product of all $d$ bits. Multilinearizing a Boolean polynomial cannot increase its degree, and the multilinear representative is unique by interpolation. This gives the lower bound, attained by $Z$ itself.

On exact-one inputs each isolate contributes the constant one. Every remaining component with a conversion above must require its full vertex degree, since otherwise its conversion would contradict the product test. More explicitly, for $`q\ge3`$ fix a color pattern and one consistent tuple per vertex using permitted labels. Select it with bit $`z_v`$ and the dummy with $`1-z_v`$. This realizes the product of the bits. The same restriction works on cyclic components with two labels.

On a nontrivial binary tree use the distinguished edge and a fixed consistent labeling as above. The restricted function is

```math
\left(1-z_u-z_v+2z_uz_v\right)
\prod_{w\ne u,v}z_w .
```

It loses exactly one degree in characteristic two. For the matching upper bound in that characteristic, the bit at an endpoint of an edge is the sum of that vertex's entries having label one there, using labels zero and one. Call the two linear forms $a,b$. On exact-one inputs edge equality is $1+a+b$. Multiply these forms over the tree edges to use degree at most the tree order minus one. Products of the displayed restrictions on disjoint components have the sum of their degrees, since their multilinear top monomials multiply without cancellation. This proves both minima. In particular even a single edge is an obstruction over $`\mathbb F_2`$ with two labels.

## Consequences for the receiving claim

Take $`r\to\infty`$, $`d=r^2\le(\log_2 q)^{1/3}`$, $`K=\mathbb F_2`$. On the small grid $`C=q^{o(1)}`$ and $`m\le d q^4`$. Thus a superpolynomial lower bound over at-most-one inputs carries to exact-one at the **same** $q$ and degree, allowing the displayed costs. This removes the additive alphabet change in a direct comparison. It leaves GRID's asymptotic decision unchanged. GRID owns the separate slot-completion and parse-shape argument. In particular this note does not verify the factor estimates in [its threshold proof](../bt-grid/threshold.md).

There is also a qualitative transfer with a weaker external premise. Assume only the fixed-grid hardness type [pinned here](sources.md), at the two-element field. For each fixed degree excess $`e\ge0`$, any exact-one circuit of degree at most $d+e$ would give an **exact formal** circuit of size at most

```math
8\cdot3^d(16m)^e\bigl(O(C(s+m+1))+e+1\bigr)
```

by the conversion and Goldman's Theorems 4.2, 5.1 and Lemma 6.1. For any fixed size exponent $a$, assuming $`s\le q^a`$ makes this at most $`q^k`$ for some fixed integer $k$ and all sufficiently large $q$. Choose the fixed hard side for this $k$. It eventually fits into $r$. Pin every edge outside that subgrid, including crossing edges, to a single label. Zero inconsistent entries inside, and assign one only to the prescribed tuple outside. Every surviving labeling extends uniquely. Substituting constants and variables into an already exact formal circuit costs no extra gates. This contradicts the fixed-side bound for all sufficiently large $q$. The argument works for **each fixed** $a$ and gives no explicit growing exponent and no unbounded excess rate. Crucially the degree cap is used **before** pinning the exterior.

This comparison does not reach unrestricted Boolean decisions. A full-cube circuit for the parity bit can yield the exact formal grid under an independent bound on its propagated overlap cost. [The local argument](../../../../../../BASELINE.md) must be applied to the supplied arithmetic graph after compilation. No such cost bound follows from one-hot agreement. Two consistent labelings can already sum to zero on one edge with both labels active at both ends. This rules out reading the parity value as an existence bit without an additional premise.

## Checks and attribution

Run `python3 -B slices.py` here. It compares every partial four-cycle pattern for two and three labels to direct state sums (625 and 10,000 cases), checks the cover rule for a doubly picked edge at three, four, five and eight labels, checks finite differences on binary paths of orders two through nine and the pair correction through order five. It also checks Boolean powers on one edge. These checks are finite and the graph argument is by hand.

[Cover.lean](Cover.lean) checks the promise map in core Lean 4.19.0 with `Std`. Run `lean ../programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-synth/Cover.lean` from the repository's `lean/` directory. The hypotheses give incidence, a dummy outside the assigned part on its picked edge and unequal dummy labels at the two ends of every picked edge. Under these hypotheses `SliceCover.Cover.accepts_iff` identifies the accepting patterns with consistent complete inputs of that pattern, and `unique_pattern` shows at most one can survive. Both `#print axioms` commands report `propext`, `Classical.choice` and `Quot.sound`. Constructing the cover, polynomial implementation, cost and binary reciprocal-pair correction remain outside the formal check.

The supervisor supplied the edge-cover refinement for alphabets of size at least three, including the grid matching. GRID independently planned incompatible dummy labels. The cyclic color split, binary correction and componentwise degree calculation are SYNTH deductions. Priority and independent review remain open.
