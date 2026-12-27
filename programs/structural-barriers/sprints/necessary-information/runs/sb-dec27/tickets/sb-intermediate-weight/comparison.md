# Scope, earlier estimates and sources

## Two nearby guarantees

The [private header comparison](https://github.com/amcnamara/research-complexity/blob/cd94f4db18fa88ac237aea671fe0907b2fd12d5f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-header/result.md) uses triangular length $R$. In this ticket $`R\le w`$ follows by charging the diagonal pairs to disjoint sets of cover indices. [Watts, Theorem 2.2, PDF p. 5](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v13i1r74/pdf#page=5) gives this fractional lower bound for isolated entries. [Fabiański et al., STACS 2019, Section 2, p. 4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.27/LIPIcs.STACS.2019.27.pdf#page=4) define the corresponding semi-ladder on the complement after reversing the two lists.

Use the actual $`p=\lfloor w^{3/4}\rfloor`$. For $`p\ge R`$ one bit suffices. Otherwise [the peeling bound](https://github.com/amcnamara/research-complexity/blob/cd94f4db18fa88ac237aea671fe0907b2fd12d5f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-header/peeling.md) gives

```math
O\left((R/p)\log(2R/p)+\log\log(R+2)\right).
```

This already gives the target when $`R=O(w/\log(2w))`$. The [obstruction](https://github.com/amcnamara/research-complexity/blob/cd94f4db18fa88ac237aea671fe0907b2fd12d5f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-header/limits.md) at large $R$ limits the number of reports the first message can select for a fixed observer input. The [extra-input upper bound](https://github.com/amcnamara/research-complexity/blob/cd94f4db18fa88ac237aea671fe0907b2fd12d5f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-header/comparison.md#separate-comparison-with-a-free-first-message-at-the-reader) gives the reader the first message at no cost. Our [integer proof](integer.md) permits every bit to vary with the first message and supplies just the report and the question to the reader. This changes the conclusion even in the ordinary rectangle case.

The [weighted vote argument](https://github.com/amcnamara/research-complexity/blob/115caae95dbd48b5d676391df0170df2cd2e6ace/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-weighted-votes/proof.md) fixes $`\delta`$ in the first budget $`\lfloor\delta w\rfloor`$. Its cap estimate has constants depending on $`\delta`$. At $`\delta=w^{-1/4}`$ the small-weight shortcut and the whole-class rounding threshold must be reconsidered. The rounding itself still fits eventually, since $`p/2+O(\log w)\le p`$. The large records have $`\eta=\delta/32`$ and their count bound $`64w/p`$ is already of the entire desired report order. There is no remaining allowance in that estimate for growing cost per record.

More specifically $`\rho=1-2^{-\eta}=\Theta(\delta)`$. Even with one separate bit the displayed sampling estimate in the vote proof uses accuracy $`\rho/8`$ in these records. The support-cost and union-cost bounds supplied to the [weighted repair](https://github.com/amcnamara/research-complexity/blob/115caae95dbd48b5d676391df0170df2cd2e6ace/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-weighted-votes/repair.md) are of orders $`\delta^{-1}\log(1/\delta)`$ and $`\delta^{-2}\log(1/\delta)`$. Its constants and trace exponent also depend on intersection and mass margins. For one bit, exact label frequencies can avoid the sampling issue, but the number of repairs and the costs of their separate descriptions still need a new bound. None of this lower-bounds the optimized common report. [The quantitative tests](examples.md) keep the actual first budget while changing the architecture.

## Proof ingredients

[Harangi, Niu and Bai, v3, Lemma 4.3, PDF p. 15](https://arxiv.org/pdf/2208.14899v3#page=15), [journal version](https://doi.org/10.1016/j.ejc.2023.103779), identify an antiblocker at a logarithmic optimum. Take their probability space to be the index set with normalized rectangle weights and their convex set to be the hull of the supplier incidence vectors. This is exactly the reciprocal inequality used here. We give the finite derivative directly. [Last and Penrose, Theorem 20.4, PDF p. 229](https://stoch.math.kit.edu/img/Last/lastpenrose2017.pdf#page=229) give positive association for increasing Poisson events. Independent Bernoulli inclusion with our parameters corresponds to positive counts at the atoms of a finite Poisson process. [Association.lean](Association.lean) proves the needed finite statement without a Poisson limit. The two uses of the same reciprocal costs, to restrict the suppliers and then select a common list of witnesses, are part of the present derivation.

[Littlestone, Machine Learning 2, 1988, Theorem 7, p. 300](https://www.cs.cmu.edu/~wcohen/10-605/papers/winnow.pdf#page=16) analyzes promotion and deletion for a sparse disjunction. See [Arora, Hazan and Kale, Section 3.1, p. 12](https://www.theoryofcomputing.org/articles/v008a006/v008a006.pdf#page=12) for the related linear-margin analysis. In [the sparse argument](sparse.md) every incidence test is zero or at least one under the supplier's weighted vector. The gain needed here is a bound on the number of leaves of a public tree. The promotion factor changes with the estimated mass and the two branch costs must satisfy a simultaneous exponential inequality.

## Neighboring models

* [Malak, Definitions 2–4, pp. 3–4](https://arxiv.org/pdf/2204.11927#page=3), [ITW 2022](https://doi.org/10.1109/ITW54588.2022.9965814), studies fractional coloring for point-to-point compression with decoder side information. Our fractional number covers supplier–question pairs and constrains a private earlier message. The final number of reports is an ordinary coloring number for fixed supplier classes.
* [Alon et al., v2, Lemma 32, p. 28](https://arxiv.org/pdf/2107.08444v2#page=28) extract a coloring from a disambiguation. [Cheung et al., ICALP 2023, Theorem 6, p. 3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol261-icalp2023/LIPIcs.ICALP.2023.42/LIPIcs.ICALP.2023.42.pdf#page=3) obtain a dimension obstruction for completions of a partial class with small Littlestone dimension. Our choice of the first partition changes the partial rows themselves, and all resulting rows must share one completion library. The [fixed-partition and related comparisons](https://github.com/amcnamara/research-complexity/blob/cd94f4db18fa88ac237aea671fe0907b2fd12d5f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-header/comparison.md) remain in force.
* [Sefidgaran and Tchamkerten, v2, Definition 5 and Theorem 3, p. 12](https://arxiv.org/pdf/1312.3631v2#page=12) use a Markov hypothesis on a directed tree for their rate region. The present promise factors given the last input, with one use, maximum binary lengths and no source distribution. The [weighted source comparison](https://github.com/amcnamara/research-complexity/blob/115caae95dbd48b5d676391df0170df2cd2e6ace/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-weighted-votes/comparison.md) also distinguishes the earlier cover-free, packing and intersection examples. In particular [Hajiabolhassan and Moazami, Theorem 1, p. 3](https://arxiv.org/pdf/1008.3691v2#page=3) relates disjoint-set incidence to an ordinary biclique cover. This leaves the optimization over both encoders untouched.

## Search coverage

On 27 December 2026 UTC the shared semantic and lexical indexes, academic graph and external primary sources were checked for common or private decoders, partial concepts, independent-set containers, fractional biclique covers, graph entropy, positive association and multiplicative updates. The snapshots reported S2AG CS v2 as of 10 November 2026, citing years from 2020 and abstracts from 2018, arXiv release 316 with metadata through 25 December and July 2026 Crossref. The local incoming and outgoing S2AG counts were as follows.

| Record | Incoming | Outgoing |
|---|---:|---:|
| Harangi et al., both arXiv and journal | 2 | 10 |
| Malak, both arXiv and ITW | 19 | 31 |
| Littlestone, [first identifier](https://doi.org/10.1023/A:1022869011914) | 364 | 0 |
| Littlestone, [second identifier](https://doi.org/10.1007/BF00116827) | 27 | 0 |
| Arora et al., journal | 589 | 0 |
| Alon et al., arXiv | 81 | 69 |
| Cheung et al., arXiv | 7 | 11 |
| Fabiański et al., arXiv | 30 | 0 |
| Sefidgaran and Tchamkerten, both versions | 9 | 0 |
| Hajiabolhassan and Moazami, both versions | 0 | 0 |

The two records for Littlestone may overlap. Book and chapter lookups for Last and Penrose did not resolve locally. The earlier comparison files record additional missing proceedings and historical coverage. These are discovery checks. Priority and independent verification remain open.
