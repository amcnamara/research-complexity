# Sublinear seed width with only raw positive clauses in the odd cuts

**HOST · family · conditional construction.** One term can realize more than polynomially many necessary count arrays by independent choices inside its requirements. This part is unconditional on the fixed K3 seed. There is also a way to use the choices in every odd comparison of a common rank, with no supplied counts, signed literals or clipped answers. It gives

```math
u=O(m\ell^6/L)=o(m),\qquad L=\log_2 n,\qquad\ell=\log_2 L .
```

The upper bound requires a **signed source hypothesis**. For example it suffices that on each weight separately the seed have an OR of signed CNFs of size polynomial in the ambient $n$, at one fixed exponent. This premise is open here. The previously used ordinary size assumption at unrestricted depth alone has not supplied it.

A second result characterizes sublinear width with arbitrary redesigned ranks. Under ordinary polynomial size, it is enough to make a short integer score, with raw positive cuts, that strictly increases at every seed boundary edge. One need not specify any even comparisons in this test. This allows another sufficient hypothesis confined to a sparse list of weights and two promises on each. **The unconditional choice between sublinear width and a linear lower bound for the entire raw model remains open.**

## Scope of the comparison

Use the [fixed HOST parameters](https://github.com/amcnamara/research-complexity/blob/0a3542eac97431ea3b2077803bd224a41a102316/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-alternation/result.md#common-target-and-price) and [Kardeş v1, §3, equations (3) and (6)](https://arxiv.org/pdf/2612.00464v1#page=6). Logs are binary. The seed takes $m$ bits for the least prime $`m\ge L^2\ell^3`$, so $`m=\Theta(L^2\ell^3)`$. An input set $X$ is true for $h$ if it contains the image of $`1,\ldots,k`$ under a polynomial over the field of order $m$ of degree below $c$, with at least $`\lceil k/2\rceil`$ distinct image points. The prescribed parameters have $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\log m)`$ and $`k/2-c\log m\ge\gamma k`$ for fixed $`\gamma\gt0`$.

There is one nondecreasing integer rank $r$ on the cube with minimum zero and maximum $u$. Require exact answers on every input.

```math
E_i=[r\ge i],\qquad G_i=[2r+h\ge 2i+1],\qquad 0\le i\le u.
```

The even $`E_i`$ have arbitrary positive circuits. Each odd $`G_i`$ is an OR of listed terms, each an AND of requirements, each an OR of independently selected branches, each branch a positive CNF over the raw variables. Thus the five layers are OR, AND, OR, AND, OR. Use constants and unrestricted reuse. Expand the gates with binary AND and OR for price, counting each gate once, with wires and fan-out free. Ordinary circuits also pay for unary NOT gates. Everything is nonuniform. The constructed tables pay one polynomial price **in total**, including the wiring, all signs replaced by raw tests, all weight guards and every address. The signed formulas are descriptions used to build these circuits.

## How the alternatives can agree

The [previous exchange examples](https://github.com/amcnamara/research-complexity/blob/0a3542eac97431ea3b2077803bd224a41a102316/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-alternation/result.md#where-the-exchange-fails-and-what-the-extra-choices-buy) leave open whether switches between alternatives can be useful on genuine odd cuts without supplied small-deletion counts. A common problem is that two requirements can assert opposite values of the same hidden bit. The construction prevents a false acceptance even if every OR makes an independent choice.

1. [Short labels](consensus.md) give a direct implementation. Split the positions into groups, then chunks of at most $`\lfloor L\rfloor`$ bits. Each outer term stores a size and an additive label per group. In each requirement the OR may choose a fresh decomposition of one group's pair into chunk pairs. An individual chunk request is a positive CNF. On inputs within $D$ extra ones of the specified weight the possible subset in each group is unique, so all clauses refer to the same smaller word. This already gives $`D=\lfloor\sqrt{L/\ell^5}\rfloor`$. [One conjunction](consensus.md#one-price-and-many-implicit-profiles) of these raw guards accommodates $`2^{\Omega(m/L)}`$ distinct forced count arrays on true words of a single weight. There are only polynomially many alternatives at any requirement.
2. [Local linear tests](linear.md) extend the interval to $`D=\lfloor L/\ell^6\rfloor`$. A region uses several partitions. A short label determines its feasible counts within one row. The conjunction now checks every possible location of excess. At the starting weight all these checks are exact. Up to $D$ weights above, one correct choice of the excess locations leaves a small set of uncertain bits. Express each by a linear combination of available cell counts and the other bits. Substituting these expressions **before** choosing wires keeps each query an OR of positive CNFs. The chosen counts need not have a common realization. The circuit separately checks that the predictions are binary, contained in the input and of the claimed total size.
3. For each $p$ the second conversion produces a raw $`A_p`$ exact on weight $p$ for its signed source $`f_p`$, zero below, and through $`p+D`$ accepting only if some $p$-subset satisfies $`f_p`$. When $`f_p`$ agrees there with $h$, take $`r(X)=\lfloor |X|/(D+1)\rfloor`$. At $`s=i(D+1)`$ the odd answer is

```math
[|X|\ge s+D+1]\lor
\bigvee_{p=s}^{\min(m,s+D)}A_p(X).
```

Every weight threshold is itself implemented in the raw form. This proves the announced upper at every address under the slice assumption. [The local source model](linear.md#atoms-and-local-data) also allows clauses testing residues of weighted sums in a constant number of regions.

## Allowing the even cuts to carry information

[The boundary equivalence](boundary.md) has no assumption on the form of the rank. An admissible score $s$ is nondecreasing, normalized at zero, with raw polynomial-price thresholds and a strict increase at each one-bit edge changing $h$ from false to true. Every rank as specified above gives such a score $`s=r+h`$ of span $`u+1`$. Ordinary size $`C(h)`$ is polynomial when $u$ and both cut prices are polynomial.

Conversely, under $`C(h)\le n^{O(1)}`$, any admissible score of polynomial span $`v_*`$ gives the requisite cuts at width at most $`v_*-1+O(m\ell/L)`$. Subtracting $h$ preserves monotonicity. Adding a coarse weight count to the result allows the even comparisons to use positive circuits for short intervals of the ordinary calculation. The odd comparisons remain raw by a product of two lists of terms. This proves an equivalence at sublinear width, with no hypothesis on how proofs are shared within any competitor.

[The sparse version](sparse.md) applies this to the actual seed with the following sufficient assumptions.

* Ordinary size $`C(h)`$ is polynomial in $n$.
* Use only $`O(\ell^{5/2})`$ weights, starting at $2k$ and advancing from $p$ by $`1+\lfloor pL/k\rfloor`$. At those weights require one polynomial bound on signed sources that accept true words with a pivotal deletion and reject false words within $`\lceil 2k/\log\ell\rceil+D=o(k)`$ additions of being true. All other answers are free.

For each desired weight, a fixed list of raw restrictions can retain a witness and reach the chosen smaller weight. Each restriction must also lose few points of **every** witness, so false inputs stay within the stated promise when necessary. [The internal boundary test](sparse.md#only-internal-edges-need-to-be-separated) can disagree with $h$ elsewhere. Concatenating the scores on the intervals and using the even computation gives the same $`O(m\ell^6/L)`$ bound. The construction uses restrictions only to select raw wires and constants. It implements every required count from those raw inputs.

## What a linear obstruction would prove

Let $`S_3(n)`$ be the maximum over weights of the minimum size of a signed OR of CNFs agreeing with $h$ on that weight. Take description length including literal occurrences. For some fixed $C$, the construction gives price at most $`(S_3(n)+1)n^C`$ at width $`\lfloor m/(D+1)\rfloor`$ on the actual length $n$. This is a finite reduction. In particular suppose for **every** fixed exponent $A$ that every feasible common rank of comparison price at most $`n^A`$ eventually has width $`\Omega_A(m)`$ in this raw model. Then

```math
S_3(n)=n^{\omega(1)}
=2^{\omega(\sqrt m/(\log m)^{3/2})}.
```

Indeed even one fixed polynomial bound along infinitely many lengths gives the constructed sublinear rank along those lengths at another fixed degree. The logarithmic scale follows from $`m=\Theta(L^2\ell^3)`$ and $`\log m=\Theta(\ell)`$. It follows in particular that signed depth-three circuits with top OR computing the whole seed would need this superpolynomial price. Reuse within a fixed number of layers changes description length by at most a polynomial. This implication needs no ordinary upper assumption. With an ordinary upper, the same contradiction applies even to the [sparse partial tests](sparse.md) taken at their maximum price.

This is a cost of proving the proposed lower bound. We have no signed depth-three lower bound from the argument alone. Conversely failure to obtain a small signed source does not prove a raw width obstruction.

## Fixed family and negation budget

Use [the control convention](https://github.com/amcnamara/research-complexity/blob/0a3542eac97431ea3b2077803bd224a41a102316/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-alternation/result.md#effect-on-the-family-comparison)

```math
w=\lfloor\sqrt{n/8}\rfloor,\quad Q=\binom w2,\quad
j=\lfloor\log(Q/m)\rfloor,\quad t=2(2^j-1).
```

Use $`T_0=h`$ and $`T_{a+1}=\mathrm{Maj}_3(T_a,T_a,h)`$ with disjoint ballots. The constant-root controls AND or OR two disjoint $`T_{j-1}`$ outputs. There are $t$ copies of the seed, $`tm=\Theta(n)`$, $`tm\le2Q\le n/8`$, and $`n-tm`$ unused bits. Full K3 takes majority of the same two children with HALF-CLIQUE at threshold $`\lceil w/2\rceil`$ on $Q$ other edge bits, ignoring $`n-tm-Q`$ bits.

[The control criterion](https://github.com/amcnamara/research-complexity/blob/119623a2073fa3a9490d6f60e628874bec400e6d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-easy/result.md#exact-polynomial-criterion-without-a-method-hypothesis) uses unrestricted positive cuts. At $`q=O(L)`$ NOTs and one fixed polynomial price it requires $`tu_A\le 2^q-1`$ eventually for some $A$, where $`u_A`$ is minimum unrestricted seed width at maximum price $`n^A`$ per cut. The [extracted local ranks](https://github.com/amcnamara/research-complexity/blob/a198d84b73b830537497bfac770d9605355f4ada/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/sum.md#extracting-the-intervals) have total span at most $`2^q-1`$. Nothing in extraction forces the raw form here. Conversely, a table of width $u$ at maximum cut price $S$ gives either control using $`q=\lceil\log(tu+1)\rceil`$ NOTs at [total cost](https://github.com/amcnamara/research-complexity/blob/e642dad1b6411e67b512f135e548d5fa10ac57af/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-adjacent/result.md#control-comparison)

```math
t(2u+1)S+O((q+1)^2(t+tu+q+1)).
```

The new conditional raw construction therefore suffices at

```math
q\le L-\ell+6\log\ell+O(1).
```

[ROOT's unrestricted interval construction](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md#one-degree-on-the-fixed-seed) already gives $`u=O(m\log\ell/L)`$ and $`q\le L-\ell+\log\log\ell+O(1)`$ under the ordinary hypothesis alone. The contribution here concerns the five raw layers and implicit choices. The [review of the deterministic rise inequality](https://github.com/amcnamara/research-complexity/blob/1ada6ad5914f3d3fba49a4753bcee3c971ec481e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-rise/review.md) supports the previous unrestricted $`u_A=\Omega_A(\ell^{3/2})`$ from odd cuts and common monotonicity, giving $`q\ge j+\tfrac32\log\ell-O_A(1)`$ for the controls. It does not cover this construction. [The separate graph restriction](https://github.com/amcnamara/research-complexity/blob/11a835b0a8bb8b8ef4708daabf84cbff2baceab1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth/bound.md#restricting-the-fixed-output) for full K3 remains unchanged. No improved unrestricted lower bound or direct $`O(m/L)`$ rank follows.

**Next decision.** Test the signed partial predicate in [the sparse reduction](sparse.md) on the first anchors of constant density. The positive obligation is a true word losing truth upon one deletion. The negative obligation includes words short of a witness by up to $`\lceil2k/\log\ell\rceil+D`$ positions. A signed CNF accepting one positive and rejecting the required negatives is insufficient without a polynomial cover of the positives. A negative result for these sources alone would leave the independent [raw boundary score test](boundary.md) available.

## Provenance and verification

Start revision `965b5b3ef7c03494ce2eefc439a0bc3bd16ef12a`. The [preceding HOST result](https://github.com/amcnamara/research-complexity/blob/0a3542eac97431ea3b2077803bd224a41a102316/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-alternation/result.md) distinguishes the exchange failure from a conditional upper using supplied counts. [Graham and Sloane, 1980, Theorem 4](https://fanchunggraham.ucsd.edu/ron/papers/80_05_constant_weight.pdf#page=2) and [the earlier signed-call work](https://github.com/amcnamara/research-complexity/blob/4ae0de811a5311caaa00a8a4a2ac81d592da6459/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band/buckets.md) are the closest coding and count precedents. The latter uses repeated predictions. [The linear implementation](linear.md#one-or-of-cnfs-per-linear-query) substitutes the chosen equations into local tests before assembling the raw layers. [The sparse proof](sparse.md#why-the-intersection-bound-matters) compares the earlier short-witness argument.

For context [Cavalar and Oliveira, Theorem 1.3](https://arxiv.org/pdf/2305.06821#page=6) studies consequences of simulation for whole classes of monotone functions. Here the signed lower-bound implication uses one particular seed and the added-layer rank hypothesis. [Lecomte and Ramakrishnan, Theorem 1](https://arxiv.org/pdf/2609.34029#page=2) concerns arbitrary symmetric functions. The seed is specified by image containment, and that theorem does not provide the signed source at this length. [Beimel and Nir's multislice abstract](https://eccc.weizmann.ac.il/report/2026/213/) concerns formulas over slice gates. We require explicit implementations at the raw depth. The ECCC full download for that report was unavailable on the attempted retrieval. No estimate here depends on these three comparisons.

December 26 history, lexical, semantic and academic searches included signed depth three, constant-weight codes, monotone slice simulation and coverage of boundary edges. The index included CS S2AG v2 of November 10, arXiv metadata through December 25 and partial July Crossref, all 2026. Some local vectors were stale. Reference and citation checks included the [1980 identifier](https://doi.org/10.1109/TIT.1980.1056141), [ISAAC 2023](https://doi.org/10.4230/LIPIcs.ISAAC.2023.7), the Cavalar–Oliveira preprint and [CCC edition](https://doi.org/10.4230/LIPIcs.CCC.2023.29), the multislice record, Lecomte–Ramakrishnan and Kardeş. The older references were incomplete and the local graph lacked resolved citation coverage for the CCC identifier and Kardeş. Priority and independent review are open.

Replay from the root with the pinned Lean toolchain.

```sh
set -e
p=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked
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

The four proof notes give the coverage of the finite tests and Lean lemmas separately. The largest axiom list is `propext`, `Classical.choice` and `Quot.sound`. The combinatorial designs, probability bounds, compilation, gate counts and reductions between circuit models are hand proofs.
