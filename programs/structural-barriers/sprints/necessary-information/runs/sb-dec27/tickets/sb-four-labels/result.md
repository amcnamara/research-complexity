# Four labels at a fixed supplier fraction

**EQUIVALENCE · candidate for [cover](../../../../../../OBLIGATIONS.md).** Yes. For fixed $`0\lt\delta\lt1`$, at $`p=\lfloor\delta R\rfloor`$ the worst optimum satisfies

```math
2\le W(R,2,p)\le 7W(R,1,p)=O_\delta(1).
```

The [reduction](proof.md) holds for **every** supplier budget, independently of the [binary candidate](https://github.com/amcnamara/research-complexity/blob/ff9cd4c134f0126ebac0e2b66bdcd3a82ecc09f2/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-fraction/result.md) used for the last estimate. Its assumptions are finite alphabets of arbitrary size, a nonempty promise $`P(x,z)\land Q(y,z)`$, triangular length of $P$ at most $R$, and exact Boolean answers $`D_1(y,z)=D_2(\beta(x,y),z)`$ there. The separate label $`\beta`$ has two bits. The redesigned chain uses fixed binary lengths, deterministic public maps and free local work. The reader has only the report and question.

## Why one supplier map suffices

Every nonconstant question splits the four labels into two sets. Ignoring orientation gives seven possible splits. Give the auxiliary observer a split index alongside its original input and restrict its part of the promise to questions selecting that split. The separate label becomes one bit, membership in one side. This leaves $P$ unchanged. Apply the binary result once to that joint task. The original observer can now send all seven reports using the same supplier message. The question tells the reader which block to read. Constant questions can ignore the bit.

An empty intersection of admissible label sets can require four questions to witness it. The [exact example](proof.md#a-four-way-conflict-with-exact-optimum) has no smaller witness. The optimum is three report bits when $`p\le1`$, then two. Splitting on pairs would miss this obstruction. The reduction avoids asking any one original label to serve a merged supplier class.

For $b$ separate bits the same proof gives a factor $`2^{2^b-1}-1`$ over the binary optimum. For every fixed $b$, the optimum has the same order as in the binary case throughout the full range of $R$ and $p$, with constants depending on $b$. A uniform constant for growing $b$ is impossible even at triangular length one. More strongly, the [previous lower bound](https://github.com/amcnamara/research-complexity/blob/cd94f4db18fa88ac237aea671fe0907b2fd12d5f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-header/comparison.md#the-previous-lower-bound-beyond-the-former-budget-range) gives $`W\ge b^2/131072`$ when $`R\ge b`$ and $`p\le R`$. The test count is sharp only for factoring every column through one chosen binary test. It leaves the optimal dependence of the actual report on $b$ open.

## What was already known

[Dietterich and Bakiri, JAIR 2 (1995), p. 270, Table 5 discussion and Section 2.3.1](https://arxiv.org/pdf/cs/9501101#page=8) count the nonconstant binary columns on $K$ classes up to complement and construct the exhaustive code. Complementing their columns to make the first entry zero gives exactly this library. Their purpose is multiclass prediction. Here the tests represent a public decoder and the reader selects a single report on an exact promise.

The closest internal step is the [earlier projection argument](https://github.com/amcnamara/research-complexity/blob/f5eb9646ebb56e8d87825124c066cc4cdab93c94/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-triangular/controls.md#why-a-collection-of-binary-comparisons-loses-a-factor). It concatenates reports from one expanded binary task when each question reads a specified coordinate. Apply it to the exhaustive code of the separate label. The [weighted-cover proof](https://github.com/amcnamara/research-complexity/blob/d9d29c73ec2231f1949c6ab9392b6ed6eec24c52/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-weight/proof.md#one-small-public-set-of-answer-tables) counts decoder columns within a block for a union bound. The [one-row endpoint witness](https://github.com/amcnamara/research-complexity/blob/cd94f4db18fa88ac237aea671fe0907b2fd12d5f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-header/endpoint.md) supplies the example.

[Du, Mitzenmacher, Woodruff and Yang, Theory of Computing 19(10), 2023, Theorems 3.1 and 4.1](https://theoryofcomputing.org/articles/v019a010/v019a010.pdf#page=12) separate player counts on a promise and simulate deterministic communication on total symmetric functions with a position counter. Their simulation substitutes a compatible prefix. The argument here uses exact factorization at the original label and a new product promise, so it needs no totality or symmetry. The contribution claimed here is a deduction from known tests, the projection observation and the binary candidate. Priority of the communication comparison is open.

On 27 December 2026 UTC I checked the shared program and paper indexes by lexical and semantic search, the offline academic graph and external sources under one-way communication, partial functions, decoder columns, projection, complements and exhaustive output codes. Discovery used S2AG CS v2 dated 10 November 2026 with citing years from 2020, arXiv release 316 through 25 December and July 2026 Crossref links. Incoming and outgoing checks found 431 S2AG citations and four Crossref citations for [the learning preprint](https://arxiv.org/abs/cs/9501101). The [journal DOI](https://doi.org/10.1613/jair.105) did not resolve locally. The [communication preprint](https://arxiv.org/abs/1905.07135) and [ICALP edition](https://doi.org/10.4230/LIPIcs.ICALP.2019.97) shared two indexed S2AG citations and the [journal edition](https://doi.org/10.4086/toc.2023.v019a010) had zero. Outgoing S2AG reference lists were empty for the resolved records. These searches miss older citing years and some editions.

## Verification and decision

[Lift.lean](Lift.lean) proves the transfer for any finite test family, the count for a distinguished label plus any finite nonempty set of remaining labels, and the four-label conclusion with a report of exactly $`7q`$ bits given a $q$-bit binary guarantee. The type of the supplier message is unchanged. The proofs of `transfer`, `fixed_labels` and `four` use only `propext`, `Classical.choice` and `Quot.sound`. The binary bound is an explicit premise. The passage to suprema and the lower bounds are hand arguments. Independent review remains open.

[check.py](check.py) verifies the possible unary factorizations for all 16 columns, the four-way obstruction and 60 legal triples. For supplier budgets zero, one and two it checks all 1, 16 and 256 maps, respectively. The necessary numbers of reports in the worst cell match explicit global encoders at five, five and four.

Replay from the repository root with Lean 4.19.0 and sibling mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-labels
python3 -B "$d/check.py"
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
f="$PWD/$d"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
 "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$f/Lift.lean")
```

**Decision for the supervisor.** Close the fixed-label question subject to review of the binary bound. A distinct test would ask whether $`O_\delta(b^2)`$ report bits suffice uniformly in $R$ for growing $b$ at the same fraction. This comparison concerns the stated observation order. It supplies no substitution of fractional weight for the integer cover bound and has no complexity class consequence.
