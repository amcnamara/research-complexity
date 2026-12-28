# SOURCE handback · shorter uniform reports

**Candidate under the original seed law.** On every sufficiently large even exponent, $132$ fixed, exact deterministic readers finish the specified reports on all target words from blank in $`O_\mu(BQ/(n^{1/4}(\log n)^{1/8}))`$ steps apiece. For these readers the seed probability admitting any jointly matching genuine negative in radius $33Z$ is $`2^{-\Theta_\mu(q^2/\log q)}`$. The readers precede every fixed positive time coefficient and bounded width multiple of $`Q^2`$. See [the exact quantifiers and observations](horizon.md#model-and-event).

## Change to the source argument

The [parent result](https://github.com/amcnamara/research-complexity/blob/a3330eeb4984b63c9bb9c0255b7796420b84218b/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-preparation/uniform.md) got below $BQ$ by a slowly growing factor. Its [cost calculation](https://github.com/amcnamara/research-complexity/blob/a3330eeb4984b63c9bb9c0255b7796420b84218b/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-preparation/cost.md#exposing-two-kinds-of-checks) requires paying for both traversals and encoded positions. Balancing them at the new scale needs fewer checks per row column. Here is how the reduction works.

1. [Counting centers](centers.md) bounds the number of vertices with two neighbors in any small set, even after arbitrary later matching lifts. Project a witness pair and charge the endpoint with smaller multiplicity. The separate high-degree estimate matters since a single center may support many pairs.
2. [Encoding dense sets](density.md) now needs few full vertex names. Reconstruct in rounds from lists of possible centers. Trim a failing test before counting it, and reset the ranks after short runs. Together these changes permit $`p=\Theta(\sqrt{q/\log q})`$ checks.
3. [Copy assignments](horizon.md#grouping-the-rows-without-a-second-large-coordinate) use $32$ polynomial maps on edges plus the zero map. A large changed copy under one grouping meets many disjoint changed copies under another. This avoids a second full graph coordinate. A protected initial substring supplies both graph and map descriptions under the original marginal.
4. [The schedule](schedule.md) charges preparation, earlier predictions, windows, traversals and both types of marker trips, for every description. [Zero patterns](exceptions.md) show that some descriptions really admit common changes after imposing all reports. The count subtracts the entire YES catalogue.

For the [checked trade](https://github.com/amcnamara/research-complexity/blob/a25fd2cd27d2204b2334b5d75a723386275c0356/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-trade/review.md#quantifiers-and-the-two-scales), the balanced protected scale is $`B\sqrt S=\Theta_\mu(BQ/\sqrt n)`$. This candidate moves the obstruction closer to that scale. It leaves a factor of order $`n^{1/4}/(\log n)^{1/8}`$ between the displayed report cost and that protection scale. The [source obligation](../../../../../../OBLIGATIONS.md) remains open for general charges. A common coupling may still force slow decisions on paths with different reports. Time through the exact fallback can be exponential in $Z$. There is no conclusion here about the optimal time exponent for deciding MCSP.

**Next decision.** Independently test the persistent two-neighbor estimate and the conditional count after pruning. If retained, test a power beyond $1/4$. The particular comparison in (6) pays order $q/P$ bits per vertex for initial names against a tail of order $`P\log q`$. Pushing below $P$ of order $`\sqrt{q/\log q}`$ needs control of that comparison or another method. This is a limit of the estimate. It gives no universal lower bound for ordered layouts.

## Related work and scope of the search

* [Dujmović, Sidiropoulos and Wood, v3, Theorem 2](https://arxiv.org/pdf/1501.05020v3#page=2) give three-monotone bipartite expanders ([journal record](https://doi.org/10.4086/cjtcs.2016.001)). [Hsieh et al., v1, Theorem 1](https://arxiv.org/pdf/2504.15087v1#page=3) give explicit lossless expansion at sufficiently large fixed degrees. We need degree growing with length, one increasing injection per ordered block pair and an absolute bound on minimum degree in all small selected subgraphs. The two expansion statements alone do not give this combination.
* [Anderson et al., April 2022, Theorem 1.1 and pp. 2–3](https://web.cs.wpi.edu/~gsarkozy/Cikkek/95.pdf#page=2) describe the random permutation bound for contagious sets, including [Reichman's result](https://doi.org/10.1016/j.disc.2012.01.016). See also the [published Anderson et al. article](https://doi.org/10.2140/involve.2023.16.59). The small initial set is familiar. We specify the rest of a particular induced set inside a larger host by listing positions in short simultaneous candidate lists. Formula (6) and its application to the conditional lift tests are deductions here.
* For the moment and polynomial ingredients see [the earlier source comparisons](https://github.com/amcnamara/research-complexity/blob/a3330eeb4984b63c9bb9c0255b7796420b84218b/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-preparation/checks.md#prior-comparison-and-verification-status). The distinction from the time lower bounds in [Cheraghchi, Hirahara, Myrisiotis and Yoshida, STACS 2021, Theorems 1–2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol187-stacs2021/LIPIcs.STACS.2021.23/LIPIcs.STACS.2021.23.pdf#page=3) persists. The records can already disagree while no decision has been taken.

Program, semantic paper and academic searches covered ordered matchings, monotone expansion, small dense sets, two-neighbor activation, random lifts and lossless expanders. Public text and citation checks used arXiv and published identifiers where located. The offline snapshot includes partial S2AG CS v2 of 2026-11-10 (CS citations from 2020), arXiv 316 with changes through 2026-12-25 and Crossref to arXiv from 2026-07. Historical vectors were stale. The graph missed the published Anderson identifier and had uneven citation counts across the versions of the layout paper. The locators above refer to the versions inspected. Edition differences and priority remain open.

## Reproduction

Use Lean 4.19.0 and the sibling Mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Run from the repository root.

```sh
r=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27
d="$r/tickets/tape2-source-horizon"
python3 -B "$d/audit.py"
for f in "$PWD/$d/Centers.lean" "$PWD/$d/Counts.lean" \
         "$PWD/$r/tickets/tape2-source-balance/Rows.lean" \
         "$PWD/$r/tickets/tape2-source-coupled/Sparse.lean" \
         "$PWD/$r/tickets/tape2-source-preparation/Cross.lean"
do
  (cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
    "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$f") || exit 1
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

[Centers.lean](Centers.lean) proves the smaller-multiplicity charge (3) given matching, admission of each pair into the indicated levels and the per-level incidence bound. [Counts.lean](Counts.lean) proves the rotation and distance count from image spread and per-copy mass, summation with resets and the numerical contradiction in (8). Rechecked [Rows.lean](../tape2-source-balance/Rows.lean), [Sparse.lean](../tape2-source-coupled/Sparse.lean) and [Cross.lean](../tape2-source-preparation/Cross.lean) for the reused row, matching, cost, endpoint and one-step inequalities. The checked declarations use at most `propext`, `Classical.choice` and `Quot.sound`. Graph generation, the probability and counting proofs, asymptotics, machine realization and label counts remain mathematical arguments requiring independent review.

[audit.py](audit.py) checks $118952$ small sets across every binary shift table on a complete three-by-three bipartite graph, including $147072$ witness pairs with unequal multiplicities. Charging the larger endpoint can require more charges than any single partner can support in $11412$ cases. All $65536$ bucket assignments decode in the activation test. The rotational tests compare $768$ rows per sweep on each side, $4560$ pairs of edge names and $896$ missing right visits. Omitting one test map loses separation. The final checks use exact integer inequalities at $21$ parameter choices with $`1023\le l\le4096`$. A negative control at $l=512$ violates the asymptotic tail comparison for phase three. The result gives no practical onset. These checks do not simulate a full target length.
