# Disjoint rectangles and exact quadratic losses on one subset table

**Independent CHECK of `om-kernel-radial` under [slack](../../../../../../OBLIGATIONS.md), 1 January 2027.** For each integer $`m\ge 1`$, both indices run over all subsets of $`[m]`$. Write $`j=|A\cap W|`$ and $`B=(m+1)^4(3/2)^m`$.

| Claim | Verdict | Bounds |
|---|---|---|
| Minimum number $`K_m`$ of disjoint rectangles covering zero hits and avoiding one and two hits, with disjointness on the entire product | **Confirmed** | $`(3/2)^m\le K_m\le 64 B`$ |
| Nonnegative real rank of the full table $`G_m(A,W)=(j-1)(j-2)/2`$ | **Confirmed** | $`(3/2)^m\le \mathrm{rank}_+(G_m)\le 128 B`$ |

The [pinned derivation of (42) and (44)](https://github.com/amcnamara/research-complexity/blob/32d15d47c9e6560e82a11c73e607f47bb947c6ce/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-radial/parity.md) uses [the partition argument, sections 1–2](https://github.com/amcnamara/research-complexity/blob/32d15d47c9e6560e82a11c73e607f47bb947c6ce/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-partition.md#1-paying-for-one-block). I verified all 32 parent file digests at `32d15d47c9e6560e82a11c73e607f47bb947c6ce`. The cited report is a dependency outside the parent directory. At this revision its Git blob `d69573c9d17ee47d29c60e4e8324ac6e8d0197ce` agrees with the cited version. The earlier [pool estimate (41)](https://github.com/amcnamara/research-complexity/blob/32d15d47c9e6560e82a11c73e607f47bb947c6ce/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-radial/pools.md) uses $`K_m`$ for a bounded fractional completion. That weaker requirement alone allows overlaps.

Before opening this revision I froze a search for duplicate witnesses at high intersections, a residual check, the lower-bound capacity test and endpoint and rounding checks. I disclosed sixteen earlier reviews including lists, prices, ranks and traces. I knew the support argument, quadratic losses and earlier overlap and rate estimates. I derived the exact identity below by counting **ordered pairs of different bits** and checked the budget by charging a penalty for missing any column.

## Why the lower bounds coincide

Encode a disjoint pair as a ternary word, recording neither, row only or column only at each position. Call a family valid when the row from any word and the column from any word in it never meet exactly once. The disjoint entries of every permitted rectangle are valid. In a nonnegative factorization every product has rectangular positive support, and a positive contribution at a zero cannot be canceled. Thus both models must cover all $`3^m`$ words by valid families.

For completeness, apply the [Kaibel–Weltge induction, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). Remove the first digit and call the three sets of tails $X$, $Y$ and $Z$ in the order above. A tail common to $Y$ and $Z$ would give a cross intersection consisting of that first position alone. Thus $`Y\cap Z=\varnothing`$. Each of $`X\cup Y`$ and $`X\cup Z`$ stays valid since the first position cannot contribute to a cross intersection in either union. Their sizes sum to at least $`|X|+|Y|+|Z|`$ because the two overlaps with $X$ are disjoint. Inducting from one empty word gives capacity $`2^m`$ even in the presence of arbitrarily many higher intersections. Division proves both lower bounds. The [v6 correction notice](https://arxiv.org/abs/1307.3543v6) concerns Lemma 2. Here validity follows directly from the supports.

At $`m=1,2`$ there are no unspecified entries. Complementing the column index turns both tables into the inclusion matrix. Ordering by size makes it triangular with diagonal one, so ordinary rank and the row decomposition give exactly $`2^m`$ in both models.

## One family with the stated budget

Fix $`q=|W|`$. A draw includes positions independently with probability $`1/2`$ in a pool $U$. Discard pools with $`u=|U|\lt q`$ at zero cost. Otherwise let

```math
 b=\lceil\log_2(2(m+1)^2)\rceil,\qquad E=\mathbb F_2^{u-q+b},\qquad L=|E|.
```

Give positions in $U$ independent uniform labels $`v_i\in E`$, using zero elsewhere. For $`W\subseteq U`$ let $`D_W`$ be the span of labels outside $W$. Success means the labels on $W$ have distinct nonzero cosets modulo $`D_W`$. Conditional on $U$ and all outside labels, the outside span has at most $`2^{u-q}`$ elements. Each zero or coincidence therefore has probability at most $`2^{u-q}/L=2^{-b}`$. The conditional failure probability is at most $`(q+\binom q2)2^{-b}\le 1/2`$. Inclusion has probability $`2^{-q}`$. This also handles the empty column and the full column.

Take $`4(m+1)2^q`$ independent draws in this layer. For a fixed column let $p$ be its success probability per draw and $`r=2^{q+1}`$. Since $`rp\ge1`$, Bernoulli's inequality gives $`(1+p)^r\ge2`$, whence $`(1-p)^r\le 1/2`$. There are $`2(m+1)`$ such groups of draws. Summing miss probabilities over **all** columns gives at most $`2^m 2^{-2(m+1)}\lt1/4`$.

Let $C$ count all available colours across draws, including unused successful draws. A single draw in layer $q$ has mean cost at most $`2^{b-q}(3/2)^m`$ since $`\mathbb E 2^u=(3/2)^m`$. Accounting for discarded draws gives the exact mean

```math
\begin{aligned}
\mathbb E C &=4(m+1)2^{b-m}\sum_{q=0}^{m}\sum_{u=q}^{m}\binom mu 2^u\\[0pt]
 &=4(m+1)2^{b-m}(3+2m)3^{m-1}\\[0pt]
 &\le 4(m+1)^2 2^b(3/2)^m\le16 B .
\end{aligned}
```

Each $u$ occurs $`u+1`$ times. The weighted binomial sum follows by marking one retained position or marking none. Rounding gives $`2^b\lt4(m+1)^2`$. Add $`64B`$ to the cost if **any** column misses. The penalized expectation is at most $`32B`$, so one tuple costs less than $`64B`$ including the penalty. It must cover everything. This also validates the source's Markov and union bounds without assuming independence of cost and success. Fix such a tuple for the whole table. There is no error or randomness in the resulting entries.

## The adverse case and the partition

Assign each column to exactly one successful draw in its layer. Within a draw write $`c(A)=\sum_{i\in A}v_i`$. For each $`x\in E`$ use

```math
 \{A:c(A)=x\}\times\{W: W\text{ is assigned here and }x\in D_W\}.
```

Every cell has only one possible draw and then only one possible colour, even on the unspecified entries. Its membership indicator $h$ is one exactly when $`c(A)\in D_W`$ in that draw. In the quotient only hits contribute. Zero hits give zero sum, one hit gives a nonzero coset and two distinct nonzero cosets cannot sum to zero. This proves the first upper bound.

**Why assignment matters.** Take $`j=3`$ or $`4`$, $`m=j+1`$ and $`A=W=[j]`$. In two full pools take $`v_i=e_i`$ for $`i\ge2`$, but set $`v_1=\sum_{i=2}^t e_i`$ with $`t=j`$ in one draw and $`t=j+1`$ in the other. Both draws succeed. The row colours are zero and $`e_{j+1}`$, both in the outside span. Keeping all successes produces two witnesses for the same cell. The assignment removes this defect. Testing only for a raw zero would also fail on a disjoint row carrying the outside label.

## Exact nonnegative payment

For the second verdict keep those same indicator products. Each draw has one more slot for every binary linear functional $`f\in E^*`$. Its row factor depends on the draw and the row only. Put $`s=|\{i\in A:f(v_i)=1\}|`$ and read $`e=f(c(A))`$ as zero or one. Use

```math
 b_f(A)=2s(s-2)+2e=8\lfloor s/2\rfloor\lfloor(s-1)/2\rfloor .
```

Parity gives $`e=s\bmod 2`$. The factor vanishes for $`s=0,1,2`$ and is positive thereafter. For an assigned column set $`T_W=\{f:f(D_W)=0\}`$ and give each such functional coefficient $`1/|T_W|`$. Give zero to every other functional and to columns assigned elsewhere. The zero functional always belongs to $`T_W`$.

Average uniformly over $`T_W`$. A vector outside $`D_W`$ admits an annihilating functional taking value one on it, by extending its nonzero coset to a basis. Translation by that functional pairs opposite readings. In particular $`\mathbb E e=(1-h)/2`$. Outside labels contribute nothing to $s$, and each hit is balanced, so $`\mathbb E s=j/2`$. For each ordered pair of different hits their sum is outside $`D_W`$, so the bits differ half the time. The count of ordered unequal bits is $`2s(j-s)`$, of mean $`j(j-1)/2`$. Consequently

```math
\begin{aligned}
 h+\mathbb E b_f(A) &=h+(2j-4)\mathbb E s-\mathbb E[2s(j-s)]+2\mathbb E e\\[0pt]
 &=1+(2j-4)j/2-j(j-1)/2\\[0pt]
 &=(j-1)(j-2)/2 .
\end{aligned}
```

The residual at three hits is $`1-h`$ and at four it is $`3-h`$. Dependencies among three or more hits are allowed. The functionals all come from a single dual per draw, of size $`|E|`$. Only column coefficients depend on the subspace. Thus at most $`2C\le128 B`$ products suffice, simultaneously for every entry. This argument uses real weights and makes no assertion on integer cost, other tables or a transfer to a different geometric model.

## Verification and replay

- [Capacity.lean](Capacity.lean) proves the valid-family induction and the cover bound on ternary words. The support interpretation is by hand.
- [Audit.lean](Audit.lean) proves uniqueness for a draw-dependent colour type, dual cardinality, balancing by annihilator translation, the ordered-pair sum, row nonnegativity, the entry identity with denominators cleared and the prescribed cases. It assumes the label conditions and the relevant finite types. It assumes no moment or parity average.
- [Budget.lean](Budget.lean) proves rounding, the bound on a column miss scaled by four times the column count, and simultaneous selection with both numerical coefficients from the layer expectations and aggregate miss bound. The sampling law, probability inputs, assembly of the rectangles and rank-one products, and interpretation over the reals remain mathematical arguments by hand.
- [control.py](control.py) tests all 65,812 row families through $`m=4`$ against their largest compatible column sets avoiding single hits. It checks 87,380 cells through $`m=8`$ in fixed full pools, including 462 multiply eligible columns and 12,641 entries with three or four hits and at most one unused position. Both membership values occurred at both hit counts. It checks all 32,768 subsets of the nonzero four-bit labels, 6,544 layer and quotient dimension combinations through $`m=32`$ and 33,152 layer costs through $`m=256`$. The fixed pools exercise the payment rules. The general existence argument uses the distribution above.

I also replayed the pinned parent [Python control](https://github.com/amcnamara/research-complexity/blob/32d15d47c9e6560e82a11c73e607f47bb947c6ce/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-radial/parity.py) on 86,112 entries and [Lean checks](https://github.com/amcnamara/research-complexity/blob/32d15d47c9e6560e82a11c73e607f47bb947c6ce/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-radial/Parity.lean). With Lean 4.19.0 at trust zero and warnings as errors, the printed dependencies for the parent and review use only `propext`, `Classical.choice` and `Quot.sound` or none. From the checkout root with the shared Mathlib build available, run

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-partition
rev=32d15d47c9e6560e82a11c73e607f47bb947c6ce
src=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-radial
python3 -B "$d/control.py"
git show "${rev}:$src/parity.py" | python3 -B -
(
  set -eo pipefail
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Audit Budget Capacity; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean"
  done
  git show "${rev}:$src/Parity.lean" | "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
)
node graph/github_math.cjs "$d/review.md"
```

## Comparison boundary

[Sergeev v1, Theorems 1 and 2](https://arxiv.org/pdf/2607.27014v1#page=3) studies the partial unique-disjointness matrix with disjoint and single-hit entries prescribed. The partition estimate there has exponential base below $`1.89`$. The $`3/2`$ rate up to a polynomial is for a cover. Neither quoted bound supplies the stronger disjoint completion with two hits forbidden or the exact quadratic payments.

I compared semantic matches for unique disjointness, rectangle partition and rank in programs, historical records and papers, plus academic title matches, references and citations under the Kaibel–Weltge and Sergeev arXiv and DOI identifiers. The historical shard warned of staleness. Coverage includes S2AG CS of 10 November 2026 with citing years from 2020, arXiv 316 with metadata through 29 December 2026, July 2026 Crossref links and selected updates. The Sergeev DOI is for the preprint. Editions and citation coverage are incomplete. No priority verdict is offered.
