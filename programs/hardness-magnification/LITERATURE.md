# Hardness magnification · evidence and ticket priorities

[Opening questions](sprints/locality-barrier/SPRINT.md) · [Search coverage](../2026-12-27-search.md) · [Bibliographic leads](sources.tsv)

## The implication to preserve

**MERGE and SYNTH.** Start with [McKay, Murray and Williams, Theorem 1.4, third bullet, and §5](https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf#page=3). The paper treats search, allows a fixed oracle in PH, and compares size and depth simultaneously. Its construction merges descriptions of children. Trace the cost of obtaining descriptions separately from deciding membership.

For the opening problem use the [CSLib decision specialization](https://github.com/cslib-community/cslib-frontier/blob/main/CslibFrontier/Computability/MCSP/Magnification.lean#L825-L845) and [declaration index](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/MCSP/Magnification.html). For one fixed inner exponent $k$, and every integer $`c>0`$, the needed lower bound exceeds $cN(n+1)^c$ on some $N=2^n$. Count all gates in binary De Morgan circuits. This stronger hypothesis on size alone suffices. Pin the exact declaration and dependencies before using it for formal verification. The [state record](STATE.md) keeps that hypothesis open.

Three alternatives deserve explicit comparisons.

* [Oliveira and Santhanam](https://doi.org/10.1109/FOCS.2018.00016) and [Oliveira, Pich and Santhanam](https://doi.org/10.4086/toc.2021.v017a011) give different variants and resources. Identify the approximation gap, the promise and the class separated before importing a threshold.
* [Hardness Magnification for All Sparse NP Languages, Theorem I.1](https://doi.org/10.1109/FOCS.2019.00077) makes sparsity a resource. Retain the dependence of the language and its density on the requested exponent. Choosing a new hard language for each polynomial budget does not establish one language outside P/poly.
* [Atserias and Müller](https://arxiv.org/abs/2503.24061) use sparse distinguishing matrices. Compare the distribution and formula model at their strongest threshold. Any application to a worst-case decision DAG needs a size calculation in that model.

## Where a method has to change

**ORACLE.** [Chen, Hirahara, Oliveira, Pich, Rajgopal and Santhanam](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITCS.2020.70) compare methods that also work when small gates can compute arbitrary functions with cheap oracle constructions. Use the [full version](https://arxiv.org/pdf/1911.08297#page=13) for the parameters. Try to run each proposed lower proof with the same query count, arity and path adaptivity as the upper construction. Only a match justifies eliminating that proof strategy.

**LOCAL and FIBER.** [Murray and Williams](https://theoryofcomputing.org/articles/v013a004/) study restrictions on reductions to MCSP. [Allender and Hirahara](https://eccc.weizmann.ac.il/report/2017/073/) distinguish other minimization problems and types of reductions. [Vasiurin's deposit](https://zenodo.org/records/25213400) studies maps completing partially specified tables. Compare what the map learns about labels, the output length and access to oracles. The [opening calculation](BASELINE.md) instead permits a different collection of arbitrary affine observations for each output bit. A parity may inspect the entire input. Its image-size bound applies only to exact decoding.

[Element Distinctness, v4, §14.12](https://www.preprints.org/manuscript/202611.0576) flags both the density of the accepting set and the lack of a magnification implication for that target. Check the [Lean project](https://github.com/danielweis/list-distinctness-circuits) separately. Even accepting the reported superlinear bound, one logarithmic exponent on that function falls short of the decision premise. The research question is whether a reduction can preserve enough of the argument after changing the target.

Read [Li's truth-table quotient comparison](https://zenodo.org/records/24054918) before crediting a new small-fiber argument. It examines transfers between thresholds in the one-tape setting. State whether the size of each fiber is an assumption or follows from the observation model. The [range-query problem of Bille and coauthors](https://arxiv.org/abs/2608.17907) also allows preprocessing. Giving the encoder the decision itself destroys the local obstruction.

## Claims to compare before spending a second ticket

**CHARGE.** Compare [Artsemyeu's De Morgan calculation](https://hexagonmath.org/pdf/2612.02342v2) with [Thistlethwaite, v3](https://zenodo.org/records/25138478), which reports a coefficient exceeding two in the full binary basis at threshold $\lceil n^{5/3}\rceil$. Preserve the inner basis too. Both claims concern a linear scale. Test whether restrictions can be iterated without destroying the instance family. The Hexagon identifier is specific to that host. Consult [Matsuo's audit](https://zenodo.org/records/23234961) for examples of gaps in moving from a formula argument to a shared DAG.

**TARGET.** Compare [Hrubeš, Theorems 2.3 and 2.5](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=6) with the [algebraic program](../algebraic-complexity/STRATEGY.md). Test the minimum over all positive shifts on the *same* exact slice. A selected submatrix must be justified by maps into opposite decisions at that threshold.

**Park unless the model changes.** [Ilango](https://eccc.weizmann.ac.il/report/2019/021/) considers restricted circuits. [Austrin and Risse](https://arxiv.org/abs/2311.12994) lower-bound proof degree. [Werby](https://zenodo.org/records/25610341) treats partial inputs and bounded depth. [Hirsch and Volkovich](https://arxiv.org/abs/2612.32844) use oracle access and fixed polynomial bounds. Each can supply controls. None by itself verifies the size premise in this program.
