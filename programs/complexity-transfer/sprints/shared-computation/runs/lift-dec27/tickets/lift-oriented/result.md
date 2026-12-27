# One direction of disagreement on the bare pyramid

**Candidate findings for the signed obligation.** Complementing the product gives a sharp quadratic count. For the positive product the exponential question is open. The proposed simulation of two directions by product lanes fails even with arbitrary reordering between logical rows. The failure costs **exponential width** under the comparison conditions below.

Use rows of lengths one through $n$, positions numbered from zero and children at positions $`i,i+1`$. Let $`N=n(n+1)/2`$, $`J=N-n`$. There are $`N+1`$ possible answers. The apex condition fails at zero. A site with value one fails when all its children are zero, including a bottom site with no children. The apex can carry either kind of label. The two private words range over all independent bits at the $N$ sites. No helper assignment is supplied.

Over any field $K$, count arbitrary terms $`f(a)g(b)`$ summing **exactly** to one pointwise. Each has one label valid throughout its nonzero support. Overlaps, cancellation and any legal choice of answer are allowed. Separately count nodes in a rooted binary rectangle cover of the same full product. Children may overlap and a shared rectangle costs once. Neither count uses error, randomness, a coefficient budget or a restriction on the choice of local coordinates.

## Costs

Set $`L=2+4J+n`$ and $`B=L+4\sum_{j=1}^{n-1}\lfloor j/2\rfloor+\lfloor n/2\rfloor`$. Intervals give lower and upper bounds. For $`n\ge2`$ the results are

