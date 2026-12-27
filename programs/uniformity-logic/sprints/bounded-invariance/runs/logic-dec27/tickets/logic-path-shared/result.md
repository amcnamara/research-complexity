# How many parts must two path orders share?

**PATH candidate.** Vanishing worst-case relative error with two table calls requires at least $`(1-o(1))2^{u^2}/u!`$ parts. A uniform compiler with two **nonadaptive** calls achieves it with at most $`(1+O(u^{-2}))2^{u^2}/u!`$ parts. This is asymptotically one per relabelling orbit. In particular $`2^{o(u^2)}`$ parts cannot suffice, even with an arbitrarily large finite rank supply.

## Experiment and conclusion

For $`u\ge2`$ take $`N=2^{u^2}`$ labelled digraphs with loops. Let $k$ be least with $`k!\ge N`$. On a Boolean table $f$ the source disagreement $\Delta$ is the chance of different bits on a uniform graph and its independent uniform relabelling. Use the same path size $`k+3`$, table access and polynomial bit clock as in [the independent-order model](../logic-path-moments/result.md) at `0e184f623bb678269bbc4c3bed17d6ae61d072d3`. The present limit is two charged calls **on every rank and table**, including repetitions.

Fix a public polynomial-time partition into $L$ nonempty parts of the $`V=(k+3)!`$ traversal ranks before seeing the table. Draw a uniform rank $R$ and an independent uniform member $`R'`$ of its part conditional on that part. Both marginals are uniform. Evaluate the same deterministic compiler separately, with only its own rank and charged access to $f$ at size $u$. Let $D$ be the chance of unequal outputs. Require both $`D=0`$ iff $`\Delta=0`$ and the existence of two orders with unequal outputs iff $`\Delta\gt0`$. Ordinary disagreement allows orders in different parts. Only $D$ must approximate $\Delta$. The relative error is $`\epsilon=\sup_{\Delta\gt0}|D/\Delta-1|`$ at each size.

* [Lower bound](lower.md). Write $`\tau=u!/N`$ and $`\eta=2^{-\lfloor u^2/2\rfloor}+2\tau`$. Even with adaptive calls and uneven parts,

```math
L\ge\frac{1-2\eta-6\epsilon}{(1+\epsilon)\tau}.
```

* [Upper bound](compiler.md). There is a construction with active fraction $`\beta=1-O(1/u)`$ and centered permutation norm $`\lambda=o(1)`$ for which every table satisfies

```math
0\lt\beta(1-\lambda^2)\le D/\Delta\le\beta\le1
\quad\text{whenever }\Delta\gt0.
```

