# Exact reports at question load two

**Candidate for the cover obligation. The optimized endpoint remains open.** A fixed positive margin below load two suffices. At two one can still pay separately for a small subrelation of low overlap. There are examples arbitrarily close to minimum cover weight where even combining ordinary rectangles and blocks leaves a linear amount of arbitrary fractional weight to handle. These examples admit optimal reports of the target order.

## Statement and costs

Use the [finite exact model](controls.md). On a nonempty domain exactly $`P(x,z)\land Q(y,z)`$ require Boolean answers $`D_1(y,z)=D_2(\beta(x,y),z)`$ with one bit $`\beta`$. Write $w$ for minimum fractional rectangle weight on $P$ and $`W_\ell`$ for the minimum also requiring total weight at most $`\ell`$ on terms mentioning each question, across all suppliers. In particular the hypothesis is $`W_2\le2w`$ and its witness need not minimize unrestricted weight.

Minimize the report length $`q_*`$ of $`D(B(A(x),y),z)`$ over both encoders and a common reader at $`p=\lfloor w^{3/4}\rfloor`$ first bits. All lengths are fixed and include control, names and padding. The reader sees only the report and its question. Public descriptions and local work are free. Choices made probabilistically in existence proofs are fixed before any inputs. There is no error allowance.

**Positive result.** In one cover of weight at most $`2w`$, choose an order of suppliers and a threshold $`0\lt\delta\le1`$. For each question compare every admitting supplier with its first admitting supplier. Mark an incidence if the terms serving both at that question have weight less than $`\delta`$. Let $L$ be the minimum weight of a fractional cover of a subrelation of $P$ containing the marked incidences. The chosen subrelation must itself have full unit coverage. With $`J_+=1+\ln(1+\ln w)`$, the [two tests and common reader](exceptions.md) give

```math
q_*=O\left(\frac{w}{\delta p}+\frac{L}{p}J_+^2+\log(w+1)\right).
```

At load at most $`2-\delta`$ inclusion-exclusion gives $`L=0`$. At two it suffices for fixed $`\delta`$ that $`L=O(w/J_+^2)`$. The regular incidences use a biased table on blocks of questions sharing their first supplier. On the other incidences the observer provides partial answers certified against the entire opposite side. When one side has probability very close to one, the reader instead uses just the other certificate and an explicit small block list. This avoids the ambiguity of an arbitrary table entry on a question with only marked incidences in its class. The result requires neither rounding every pair nor limiting a supplier's weight.

**Reduction.** Put $`\rho=q_*/w^{1/4}`$ and $`\tau=W_2/w`$. The [projection argument](reduction.md) proves the equivalence

```math
\sup_{\tau\le2}\rho\lt\infty
\quad\Longleftrightarrow\quad
\sup_{\text{all tasks}}\rho/\tau\lt\infty .
```

In fact if the bound fails, a divergent sequence exists even at $`\tau\to1`$ with load forced near two, large supplier weight, linear marked cost under every order at fixed threshold, and a growing ordinary and mixed cover gap. Supplier words, auxiliary coordinates and projection back to the original budget are needed together. In particular the observer pays for the coordinate in the report. The factor $`\tau`$ in the unrestricted conclusion can grow by [the price calculation](threshold.md). The equivalence to the unrestricted **constant** bound remains unproved.

## What fails at the endpoint