| False bit | Minimum field terms | Minimum sinks | Minimum total DAG nodes |
|---|---|---|---|
| $`1-ab`$ | $`2N+1`$ | $`2N+1`$ | $`4N+1`$ |
| $`ab`$ | $`[B,3^{2n-1}]`$ | $L$ | $`[2L+\lfloor(n-1)^2/4\rfloor,4+10J+n]`$ |
| $`a\oplus b`$ from the [previous ticket](https://github.com/amcnamara/research-complexity/blob/e31188d28ab4d4057ea30893667b7fe9f825dc01/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-bare/result.md) | $`2^{\Theta(n)}`$ | $`\Theta(N)`$ | $`\Theta(N)`$ |

At side one both product games have three terms and five nodes. At side two the positive product costs exactly nine terms and sixteen nodes. The XOR sink orders also follow by forcing one label at a time and reading a constant number of bits per label. Thus the complemented product changes the exact partition cost from the XOR benchmark even though all three permit small shared covers.

* The [sharp scan and local charges](scan.md) read the complemented product from bottom to top. A prefix of successful products has rank one. At a missing product either party can be the sole zero, and the two choices force incompatible pairs. For the positive product two missing children require four different rectangles. The positive covering DAG reuses a common entry for a child after any successful test.
* The [exact circuit comparison](fork.md) identifies the positive costs with monotone span program size and binary monotone gate count on an explicit promise. It also forces extra DAG nodes beyond the sink count by giving many individual inputs whose pairs can compute both AND and OR on different restrictions. The [unpromised total function](generation.md) uses four predecessor choices per internal site. Its span size lies between $`\chi_K-2`$ and $`4(\chi_K-2)`$ where $`\chi_K`$ is the positive term count. These are fixed-child functions. Every allowed answer transfers.

## The failed transmission test

The [guarded comparison](ordered.md) works even if both private words change. A directed failure at the comparison gate forces the intended orientation and equality of the two tested words to the specified word. Two paths exchanging adjacent lanes can nevertheless force a false one on a diagonal input. With a fixed branch order, $h$ logical steps require at least $`2^h`$ positions at the final cut under the stated path conditions.

The [stronger test](alternation.md) drops the branch order entirely. Suppose that each logical row is represented by a physical row of arbitrary copies of local directed comparisons and blanks, starting with at least one lane. Require a silent diagonal and transmission from one such row to the next on inputs differing along a path ending at either child. Inside the bands arbitrary positive products of private functions are allowed. Then the width is at least

```math
2(3/2)^{\lfloor h/4\rfloor}-1.
```

Changing a common reference word makes a longer alternating sequence of moving parties every four rows. The proof uses no ordering of labels or copies. An unrestricted reduction need not expose local comparisons at cuts. In particular this lower bound on **width of a simulation** gives no exponential lower bound on $`\chi_K`$.

There is a useful control in the other direction. [Separated groups of at most seven XOR sites](junction.md) suffice for the earlier all-field lower bound, with ordinary positive products elsewhere. At fixed spacing $`d\ge5`$ the XOR fraction tends to $`7/d^2`$ and the exponent is $`\Omega(n/d)`$. Reversing one pair of lanes lets two neighboring transmissions share a position carrying the same directed product. This changes the site gadgets and does not resolve the case with every site a product.

## What can still be proved for the positive product

The [rank estimate](toggles.md) proves the lower bound $B$ in the table. Among test matrices whose blocks depend only on the products, the best ratio of full rank to maximum legal rectangle rank is $`\Theta(N)`$. This allows arbitrary finite auxiliary dimensions. A finite North-East model estimate controls all the coefficient ranks simultaneously.

The [private-support estimate](weighted.md) allows arbitrary dependence at sites each excluding any one local pair. It also bounds the loss for exceptions depending on the input. The [matrix pencil argument](pencil.md) bounds the ratio by $`O((N+1)^2)`$ for a global matrix function of all products tensored with arbitrary local matrix weights on both private bits. These are upper bounds on **witnesses** only.

The [deletion estimate](deletions.md) applies a restriction to the **identity** instead. Partition its terms into groups carrying one label each. If each group sum uses only the products plus the private bits from at most $d$ sites chosen by that group, then the number $r$ of terms satisfies

```math
2^d r\ge \tfrac12(1-2^{-32})^{-\lfloor n/4\rfloor-1}\quad(n\ge16).
```

In particular even cancellation within each label costs exponentially many terms if the aggregate at each label has $`d=o(n)`$. A single legal rank-one private threshold term can require exponentially many monomials after **every** signed averaging over each product fiber. The attempted universal projection argument therefore fails.

The next decision is to abandon the direct two-lane simulation. For a positive lower bound one needs to handle unrestricted private correlations, for example in a global rank witness outside the above families. For a cheaper decomposition it suffices to build a small monotone span program for the [upward rule tables](fork.md). Neither inequality on tests gives such a program. An independent review should first try to defeat the alternating-path step using repeated logical sites and both changing orientations, then check the fixed-coordinate domination argument on arbitrary upward tables.

## Prior work and scope

* The [earlier comparison](https://github.com/amcnamara/research-complexity/blob/e31188d28ab4d4057ea30893667b7fe9f825dc01/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signed/comparison.md) treats Index, mass and label conventions. Its [group substitution](https://github.com/amcnamara/research-complexity/blob/e31188d28ab4d4057ea30893667b7fe9f825dc01/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signed/groups.md) changes the clauses. The [regular and bare comparisons](https://github.com/amcnamara/research-complexity/blob/e31188d28ab4d4057ea30893667b7fe9f825dc01/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-pyramid/result.md) and [bare binary proof](https://github.com/amcnamara/research-complexity/blob/e31188d28ab4d4057ea30893667b7fe9f825dc01/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-bare/words.md) are my earlier work. Only the XOR benchmark and the lower bound with separated XOR sites here need that binary theorem. The direct obstruction and positive-product calculations stand separately.
* [Göös, Kamath, Robere and Sokolov, ITCS 2019, Theorem 6](https://doi.org/10.4230/LIPIcs.ITCS.2019.38) use growing Index. [De Rezende et al., Theorem A.8 in v1](https://arxiv.org/pdf/2001.02144v1#page=24) require gadget rank at least four. Here the positive table has rank one and its complement and XOR each have rank two. The [short ordinary pebbling proof around Lemma 31](https://drops.dagstuhl.de/storage/00lipics/lipics-vol200-ccc2021/LIPIcs.CCC.2021.40/LIPIcs.CCC.2021.40.pdf#page=18) motivates the complemented scan. [Lifting for Arbitrary Gadgets](https://arxiv.org/abs/2503.24351) concerns deterministic function communication, a different conclusion.
* [Pitassi and Robere, Theorems 2.2 and 7.2](https://www.cs.toronto.edu/~toni/Papers/pr-stoc18.pdf) give the span program framework and a different generation problem. [CSLib's equality lifting](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/SpanProgram/EqualityLifting.html) also treats general generation. For the [fixed graph and letter copies](https://github.com/cslib-community/cslib-frontier/blob/ecb640a3bf8e210e62b3006eada19b56d81df349/CslibFrontier/Computability/Circuit/Monotone/GenerationSpan.lean) the cited formal theorem uses at least sixteen letters. The [two-letter consequence](junction.md#two-letters-in-the-generation-function) uses the same generation construction, the earlier binary theorem and a promise on which copies remain available. A general planar circuit evaluation algorithm such as [Ramachandran and Yang](https://www.cs.utexas.edu/~vlr/papers/gpmc.pdf) does not by itself bound the size of a monotone span program on these inputs.
* [Cancrini et al., Theorem 6.15](https://arxiv.org/pdf/math/0610106#page=30) supply the North-East model comparison. The cut proof here works directly on finite subgraphs. The [regularizing decomposition, equations (2) and (3)](https://arxiv.org/pdf/1403.2645v2#page=3) is the external linear algebra used for the matrix weights.

I searched the project records and public literature under AND, XOR, pebbling, planar monotone computation, generation, span programs and the North-East model. I checked the cited proof statements and the alphabet condition in the Lean source. [Search coverage](https://github.com/amcnamara/research-complexity/blob/e31188d28ab4d4057ea30893667b7fe9f825dc01/programs/2026-12-27-search.md) includes partial subject and date ranges. The historical vectors were stale. Lexical retrieval and citation checks around the STOC paper do not establish priority. I found no applicable theorem deciding the positive count. These results have no independent verification status.

## Replay

Each linked proof identifies its own formal and computational checks. The 40 printed declarations use only subsets of `propext`, `Classical.choice` and `Quot.sound`. The complete reductions, finite variance and contour estimates, application of the pencil theorem, circuit counting and asymptotic results are hand arguments. The scripts check finite cases and do not certify extrapolation.

[The global two-letter replay](promise.py) checks every mixture of the two promises at side two. It tests domination on all 3,904 promised inputs and checks 1,593 nonempty choices of a label, row set and its full compatible column set. Every subrectangle inherits the common coordinate.

From the repository root run

```sh
set -eu
work="$PWD/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-oriented"
for test in scan ordered toggles weighted generation deletions pencil fork alternation junction promise
do
    python3 -B "$work/$test.py"
done
node graph/github_math.cjs "$work"/*.md
node --test graph/test_markdown_math.cjs
```

For Lean use the pinned sibling checkout, starting at the repository root

```sh
set -eu
work="$PWD/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-oriented"
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version

for file in Scan Ordered Levels ZeroCorner Generation Threshold Pencil Fork Alternation Junction
do
    lean -t 0 -DwarningAsError=true -j 3 --root="$work" "$work/$file.lean"
done
```