The construction gives all zero outputs on every invariant table. Each positive output exhibits two different replies in one orbit. It is zero off directed spanning paths and at unused sizes. One program works for all bounds. [The size map](compiler.md#uniformity-and-through-bound-transfer) preserves existence and absence of disagreement through every unary bound.

The shared part $B$ has entropy $`H(B)=I(R;R')`$ in bits. The [weighted lower bound](lower.md#shared-entropy) forces at least $`(1-o(1))\log_2(N/u!)`$ bits for vanishing error, while the construction gives at most $`\log_2(N/u!)+O(u^{-2})`$ by its part count. These are distributional costs. The key in the algorithm is a graph and polynomial-size metadata using $`O(u^2)`$ bits. No efficient dense numbering of the keys is assumed.

## What makes the bounds meet

**Necessity.** Pin at most two orbits by running one reference rank on zero. Ordinary agreement fixes the output of every rank on invariant tables respecting those pins. A different answer requires an inconsistent transcript, hence two queries to the same free orbit. The first address determines that orbit even under adaptation. Test a nearly balanced table separately on each free orbit and then on their union. In a part the response probabilities add. Their disagreements $`2p(1-p)`$ lose cross terms. Relative accuracy bounds the total loss, forcing almost all the weight onto parts where one orbit alone changes the output on nearly half the ranks. A separate test on that orbit limits the weight it can account for to about $`u!/N`$. One part gives exactly independent orders, regardless of the number of ranks.

**Sufficiency.** If each orbit could be used directly, compare its representative bit with a uniform orbit bit. The first bit cancels between the two evaluations and forces ordinary agreement on invariant tables. [The cell construction](cells.md) implements a refinement with only $`O(u^{-2})N/u!`$ excess cells. Four distinguished vertices often give a canonical order. For failures use a fixed prefix and stable sorting of the suffix. Controlling the expected product of the factorials of tie sizes bounds the number of cells, even for rare failures.

A table can put its entire discrepancy on one split orbit. Accordingly [the compiler](compiler.md#compiler-and-relative-error) applies a short permutation word to the local graph before reading the second bit. The loss from splitting is twice the squared norm of the resulting centered cell means, scaled by $\beta$. Contraction bounds it relative to $\Delta$ even for one defect. The word uses the [indexed permutation list](../logic-path-density/generators.md#source-and-what-is-being-imported) and [padded norm estimate](../logic-path-fidelity/walk.md#starting-from-the-prior-comparisons), including their stated [Kassabov expansion inputs](https://arxiv.org/pdf/math/0505624v1#page=12). The constants are large.

**Sampling and arithmetic.** Allocate $d$ slots to each graph with $`d\,u!\mid V`$. Part sizes divide $V$, including the inactive intervals. [The exact sampler](shared.py) maps the first rank and one fresh independent uniform rank to the required mate with no further randomness, rejection or oracle access. The low slot bits supply the permutation word. Ranking, unranking, the public key, the conditional draw and the evaluation overhead take worst-case polynomial bit time in $u$, with $`O(u^2)`$-bit rank arithmetic. Add at most twice the clock of the supplied source on a matrix of length $`u^2`$ per evaluation. Uniform input ranks are the random resource.

## Which common information is being measured?

[Kumar, Li and El Gamal, Exact Common Information, Section II, equation (1)](https://arxiv.org/pdf/1402.0062v1#page=2) define one-shot common entropy by minimizing $`H(W)`$ over exact generation of a specified pair with local private randomness and conditional independence given $W$. See [ISIT 2014](https://doi.org/10.1109/ISIT.2014.6874815). For a fixed partition law, data processing gives $`I(R;R')\le H(W)`$ and the part itself attains equality. This identifies their common entropy for that law, separately from expected prefix code length.

For comparison, exact generation of the **source graph pair** has common entropy equal to the orbit entropy by the same argument. That is $`\log_2(N/u!)+\mathbb E\log_2|\mathrm{Aut}(G)|`$ for a uniform graph $G$, with the last term $`o(1)`$ by [the moving-permutation estimate](cells.md#counting-the-exceptional-cells). The missing premise is exact simulation of that pair. Here even the rank law is chosen by the compiler designer. Only the disagreement statistic for each unknown table is prescribed. Deducing a lower bound under that weaker observation requires the two-query argument.

[Ghazi, Kamath and Sudan, Definition 2.1](https://arxiv.org/pdf/1607.04322v1#page=6), [FOCS 2016](https://doi.org/10.1109/FOCS.2016.65), study local functions of independent copies of a given joint source approaching a fixed target in total variation. Their formulation does not require one two-query rule and one partition working simultaneously for every table, including discrepancies of order $`1/N`$. [The graph comparison](cells.md#comparison-and-finite-tests) records why average-time canonization alone also leaves a gap.

Local lexical, semantic and academic searches covered shared randomness, common entropy, non-interactive simulation and random graph canonization. Reference and citing searches used preprint and publication identifiers where available. The S2AG CS snapshot of 2026-11-10 restricts both endpoints to CS and citing years to 2020 onward. The Crossref to arXiv data were dated 2026-07 and arXiv metadata ran through 2026-12-25. Legacy local vectors were stale and indexed reference coverage was incomplete. Primary texts above supplement these searches. Priority remains open.

## Verification and next test

Run in this directory with the linked sibling tickets present.

```sh
python3 -B charge.py
python3 -B cell_checks.py
python3 -B checks.py
```

[Charge checks](charge.py) cover adaptive trees, unequal weights and 15,503 arrays. [Cell checks](cell_checks.py) exhaust small matrices and lifts, including reduced-width failures. [Compiler checks](checks.py) cover all 65,536 tables on two vertices, all 362,880 ranks on three vertices for the nearly balanced, one-defect and invariant controls, and all 256 assignments on a split orbit at eight vertices. On arc parity at three vertices, using only the second bit fails the ordinary test while giving zero correlated disagreement. The XOR passes both tests. The asymptotic expansion regime was not executed end to end.

Lean 4.19.0 checks the finite [charge inequalities](Parts.lean) and [weighted loss identities](Energy.lean), with `propext` and `Quot.sound`. The linked proofs give commands and scope. The transcript reduction, exceptional cell count, uniform sampling, expansion application and final asymptotics are hand arguments pending independent review. The result concerns this oracle model. It gives no general inspection time lower bound.

A distinct next question is whether three adaptive calls can reduce the leading part count. With a third call a rank can choose which orbit to compare after a first query in another orbit. The first test is whether separate orbit responses can still be made additive after pinning a negligible fraction of orbits.