* [Load one and the explicit pair example](controls.md) give tight indexing at load one, and at two a divergent integer ratio with every merged optimal term tiny, supplier weight of order $p$ and optimized report of order $`w^{1/4}`$. A fixed short first map can cost a logarithmic factor more. Holding incidence and observer promise fixed, a different output needs just one report bit.
* [The fixed partition passing the earlier gain test](reduction.md#which-cover-is-tested-by-a-fixed-partition) remains costly even on a task with a different representation witnessing load at most $`4/3`$. The gain test is on its original optimum. This distinction matters for selecting the first map.
* [The two densities](threshold.md) yield matching upper and lower orders for the weight as the cap moves through two. [Protecting the omitted incidences](protected.md) forces mixed cost $`\Omega(w^{12/11})`$ even after any one enlargement preserving disjoint question supports.
* [The joint tradeoff](tradeoff.md) allows ordinary rectangles and weighted terms confined to blocks of pairwise intersecting question supports, together with arbitrary fractional terms. Demand can be split. For each fixed $`0\lt\eta\le1/2`$ there is a sequence with $`W_2\le(1+\eta)w`$ where even after the permitted enlargement, budgeting $`Cw`$ on the first two types leaves a minimum $`\Theta_\eta(w/C^7)`$ on the last for each sufficiently large fixed $C$. The constants are uniform in $C$. The index from which the estimates apply can depend on $C$. The optimized report still has the target order. One can also impose this lower bound on a hypothetical divergence, with fixed $`\eta`$.

These are obstructions to specified representations. Their proofs allow the first map to change when testing actual cost. They give no larger lower bound on the optimized report. In particular for the full ticket the remaining guaranteed range is between the indexing lower bound $`\Omega(w^{1/4})`$ on examples and the [prior universal upper bound](https://github.com/amcnamara/research-complexity/blob/46e401492e71a9788f9373059a1e9f0fbdd8ea83/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-intermediate-weight/joint.md) $`O(w^{1/4}J_+)`$.

## Relation to earlier results and priority

The [prior result and precise gap](https://github.com/amcnamara/research-complexity/blob/46e401492e71a9788f9373059a1e9f0fbdd8ea83/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-intermediate-weight/result.md) allow arbitrary load. Its [shared weight test](https://github.com/amcnamara/research-complexity/blob/46e401492e71a9788f9373059a1e9f0fbdd8ea83/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-intermediate-weight/mixed.md#a-criterion-at-the-requested-scale) handles the no-exception case. Its [comparison](https://github.com/amcnamara/research-complexity/blob/46e401492e71a9788f9373059a1e9f0fbdd8ea83/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-intermediate-weight/comparison.md) covers the logarithmic optimizer, association, fixed partition and header results. Here a second relation and a rule that may abstain permit exceptions on the same question. On the converse side even a combination of all three types of rectangles need not have small residual cost.

[The per-question sampling bound](https://github.com/amcnamara/research-complexity/blob/e8437c472e6b0b5d53e2f2f47c2dff8dcd823b25/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-anchor-price/load.md) has two noisy first bits and one exact second bit in the separate tasks and permits pointwise error $`1/3`$. For cover weight $W$ and load $`\ell`$ it gives lengths $`O(\sqrt{W\log_2(1+\ell)})`$. In $`\lceil8W\rceil`$ public draws the expected sampled multiplicity is at most $`11\ell`$ at a fixed question. Misses and false positives in approximate membership can both be charged to error there. This supplies neither a simultaneous deterministic choice nor the asymmetric report guarantee here.

Three relevant comparisons in the literature are as follows.

* [Watts, PDF p. 3](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v13i1r74/pdf#page=3), [journal record](https://doi.org/10.37236/1100), gives the edge-transitive area formula for unconstrained fractional biclique cover. The extra constraint requires controlling load as area is lost.
* [Pinto, definitions p. 2 and Lemma 9 p. 9](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v21i1p19/pdf/#page=9), [journal record](https://doi.org/10.37236/3595), [preprint](https://arxiv.org/abs/1307.6363), studies ordinary local biclique counts on both shores, including the crown graph lower bound. Here the local bound is fractional on the question shore alone and comes with a total weight budget.
* [Hajiabolhassan and Moazami, v2, Theorem 1 pp. 3–4 and Theorem G p. 11](https://arxiv.org/pdf/1008.3691v2#page=3), [journal record](https://doi.org/10.1016/j.disc.2012.08.016), relate ordinary covers to cover-free families. In the protected relation the omitted singleton must give surviving weight on two endpoints simultaneously, with one partition shared by the blocked terms.

The shared semantic records, previous proof files, primary statements and academic graph were checked. The local snapshots report S2AG CS v2 of 10 November 2026 with citing years from 2020 and abstracts from 2018, arXiv release 316 through 25 December and July 2026 Crossref. In the 28 December UTC check the local incoming and outgoing S2AG counts were 10 and 0 for each Pinto identifier, 4 and 0 for the Watts DOI, and 0 and 0 for both Hajiabolhassan and Moazami identifiers. The mined Crossref data gave one incoming record per checked Pinto and Hajiabolhassan and Moazami identifier. Versions can overlap and older citation coverage is incomplete. No separate Watts preprint was located in these checks. Priority remains open.

## Verification and next decision

From the repository root with the sibling Mathlib checkout, the checks can be replayed as follows.

```sh
set -e
d=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-question-load
for name in controls exceptions threshold protected reduction tradeoff
do
    python3 -B "$d/$name.py"
done
file="$PWD/$d/Slack.lean"
(
    cd ../math
    export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean)
    "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$file"
)
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

The six scripts passed. [Controls](controls.py) includes 23,340 conflicts and 87,662 local price checks. [Exceptions](exceptions.py) includes numerical scale and bias tests and exhaustive small decoding patterns, with 640 failures of the unsafe fallback. [Threshold](threshold.py) and [protection](protected.py) check finite load comparisons, blocks, exclusions and common completions. [Reduction](reduction.py) and [tradeoff](tradeoff.py) test the scaling, crossing, incidence and geometric budget calculations. They do not verify an asymptotic theorem by enumeration.

[Slack.lean](Slack.lean) checks `deficit`, `sum_deficit` and `upper_half` using Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Each axiom report lists only `propext`, `Classical.choice` and `Quot.sound`. These are scalar implications conditional on the displayed area, coverage and scale hypotheses. The distributional arguments, constructions and limiting comparisons are mathematical proofs awaiting independent review. This is a finite communication result only.

**Next decision.** The missing step at load two is an exact report for linear exceptional weight or a lower bound surviving every affordable first partition. A specific test is to allow separate disjointness-preserving enlargements on a public partition of the questions. The joint obstruction uses guards in the same enlargement as the pair questions. Such a test would need to pay the shared first budget across parts and charge all observer control. Another sufficient advance would remove the factor $`\tau`$ in the reduction without giving the reader the coordinate for free.
