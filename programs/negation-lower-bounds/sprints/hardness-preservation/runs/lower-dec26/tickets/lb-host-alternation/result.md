# Seed comparisons with separate alternatives for each requirement

**HOST · family · deterministic candidate.** The [proposed simultaneous certificate](https://github.com/amcnamara/research-complexity/blob/e642dad1b6411e67b512f135e548d5fa10ac57af/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-adjacent/result.md#boundary-of-the-result) fails. A single selected conjunction can lose **every** exchange of a present bit against up to $`\lfloor\sqrt{L/\ell}\rfloor`$ fresh positions, even when each requirement may choose a new alternative. The construction works on the actual seed, at every tight weight, using only raw bits.

There is also a positive use for this freedom. With small-deletion count inputs and ordinary seed size polynomial in the ambient length, the added layer implements a common rank of width $`o(m)`$, with every address paid for. For any fixed $`\lambda\gt3/2`$ the scale is

```math
D_*=\sqrt{L/\ell^{\lambda+1}},\qquad
u=\Theta(m/D_*),\qquad L=\log_2 n,\qquad\ell=\log_2 L.
```

We prove a matching width lower bound for a method that supplies counts on partitions of the positions. It permits separately chosen partitions, slack in each row, a different interval length for each term and coverage at **either** endpoint of just an inverse polynomial fraction of the same-rank pairs in the test below. The lower bound needs no ordinary upper hypothesis. Whether the **whole** added layer obeys the earlier width obstructions remains open in both the unmasked and masked cases. In particular the construction uses masks and has width larger than $`m/L`$.

## Common target and price

Keep the [exact parameters](https://github.com/amcnamara/research-complexity/blob/e642dad1b6411e67b512f135e548d5fa10ac57af/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-adjacent/result.md#same-target-and-accounting) of [Kardeş v1, §3](https://arxiv.org/pdf/2612.00464v1#page=6). Logs are binary. The seed uses the least prime $`m\ge L^2\ell^3`$, so $`m=\Theta(L^2\ell^3)`$. The seed $`h(X)`$ is true if $X$ contains the image of the first $k$ field points $`1,\ldots,k`$ under a polynomial of degree below $c$ with at least $`\lceil k/2\rceil`$ distinct values there. Use the prescribed $`k=\Theta(\sqrt m)`$ and $`c=\Theta(k/\log m)`$ with $`k/2-c\log m\ge\gamma k`$ for a fixed $`\gamma\gt0`$.

Use one nondecreasing integer rank $r$ on the entire cube, with minimum zero and maximum $u$. Its positive outputs must be exact simultaneously on all inputs.

```math
E_i=[r\ge i],\qquad G_i=[2r+h\ge 2i+1],\qquad 0\le i\le u .
```

Write $`u_A`$ for the minimum such width with each positive comparison of size at most $`n^A`$, or infinity if infeasible. Charge each binary AND and OR once, also each unary NOT in an ordinary circuit. Wiring, fan-out and constants are free. Depth and sharing are unrestricted. One exponent must suffice across all lengths under consideration and all addresses. The widths tested here for upper bounds are at most $m$, and the control criterion below only needs polynomially many cuts at the stated budgets. Our upper price includes the entire table and implementations of the supplied inputs.

In [the earlier model](https://github.com/amcnamara/research-complexity/blob/0ea64814656fbc378e1ccecc730281f30c638f5c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-adjacent/schedule.md#precise-scope), a branch is an AND of clauses, each an OR of a raw increasing function of small positive certificate width and an arbitrary positive function of the supplied clips. A clip agrees with $h$ on an interval of weights, vanishes below and is one above, evaluated after a listed deletion. Length counts the weights, with zero denoting a pure weight comparison. The unmasked case allows only the empty deletion. Here a **requirement** is an OR of these branches. A listed term is an AND of requirements, and the output is an OR over polynomially many terms. The choices at different requirements can differ. A polynomial circuit can encode many more choices than gates.

## Where the exchange fails and what the extra choices buy

1. [Raw counts](switch.md) on the entire cube cost $`n^{o(1)}`$ in an AND of ORs of positive CNFs by splitting the counts into group and block quotas. Even one OR of CNFs on a smaller set may need more than $k$ zeros to certify failure. For the whole count, one implementation forces **every** fixed selection at a tight word to fail after losing any present position, regardless of fresh gains. After one gain the answer is true again.
2. [Count profiles](profiles.md) give the stronger failure at the level of functions. At weight $p$, record the exact counts on the cells in a small number of partitions. Use lower quotas for one such array as a term. At weight $p$ only the actual array works. A cell through a lost bit avoids all added positions for the stated exchange range. That cell fails its quota under every choice of alternatives. Taking the OR over arrays computes the actual even thresholds. The same effect occurs on all the odd and even answers at a true word's own rank for $`r(X)=|X|`$ with singleton clips. Switching the outer term is essential in these examples. [A packing bound](profiles.md#a-ceiling-for-guards-protecting-every-present-bit) limits any polynomial menu of increasing predicates protecting **all** present bits at interior true words to $`O_A(L/\ell)`$ gains.
3. [A growing interval](signals.md) uses $`D=\lfloor D_*\rfloor`$ and $`r(X)=\lfloor |X|/(D+1)\rfloor`$. At the low weight $p$ for a profile, each cell must be tight. Up to $D$ weights higher, each row has at most $D$ cells with positive surplus. Pure counts deleting at most $`m/\ell^\lambda`$ positions test unions of those cells. Together the tests identify exactly the complement of the set $F$ of present positions in at least one tight cell. A positive computation on these same counts recovers a subset of $F$, equal to $X$ at weight $p$. By positivity the ordinary circuit with both signs propagated can be used safely on this partial input. Its answer is bounded above by $`h(F)`$, and is exact at the low weight. The proof covers even quota arrays unrealizable at $p$. The raw cell tests use the independent disjunctions, separately from this positive function of the supplied counts.

With $`C(h)`$ the ordinary circuit size at this length, the [total table cost](signals.md#assembly-and-one-price) is at most $`(C(h)+1)2^{O(D^2\ell^{\lambda+1})+o(L)}`$. This gives the polynomial claim assuming $`C(h)\le n^{O(1)}`$ eventually with one fixed exponent. Ordinary polynomial size for full K3 would suffice by restriction. [A second decoder](signals.md#alternative-using-single-weight-clips) uses singleton seed clips and counts alone, with the same price when those clips are implemented. Neither decoder assumes that many implicit proofs can be charged as separate gates.

## From the price at one weight to any common rank

Fix $`0\lt\delta\lt1/2`$, $`\lambda\gt3/2`$ and constants $`A,B,C_0,C_1,C_2\gt0`$ with $`C_0\ge1`$. Consider any list of at most $`n^A`$ terms across all addresses, with arbitrary additional computations. A term $t$ can be credited at a word if it accepts there and the following data, fixed for that term, qualify. There is no requirement on the other uses of its output.

* An integer $`1\le D_t\le C_0 L`$ and a nonempty finite family of rows, each partitioning all $m$ positions into cells. In each row any union of at most $`D_t`$ cells has size at most $`m/\ell^\lambda`$. Each pair of distinct positions meets in one cell in at most a $`C_1/D_t`$ fraction of the rows.
* Fixed nonnegative integer quotas for the cells. At a credited word of weight $p$ all lower quotas hold, and their sum in **each** row is at least $`p-C_2D_t`$.

Allow any quota data satisfying these conditions, even ones the circuit has no need to check explicitly. Each separately credited system counts against the list limit. The same term and data may recur at any number of words or ranks. Arbitrarily many different branch choices inside one term incur no additional count here.

### A test independent of the rank

Put $`p_0=\lceil\delta m\rceil`$, $`p_1=\lfloor(1-\delta)m\rfloor`$. Draw a uniformly random ordering and take its prefixes $`X_p`$, conditioning only on $`h(X_{p_0})=1`$. All later words are true. For large enough fixed $K$ depending on the constants, set $`z=\lceil K D_*\rceil`$. Then

```math
\Pr[\exists p\in[p_0,p_1],\,t\text{ credited at }X_p,\ D_t\ge z]
\le n^{-B-2}. \qquad (1)
```

Indeed [the rank and probability argument](price.md#from-rank-to-price) and [the extension to this chain law](uniform.md) give probability at most $`2^{-\Omega(R_t\log(2m/R_t))}`$ per weight and term, where $`R_t=\min(m,D_t^2\ell^\lambda)`$. For $`D_t\ge z`$ we have $`R_t\ge K^2 L/\ell`$ eventually. Up to $`R_t=m/2`$ the exponent factor $`R_t\log(2m/R_t)`$ is increasing, giving at least a constant times $`K^2L`$ at the lower endpoint. Beyond $`m/2`$ the bound follows from $`m/L\to\infty`$. Choose $K$ to pay for the $`n^A`$ terms, $`m+1`$ weights and indicated error. The probability comparison uses **one law** even for different partitions.

Thus with probability at least $`1-n^{-B-2}`$ the chain has **no** such credit anywhere. For any nondecreasing rank of width $u$, among the

```math
J=\lfloor(p_1-p_0)/z\rfloor
```

successive pairs spaced by $z$ starting at $`p_0`$ at least $`J-u`$ have equal ranks, since each strict increase costs a unit. On every chain of the indicated high probability each of those pairs lacks long credit at both ends. For $`u=O(m/L)`$ this forces $`\Omega(m/D_*)`$ such missed pairs at distinct starting weights. This conclusion requires **no representation hypothesis on the rank**. An arbitrary rank can simply have all those misses.

### A matching obstruction under a coverage condition

For a given distance $`1\le d\le\lfloor L\rfloor`$, choose a chain as in (1) and independently a uniform starting weight $`p_0\le p\le p_1-d`$. Call the pair $`(X_p,X_{p+d})`$ covered if at least one endpoint is credited by some term with $`D_t\ge d`$. The following is an **extra condition** on the family of representations, used only for the lower bound.

```math
\Pr[\text{covered and }r(X_p)=r(X_{p+d})]
\ge n^{-B}\Pr[r(X_p)=r(X_{p+d})]. \qquad (2)
```

Suppose (2) holds for all those distances. It also suffices to require it just at $`d=z`$, with the constant chosen for (1). This leaves open which term covers which pair, including the option to use different terms for pairs from the same rank. Full coverage of all comparable equal-rank pairs of true words suffices.

**Consequence.** Every such nondecreasing rank, regardless of how its other tests are designed, has $`u=\Omega(m/D_*)`$. Indeed $`z\le\lfloor L\rfloor`$ eventually. By (1) the left side of (2) at $z$ is at most $`n^{-B-2}`$. The tie probability is at most $`n^{-2}`$. Summing over all $p$ shows that with probability at least $`1-(m+1)n^{-2}`$ there is no such tie anywhere on the chain. Use the $J$ successive pairs above. Strict increase on each implies $`u\ge J`$.

[Chain.lean](Chain.lean) verifies the deterministic telescoping step and its special case where each tie requires credit at one endpoint and every endpoint misses. The probability comparison and its interpretation for a list are hand arguments.

For [the actual construction](signals.md) assign $`D_t=\lfloor D_*\rfloor`$ to each profile term. The cell size and coincidence conditions hold, and at any true word $X$ of weight $p$ the actual profile for $p$ accepts at its own odd address with zero quota slack. A same-rank comparable extension has distance at most $`D_t`$. Thus (2) holds even pointwise. This proves the matching scale within this method under the ordinary upper assumption. The extra hypothesis cannot be inferred just by expanding the proofs of an OR gate. For example $`\bigwedge_{i=1}^{\lfloor m/2\rfloor}(x_{2i-1}\lor x_{2i})`$ implicitly offers $`2^{\lfloor m/2\rfloor}`$ ways to choose unit quotas on singleton cells. At words with exactly one hit per pair every such choice is forced somewhere. Merely counting these choices cannot bound the number of gates.

## Effect on the family comparison

Use $`w=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom w2`$, $`j=\lfloor\log(Q/m)\rfloor`$ and $`t=2(2^j-1)`$. Here $t$ counts disjoint seeds. The two controls take AND and OR respectively of two disjoint $`T_{j-1}`$ outputs, where $`T_0=h`$ and $`T_{a+1}=\mathrm{Maj}_3(T_a,T_a,h)`$ on disjoint inputs. They leave $`n-tm`$ unused bits, with $`tm=\Theta(n)`$ and $`tm\le 2Q\le n/8`$. Full K3 takes majority of the two children with HALF-CLIQUE at threshold $`\lceil w/2\rceil`$ on another $Q$ independent edge bits. Its $`n-tm-Q`$ other inputs are ignored.

By [the exact control criterion](https://github.com/amcnamara/research-complexity/blob/119623a2073fa3a9490d6f60e628874bec400e6d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-easy/result.md#exact-polynomial-criterion-without-a-method-hypothesis), for $`0\le q=O(L)`$ on any common length set, eventual polynomial price with at most $q$ NOTs for either control is equivalent to the same for both and to eventual $`tu_A\le 2^q-1`$ for some fixed $A$. In particular a size $s$ design gives a positive transcript comparison of size at most $`s+3q+1`$, with [local ranks](https://github.com/amcnamara/research-complexity/blob/a198d84b73b830537497bfac770d9605355f4ada/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/sum.md#extracting-the-intervals) of total span at most $`2^q-1`$. Conversely, for a feasible width $u$ at maximum comparison price $S$ with $`tu\le2^q-1`$, [the shared readout](https://github.com/amcnamara/research-complexity/blob/e642dad1b6411e67b512f135e548d5fa10ac57af/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-adjacent/result.md#control-comparison) costs at most

```math
t(2u+1)S+O((q+1)^2(t+tu+q+1)).
```

If a fixed positive fraction of the extracted ranks satisfy (2) with common constants, summing just those spans forces

```math
2^q-1=\Omega(n/D_*),\qquad
q\ge L-\tfrac12\ell+\tfrac12(\lambda+1)\log\ell-O(1).
```

The construction, conditional on ordinary seed size, achieves this budget up to $`O(1)`$ with $`q=\lceil\log(tu+1)\rceil`$. The exact criterion by itself does **not** imply (2).

The wider comparison is unchanged. Write $`B(n)=\lfloor L\rfloor-\lfloor\log\lfloor L\rfloor\rfloor`$. [ROOT's unrestricted construction](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md#one-degree-on-the-fixed-seed) already gives $`u=O(m\log\ell/L)`$ and $`q=B(n)+\log\log\ell+O(1)`$ under the ordinary hypothesis. [The earlier mixed-clause lower bound](https://github.com/amcnamara/research-complexity/blob/e642dad1b6411e67b512f135e548d5fa10ac57af/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-adjacent/result.md#what-survives-arbitrary-redesign) for a bounded number of weights per supplied clip was linear without masks and $`\Omega(m\log\ell/L)`$ with masks. Our upper uses masks and is compatible with that latter inequality.

[The independent review](https://github.com/amcnamara/research-complexity/blob/1ada6ad5914f3d3fba49a4753bcee3c971ec481e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-rise/review.md) of [the earlier deterministic result](https://github.com/amcnamara/research-complexity/blob/a403ae5232a097f1a4327bcba91d4dcaafeba519/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-scalar/rise.md) covers the first width inequality there for odd cuts alone with a common nondecreasing rank. It gives the existing unrestricted $`u_A=\Omega_A(\ell^{3/2})`$, hence $`q\ge j+\tfrac32\log\ell-O_A(1)`$ for the controls. That review does not assess the present claims. For full K3, [the separate graph restriction](https://github.com/amcnamara/research-complexity/blob/11a835b0a8bb8b8ef4708daabf84cbff2baceab1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth/bound.md#restricting-the-fixed-output) already excludes polynomial price through $`B(n)-g(n)`$ for divergent integer losses giving nonnegative budgets. The controls have no such graph restriction.

**Next decision.** Test whether implicit choices inside the individual disjunctions can supply the exclusions needed for a long stationary pair while the outer term fixes very few counts. In particular the price proof uses row totals within $`O(D_t)`$ of the word's weight. A circuit could choose many more than polynomially many such totals or assign the tests to different branches with no fixed partition at the term. A transfer requires a reason why some **fixed polynomial list** must still receive credit, or a different necessary condition on the whole disjunction. A direct $`O(m/L)`$ upper at one exponent and the unrestricted $`\Omega_A(m/L)`$ lower for each exponent both remain open.

## Evidence and limits

Start revision `6714910b1ceeca9336ffedf3da5722d1865b4feb`. The [alternating laws criterion](https://github.com/amcnamara/research-complexity/blob/01c32161baa7157015daa8db9f5464d6f91a59ce/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/alternation.md) asks for a common sequence of yes and no laws against all positive tests. The [drift calculation](https://github.com/amcnamara/research-complexity/blob/1ab3c05579bf27d0278ff0c39805a40fb34cb174/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/drift.md) limits how often one can reuse the earlier pair there. Here the law stays entirely on true inputs. We bound the probability of a **single specified kind of term** under that law. This gives no directed or randomized extension of the unrestricted width bound.

For counting by blocks see [The Composition Complexity of Majority, CCC 2022, §1.2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol234-ccc2022/LIPIcs.CCC.2022.19/LIPIcs.CCC.2022.19.pdf#page=3). [Kautz and Singleton](https://doi.org/10.1109/TIT.1964.1053689) and the [polynomial construction described by Inan and coauthors](https://arxiv.org/pdf/1808.01457#page=12) supply the disjunct sets. The [earlier protocol](https://github.com/amcnamara/research-complexity/blob/e99e9cfb103ae7bdc226f46c5208bbb336fe4fe0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-protocol/restart.md#a-polynomial-case-at-the-center) uses sparse input in a designated region. Here the sparse object at higher weights is the set of cells with surplus in each row. [BAND's construction](https://github.com/amcnamara/research-complexity/blob/876c7027c52d003a1984936c3c4e0ca2482ce41f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-separator/pins.md#one-sided-use-of-the-ordinary-circuit) uses consistent sign pairs. Our partial pairs may miss both signs. The independent-group estimate is [Ferber, Jain and Zhao, Theorem 1.11, p. 5](https://arxiv.org/pdf/1808.07222#page=5). The application to sampled and trimmed rows, biased variant and transfer by symmetric transitions are given in [price.md](price.md) and [uniform.md](uniform.md).

December 26 history, lexical, semantic and academic searches covered threshold composition, disjunct matrices, count profiles and concentration of vector sums. The academic index included CS S2AG v2 of November 10, arXiv metadata through December 25 and partial July Crossref, all 2026. Local vectors were partly stale. The reference and citation searches included the Ferber–Jain–Zhao [published identifier](https://doi.org/10.1017/S0963548321000377) and preprint. Coverage of the older coding reference and the CCC identifier was incomplete. A memory limit interrupted a broad query, so the retry used titles. No priority or independent confirmation is claimed.

Replay from the repository root with the pinned toolchain.

```sh
set -e
p=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-alternation
for file in "$p"/*.py
do python3 -B "$file"
done
(cd lean
for file in "../$p"/*.lean
do ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
done)
node graph/github_math.cjs "$p"/*.md
node --test graph/test_markdown_math.cjs
```

Each proof note gives the associated finite tests and Lean coverage. The largest axiom list is `propext`, `Classical.choice` and `Quot.sound`. The finite controls test the constructions on smaller parameters. The asymptotic estimates, probability and circuit interpretations are hand proofs.
