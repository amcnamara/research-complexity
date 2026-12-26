# When one pin per block suffices

**VALUE · cr-minimal · 26 December 2026 UTC · candidate for transfer.** In the [visible four-spin problem](../cr-rate/result.md) the one-block price $C$ is sharp at every fixed whole-word TV tolerance in $`(0,1)`$ if every block has **two physical spins with at most one outside neighbor each**. The two other spins may interact arbitrarily densely. Fields, internal pairs and strengths are unrestricted. The two sparse spins, edges and order can change with the label and length. A more general test, its cost for missed steps, and a boundary on the proof follow.

## One joint law

Use the [entropy support](../cr-rate/single.md) at `44cfc2b0fe188912fd4759b6561f4be0f43aead3`. For the four signs $`X_i`$ of block $i$, let $`Y_i`$ denote its three signs relative to the first. In nats set $`V(X_i)=w_{Y_i}-\ln 2`$. For one quadratic Gibbs law $Q$ on all the visible sites write

```math
f(S)=H_Q(X_S)+\sum_{i\in S}\mathbb E_Q V(X_i),\qquad A(Q)=f([r]).
```

If $Q$ is a shortest violation with $`A(Q)=\sigma\gt0`$, then $`f(S)\ge\sigma`$ for every nonempty $S$. Indeed, **condition on** $`X_S`$ and apply minimality to the remaining quadratic law. The entropy chain rule leaves $`f(S)`$ on the **marginal**. This holds also for minimality inside a class closed under those pins. For each block in a shortest violation, each of its four signs must have an exterior neighbor in the original graph. If one does not, fix any other sign there. Summing out the exterior now adds a function of at most two of the remaining three signs to their quadratic log weight. The one-triple bound then gives $`f(\{i\})\le0`$ since the fixed sign costs at most $`\ln 2`$ in entropy.

This argument works for **any** sign chosen as the pin. On its two fibers the map from the surviving triple to $`Y_i`$ is bijective and transports parity up to a constant sign. Indeed the parity of $`Y_i`$ equals the product of all four signs. On three signs the log contrast with parity is the only restriction on a positive quadratic law. Thus a quadratic on the surviving triple still has score $`H(Y_i)+\mathbb E w_{Y_i}\le0`$ there. This argument uses a physical pin. No edge between relative signs of different blocks is added.

## A simultaneous choice of pins and order

Select one sign per block, called the transversal. Remove these signs from the interaction graph and complete the edges inside each remaining triple. Completion just allows arbitrary internal pairs. Choose an order of the blocks. At each step look only at the triples strictly **later** in this order. For every connected component $D$ on those triples, look at which of the current triple's signs have an edge to $D$.

**Test.** Each such component must miss at least one of the current signs. Different components can miss different signs. If one transversal and order pass, $`A(Q)\le0`$.

