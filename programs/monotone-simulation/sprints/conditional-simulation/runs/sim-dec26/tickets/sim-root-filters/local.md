# A local separator at each value and each matched pair

The [threshold on the number of true completions](overlap.md#actual-extension-with-a-small-number-of-terminals) can be strengthened. At the **same choice of laws**, a difficult negative must usually support compatible projections where every retained value and matched pair still carries a difficult separation problem. It even matters how dispersed the negative completions are. The statement uses all lengths of the ordinary K3 premise.

## Restrict both sides by the same projection

Keep the domains, ordinary positive subclass $`\mathcal A`$, bags and capacities of [the overlap test](overlap.md#domains-and-observations). Fix a single bag value or a pair, with indices included, denoting the whole specification by $z$. Define

* $`\mathcal A_z`$ by taking all annotated rows of $`\mathcal A`$ realizing $z$ exactly, including all the original trace requirements.
* $`\mathcal N_z`$ by taking all actual negative rows offering $z$ in the indicated bags, each of those bags at or below capacity on that row.

The restrictions are defined without consulting probabilities. In particular the second means **every such negative**, even one of measure zero. A test sees only the permitted observations of a row. It receives no bits describing the annotation used to witness membership.

Optionally take polynomial lists of ordinary subclasses $`\mathcal A_{z,i}`$ covering the first set and $`\mathcal N_{z,j}`$ covering the second. They may overlap. Require fixed polynomial ordinary predicates with $z$ as a parameter. For the default take one whole class per side. Say the pair $`i,j`$ is hard at $z$ when there is **no** positive circuit of at most $T$ gates accepting $`\mathcal A_{z,i}`$ and rejecting $`\mathcal N_{z,j}`$ exactly. The circuit may depend on all of $`z,i,j`$. Constants are allowed, so both sides must be nonempty for hardness. Here $T$ is any fixed polynomial budget.

Add the following requirement to [survival](overlap.md#the-condition-on-a-negative-row) on a negative $y$, for each chosen value and each pair used to supply a partner.

```math
 \exists i\ \ \forall j\quad\space
 \left(y\in\mathcal N_{z,j}\ \Longrightarrow\space
 (i,j)\text{ is hard at }z\right).
 \qquad (1)
```

The witness $i$ may depend on $z$ and $y$. Call the resulting event $`\mathcal H_{K,T}`$. In particular, with the default classes, for every retained value and every matched pair the problem on $`\mathcal A_z,\mathcal N_z`$ is hard. It is permissible to make each of those negative classes smaller by prescribing a list of additional negative restrictions and including the unrestricted class as well.

**Claim.** For the same polynomially priced list of bags, and any polynomial bounds on the new predicates, counts and $T$, a polynomial positive test has advantage at least

```math
 \Pr_+[\mathcal A]-\Pr_-[\mathcal H_{K,T}].
 \qquad (2)
```

No assumption is made that a small separator on every local problem exists. Hard local problems give weaker tests. No weak or hard **conditional** law has been substituted into (2).

## Circuit and price

For each fixed choice of bag indices and $`i,j`$, select a description of a correct positive circuit of size at most $T$ if one exists. Select constant one otherwise. Make this selection a function of the projected bits $z$. Here are the costs.

1. Exact offers on a given row and given output are ordinary polynomial predicates, by requiring the indicated bits along the layered graph. Exceeding the capacity has one existential certificate of $`M_i+1`$ different output strings with those offers for bag $i$. Complement the test. Both membership predicates are now ordinary polynomial with parameter $z$, by [the all-length compatibility graph](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/blocks.md#choosing-among-more-than-polynomially-many-contexts). This use of the capacity is internal to quantified membership on **hypothetical rows**. No capacity flag is read from the data row.
2. For row length $u$ use a description of length $`D=O((T+1)\log(u+T+2))`$. Test whether a prefix admits a completion by one existential block for the rest of the description and one universal block for correctness on all rows with annotations, checking syntax and evaluation in the matrix. Check the empty prefix, and then choose one bit at a time with a fresh copy of the prefix predicate, preferring zero where possible. Include a default constant-one description if even the empty prefix fails. The number of copies is at most $`D+1`$. For ordinary predicate size plus input length $s$ each quantified block costs $`O((s+1)^{2A+2})`$ gates, $`A\ge1`$. The two applications here and the preceding capacity check are a fixed number of such operations. Dualize on the two signs of $z$, then run the one-hot positive evaluator on the raw row for $`O((T+u+1)^3)`$ further gates.
3. Let $`C_{zij}`$ denote that selected test. At each slot or pair of slots AND the [original support bit](overlap.md#actual-extension-with-a-small-number-of-terminals) with
   $`\bigvee_i\bigwedge_j C_{zij}(x)`$.
   Add to $H$ in [the overlap price (5)](overlap.md#one-shared-circuit-for-all-comparisons) the product of the two subclass counts times the price in steps 1 and 2 plus constant gates per term. The slot computations give both signs of the projection. There is no multiplicative factor counting the range of $z$ over all rows.

On an actual positive row using its true projection, some positive subclass applies. For that index **every** selected circuit accepts, including the defaults. Conflicting signs in a slot can only increase these positive outputs. On a negative and the jointly injective list, every retained slot in a bag under capacity gives the exact projection. If its added test passes, there is a positive index for which every selected circuit accepts. Every negative subclass containing this row must therefore be hard for that index, since a correct circuit would reject. This applies equally to matched pairs. The [same descending gates](overlap.md#one-shared-circuit-for-all-comparisons) prove (1)–(2).

The simultaneous negative assertion is useful when even the part of a high row throwing up a candidate can vary through a very large set. All projected words use **one** description circuit per index choice. This differs from ORing a single small list of circuits chosen in advance for every completion.

## A geometric consequence on actual rows

Here are explicit tests for easy class pairs. They avoid assuming any improvement in the positive complexity of the seed.

Fix constants $`D_0,J_0,\alpha\gt0`$. Take $T$ sufficiently large polynomial in $n$ depending just on these constants and the ordinary price. For any one of the seven named words, any fixed upward column test yielding an intermediate word, or any other positive intermediate word of fixed weights and bounded polynomial price, a hard class pair must admit on **each** side more than $`n^{J_0}`$ values at mutual Hamming distances greater than $`\lfloor D_0 L\rfloor`$. Indeed all those words have the right truth on their side and weight gap at most $`7r`$ for the named and column choices. Require that same weight gap bound for any further choice. If a maximal packing on one side were smaller than required, the balls around its members would cover that side. [The earlier two ball guards](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/near.md#a-rectangle-of-missing-and-added-positions) agree on the required side of a ball and throughout the opposite class. Use an OR on the positive side or an AND on the negative side. The total cost is at most

```math
 n^{J_0}2^{O(D_0L+7r+1)}(m+1)^{O(1)}(n^A+1)
```

beside the word circuit. In this appeal to the guards the centres are fixed for the local problem. They need not be uniformly listed as the projection changes. The selection in step 2 pays for that dependence.

For [the terminal bags](overlap.md#arbitrary-restricted-contexts) take the union $S$ of the blocks observed in one retained value or a matched pair. Let $`g=\sum_j (b_j-a_j)`$, $`g_S=\sum_{j\in S}(b_j-a_j)`$. On each corresponding class pair replace the terminal in $S$ by the fixed low word specified by $z$. On the low side this leaves $V$ unchanged. On the high side it only removes ones, because each offer must be a subword of the observed terminal. The resulting positive wiring on the remaining bits gives true and false words of weight gap $`g-g_S`$. Thus on every hard pair

```math
 g-g_S\gt\left\lfloor\frac{\alpha L}{\log_2\log_2 m}\right\rfloor .
 \qquad (3)
```

Otherwise [the short interval test](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md#one-degree-on-the-fixed-seed) on the modified word at price $`n^{A+5\alpha/2+o(1)}`$ suffices. The two packing conclusions now apply **on the remaining blocks alone** since all bits of $S$ are fixed after the substitution. The words after pinning need only have the right truth, fixed weights and a positive wiring. No claim is made that a changed high terminal is itself a realized history.

Consequently, under rank failure, the [same pair of laws](https://github.com/amcnamara/research-complexity/blob/42becc400310cd7209de1919515f3b62efac8b49/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-boundary/filters.md#what-failure-implies-for-the-same-laws) chosen at a high enough degree gives, for every system of the fixed prices,

```math
 \Pr_-[\mathcal H_{K,T}]\gt\Pr_+[\mathcal A]-n^{-J}.
 \qquad (4)
```

For $`\mathcal A=\mathcal P`$ this applies on all but $`n^{-J}`$ negative mass. The exceptional set may depend on the system. In each such row require the simultaneous choices, (1), the large separated sets on both sides in **every** required local problem and (3) for terminal bags. The packings concern the corresponding full classes and need carry no mass themselves. There is no implication from the unconditional packing of the two supports alone to those local requirements.

As a control take [the three singleton wins](labels.md#three-options-can-already-carry-the-whole-positive-circuit) with just the three physical bags. Two zero bits always extend. In the single-bit zero restriction the OR of the other two bits already suffices, so even the unary local condition fails at $`T=1`$ on the high rows. This comparison fixes the bags and uses no extra labels. In general it is still necessary to find informative projections. For example the constant bag by itself with no subclass splits simply poses the original separation question.

[Local.lean](Local.lean) proves the subclass implications, the truth assertion for pinning and the gap arithmetic. [local.py](local.py) checks 1,468 patterns with overlapping negative classes, 22,302 pinning comparisons in a four-block increasing control and the singleton example. The selection, resource bounds and packing application are hand proofs.
