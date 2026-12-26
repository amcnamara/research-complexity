# Exact controls

Run [check.py](check.py) with Python 3.12 or newer. It uses integer arithmetic and no packages. These tests check the accounting and adverse cases. The general statements are proved separately.

## Fixing addresses alone loses signs

At two sites each input row has eight bits. Enumerate all 65,536 inputs. A central vertex observes the zero tag and has proposed neighbors with words $001$ and $010$ respectively at both sites. Its predecessor and successor each use one row selected by a bit of the initial residual. Each reciprocal pointer uses one row selected by a bit of its own residual. The third coefficient pair in the selected row controls the names and reciprocal checks. A missing proposal gets the center's view as a dummy and contributes zero. This component tests incidence accounting only.

| Observation | Exact count |
|---|---:|
| Negative, zero, positive imbalance | 7,168 · 51,200 · 7,168 |
| Classes with fixed names, triple of views and both row sets that still allow different imbalances | 3,328 |
| Such classes allowing both signs | 1,024 |
| Records using just one sign, the key and that sign's row set with replies | 85,760 |
| Inconsistent signed records | 0 |

All three possible nonempty row unions occur. A second test takes one residual and two row answers in transcript-selected order. The initial residual selects between starting with a row and starting with the residual, 32,768 inputs each. The next address depends on the first reply. The last row depends on both replies. All 36,544 records of the initial view, extra tag and view, and row set with replies have a unique ordered transcript. These are tests of deterministic replay, with no assumption that this component or decoder solves the relation.

## Conditioning on the support can bias the count

At eight sites fix the residuals at three tags, each supported on the first bit of one of sites 0, 1 and 2. Each residual is $01$ in every row. All four odd sums of these tags are invalid. The zero tag is outside their affine span. At sites 0 through 2 the missing diagonal forces the target to be $01$. At all other sites each target is possible with equal multiplicity. Enumerating the relevant columns checks this directly. Fix the paid block rows 3 and 4 to zero, forcing those targets to $01$. Unused columns contribute a common multiplicity. Write $`x_i`$ for target $i$.

| Restriction | Completions | Valid zero tag |
|---|---:|---:|
| Only these observations | 64 | 27 |
| $`g=[x_5\ne0]`$ nonzero | 48 | 27 |
| $`f=g-[x_6=0]`$ nonzero | 40 | 27 |

The unrestricted ratio attains $`(3/4)^3`$. The last ratio, $`27/40`$, exceeds even $`(3/4)^2`$ despite each signed term depending on one additional row. Simply conditioning on nonzero imbalance and subtracting one free row from a probability estimate would fail for such sums. The [difference lemma](proof.md#a-count-that-retains-nonzero-imbalance) preserves existence of a failure at a nonzero point. It makes no such conditional probability assertion.

For the signed group test take $`a=b=2`$ with five groups of size five. After a valid span member is removed, at least two groups must have outside tags. At total load three no load vector leaves two groups each blocked in at least two rows. At load four exactly ten do. This tests the strict inequality $`ab\gt d`$ in the counting step only.

## Necessary budgets

Compare the [parent per-answer inequality](../ge-parity-extra/proof.md#dependence-on-the-number-of-observations) and [the joint inequality](proof.md). Each entry is the smallest extra query count allowed by the indicated inequality at those row budgets. The zero-row comparison also recovers the [previous linear bound](../ge-parity-groups/proof.md).

| Sites $t$ | $q$ | $r$ | $`P(3q)`$ | Parent per answer | Joint |
|---:|---:|---:|---:|---:|---:|
| 16 | 0 | 0 | 16 | 2 | 4 |
| 64 | 2 | 4 | 35 | 2 | 15 |
| 256 | 12 | 16 | 88 | 2 | 59 |
| 1,024 | 0 | 0 | 16 | 6 | 300 |
| 1,024 | 64 | 128 | 288 | 1 | 206 |
| 1,024 | 128 | 256 | 520 | 0 | 112 |

Now combine (1) with [the improved per-answer inequality (3)](comparison.md). For $`s=2q+r`$ the exact threshold in (3) is the minimum of $`(a+\ell+2)(\lfloor s/a\rfloor+2^{\ell+1})`$ over $`1\le a\le s+1`$. Larger values of $a$ cannot improve it. The first budget column below uses (3) alone. The next columns give necessary single-budget values using both tests. None assert feasibility.

| Sites | $`\ell`$ | Minimum $s$ from (3) | Necessary $q$ if $`r=0`$ | Necessary $r$ if $`q=0`$ |
|---:|---:|---:|---:|---:|
| 32 | 0 | 18 | 9 | 28 |
| 32 | 1 | 6 | 3 | 25 |
| 128 | 0 | 98 | 49 | 124 |
| 128 | 1 | 66 | 33 | 121 |
| 1,024 | 0 | 931 | 466 | 1,020 |
| 1,024 | 1 | 841 | 421 | 1,017 |
| 4,096 | 0 | 3,916 | 1,958 | 4,092 |
| 4,096 | 1 | 3,721 | 1,861 | 4,089 |

At 1,024 sites with one extra residual the previous necessary bound was $`s\ge253`$ from $`t\le4s+15`$. The exact optimized test gives $`s\ge841`$. The table comparison suffices at $`s=1024`$. The script also checks the rounded square-root estimate against the integer minimum for $`0\le s\le511`$ and $`0\le\ell\le12`$.
