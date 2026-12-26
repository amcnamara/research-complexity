# Removing the dedicated pair gates and comparing the results

## What changed

The [earlier mixed-width example](../ge-unary-density/density.md) at `cebe0c235e266d607da640adca24882110fcd422` had a polynomial unary proof at a degree just below twice the input budget. The deletion control below shows why removing just the pair gates leaves that possibility intact. A different construction gives the negative answer.

* [Count chains](core.md) at `604a353e62029a5818e4719f4b43290ac5fbd43d` give a degree-eight polynomial-bit integer certificate and an exponential unary lower bound at all degrees. This is the part needed for the simulation obligation.
* [Selector repair](diagonal.md) at `c1b5c9eead4ff841a4cf83155f22b105986fd2cb` gives the stronger promise of small rational mass on the **same** formula, with both input witnesses of at most logarithmic degree. The lower bound tests the final identity, including terms that read common variables. It is independent of how an algorithm groups, identifies or cancels terms.
* [Common width](slack.md) at `0a5e01172141d6bb33834939e4b674c97a64e448` quantifies the extra degree above the normalized clause width. For $N$ variables and growing allowance $s$ up to the logarithmic clause width, the worst-case leading exponent of unary mass is $s$ in base $N$. Here the binary proof uses no extra literals. Bounded allowance gives a polynomial existence guarantee. In all cases normalize clauses by dropping tautologies and counting distinct literals.

These are candidate mathematical arguments. The program's status requires independent assessment. A review should first test equation (5) of the core on monomials meeting several links with replicated activities and on the terminal link from each side. A separate falsifier for the strongest extension would be a cube that distinguishes holes in three label blocks of one monotone cut.

## Deletion control

Use **the earlier parameters only in this section**. With $`m=h^2`$, $`n=2^m`$, $`d_0=m+4h+1`$, $`T=n+n^2`$, take the delayed incidence construction of the earlier example. Delete every separate gate added just for a pair of distinct leaves, including its private variables and private padding. Keep the global tree and all incidence trees. In particular an incidence of two rows has its ordinary two-child addition. The two input proofs survive since they use only the aggregate tests and tree errors. The lower bound through $`d_0+m-1`$ survives by deletion. Any proof using only the remaining clauses is a proof on the old instance ignoring the deleted variables.

Denote the three rows of stage $k$ by $`P_k,Q_k,R_k`$ in their original order, and let $`Y_i`$ be the parity of row $i$. Take $`K=1-\sum_iY_i`$ from the global root and its addition errors. The incidence aggregates from the remaining tests satisfy

```math
\begin{aligned}
G_u &=Y_I+Y_U+\sum_{k=0}^{n-1}Y_{R_k},\\[0pt]
G_{c_k}&=Y_{P_k}+Y_{Q_k},\qquad G_{b_k}=Y_{Q_k}+Y_{R_k}.
\end{aligned}
```

For $`k\ge n`$, the incidence tree of $`b_k`$ itself supplies the product of its two children, by [the local product expansion](../ge-unary-ratio/family.md) at `6204b221ac26a48b900125dae39ea18399075da9`. Therefore the needed identity is

```math
1=K+G_u+\sum_{k=0}^{T-1}G_{c_k}
  +\sum_{k=n}^{T-1}\left(Y_{R_k}G_{b_k}-Y_{R_k}Y_{Q_k}\right).
```

Each parenthesis equals $`Y_{R_k}`$ by idempotence. This uses the earlier escape on just the late third rows. The aggregate lists have degree $`d_0`$. The product list before private padding has degree at most $2m+1$, hence at most $`d_0+m-1`$ after the extra $`d_0-m-2`$ bits. The factor $`Y_{R_k}`$ costs $`2^{m-1}`$ odd words of width $m$ on each aggregate term. There are $O(T)$ remaining gates, so for example

```math
O\!\left(T(m+2^m)4^m 2^{d_0-m-2}\right)
```

