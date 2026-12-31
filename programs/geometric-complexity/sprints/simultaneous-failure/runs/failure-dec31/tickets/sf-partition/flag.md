# Which rows can certify a loss inside their own group?

**PARTITION · structural lower bound for [faces](../../../../../../OBLIGATIONS.md).** The [cubic decision](../../../../SPRINT.md) stays open. The result below forces a simultaneous alternative for every pair of lifts, including pairs with large cut dimensions. Its cost counts the original inequalities. It needs neither minimum size nor a bound on the number of vertices surviving a restriction.

Take the hull $`C_n`$ of the binary singles and distinct unordered pair products and write $`D=n(n+1)/2`$. Fix any nonempty real polytope $Q$ and $`R=C_n+Q`$. Allow any two real lifts with $a$ and $b$ inequalities respectively, equations free, arbitrary affine outputs and possibly unbounded fibers. Write $`N=a+b`$ and take positive integers $`p+t+m\le n`$.

**The test.** Put the $N$ physical inequalities, one per leaf, in any full binary tree. Its leaves can mix the two lifts arbitrarily. There is one sequence of $t$ selector restrictions such that **every pruning of that tree**, even one chosen afterwards, has the following property.

* At each of $pt$ cells there are $m$ independent changes of positive slack on newly tight rows. The rows available at different times are disjoint. The same row can help several labels at one time.
* Choose any $m$ independent row pivots at each cell. In each group of the pruning, charge a pivot locally if the tight negative rows in that group alone certify the required zeros, as defined below. Keep at most one such pivot per group **per cell**. In total at most $`12a+13b`$ pivots can be kept. This holds for every terminal optimizer and every choice of the indicated preimages.
* Thus at least $`pmt-12a-13b`$ pivots either have an actual witness outside their group or repeat a group already charged at the same cell. If each group has at most $s$ positive rows, at least $`pmt-s(12a+13b)`$ pivots have outside witnesses. Independence here is within a cell.

At $`p=t=m=\lfloor n/3\rfloor`$, an assumed $`N=o(D^{3/2})`$ first enters in making the number kept $`o(pmt)`$. Even taking $`s=\lfloor\sqrt{pmt/N}\rfloor\to\infty`$, all but $`o(pmt)`$ pivots must have outside witnesses on every such pruning. In place of a tree one may prescribe any family of at most $`2N`$ sets of rows and then select any disjoint subfamily.

## One flag and the independent changes

Use selector bits $`s_i`$, control bits $`x_h`$ and free bits $`y_j`$ with $`1\le i\le p,\ 1\le h\le t,\ 1\le j\le m`$. Use a binary array $`\sigma\in\{0,1\}^{p\times t}`$. First restrict to exactly one selector and no spare bits by minimizing the squared selector sum error and the sum of spare bits. Next, at step $h$, minimize

```math
 \sum_i s_i\big(\sigma_{ih}+(1-2\sigma_{ih})x_h\big).
```

These scores are affine readings after reducing binary squares. On the target the surviving words at label $i$ have $`s=e_i`$ and $`x_{\le h}=\sigma_{i,\le h}`$, with the suffix and all of $y$ free. At every step choose a generic exposing price for just this target subface of the preceding target face. Apply that same price to the two preceding summand faces. Write $`C^h,Q^h,R^h`$ for the resulting faces, indexing the initial restriction by zero.

Here is the genericity detail. Prices constant on the desired target subface form the orthogonal complement of its direction space. The prices exposing it in the preceding face contain a relatively open set there, by the strict inequalities at the other vertices. Avoid ties on the preceding negative face between vertices whose difference lies outside the target subface direction space. Only finitely many proper hyperplanes are excluded. It follows that

```math
 R^h=C^h+Q^h,\qquad
 \mathrm{span}(Q^h-Q^h)\subseteq\mathrm{span}(C^h-C^h).
```

The sum identity follows from additivity of deficits, including for ties. Restrictions on finite polytopes can also be realized by successively smaller perturbations of the earlier prices. The argument uses only the common exposed faces and applies to arbitrary changes of presentation.

Fix any $`q\in Q^t`$ and any of its negative preimages. At step $h$, let $`J_h`$ be the set of positive inequalities tight throughout the full preimage of $`R^h`$ for the first time. On directions of the preceding lifted face, write $A$ for the linear map taking differences of slacks on $`J_h`$. Use the vector of $m$ readings

```math
      B_j=x_h y_j-\sum_l \sigma_{lh}s_l y_j .
```

Each displayed product denotes an output coordinate. These readings vanish on $`C^h`$ and are constant on $`R^h`$. Composing their linear parts with the lift output gives a map $B$ with $`\ker A\subseteq\ker B`$. Indeed a direction in that kernel preserves the old tight rows and the new ones. At a point of the new face strict on all other rows, short steps of both signs are feasible on the preceding face, so preserve optimality. Such a point exists by averaging finitely many witnesses.

