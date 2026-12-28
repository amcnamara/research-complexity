# A common reader at the intermediate first budget

**Candidate for the cover obligation. The optimized question remains open.** Write $`q_*`$ for the minimum length of the second message, optimizing both maps. For the model below the [universal bound](joint.md) and [indexing lower bounds](examples.md) give

```math
\begin{aligned}
q_* & = O\left(w^{1/4}(1+\ln(1+\ln w))\right) &&\text{on every task},\\[0pt]
q_* & = \Omega(w^{1/4}) &&\text{on explicit families}.
\end{aligned}
```

The double logarithm is [necessary for some fixed first maps](tight.md) satisfying the full sufficient condition used to select classes in the upper proof. Even a completely unrestricted common reader incurs the loss. In the same examples a different first map removes it.

**The case of tiny weights is equivalent to the full question.** For any nondecreasing finite $`L(w)\ge1`$, one may [restrict the target bound](transfer.md) to instances with integer count at least $`wL(w)`$ and every merged term of every fractional optimum at most $`1/L(w)`$. This equivalence respects the floor in the actual first budget.

## Quantifiers and costs

The task is finite and Boolean. Its nonempty legal domain is exactly $`P(x,z)\land Q(y,z)`$. On it the answer is simultaneously $`D_1(y,z)`$ and $`D_2(\beta(x,y),z)`$ for one bit $`\beta`$. Write $w$ for the least total nonnegative weight on complete rectangles in $P$ covering every incident pair to weight at least one. Put $`p=\lfloor w^{3/4}\rfloor`$. The deterministic chain must answer exactly as $`D(B(A(x),y),z)`$. The supplier sends at most $p$ bits. The observer sends at most $q$ bits. Lengths are fixed, with all padding, indices and control charged. Descriptions and local work are free.

For each first message and observer input there is a partial answer row on questions. Its entry at $z$ is $`D_1(y,z)`$ if some supplier sending this message makes the triple legal. The entry is undefined otherwise. Two rows conflict if some question demands opposite answers. For fixed $A$, the minimum number of reports is the chromatic number of this graph. All rows given the same report are compatible. Conversely a color class can use a common completion on all questions. The graph contains rows from **all** first messages. Its optimization over $A$ is the issue here.

## How to check the upper bound

Use $`k=32w/p`$ and, for large $w$, $`D=\ln w`$, $`J=1+\ln D`$ in the proof files. Bounded weights are covered by the greedy argument at the start of [the entropy proof](entropy.md). The upper proof works with any given cover of the specified weight.