bounds the unmerged unit mass. Here the global and $u$ trees are used once each and every $`b_k,c_k`$ tree has just one gate. Enumerating this list including the indexed sources takes polynomial time in $n$. The formal complement charge at degree $`d_0+m`$ is polynomial too. Thus the first polynomial unary degree remains **exactly** $`d_0+m`$.

Run `python3 -B deletion.py` here. [The control](deletion.py) expands the global and incidence trees, checks raw source containment, gives each chosen source its proper private pads and tests the resulting multilinear identity. The three smaller controls vary delay, remaining stages, word width and extra pads independently.

| Delay | Later stages | Word width | Extra pads | Raw sources | Merged mass | Output degree |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 2 | 444 | 1,032 | 6 |
| 2 | 3 | 2 | 1 | 8,568 | 7,888 | 7 |
| 1 | 2 | 3 | 1 | 26,688 | 26,688 | 9 |

## Prior work, verification and boundaries

[Göös et al., v3, §2.5 question 3](https://arxiv.org/pdf/2205.02168v3#page=10) ask for a simulation on CNFs. Their §3 provides a related use of low-degree coefficient bounds and XOR for Sherali–Adams. [Filmus et al., ITCS 2024, Lemma 5.3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol287-itcs2024/LIPIcs.ITCS.2024.48/LIPIcs.ITCS.2024.48.pdf#page=16) use XOR to transfer required Nullstellensatz degree to size. Here a proof of constant degree exists, so the argument must preserve the coefficient budget while restricting.

[Braulov, Filmus and Smal, v1, Theorems 3.4 and 4.1](https://arxiv.org/pdf/2612.37676v1#page=12) relate the binary and unary proof conventions to Weighted and Signed Hitting. Their qualitative strictness attribution to Cavalar, Göös, Riazanov, Sofronova and Sokolov cites a personal communication. This investigation uses no theorem from that communication. The evidence supplies a direct derivation, the simultaneous small rational mass condition and the quantitative extra-degree comparison. Neither priority nor the extent of overlap with unpublished arguments is established.

[Lee, Prakash, de Wolf and Yuen, Appendix C, (30)](https://arxiv.org/pdf/1601.02311#page=30) describe the symmetric knapsack moments. The needed application permits counts exceeding the layer size. [Atserias, Lauria and Nordström, v1, §3 and §4](https://arxiv.org/pdf/1409.2731v1) use relativized pigeonholes and restrictions in size lower bounds. Here the interval proof charges every additional literal in a static equality, and works at arbitrary replacement width. The earlier selector calculation at `6833bd12d4c5f675a07c6555b9a88a8e337b6dbf` supplies the [two specified selector estimate](../../reports/2026-12-26-060558-selector-cost.md) used in [diagonal.md](diagonal.md). The common-width example uses its own ordered-cut estimate.

Searches included the shared research index, semantic retrieval with lexical fallback, offline academic graph and primary web texts under unary and integer Nullstellensatz, signed and weighted hitting, coefficient size, XOR, prefix matching, symmetric knapsack, relativized pigeonhole and interval encodings. Citation and reference checks included [the benchmark's journal identifier](https://doi.org/10.1145/3663758), the preprint and earlier conference records, and the [previous search](../ge-unary-ratio/ceiling.md). S2AG CS coverage through 2026-11-10 predates the December hitting paper. The arXiv metadata snapshot through 2026-12-25 and web searches give partial recent coverage. We use the stated preprint locators where editions could differ.

The three Lean files check inversion, recurrence and conditional algebra, capped averaging, and interval boundaries. They do not yet verify the full CNF construction or the connection from each conditional law to all refined violations. Four Python scripts exercise exact finite controls. None of these comparisons asserts an ordinary circuit lower bound, a total-search algorithmic lower bound or a resolution of the class problem. The remaining verification target is an independent check of the all-degree proof under the exact twin-literal conventions. A separate quantitative question is whether the subleading gap between the two bounds for common width can be reduced to polynomial factors uniformly up to logarithmic allowance.
