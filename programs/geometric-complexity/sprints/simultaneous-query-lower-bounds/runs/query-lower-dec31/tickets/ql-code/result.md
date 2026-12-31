# Simultaneous dependence on common recovery sets

**CODE · open at both requested rates.** At $5u$ labels per nonzero grid request, even the same numerical decoder coefficients can pass every batch through $`\lfloor u/2\rfloor`$ requests, with independent scalar changes to their targets. Yet no one dictionary can work on all those lists, even if all coefficients are reconsidered. The missing condition is a **single linear map on the joint span** across all batches. Below are the quantitative limits on testing for it.

All statements use the [sprint's real measurement model](../../../../SPRINT.md), one list for all outputs, arbitrary reals, reuse and cancellation, with no access to the data beyond the paid labels. A dictionary in a batch must be one witness for that entire batch and every real matrix. Only in the local tests is the dictionary allowed to change between batches. Random choices establish existence of fixed families. There is no allowed query error.

## What the joint constraints buy

* [Fixed coefficients, (1)–(3)](joint.md). Stack the maps to label coefficients as $C$ and the required output tests as $B$. The obstruction is exactly $`B(\ker C)`$, of dimension $`u^2-\Delta`$ for square signs. A common sample $X$ pays once for the joint space $`B(C^{-1}P_X)`$, where $`P_X`$ is its coordinate space. This can strictly exceed the sum of spaces recovered separately. Other decoders on the sample can recover still more. Ordinary partial capture only uses separate hits. On the grid, testing all families of at most $`L-u^2+u+1`$ requests suffices for fixed coefficients. A one-dimensional obstruction can require $`(1-o(1))L`$ requests and disappear on the very same lists after redecoding.
* [Free redecoding, (4)](path.md). There are prescribed lists on a subsystem of the grid shorter than $5u$ whose incompatibility requires at least $`(1+o(1))u^4`$ requests. With lists of length $`O(u^2/\log u)`$ and the whole grid or sign cube specified, at least $`(1+o(1))u^5/\log_2 u`$ requests can be necessary. The completions use known designs on disjoint labels. New lists bypass the contradiction.
* [Independent rescalings on batches, (10)–(13)](batches.md). With coefficients fixed across tests the least list cap for this stronger test on every batch of size at most $h$ is

```math
       u+(1+o(1))\frac{4u\ln u}{\ln(u^2/h)}
       \quad\text{for}\quad
       u\le h\le (1-\ln^2(u)/\sqrt u)u^2.
```

The upper examples can simultaneously fail globally after arbitrary redecoding. Near the upper endpoint the cap is $`o(u^{3/2})`$. These examples price a particular local criterion. Success for every batch under this criterion is neither required by the sprint nor sufficient for global recovery.

## A global conditional inequality and its adverse case

For one globally exact family $`C_x`$, let $`\rho`$ count independent scalar functions $`\lambda`$ supported by a common replacement dictionary per function, with $`D_\lambda C_x v=\lambda(x)xv^\top`$ simultaneously on all nonzero requests. Take the minimum dimension of **restrictions of this space** after deleting at most $`2/u^3`$ of the full grid's size. Then $`\rho\le 2u-1`$ sharply. For integers $`k\ge1`$ with $`k(k+1)\lt2u`$ put $`m=1+u\binom{k}{2}`$. The [global bound (6)](sharing.md) on the mean list length $s$ is

```math
 \rho\ge 2u-k \quad\Longrightarrow\quad
 s\ge(u^3-m+1)\left(1-\left(\frac{4u-2k-1}{u^4}\right)^{1/m}\right).
```

This reaches matching order for $`k=O(\log u)`$ and the milestone for $`k=O(u^{1/4}\sqrt{\log u})`$. Joint constraints supply a large space of functions with few zeros before sampling enters the proof. No lower estimate on $`\rho`$ of this strength follows from the definition of the model.

[Changing the decoder, (14)–(16)](recoding.md) rules out requiring such a premise of **every** cheap decoder. On any full grid scheme one can keep the readings and at most double worst cost while forcing $`\rho=1`$. On signs the corresponding exact statement costs a factor of three. Even request-dependent linear changes of the **whole** output must be constant. On the grid one can make this conclusion hold after erasing a $`1/(128r)`$ fraction of the equations by request, where $`r=\mathrm{rank}(C)`$, at worst cost at most $`48s`$. The full deletion tolerance follows at a constant increase in size. Replacing the coefficients anew is outside this obstruction.

**Decision.** Retire separate hit counting, independent witnesses on small batches and a universal high rescaling hypothesis as sufficient tests. The [checked full-grid design](https://github.com/amcnamara/research-complexity/blob/abd149c26812e2b05651285c69e6307c2260ebcd/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/review.md) already has $`\rho=O(u/\log u)`$. A distinct question is whether a putative strict improvement forces the **existence** of a comparable-cost redesign with the premise of (6). More generally one needs to exclude $`B(\ker C)=0`$ simultaneously for **every** low-cost choice of lists and coefficients. The prescribed-list obstructions exclude only particular choices. No conclusion about the general sign inequality, the unrestricted optimum or the original register's rectangle question follows.

## Comparison and verification

The comparison starts at [the sampling control](https://github.com/amcnamara/research-complexity/blob/8f125d4e2d92100ef1482b8d1a8a285f7bd304d7/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/reports/2026-12-31-sample.md) and [INFORMATION's local rank witnesses](https://github.com/amcnamara/research-complexity/blob/ec1ef7703daa3edfcc6fb5792f3f0da248835b54/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-information/local.md). The five notes give primary locators, proof dependencies, controls under changes of basis and the differences from earlier results. The batch test uses the multiset Hall criterion with label erasures. The global bound uses Macaulay's theorem. Neither standard ingredient is a novelty claim.

The published program and historical searches included sampling, dependence, linear recovery, prescribed subspace incidence, erasures, batch codes and growth of polynomial spaces. The offline academic search used arXiv snapshot 316 through 2026-12-29, the 2026-11-10 S2AG CS subset and the July 2026 Crossref mapping. I checked reference and citation coverage across preprints and journal identifiers for the cell model, batch comparisons and prescribed incidence, including arXiv 1504.01836, 1701.02708, 1511.04580, 1102.4951 and 1603.04109. Coverage is partial. The CS subset restricts citing years to 2020 onward and abstracts to 2018 onward. Preprint edges were often missing. The journal identifiers for the incidence and Macaulay sources were unresolved locally. For [Guo and Zhang](https://doi.org/10.1016/j.dam.2026.04.038) only publisher excerpts were available for comparison. Priority remains open.

All five scripts passed on exact counts, rational ranks or explicit identities. The pinned [sample replay](https://github.com/amcnamara/research-complexity/blob/8f125d4e2d92100ef1482b8d1a8a285f7bd304d7/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/reports/check_sample.py) passed 131,072 sample comparisons, 2,048 matrix units and 24 threshold tests. The pinned [address replay](https://github.com/amcnamara/research-complexity/blob/abd149c26812e2b05651285c69e6307c2260ebcd/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/stress.py) passed 256 toy comparisons, two adverse perturbations and six boundary cases. Those checks reproduce finite controls only.

The five Lean files cover 15 declarations using Lean 4.19.0, `--trust=0` and warnings as errors, with axiom reports limited to `propext`, `Classical.choice` and `Quot.sound`. They cover rank identities, consistency and propagation implications, group growth arithmetic, a dimension-to-sampling implication, independent scaling, captured subspaces, two output comparisons and stable span trimming. The instance constructions, polynomial and probability arguments, application of Macaulay's theorem and asymptotic deductions are hand proofs. Each note gives its own replay commands. These are author results without an independent verdict.