1. [Select first classes](entropy.md#the-first-message) with the strengthened [gain condition (8)](gain.md#full-gain). The weighted logarithmic maximizer bounds the potential by $`2w`$. For every starting supplier law, split at a violation and use the full conditional drop to pay for its binary entropy. Keeping the entire class on the positive branch makes every leaf class an intersection of complements of supports. Leaf entropy at most $`p/16`$ nats gives a large class for every starting law. Minimax and a dimension bound give at most $`2^p`$ public classes covering all suppliers. Send the first containing index. Each class has a public law, possibly zero at some members.
2. [Choose tests at the observer](joint.md#finding-tests-for-a-terminal-class). Questions forcing opposite separate labels have disjoint supplier supports. Take the side with class probability at most one half. After $`O(k/D)`$ private choices, the gain estimate pays for finding a supplier whose incident live rectangles have expected missed weight at most $`1/8`$. Remove the questions that supplier admits and repeat. Each step removes at least one unit of weight, so there are at most $`2k`$ tests.
3. [Use one library across all classes](joint.md#a-common-library-for-weighted-tests). A short sample passes all the tests with probability at least $`2^{-2k-1}`$ by positive association and truncation. Two finite approximations bound the number of distinct tests needed for the union bound independently of the number and minimum weight of the rectangles. Missed weight less than one in a chosen test ensures that every question removed in that step is hit. The report spends $`O(k+\log w)`$ bits on a public index and $`O(kJ)`$ on actual supplier labels.
4. [Complete the report](joint.md#decoding) with a bit and $`O(k/D)`$ [union certificates](unions.md#a-polynomial-list-before-taking-unions), each costing $`O(\log w)`$ bits. Each certificate contains all questions of a selected private supplier and avoids every question forcing the opposite label in this row. The reader gets only the padded report and $z$. Random choices prove existence of fixed public descriptions.

The earlier [tangent estimate](entropy.md) and [full conditional drop](gain.md) gave losses $`J^3`$ and $`J^2`$ respectively. The test library avoids the extra cost of driving the total missed weight down to a small fraction of the live weight.

## A reduction that survives optimization

[The color product](transfer.md#a-color-product-at-any-fixed-budget) adds an independent disequality condition on two colors to $P$. It preserves the optimum for each fixed first budget and multiplies $w$ by $`4(1-1/n)`$ for even $`n\ge4`$. At every optimal term a tight projected incidence forces balanced cuts and bounds the term by $`4/n`$. The integer count is at least $`w\log_2 n`$.

The increase in weight would allow a larger first message. To compensate, [repeat the supplier across independent coordinates](transfer.md#repetition-with-the-observer-choosing-a-row) before adding colors. An observer and reader select a common coordinate under the promise. From any chain for the enlarged task at its prescribed budget, enlarge each projected message class to all suppliers on which its answer rule works. Minimax and the dimension bound on these larger classes reduce their count to fit the original first budget. The reader pays sixteen additional bits for the coordinate. The enlarged weight stays within an absolute factor of the original, even for arbitrarily many colors.

**Constant slack in the first budget is harmless for a universal bound.** In fact a proof on the restricted family with $`\lfloor C W^{3/4}\rfloor`$ first bits for any fixed $`C\ge1`$ and $`O(W^{1/4})`$ report bits would suffice. In the same reduction take the number of coordinates $r$ to be any fixed power of two with $`2C\cdot4^{3/4}r^{-1/4}\lt1/2`$. At enlarged weight $`W\le4rw`$ the exponent for sampling classes is then at most $`2CW^{3/4}/r\lt w^{3/4}/2`$. The first index still fits the original floor and the reader pays just $`\log_2 r`$ additional bits. This implication concerns uniform bounds over tasks. At a single task the optimum can change with the first budget.

## Which losses survive a change of map?

| Test | What is proved |
|---|---|
| [Balanced cuts and equal sizes](examples.md) | In one family every optimum uses terms of weight at most $`4/n`$ even after merging, while the integer count divided by $w$ diverges. In another the integer count, triangular length and $w$ coincide. At the actual budget both have optimal hard cost $`h/2=\Theta(k)`$ and easy cost one on the same incidence. |
| [Small reciprocal cost](obstacle.md) and [stronger class tests](menus.md) | Short public lists of suppliers can fail even though a table at the desired cost works on the same first partition. |
| [Pair questions](pairs.md) | With tiny terms at every optimum, a disjoint first partition passing (8) forces $`\Theta(k\log J)`$ bits by conflicts between different classes. Redesign gives $`o(k)`$ bits. |
| [Many patterns per group](tight.md) | For an optimal cover and a maximizing global law, classes passing (8) can require $`\Theta(kJ)`$ bits. With a free first message at the reader, $`O(k)`$ bits suffice. The base task has $`q_*=1`$. An augmented task has $`\log\lvert X\rvert/p\to\infty`$, the same fixed-map loss and $`q_*=\Theta(k)`$. |

In the last test the hard rows are indexed by vectors of $`\Theta(k)`$ symbols from a code of size $`\exp(\Theta(J))`$. Any two distinct vectors have a question on which both rows are defined and disagree. The lower bound allows every report bit to depend on the first message and the observer input. [The colored version](transfer.md#sharpness-of-8-with-every-term-small) keeps the full separation and the class inequalities even when every optimal term is arbitrarily small. It rules out improving just the final decoder uniformly on all choices passing (8).

## Where the target is attained

* [Ordinary rectangles](integer.md) give $`O(m/p+\log(m+1))`$ bits for $m$ rectangles and $`16\log_2(m+1)\le p\le m`$. If $`p\ge m`$ the membership vector suffices for one bit. This settles the target for $`m=O(w)`$.
* [Sparse incidence](sparse.md) gives one bit at first cost at most $`8d\log_2(\mathrm e w/d)`$ when each supplier sees weight at most $d$. [Expected missed weight](exposure.md) gives the target when the maximum incident weight is at most a small constant times $`p/J`$, and more generally under (12). Even ordinary indexing shows why (12) cannot be necessary. A telescoping sum there limits uniform improvement of the dyadic gain by changing the concave function.
* [Mixed covers](mixed.md) permit ordinary rectangles and fractional terms confined to blocks of questions with pairwise intersecting supports. A blockwise fractional cover of weight $`O(w)`$ suffices. [Disjoint subsets and membership](separation.md) force the minimum total mixed cost up to $`\Theta(w\ln w)`$ even allowing one enlargement preserving disjoint supports. Separating the question types still gives a short report, and adding an indexing component gives optimized cost $`\Theta(k)`$.

## Comparisons and decision

The [source audit](comparison.md) follows the [header result](https://github.com/amcnamara/research-complexity/blob/cd94f4db18fa88ac237aea671fe0907b2fd12d5f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-header/result.md) and [fixed fraction proof](https://github.com/amcnamara/research-complexity/blob/115caae95dbd48b5d676391df0170df2cd2e6ace/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-weighted-votes/proof.md) to the relevant primary comparisons. The earlier triangular estimate can lose a logarithm when triangular length is comparable to $w$. The fraction-dependent repair already budgets order $k$ large records when the first fraction shrinks to $`w^{-1/4}`$, leaving no allowance in that estimate for growing cost per record. The present bound is uniform. It charges every field and allows all report bits to depend on the first message.

[Harangi, Niu and Bai, v3, Theorems 2 and 4, PDF p. 4](https://arxiv.org/pdf/2209.00283v3#page=4), [journal version](https://doi.org/10.1109/TIT.2023.3315304), give variational formulas for conditional graph entropy with a prescribed law and graph. Here the entropy controls the choice of first classes for each starting law. The passage to worst lengths and one common completion family as those classes change requires the covering and test arguments above. The additional academic graph check on 28 December UTC found six incoming and thirteen outgoing S2AG links under each identifier, with no mined Crossref links in that lookup. See [search coverage](comparison.md#search-coverage) for dates and limitations. [The reduction comparison](transfer.md#relation-to-prior-work) credits the product and projection results and records the limits of the additional searches. The title-only queries subsequently resolved both works in the local papers index. Priority and independent verification remain open. The consequence is a one-use communication bound and a limit on a sufficient condition for selecting classes. There is no class separation claim.

**Narrow the next test to the choice of classes.** Can one choose at most $`2^p`$ covering classes whose rows together admit $`2^{O(k)}`$ completions, using more than the separate inequalities (8)? Writing $`G_A`$ for the conflict graph, a negative answer needs a family with $`\min_{A:\,\lvert A\rvert\le p}\log_2\chi(G_A)=\omega(k)`$. The sharp example gives this growth for a specified choice of $A$. An independent check should test the enlarged positive branch, uniformity of the library over arbitrarily small terms and all auxiliary incidences in the sharp example.

## Reproduction and limits

From the repository root, using the sibling math checkout with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, the following reruns the checks.

```sh
set -e
d=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-intermediate-weight
node graph/github_math.cjs "$d/"*.md
for file in examples tests unions entropy pair_checks mixed restriction joint tight transfer
do
  python3 -B "$d/$file.py"
done
f="$PWD/$d"
(
  cd ../math
  export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean)
  for file in Association Update Drop Gain Witness Projection
  do
    "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$f/$file.lean"
  done
)
node --test graph/test_markdown_math.cjs
```

All ten Python replays passed locally. [Examples](examples.py), [branch and reader tests](tests.py), [unions](unions.py), [conditional losses](entropy.py), [pair tests](pair_checks.py), [mixed covers](mixed.py), [restrictions](restriction.py), [joint tests](joint.py), [code patterns](tight.py) and [the reduction](transfer.py) check finite cases. For example, the code patterns replay checks 705,483 incidences and 2,016 conflicts. The reduction replay checks 2,916 canonical classes including 868 strict enlargements. Numerical estimates and finite enumeration support the proofs and leave the asymptotic arguments to the written derivations.

The six Lean files passed with warnings treated as errors. [Association](Association.lean) checks finite positive association, [Update](Update.lean) the sparse branch charges, [Drop](Drop.lean) the conditional tangent estimate, [Gain](Gain.lean) the scale calculation, [Witness](Witness.lean) test selection and its covering implication, and [Projection](Projection.lean) projection correctness and the dimension witness bound. The printed axiom lists use only `propext`, `Classical.choice` and `Quot.sound`. The complete protocols, minimax, sampling arguments, auxiliary constructions and asymptotic comparisons remain informal.