Reveal all transversal signs first at entropy at most $`r\ln2`$. In the prescribed order reveal each triple conditional on this transversal and the triples already seen. For each value of this past the current marginal is obtained by summing over the later triples. That sum factors over their components. Each log partition function added to the local log weight depends on at most two current signs. This is precisely the sufficient direction of [Asmussen and Edwards, Theorem 2.3, p. 569](https://www.stat.cmu.edu/~brian/720/week04/asmussen-edwards.pdf#page=4), applied to the remaining pair model with all local pairs allowed. Apply the one-triple bound to each current conditional marginal and sum the entropy chain. Equivalently these steps bound the actual increments of $f$ after conditioning on the transversal. They need no hypothesis that arbitrary block marginals are quadratic. All proofs extend to limits of laws on the permitted supports by continuity.

**Constructing the choice.** Suppose two distinct signs per block each have at most one incident cross edge. Start at any block and pin any one of its signs. Choose a surviving one of its two sparse signs. If this sign has a neighbor at a later, unprocessed block, prescribe that neighbor as the pin of its block and process that block next. Otherwise restart anywhere on the remaining blocks. Inductively at most the next block has a prescribed pin. At each step its selected surviving sign has no later neighbor left after removing the chosen pins. This proves the opening claim. The order and pins are determined from the component graph before any values are observed. With adjacency lists this takes linear time in the input size.

For example, allow a complete graph on the last two signs of every block and a matching between all first and second signs across blocks. No sign has to be isolated. An arbitrarily strong positive matching covers a linear number of disjoint pairs. This class can violate both earlier sufficient tests. With all other interactions zero, match two blocks coordinate by coordinate with strength $`K\to+\infty`$, in disjoint pairs repeated throughout the word. After pinning the first signs the remaining triples approach identical uniform triples in each pair. Their mutual information tends to $`3\ln2`$. For the [signed spectral condition](../cr-rate/spectral.md) at `a235212080d84ad327b9ec69f401b231bdac292e`, even after deleting $`o(r)`$ blocks the rectangular restriction across intact matched partners has linearly many singular values $K$. Within-block adjustments have zero restriction. The positive and negative exceptional matrices above eigenvalue $`.1`$ each have rank $`o(r)`$ by the stated log determinant and trace conditions. The rest including the weak background has norm at most $`.202`$. A vector in the matched subspace annihilated by both low rank restrictions contradicts this bound for $`K\ge1`$.

## Recognizing failure

With pins fixed, removing a block can only split later components and delete edges, so a step that passes on a set still passes on any subset containing the current block. Consequently one may greedily take any passing block until stuck. In particular a fixed transversal admits an order exactly when there is **no** vertex set $B$ of at least two residual blocks with both properties below.

1. The graph on $B$ is connected and stays connected after deleting any one block. Here vertices are triples. A single vertex is connected.
2. Every block in $B$ has all three surviving signs incident to edges into other blocks of $B$.

Such a set prevents its first block from passing. Conversely, in a stuck remainder take an inclusion-minimal nonempty set $B$ in which no step passes. It must be connected, since otherwise any component works. If deletion of $v$ splits it, some component $D$ after deletion touches all three signs of $v$. Restrict to $`D\cup\{v\}`$. Block $v$ still fails. Every $`u\in D`$ still fails as well. All its neighbors in $B$ are retained, and paths connecting those neighbors in $`B\setminus\{u\}`$ can be taken simple. Any detour outside the restriction would visit $v$ twice. This contradicts minimality. Hence both properties hold. A genuine violation must leave such a set for **every** choice of pins. For two blocks the test fails for every transversal exactly when each row and column of the four by four cross support has at least two entries. One pin can erase a lone neighbor, and another can be chosen to preserve the freed sign.

Greedy recognition is polynomial for given pins. Enumeration over $`4^r`$ transversals is sufficient in general. No polynomial search for an optimal transversal is asserted. The sparse construction avoids this search.

## Cost of nearly passing

Use cross log weights $`J_{ab}x_ax_b`$ counted once. For a given transversal and order define

```math
e_i=\sum_{D\ {\rm later\ component}}\min_{a\ {\rm surviving\ at}\ i}
       \sum_{b\in D}|J_{ab}|,
\qquad
B=\sum_i\min\{\ln\textstyle\sum_y\exp w_y,\ G e_i/8\},
\qquad G=-s^\top w\lt 5.301 ,
\qquad (1)
```

where $s$ is parity on the ordered triple alphabet. Then $`A(Q)\le B`$. In particular each failed step costs at most $`.16865`$ nats, regardless of strength. Both constants are checked in [control.py](control.py).

For any past values let $q$ be the current conditional law of $`Y_i`$. Its log contrast has absolute value at most $`8e_i`$. Indeed in each component delete the interactions to its cheapest current sign. Its log partition function changes by at most the deleted absolute sum, uniformly over current values, by bounding the integrand ratio. What remains contributes zero parity contrast. Sum over the eight signs of the contrast and all components.

For completeness put $`F(q)=H(q)+q^\top w`$. If $`F(q)\gt0`$, then $`g=-s^\top\ln q\gt0`$. Otherwise interpolate toward the normalized exponential of $w$ which has positive score and negative log contrast. Concavity would give positive score somewhere with zero log contrast. Move from $q$ along $`q+us`$ to the first zero of the log contrast at $`u=\delta`$. This point exists in the positive simplex as an odd coordinate tends to zero and the contrast derivative is $`\sum_j1/(q_j+us_j)\ge64`$ by Cauchy–Schwarz. Hence $`\delta\le g/64`$. Entropy increases along this segment and the potential falls by $`G\delta`$, so

```math
F(q)\le G\delta\le Gg/64\le Ge_i/8 .
```

The other bound in (1) is the maximum score on the entire simplex. Conditional summation proves the claim. Minimize (1) over pins and orders **for each component separately** if desired. Further whole-block pins never increase this bound in the inherited order. Splitting a later component can only lower the sum of the separate minima. Normalized powers in $`(0,1]`$ shrink the couplings. Both operations can change fields arbitrarily without affecting the proof.

## Fixed-error implication

For the iid alternating blocks keep one global list of size $`M_r`$ with $`\log_2 M_r`$ bits before rounding and no hidden signs. If every entry has a choice with $`B\le r\beta+o(r)`$ uniformly, then at any fixed whole-word TV in $`(0,1)`$,

```math
\liminf_{r\to\infty}r^{-1}\log_2 M_r\ge C-\beta/\ln2.
```

Use the [power and pin argument](../cr-rate/dilution.md#from-a-universal-score-inequality-to-a-strong-converse) at `8ed1fa7b76c6fc0d67dc99149d545570f30f537c`. All it needs at the comparison step is the score bound for each powered entry conditional on a prefix of $`o(r)`$ whole blocks. The preceding hereditary property gives $`r\beta+o(r)`$ there. Thus for overlap $`\exp(-o(r))`$ the bound there on average posterior entropy acquires this same additive term. Subtract from the unchanged word entropy $`rH(P)+o(r)`$ to obtain the display. Passing to a subsequence gives exponential loss of overlap below that bound by a fixed gap. Limits of entries with the same budget are permitted by approximation at each length. If $`\beta=0`$ and the class allows products, the [three-table construction](../cr-rate/single.md#list-construction-and-remaining-test) supplies the matching upper bound. In particular $`o(r)`$ failed steps or $`o(r)`$ total leakage in (1) is harmless. One can also pin and discard $`o(r)`$ arbitrary exceptional blocks first at bounded score per block.

## Sharp boundary for the pointwise steps

Fix a transversal and order on an allowed support with unrestricted internal pairs. Suppose at one step a later component touches all three surviving signs. Then there is a permitted positive quadratic whose current conditional triple scores **strictly positively** on a positive-probability past. Set all past signs to plus in the tested cell. Copy a single sign $U$ over that later component by taking large ferromagnetic couplings on a spanning tree. Leave other unused coefficients zero. In the equality limit give one copy the field $`d_{\rm pin}(\ln 2)/2`$ and use one incident edge from each surviving sign $j$ to the component with strength $`d_j(\ln2)/2`$, where $`d_j`$ is its physical weight from $`(1,2,1,2)`$. Here $`d_{\rm pin}`$ is the physical weight of the chosen pin in the current block. Summing $U$ now gives exactly the source conditioned on that pin being plus, because each binary normalization is independent of the sign of $U$. The relative triple law is $p$, with $`F(p)\gt.02145`$. Continuity gives a finite choice. The construction shows necessity for the uniform pointwise step, even for the particular score used here. Different failed steps could require different laws.

### A simultaneous two-block control

Here is one strictly positive law with positive score on **all proper nonempty subsets** of its two blocks. For every fixed order and every pair of pin coordinates the first conditional triple can have strictly positive score. Put $`x,y\in\{-1,1\}^4`$. The log weight multiplied by $100$, up to a constant, is

```math
\sum_j d_j(x_j+y_j)+\sum_{j\lt k}a_{jk}(x_jx_k+y_jy_k)
 +\sum_{j\le k}c_{jk}(x_jy_k+x_ky_j).
```

Use lexicographic order on each index set, with the diagonal counted twice in the last sum.

```math
\begin{aligned}
d&=(-260,-88,-94,-259),\\[0pt]
a&=(-33,-36,-196,-42,-19,-36),\\[0pt]
c&=(-93,-113,-115,-180,9,15,-111,8,-114,-91).
\end{aligned}
```

The [interval enumeration](control.py) gives each singleton score between $`.038`$ and $`.039`$ nats. For any two coordinates pin the first block's chosen sign to plus and the second's to minus. This cell has mass above $`.229`$. The first triple's score exceeds $`.039`$ in it. Symmetry interchanges the roles, so the failing cell may depend on the order. **Averaging** the first triple score over the pins gives less than $`-.052`$ in each choice of coordinates. The mutual information between full blocks is about $`1.14795`$, leaving total score between $`-1.072`$ and $`-1.070`$. Numerical optimization suggested parameters only. The example refutes an inference from positive proper subset scores to universally safe pointwise steps. It does not refute an averaged proof, a value-dependent order, or the unrestricted rate conjecture.

## Checks

[graph.py](graph.py) checks all $`65\,536`$ two-block supports, including $`7\,343`$ failures, and tests the obstruction criterion and constructive order on separate families of 560 small graphs each. [Sweep.lean](Sweep.lean) verifies the simultaneous choice of distinct ranks and pins with the sparse hypothesis and one prescribed starting pin. Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors reports `propext`, `Classical.choice` and `Quot.sound`. The graph characterization, entropy arguments and application of the parent score and rate proofs are hand deductions. The numerical enclosures rely on the parent's [single.py](../cr-rate/single.py). Independent review and priority remain open.