In cell $`(i,h)`$ use the word at label $i$ with the correct earlier control bits, **opposite** bit at $h$, and zero suffix. Take any positive lift points over its translates by $q$ for $`y=0,e_1,\ldots,e_m`$. Subtract the first lifted point from each of the others. These differences are directions of the preceding lifted face. Their $B$ readings are $`(1-2\sigma_{ih})e_j`$. Hence their $A$ readings have column rank $m$ by the kernel inclusion. Choose any row basis of the resulting matrix on $`J_h`$. A pivot has positive slack at one of the points, since its row of differences is nonzero.

## What a group can certify

Let $v$ be a set of physical rows with $`a_v`$ negative and $`b_v`$ positive rows, $`n_v=a_v+b_v`$. On the negative lift keep just the extra equalities fixing to zero the slacks that are zero at the chosen preimage of $q$ **inside** $v$. Denote the resulting image by $`Q_v`$. All original inequalities are still enforced. Thus $`q\in Q_v`$, and $`a_v`$ bits suffice to specify this set given the lift and $v$.

For each positive row $`r\in v`$ and label $i$, define $`U_{ri}^v\subseteq\{0,1\}^t`$ by including a control word $x$ if for **some** free word $y$, some $`q'\in Q_v`$ and some positive lift point over their sum at label $i$, row $r$ has strictly positive slack. This table depends only on the group, lifts and its negative bits. No prices or optimizer outside those bits are needed to define it.

Let $`H_{ri}^v`$ be the first length at which no word in this table agrees with the prefix of $`\sigma_i`$. Use zero for an empty table and $`t+1`$ if agreement lasts to the end. Put $`H_r^v=\max_i H_{ri}^v`$. Say that $v$ records cell $`(i,h)`$ if some positive row in it has

```math
                    H_{ri}^v=H_r^v=h,\qquad 1\le h\le t .              \qquad (1)
```

For a pivot $`r\in v`$ of that cell the wrong-bit witness gives $`H_{ri}^v\ge h`$. The pivot is locally certified exactly when $`H_r^v=h`$. Otherwise there is a surviving label, a control word matching through $h$, a free word and a $`q'\in Q_v`$ with a positive slack in that row. Necessarily $`q'\notin Q^h`$ since the translated point would otherwise be on $`R^h`$. At least one negative row tight throughout the lift of $`Q^h`$ **outside** $v$ has become positive. Indeed those tight rows together define the face in the original lift, by the same strict-point argument. All inside tight rows were preserved. This is an actual change of slack. Several pivots can use the same outside negative row.

For the group containing all rows, fixing the tight rows of the chosen preimage forces membership in $`Q^t`$, even at a nonvertex. Every pivot is then locally certified. At the opposite extreme a group with no negative rows has $`Q_v=Q`$.

## Counting cells by withholding labels

For each group $v$ let $`c_v(\sigma)`$ be the maximum number of **distinct** cells (1) over the $`2^{a_v}`$ negative masks. One may allow all masks, interpreting infeasible masks by empty tables. This separate maximum makes the bound simultaneous over every choice of terminal preimage.

Sample all array entries independently and uniformly. Put each label independently in a training set $T$ with probability one half. Give a reader $T$ and the entire training rows of the array. For one group, permit a message of $`n_v`$ bits. It specifies the negative mask and one flag for each positive row. For the intended message, flag $r$ if $`1\le H_r^v\le t`$ and its maximum is attained at a training label.

When the flag is set the time $`H_r^v`$ is the maximum on training labels. At that time on a held-out label, inspect the table for that row and label using **only the strictly earlier bits** of this label. If the prefix still occurs, the true next bit must destroy all agreement. Thus for a true flag only one next bit occurs in the table at this prefix, and its opposite is the correct prediction. Abstain for an empty prefix class. Fix deterministic behavior for malformed messages, for example abstain on a nonunique choice and take the first prediction in a conflict. Count each predicted cell only once.

Write $Y$ for the largest number of held-out bits predicted with no errors by any message at this group. Fix the array and one maximizing mask for $`c_v`$ before sampling $T$. Choose one witnessing row for each recorded cell. At most $`b_v`$ cells can have a chosen witness attaining its maximum at a unique label. For every other cell, choose another maximizing label. With probability $`1/4`$ the original label is held out and the other is in training. All such predictions use the same true message. Hence

```math
 c_v(\sigma)\le b_v+4\,\mathbb E_T Y .
```

For fixed training data and a fixed message, order the other bits by time, breaking ties by label. Whether to predict and the predicted bit depend only on earlier bits and the given data. The probability of making at least $k$ predictions without error is at most $`2^{-k}`$. One proof counts remaining completions recursively. An abstention keeps both branches, a prediction keeps at most one and reduces the required number by one. Union over all messages gives $`\Pr[Y\ge n_v+j]\le 2^{-j}`$ for $`j\ge1`$. Summing the tail and using convexity yields

```math
             \mathbb E_\sigma(c_v-b_v-4n_v)_+\le 4 .                    \qquad (2)
```

