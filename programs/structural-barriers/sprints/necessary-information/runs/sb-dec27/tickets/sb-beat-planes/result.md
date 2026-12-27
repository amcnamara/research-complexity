# Three short reads beat the plane rate

**Candidate for the reuse obligation.** Yes. There is a protocol with $h$ private bits and a report of $`0.55199h+o(h)`$ bits including control. It attains joint success at least $2/3$ for every fixed word, binary table and request, with **zero allowed errors**. The [proof](proof.md) establishes the strict comparison with $`2^{-6/7}=0.5520447568\ldots`$ using at most three nonadaptive intervals of $`O(D^2)`$ bits each.

This is the [four-direction contract](https://github.com/amcnamara/research-complexity/blob/7908c4cca50c1baf0ec2891f0f1485e51e246716/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-directions/proof.md) for $`h=D^3`$ and primes $`D\to\infty`$, with horizontal slopes $1,2,3$, all verticals and all singletons. The supplier encodes any word in $`[h]^h`$ before demand. The observer knows the private message, demand and table. The reader has only the fixed report, demand and addressed letters in addition to the public tape. Work and descriptions are free. The tape is independent of the fixed inputs.

Combining with the [parent candidate lower bound](https://github.com/amcnamara/research-complexity/blob/7908c4cca50c1baf0ec2891f0f1485e51e246716/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-directions/result.md) puts the infimum of unrestricted limiting upper rates in

```math
0.50063\lt R_*\le 0.55199.
```

The construction stands on its own. The exact optimum and an independent check of these results remain open.

## What makes the saving possible

The [plane protocol](https://github.com/amcnamara/research-complexity/blob/7908c4cca50c1baf0ec2891f0f1485e51e246716/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-directions/proof.md#upper-bound-by-two-types-of-planes) uses one list per selected plane. It pays again at every intersection. A [geometric count](https://github.com/amcnamara/research-complexity/blob/7908c4cca50c1baf0ec2891f0f1485e51e246716/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-directions/blocks.md) shows that the expected charge of $`(7/6+o(1))h`$ row occurrences is optimal to leading order for covering lines in small blocks. The new code changes the number of bits needed for these occurrences.

On one type of public draw, serve all horizontal lines and a union of vertical planes called strips. Each selected strip names letters that occur **nowhere** in it. These exclusions reduce the alphabet faced by each vertical, paying exactly for the exclusion names at leading order. Each special horizontal line can use its strip's exclusions to discard part of a base layer list. All three slopes in that layer use the same extra letters to fill the freed slots.

At a point where three strips meet, every horizontal request through it can therefore use the enlarged choice. In the other rows a base list still suffices. The supplier gets a saving of $`\log_2(7/6)`$ bits for every row in this triple intersection in the covering calculation. The intersection is a fraction $`0.0025421763+o(1)`$ of all rows. The observer knows which lists to combine before seeing any addressed letters. The common table array carries no list headers.

The [coverage calculation](proof.md#geometry-and-coverage) and the [two private costs](proof.md#choice-b-and-the-report) use strict slack. All bounds in this table apply to the limiting constants.

| Quantity | Certified bound |
|---|---|
| Supplier bits per row on the strip draw | $`\lt0.999917`$ |
| Supplier bits per row on the mixed-plane draw | $`\lt0.999982`$ |
| Coverage of each line before search and size failures | $`\gt2/3+0.000005`$ |
| Coverage of a singleton before those failures | $1$ |

The fixed budget holds separately on both draws. Every search succeeds except with vanishing probability uniformly for each fixed word. The lists are checked for size after conditioning on the forced letters. A repeated letter may need both the base and the enlarged set. These events are nested, so counting each occurrence separately is conservative.

## The first failure with two reads

The [supervisor's single-interval argument](https://github.com/amcnamara/research-complexity/blob/aae99be6696798671b207dc0ce2d59ca3be3a11d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/one_interval.md#why-each-field-must-cover-few-rows) assigns each line to just one field, then charges that field for its whole union of hit rows. This is justified because a record of the field fixes the required list. With two reads the joint record can fix the list while either field alone leaves every letter possible.

For example take independent uniform binary row labels $X,Y$ and store $Y$ and $`X\oplus Y`$ in separate fields. A joint read determines the singleton list for $X$. Conditional on either field alone $X$ remains uniform. Independent copies give an arbitrarily large such example. Counting joint records by pairs can also count the same bit several times. This example pinpoints the failed inference and gives no four-direction rate by itself.

In the actual protocol an ordinary horizontal line reads just its layer. A selected one reads a layer name **and** a strip name to form $`(A_z\setminus F_T)\cup E_z`$. Verticals read at most three fields, including the residual name stored with the first incident strip. The [access rule](proof.md#cost-and-access) requires no adaptive selection by the table. If the [one-interval lower bound](https://github.com/amcnamara/research-complexity/blob/aae99be6696798671b207dc0ce2d59ca3be3a11d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/one_interval.md) holds, these three reads strictly improve on every single interval of sublinear size.

There is a specific obstruction to reducing this construction to two reads. Ignore one exclusion at every triple vertical and use the same independent residual search with the two remaining exclusions. Formula (6) then increases the cost per triple row by $`J=\log_2(6/5)`$. This exceeds the saving $`B=\log_2(7/6)`$ because $`(5/6)(7/6)\lt1`$. Even the baseline $`(1+a)\log_2(1/d)`$ on this draw exceeds one. This rules out that particular budget calculation. It leaves open whether a different two-interval code can beat the plane rate.

## Relation to source results

* [Viswanatha, Akyol and Rose, v1, Theorem 1 and coding scheme](https://arxiv.org/pdf/1512.01749v1#page=7) use common messages associated with subsets of descriptions to obtain a multiple-description rate–distortion region. The sharing here has a different accounting rule. Each exclusion is stored once in the supplier message, and several permitted reads reuse it. The decoder receives a report about another input, the arbitrary table, with side information about the actual addressed letters.
* [Noorzad, Effros and Langberg, v2, Theorem 1](https://arxiv.org/pdf/1508.03349v2#page=3) give a multivariate covering lemma for joint typicality under subset rate conditions. Here independent candidate arrays are searched sequentially for a fixed word. The forced events are letter membership or absence. Controlling the size of the lists after these searches matters even for a constant word.
* [Pananjady and Courtade, v1, Theorems 1 and 2](https://arxiv.org/pdf/1504.02063v1#page=3) bound mean codeword length for locally decoding a sparse binary source by bit probes. Our charged quantities are a fixed storage length and fixed report length. The probe units are whole sublinear intervals, and the observer only needs a suitable list for the table request. The source bits need never be recovered.
* The common decoder uses standard binary covering arrays. [Sarkar and Colbourn, v1, section 2](https://arxiv.org/pdf/1603.07809v1#page=2) review a classical probabilistic bound. The finite union bound in the proof allows the strength to grow with the table. [Hoeffding's Theorem 2](https://doi.org/10.1080/01621459.1963.10500830) applies to the remaining independent indicators after fixing the word constraints. The concentration argument needs no independence between different lists. All random draws for fixed $D$ have finite support. With fair bits only, approximate the full tape law in total variation by $o(1)$ and absorb this in the same coverage margins.

The [parent comparison](https://github.com/amcnamara/research-complexity/blob/7908c4cca50c1baf0ec2891f0f1485e51e246716/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-directions/result.md#comparison-with-other-bounds) concerns Finner stability and weighted permanent bounds for the converse. The new upper bound uses neither as a premise. Its candidate contribution is the shared exclusion and extension rule with a strict improvement under the original resource limits.

**Priority is open.** I checked the shared program and historical indexes, semantic and lexical matches, Mathlib, the academic graph and primary papers. Search terms included overlapping descriptions, multiple-description coding, local source decoding, interval and cell probes, multivariate covering and covering arrays. I checked reference and citation directions under available preprint and published identifiers. The local snapshots covered arXiv metadata through 25 December 2026, the July 2026 Crossref mapping and the 10 November 2026 S2AG computer science graph. The latter restricts endpoints, citing years to 2020 onward and abstract coverage to 2018 onward. Historical vectors were stale, several reference lists were empty or unresolved, and final editions were not exhaustively compared. The theorem numbers refer to the linked versions.

## Replay and limits

Run `python3 -B check.py` and `sh replay.sh` here.

* [Exact checks](check.py) enclose the logarithms with rational series bounds, verify the coverage and budget inequalities, check incidences for eight primes, and enumerate 7,776 word and intersection patterns for repeated-letter requirements.
* The small protocol uses $D=5$ with explicitly sized dictionaries. The two choices use 79 or 30 bits padded to 125. The reader reconstructs an even-parity table from a 124-bit report. Four words including a permutation and repeats, three tables, all 225 requests and 40 weighted public draws give 108,000 cases. All pass. Eight word, draw and request combinations actually need an extension. The finite dictionaries test membership, access and decoding. The asymptotic gain follows from the probability and cost analysis.
* [Strip.lean](Strip.lean) verifies the membership rule, the finite cancellation from strip incidences, both coverage margins, the probability parameters, both real logarithm budgets and the strict rate comparison. [Replay](replay.sh) uses Lean 4.19.0 and sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` with trust level zero and warnings as errors. Eight `#print axioms` checks give no axioms for `serve` and only `propext`, `Classical.choice` and `Quot.sound` for the others. The geometry, first-success conditioning, probability estimates, field layout, common array and limiting argument remain written proofs.

**Decision.** The unrestricted comparison is resolved at candidate level. Independent review should test the conditioning order in choice A and the cost cancellation for repeated letters. The next access question is whether two sublinear intervals can already give a strict gain. This finding concerns the specified communication model and has no complexity-class consequence.
