# Can the first few NOT inputs agree on one socket face?

CERT · circuit · candidate conditional obstruction

[Chain and pruning tests](chains.md) · [One extra NOT](interval.md) · [Physical copying cost](delay.md) · [Same or fewer NOTs](same.md) · [Replay](replay.py)

**Decision.** A proof seeking even an unbounded factor of concentration on one of these faces must confront re-encoding of the implementation. Given a growing saver and the [gate test (10)](interval.md#gate-price), there is another growing saver such that **every** choice of $d$ NOT inputs realizes $`\Omega(2^d)`$ patterns on **every** allowed face of **every** socket cube of the specified construction. This includes the choice of rows, face, topological order and positions after inspecting the circuit. This maps proposed circuits to circuits. No initial growing saver is known here. The formula hypothesis has not been removed from the lower bound.

## Exact scope

Use [the fixed comparison](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Keep the labelled Lift2 ordered split graph, split trees, request order, matching, constants and first-core singleton charge fixed before all choices. Set $`P=16v`$, $`\ell=\log_2P`$, $`J=\lceil\log_2\ell\rceil`$. Require deterministic zero error on every superset of a coherent binary address row and every subset of a column from common two-entry tables satisfying the local parities. Other answers are free. Charge binary AND, binary OR and unary NOT gates once each, including input complements. Inputs, constants, wires, fan-out and depth are free. The cap is $`P^8`$.

Take [one installation](../l3-formula-front/sockets.md) at `893d29e39f70d80513b86acdc3233872f70acc88`, one coherent row per block and a high or low switch at each socket. Use at most $`\delta P`$ pinned sockets for sufficiently small fixed $`\delta\gt0`$, counting repeated contacts just once. Under induced packing, fixed-alphabet Index lifting and the connected rational Tseitin degree exclusion, good rows exist for each correct circuit at the cap, as in [the face review](../l3-review-faces/review.md) at `a787a2e65d747394d476c6532ed6a6bf488869fe`. Their canonical chains give at least $`aP/\ell`$ distinct full words on each face for some fixed $`a\gt0`$.

For the **original** circuit with $k$ NOTs and any $J$ positions, let $`w_J`$ count the different patterns in those positions on one such face. Then

```math
 w_J\ge\frac{aP}{\ell\,2^{k-J}}\ge aP/2^k
```

by counting the remaining bits per pattern. Thus $`2^k=o(P)`$ makes the bounded-pattern conclusion contradictory. Proving that one such face must nevertheless exist would exclude the proposed saving. This observation alone leaves open whether $`w_J=o(2^J)`$. After the full transformation the stronger bound $`w_J=\Omega(2^J)=\Omega(\ell)`$ holds even when the positions include the very first $J$ in an order chosen after the face.

## What changes under re-encoding

Start with any separator of size $s$ and $`1\le k`$ with $`2^k=O(P)`$. Let $U$ count the physical binary gates having both a NOT ancestor and a NOT descendant. The full construction uses $`k+1`$ NOTs and size at most

```math
 s+1+2\lceil\log_2(16k)\rceil U+O(P^2).
```

The unpruned proof uses just the geometry of the installed switch cube. A fine chain loses at least one physical port at each of $`\Omega(P)`$ steps. Add a calibrated weight offset to an increasing score of the clamped old record. Each new complete history fixes the sum, hence fixes the offset along this chain. A history occurs at most $`O(P/2^{k+1})`$ times. Grouping histories by any pattern gives the claimed bound and limits the score summed over the chain to $`O(P)`$ times its uniform mean. One shared decision suffices. Any nonempty simultaneous replacement of transformed NOT outputs by constants destroys a required answer.

Earlier [CERT shifts](../l3-cert/shift.md) and the [SPREAD grid](../l3-spread/grid.md) also give the pattern obstruction with sufficient room for weight. The former works on all rows. The grid has a possible plateau at the upper clip. For good rows it costs at most one strict block interval, leaving $`\Omega(P)`$ usable fine edges. [Details and their prices](chains.md#count-visits-rather-than-the-endpoints-of-a-range) use both sources as of `6b215e7386dd6cc2b8730e9df485eb579194f08b`. These older full constructions can require a linear number of traversals in $k$.

* **Gate slack.** At degree eight use (10) or substitute the [two-marginal price (11)–(13)](delay.md). In particular $`s=o(P^8/\log\ell)`$ suffices eventually. If only the scheduled first $J$ bits matter, transforming $`t=J-1`$ old digits suffices at $`s=o(P^8/\log J)`$. From $`s\le P^8`$ alone the full bound is $`O(P^8\log\ell)`$, hence fits any fixed larger degree eventually. This changes the cap.
* **NOT minimality.** One extra NOT preserves $`2^k=o(P)`$ along the same orders. It can destroy exact minimality. If the number $F$ of ordered sign segments is at most $`(1-\eta)2^k`$ for fixed $`\eta\gt0`$, [the same-count variant](same.md) gives the same pattern obstruction with no extra NOT subject to (10) plus (18) with its parameters. This transfers even an exact NOT minimum when the size test fits. For $`F\lt2^{k-1}`$ its shorter variant and sufficient size slack rule out minimality.
* **All fixed degrees.** Existence of a growing saver at some fixed polynomial degree is equivalent to existence at some fixed degree with this full pattern obstruction and constant-substitution property. Take a larger fixed degree covering the quadratic term and logarithmic copying. The converse forgets the extra properties. For good-row existence at a changed degree $`b\ge8`$, use the socket proof with auxiliary monotone exclusion $`P^{b+6}`$ in its block parameters. The cut guard costs $`P^b`$ and the covering amplification uses $`O(P^5)`$ copies. Only the constant in the logarithmic block length changes. The implication preserves both an all-large-orders saving and a saving on a subsequence separately.

## Tests that survive changing the record

The [interleaving argument](https://github.com/amcnamara/research-complexity/blob/60cd8ddfa1018a5a47c825b8236b427170b2b9e7/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-001629-interleaving.md) charges data pins and chains of shared control settings so that deleted bits are determined by the others on the final face. For any full unpruned version above, $`\Omega(2^h)`$ full words on every indicated face rule out that implication for **any unbounded number** of erased positions among the $h$ actual bits. This includes arbitrary repositioning and even unrestricted exact recovery from the rest. The interleaving price therefore cannot fit the allowed pins for such a deletion whenever its other premises hold.

For the grid and the two new complete layouts, [the pruning test](chains.md#pruning-and-arbitrary-new-output-gates) permits arbitrary omitted levels, positive left replacements using available wires, boundedly many other NOTs, shared controls and a new decision, retaining the stipulated comparisons and parent gates in round order. Good rows now refer to the **modified** correct circuit at the cap. The first wrong live left supply forces a constant suffix of later retained inputs. Few full words are possible at early faults, even if a lower branch remains active. Each such word touches at most two strict block steps. Counting inside the steps gives $`\Omega(2^J)`$ actual prefix patterns, the endpoint score bound (6), and only a bounded number of omissions through the first $J$ retained bits. This does not prove the same scattered-bit recovery obstruction after arbitrary pruning or replacement of the comparison logic.

The earlier [width-four rank obstruction](../l3-prefix/prefix.md) at `77502b1a38b160fc759a7eb50fb447cf271af927` restricts **fresh minima** on all eligible common wire products with the specified hardness at actual size or at the cap. That separator saves a fixed amount. Here the hypothesis allows a growing saving. The chains count changes of certified words and switch refinements on a particular family of positive cubes, with no requirement of minimization. The calibrated weight range uses this installation. Neither assertion supplies the other's quantifiers.

## Overlap and verification

The [earlier asymmetric comparison](https://github.com/amcnamara/research-complexity/blob/0a5e4ff0dd7c4018c5fad66c04dbe988647444ed/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-ambiguity/merge.md) and CERT supply the ordered pivot idea. SPREAD supplies the comparison with damaged flags and the pruning model. [MERGE](../l3-residual-cost/decision.md) at `be92ba0c94c3661a3eb96aabe6df069bacb40972` supplies weighted jumps, temporary and permanent traversals, the single-marginal schedule and the array cost of reading ahead. The deductions here are the fine-chain test through early faults, the calibrated one-extra or same-count implementation, and the second array bound for waiting to reuse controls. Together the two array bounds match the traversal price up to $`O(U)`$ for arbitrary loads including bypasses. This converse assumes a full strictly ordered array and fresh traversal of intervening gates. It neither requires an implementation to keep that array nor rules out cheaper sharing.

[Fischer, Yale TR-1104, Theorems 4.1 and 4.3–4.5](https://engineering.yale.edu/application/files/8117/3688/9867/tr1104.pdf#page=16) treats the inversion count of a system and the general input-complement construction. [Beals, Nishino and Tanaka, SIAM abstract](https://doi.org/10.1137/S0097539794275136) improves inverter size at the full input inversion budget. That budget exceeds a growing saver's count even with one extra gate. [Amireddy, Jayasurya and Sarma v1, Theorem 4.3](https://arxiv.org/pdf/2301.00136v1#page=17) gives adaptive monotone queries. [Sheshadri v2, Theorem 17 and (35)](https://arxiv.org/pdf/2608.07611v2#page=30) uses common random prefixes in a discrimination argument with error. [Kardeş v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) uses weight intervals to give a fixed saving for monotone families. Our question concerns the actual word of an already cheap implementation on all socket faces, with exact answers and an explicit charge for each reuse. See also the [source audit](../l3-prior/sources.md) at `95936cd9c54e2411219628f3c54511442cc9fa6c`.

I compared published program and historical text and semantic matches for inversion complexity, shared controls, monotone queries and replay. Offline title and two-way citation searches included `10.1145/320941.320945`, `10.1137/S0097539794275136`, `2301.00136` and `10.1007/978-3-030-58150-3_23`, `2608.07611` and `2612.00464` with DOI aliases. S2AG CS v2 is dated 10 November 2026 with citing years from 2020 and abstracts from 2018, the arXiv window through 25 December and Crossref associations from July. The historical index and DOI vectors indicated staleness. The SIAM record did not resolve in S2AG, the title for `2608.07611` conflicted with the PDF, and the ECCC site for TR26-361 returned a maintenance page on recheck. The comparison uses the Yale revision and the linked arXiv editions. Earlier editions and recent links are incomplete. Priority is open.

Run from the repository root with built Mathlib. Set `MATH_PACKAGES` if the package directory differs from the checkout default.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-cube-agreement
python3 -B "$d/replay.py"
node --test graph/test_markdown_math.cjs
```

[Replay](replay.py) runs the five Python controls, the Markdown preflight and six Lean lemmas. Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors passed. The printed axioms are contained in `propext`, `Classical.choice` and `Quot.sound`. [Delay.lean](Delay.lean) covers the asymmetric interval step, permanent comparison under the width and jump bounds, lower-parent arithmetic and the bin inequality. [Pivot.lean](Pivot.lean) covers the comparison of ordered tags and one inductive step of their fold. The general circuit inductions, physical costs, face implications, summations and asymptotics are hand proofs. The earlier independent face verdict does not cover this transformation.

**Next decision.** The first missing premise for a counterexample at the literal cap is a growing saver with the necessary gate slack. Conversely a universal restriction theorem must use something the transformation cannot preserve. Test a restriction after **minimizing physical size at a fixed NOT allowance**, where re-encoding may lose that second optimality. Alternatively seek a conclusion invariant under all decision-preserving changes of record. The unrestricted value of $`K_8(P)`$ remains open.