No independence of the groups is required. For a fixed family $`\mathcal F`$, some one array has total excess in (2) at most $`4|\mathcal F|`$. Any disjoint subfamily, selected even after the array and all lift points, therefore satisfies

```math
       \sum_{v\text{ selected}} c_v\le b+4N+4|\mathcal F| .               \qquad (3)
```

A full binary tree has $`2N-1`$ nodes. Apply (3) to the groups at any pruning to obtain the stated bound. The proof charges each positive flag and each negative coordinate at most once in the pruning. A separate choice of pruning per cell would lose disjointness.

## What would complete the lower bound

For $`p=t=m=\lfloor n/3\rfloor`$, it would suffice to find a tree after the lifts such that **for every array** some choice of terminal preimage, row bases and one pruning keeps $`\epsilon pmt`$ pivots for a fixed $`\epsilon\gt0`$. Then (3) would give $`N\ge\epsilon pmt/13\ge\epsilon D^{3/2}/832`$ for $`n\ge12`$. A paid replacement of cost at most $`K N`$ would divide this last constant by $K$. No such pruning has been proved. In particular the full group retains just one cell charge per $m$ pivots, and singleton groups can require global negative information. The statement controls neither the rank inside a crowded group nor simultaneous reuse of its outside witnesses.

If $Q$ is a point, take singleton groups. Every pivot is locally certified, hence $`pmt\le13N`$. Adding the positive body to both summands or using the [polygon test](../sf-red/faces.md) at `12fcbeb6a0e28400ddc758bef0b836baf10aabf8` changes neither the proof nor its cost convention. Apply it to the final lifts with their entire costs. It makes no claim on net removals above the cost of padding. It uses no physical inequalities shared between the two systems.

**Opening adverse test.** In [the interval example](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-pair/intervals.md) at `a4ac09f91123b776256b82e65c977517b6daade1`, $`N'=5d`$ is the ambient dimension and $`p'=O((N')^{1/4})`$ the base dimension. The two layers cost at most the base virtual size plus $`4(N'-p')`$, linear under [Black, Hertrich, Kober and Loho, v1, Theorem 1.1](https://arxiv.org/pdf/2610.15909v1#page=2) (11 October 2026, external preprint). Endpoint masks avoid the listed within-group output spaces, so crossing ranks at one exposure are at least $d$ and $`d-2p'+1`$ for any polynomial redesign. A tree cut into groups of at most $`d/4`$ uses a bounded number of cuts at linear cost. Thus both widths can be linear and both size-times-width products quadratic at linear size. I replayed the earlier exact checks, including 4 line hits in 65,536 masks, 132 plane hits in 12,288 masks and 56 nonzero determinant coefficients. That example changes the target. The new argument counts losses along a common flag.

## Coverage

[Holdout.lean](Holdout.lean) checks the fresh-row rank implication given the kernel and contrast identities, the recursive count with abstentions, the forced bit, excess arithmetic and pruning. [replay.py](replay.py) checks 10,368 translated coordinate differences, 576 first-mismatch matrices, a rare positive excess and 17,408 abstract node-message inputs over 1,024 arrays. It counts 85,614 correct predictions and checks 28,125 conditional laws. The tables in this check need no geometric realizability. The geometry, probabilistic interpretation, flag selection and passage to the unrestricted alternative are hand proofs. No independent verdict or priority claim.

The [bank comparison](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-180002-bank-rows.md) at `63303b0d005cf0c4a10ddb36562960cb22c4cfb1` uses support information and a degree condition. The [mixed-face review](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-check-sharp/review.md) at `6dd708330572f4ef982f24e467cb1251dfa4b244` uses one set of columns across tests. Here the free-bit contrasts force independent pivots on each new face even with a moving terminal optimizer. The training split avoids sending a time index per row. The argument above is self-contained.

For comparison, [Floyd and Warmuth, 1995, Theorem 4](https://mwarmuth.bitbucket.io/pubs/J30.pdf#page=10) count examples in a compression scheme driven by mistakes. Here a flag permits correct predictions with abstention, the history is a strict prefix and the error-free count is a direct binary tree argument. Searches covered crossing ranks, mixed faces, withholding labels and sample compression in program records, the semantic index and the academic graph. The local graph included arXiv 316 through 29 December 2026, S2AG CS of 10 November (CS endpoints, citing year from 2020), July Crossref links and selected updates. A broad local abstract scan was stopped under load. Title and identifier lookups, web texts and citation checks gave 0 incoming and 20 outgoing S2AG records for Black et al. under arXiv and its arXiv DOI, 82 incoming and 0 outgoing for the [Floyd–Warmuth journal DOI](https://doi.org/10.1023/A:1022660318680). Coverage and edition matching are incomplete.

Replay from the repository root with the pinned Lean 4.19.0 toolchain. The five declarations printed only subsets of `propext`, `Classical.choice` and `Quot.sound`.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-partition
python3 -B "$d/replay.py"
node graph/github_math.cjs "$d/flag.md"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Holdout.lean"
)
```
