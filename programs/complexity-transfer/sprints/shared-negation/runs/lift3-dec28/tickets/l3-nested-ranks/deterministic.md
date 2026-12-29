# How many trials even with a deterministic choice?

**PRIOR · compare · derived candidate.** The [tail calculation](deletion.md#sharp-cost-of-the-certificate) gives an optimal exponent for one random construction. A separate question is whether choosing trials **jointly after seeing the matrix** can bypass that estimate. For the stated certificate there is a matching worst-case bound even for deterministic choices. This deduction uses GUARD's [terminal restriction and joint codimension formula (4)](https://github.com/amcnamara/research-complexity/blob/c3052d710fe46371bd665f554adde865e85bacf7/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-outer-family/obstruction.md#simultaneous-choice-after-seeing-the-maps) published at `c3052d710`. The large matrix and the terminal obstruction are due to that construction. The application here is to independent thresholds at both levels of a nested family.

## Certificate and theorem

Keep the [exact problem](transfer.md#the-fixed-problem-and-the-two-signs), $`n=2M=32P`$, $`u=\lceil\log_2(n+2)\rceil`$, $`S=sz`$, $`s,z=n^{1/3+o(1)}`$, and use constant redundancy. Take any integer thresholds

```math
                1\le k\le z,\qquad 1\le a\le\lceil s/2\rceil .
```

A trial requires $`G_S`$ and fewer than $k$ lost centers. A center is lost if it misses $`G_s`$ or at least $a$ leaves there fail the local tests. Include the [optional fine condition](events.md#fine-versions) $`G_{32u}`$ as one of those tests. Further discard centers at $a$ additional losses from ordered changes as in [the second pass](deletion.md#two-passes-of-deletion). Demand fewer than $`F/16`$ lost trials on every promised mask, with the whole menu fixed before that mask. In the lower bound the forms at each node may be arbitrary ordered lists, without independence or a bandwidth restriction.

Put $`r_*=\min(s,au)`$. Then the optimal worst-case number of trials for this certificate is

```math
     F=\Theta\left(\frac{n}{k r_*}\right),\qquad
     Fp_zp_s=\Theta\left(n\,\frac{z}{k}
                       \max\left(1,\frac{s}{au}\right)\right).         \qquad (15)
```

The second count is of version occurrences in this architecture. Duplicated gates are not charged twice in the circuit model. No physical gate lower bound follows. Even the looser requirement of **one** surviving trial on each mask has the same worst-case order. When $`a\ge\lceil s/u\rceil`$, both assertions hold **without** the optional fine condition.

## Upper bound for the full threshold range

In (10) the lower limit on $a$ was needed only to simplify the exponent. The subset proof itself works for every $`a\ge1`$. Since $`p_z,p_s\le n`$, the term inside the power after bounding the binomial by $`p_z^k`$ is at most

```math
         O(n^2)2^{-s}+n^{1-9a}+n^{1-7a}\le 2^{-r_*/2}
```

eventually. Indeed $`s/u\to\infty`$ and $`r_*\le au`$. The coarse risk is $`O(n)2^{-S}`$ with $`S\ge kr_*`$. Thus trial loss is at most $`2^{-\Omega(kr_*)}`$, uniformly in these thresholds. Independent trials and the [same fixing argument](deletion.md#from-one-mask-to-one-choice-of-constants) with a sufficiently large absolute multiplier give the upper bound. Every surviving center still loses fewer than $s$ leaves.

## A simultaneous loss chosen after the menu

Use the [terminal version](https://github.com/amcnamara/research-complexity/blob/c3052d710fe46371bd665f554adde865e85bacf7/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-outer-family/obstruction.md#a-simultaneous-deficit-of-several-rows) with **one** missing rank, independently of our threshold $k$. At this specialization the protected dimension is $`d_0=\lfloor P/64\rfloor`$, the smaller order parameter is $`P_0=16\lfloor v/256\rfloor`$ and its width is $`g-9`$. The latter grows and is at most $`\log_2 P_0`$ eventually. Use the supplied [nonvacuity choice](https://github.com/amcnamara/research-complexity/blob/c3052d710fe46371bd665f554adde865e85bacf7/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-outer-family/obstruction.md#nonvacuity-and-interpretation) for both signs or install a prescribed smaller instance. The cited completion gives one legal large matrix before any trial choice.

For clarity, a selected list of slack $b$ costs $`b+9g`$ in that argument. At terminal rank at least $`M-7g`$ look at the first $`e=M-7g-b`$ rows, extending their span in the full dual to dimension $e$ if necessary. Its codimension is $`m-e=b+9g`$. Provided the sum of these codimensions is less than $`d_0`$, a common nonzero normal in the protected summand belongs to every extended row space. The corresponding restriction kills this normal on the enabled span throughout the embedded problem. The first $e$ rows therefore have rank at most $`e-1`$, including when they started dependent. Adding one rank per further row cannot restore onto at the shorter test. The same restriction works at the terminal cut regardless of inspection order. This step is about the onto requirement alone.

Target any $`T_0=\lceil F/16\rceil`$ trials. To force each trial to fail, choose the cheapest one of the following families of lists in it.

| Lists included for this trial | Codimension charge |
| --- | --- |
| Its one coarse list | $`S+9g`$ |
| One list at each of $k$ named centers | $`k(s+9g)`$ |
| One list at each of $a$ named leaves in each of $k$ named centers | $`ka(32u+9g)`$ |

The names can be selected arbitrarily in advance of the obstruction. A single common normal forces the chosen losses in all trials if $`T_0`$ times the minimum $w$ of these charges is less than $`d_0`$. On either sign, later deletion and the scheduler's choice among survivors cannot undo any one of those certificate failures. Shared or repeated lists can only reduce the needed codimension. Therefore

```math
             d_0\le T_0 w,\qquad
             kr_*\le w\le 41kr_* .
```

For the second inequality use $`g\le u\le s`$, $`k\le z`$. This proves the lower bound in (15). To deny even one survivor take $`T_0=F`$. To omit the fine test drop the last row of the table, which still gives $`w=\Theta(ks)`$. The lower bound then matches the upper whenever $`au\ge s`$. Without the optional test and with smaller $a$, the leaf part of the lower bound is left open. The obstruction also needs the stated coarse and center onto requirements for the corresponding rows of the table. For example an injection-only center test could evade the second row.

[Thresholds.lean](Thresholds.lean) proves the charge sandwich and the implication from the three terminal obstructions to the necessary menu cost. Its hypotheses explicitly include the simultaneous-loss premises for each selected family. The construction and validity of the large matrix are the pinned input above. This is a transfer of a published candidate, without independent verification.

## Consequences and scope

For $`k=z`$, $`a=\lceil s/u\rceil`$, the optimal count is $`\Theta(n/S)`$ trials and $`\Theta(n)`$ version occurrences. At $`a=1`$ even $`k=z`$ costs $`\Theta(ns/u)`$ occurrences with the fine condition. At $`k=1`$ and $`au\ge s`$ the cost is $`\Theta(nz)`$ regardless of the fine condition. Thus both tolerances have to scale. With the full certificate and constant redundancy the $`n^{1+o(1)}`$ criterion is equivalent to $`z/k=n^{o(1)}`$ and $`\max(1,s/(au))=n^{o(1)}`$. These statements hold along every subsequence of the given scales. They apply to arbitrary joint choices of the fixed projections, including those chosen for this particular promised matrix. They do not require that a circuit finding the correct answer must possess such a certificate.
