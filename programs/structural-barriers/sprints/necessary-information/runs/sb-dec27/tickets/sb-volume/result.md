# How far above volume must the binary report be?

**MINIMALITY · [decoder](../../../../../../OBLIGATIONS.md) · candidate, awaiting independent review.** Constant overhead under unrestricted redesign remains open. For positive multiples of three $k\ge6$, the bounds here are

```math
k+1\le K\le Q\le k+\lceil\ln k\rceil+10 .
```

The lower bound is on the width itself. The upper bound uses one decoder. The two independently optimized costs agree at $k=3,6,9$, with values $3,7,11$ respectively.

## Exact experiment

Use the [binary parent](../sb-extra-bits/result.md#statement-and-witness) at `3a4ae9fde8aa3e089bf265ecde6f2ecad06cecbf`. The supplier has a word of length $k$ over $h=4k/3$ symbols. Before seeing the axis it sends $p=\lceil k\log_2(4/3)\rceil$ bits to the observer. The observer has this message, the axis and an arbitrary binary table of length $h$. The reader has only the fixed report, axis and actual symbol on that axis. It must recover the corresponding bit. All maps are deterministic and exact. Public descriptions and local work are free. Fixed control is charged.

For the [box reduction](../sb-array/square.md#costs-and-the-box-formulation) use at most $M=2^p$ actual products. Each supplier cell lies inside the product of its projections. Conversely choose the first containing product for each word. The smallest possible maximum side size is $K$. For $Q$, also choose one binary array per axis. Each report number selects one row in that axis. The rows must realize every table restriction on every side used there. Conversely the observer can send a matching row number. Optimize the report length over both covers and arrays. This implies $Q\ge K$ even when the two optima use different covers. All probabilistic constructions below fix their public maps before any input arrives.

## What changes

| Test | Finding |
|---|---|
| [Actual joint list and decoder](upper.md) | Sample exactly $M$ products with unequal symbol inclusion rates. A single binary kernel realizes every side. The harmonic translate estimate would spend $\ln k+\ln\ln k+O(1)$ extra bits. The new width costs $\ln k+O(1)$. |
| [Limit of sampling](batches.md) | For independent identically distributed boxes to succeed with probability bounded away from zero, the width must be at least $k+\ln k-O(1)$. This also holds for exponentially many independent identically distributed batches with arbitrary dependence inside each batch. A rare successful family is still possible. |
| [Width and incidence](geometry.md) | A four-axis integer slice forces $K\ge k+1$. At width $k+c$ with $1\le c=o(k)$, order $k/c$ axes must have real incidence rank at least order $\ln(k/c)/\ln\ln(k/c)$, with a quantitative allowance for deleting labels. |
| [How many sides](counts.md) | At $\ln k\le c=o(k)$ the order of the required maximum number of sides and symbol membership patterns is attained at width and report at most $k+(1+o(1))c$. |
| [One common reader](decoder.md) | A simultaneous binary rank bound prices separated sides at exactly their maximum size. Four transmissions and six receivers also refute the fixed-pattern product lower bound in [Tsimbalo et al., v3, (14)–(15)](https://arxiv.org/pdf/1709.05477v3#page=4). The average over erasures is a different question. |
| [Constant slack](integral.md) | For every fixed integer $c\ge1$ and all large admissible $k$, one explicit side list of optimal incidence order has integer width $k+c$ and a common reader at that width. Its product fractional weight is $(4/3)^k e^{-c+o(1)}$. This meets the label budget fractionally. |
| [Actual label alignment](alignment.md) | At fixed slack a linear number of axes must differ substantially even after optimal symbol renaming. When $c=1$ and $M(3/4)^k\to1$, more than nine tenths of the axes can be selected pairwise separated as quantified there. This tests arbitrary joint products. |

The [small covers](geometry.md#exact-controls) and [twelve-axis restriction](alignment.md#a-finite-restriction-at-twelve-axes) make the distinction concrete. At nine axes the two extra bits are already necessary for width. At twelve axes $14\le K\le Q\le15$. Forcing the same width-fourteen sides in each axis would require at least 35 labels against 32 available. Even on the optimal 35-label repeated list with all sides of size fourteen, the reader would need fifteen bits. This does not establish a gap between the unrestricted optima.

## First missing implication

**For a positive result**, the [integer construction](integral.md) leaves one explicit question. Let $R_{k,c}$ be the minimum number of products from its side list covering all words, and let $\lambda$ be the uniform inclusion probability there. A bound $R_{k,c}\lambda^k\le B$ for an absolute $B$ and any sufficiently large fixed $c$ would suffice. Take $c\gt\ln B$ and use the same common matrix. The construction gives the fractional certificate for each $k$, without rounding its weights into such a list. Failure for these lists alone would leave other choices open.

**For a width obstruction**, let $D_d$ be the least density for arbitrary products of sides of mass at most $3/4$ on freely chosen finite probability spaces as in [the density transfer](geometry.md#a-necessary-density-condition-for-unrestricted-geometry). Divergence would force $K-k\to\infty$. Boundedness alone still leaves the label ceiling, integer symbol counts and reader to address. The forty-axis bound and [failure of ceiling iteration alone](alignment.md#the-slice-requirement) identify a limit of that method.

**For a decoder obstruction**, a bad prescribed array cannot show $Q\gt K$. One must obstruct every width-optimal cover. The [odd-relation test](decoder.md#when-the-width-itself-pays-for-the-reader) gives a necessary condition for such a gap. The constant-slack construction already bypasses that cost on its entire list.

**Recommendation.** Narrow the next test to coordinated selection of products from the signed family. A useful first target is a bound independent of dimension on the ratio above, or a growing lower bound for its unrestricted selections. No successor started. No change to a class-level objective.

## Coverage and replay

[Source comparison](prior.md) records established inputs, locator versions, search limits and unresolved priority. The proofs are hand arguments with partial formal checks. No independent verification is claimed.

| Lean file | Checked part |
|---|---|
| [Extend](Extend.lean) | Linear extension, correction and common reader |
| [Prices](Prices.lean) | Product weights and the exceptional label split |
| [Stem](Stem.lean) | Recurrence dominance, equal weight sums and omission arithmetic |
| [Integral](Integral.lean) | Integer remainder, slack and width arithmetic |
| [Relations](Relations.lean) | Scalar error estimates and one telescoping step |

Under the pinned toolchain with `--trust=0 -DwarningAsError=true` the printed dependencies are subsets of `propext`, `Classical.choice` and `Quot.sound`. No Lean file proves the complete asymptotic theorem. The six Python files check finite counts, ranks, arithmetic and explicit examples. From the checkout root run

```sh
t=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-volume
for f in "$t"/*.py; do python3 -B "$f" || exit 1; done
for f in "$PWD/$t"/*.lean; do
  (cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$f") || exit 1
done
node graph/github_math.cjs "$t"/*.md
python3 -Bm unittest discover -s research -t .
node --test graph/test_markdown_math.cjs
```
