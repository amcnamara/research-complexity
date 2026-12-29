# When must a helper preserve signed mass?

**PROOF · mass · candidate.** On the reviewed switched count chain, flags for individual violations and their prefix disjunctions give a linear first-failure partition under substitution. Charging the same definitions on inconsistent assignments preserves **exactly** the old exponential minimum. One global Boolean answer, however it is defined, still leaves exponential cost under either rule. A single helper literal *per term* is a different resource.

## Rules and input

Use the [construction and generator](https://github.com/amcnamara/research-complexity/tree/ab31d097a0f201e4a3538f630ba4c8fdc12df86e/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-sparse-cost) at `ab31d097a0f201e4a3538f630ba4c8fdc12df86e`, including `cost.py:gates` and `slice.py:ports`. The [independent review](https://github.com/amcnamara/research-complexity/blob/5bad9b799fbfa3db64b75300a2e76ddd89aaa3cb/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seventeen/review.md) at `5bad9b799fbfa3db64b75300a2e76ddd89aaa3cb` gives the following input to this argument. For $`n\ge 2^{24}`$, set $`D=\lfloor n/(64\cdot4097)\rfloor`$, $`q=\lfloor D/8\rfloor`$. The original minimum real mass $`L_0`$ satisfies

```math
2^{q/2}\le L_0\le O(n\log n\,2^n).
```

All lifted wire and activity bits are original inputs $x$. No assignment is excluded. The original formula has $`\Theta(n^2\log n)`$ variables and clauses, width at most eight and indexed length $`B=\Theta(n^2\log^2 n)`$. The exponent is $`\Theta(\sqrt B/\log B)`$.

A proof supplies a fixed acyclic list of fresh Boolean gates $`y_j=g_j(x,y_{\lt j})`$. Allow arbitrary tables on at most eight named inputs including constants and earlier outputs. Count gates, their tables and input incidences once, and count every proof occurrence separately. Depth counts gates on a longest path. No randomness or adaptivity. A **cube** fixes any subset of the available bits in either polarity. Conflicts give zero. A term fixes all the bits of an original forbidden pattern (one clause violation), refined by any cube on $`x,y`$. There is no degree, precision, support or reuse restriction in the lower bounds. The two rules are as follows.

* **Substitution.** Only original sources are allowed. Require the sum to equal one on every $`(x,g(x))`$, evaluating the whole list of gates in order.
* **Charged equations.** Also allow a full wrong row of a gate table, fixing its inputs and its incorrect output, again with any literal refinement. Require one on the whole $`(x,y)`$ cube. Equivalently take the CNF forbidding these rows together with the original clauses. A signed residual $`y_j-g_j`$ times a cube can be expanded into at most $`2^8`$ such terms. A wrong row is itself a sign times that residual refined by its input row. All exact equalities of costs below use the wrong-row convention.

Use a single finite sum with real coefficients. Collect identical cubes, retaining any valid source, and charge the sum of absolute coefficients. Upper lists use signed units and bound cost even before collection. This is the pointwise weakening convention of [Braulov, Filmus and Smal, v1, Definition 2.1](https://arxiv.org/pdf/2612.37676v1#page=5) with the specified changes of domain, variables and price. In particular, the lower bounds price arbitrary real mass. The signed-unit upper lists under the charged rule are Signed Hitting on the augmented CNF.

## Three elimination tests

Write $A$ for the mass of terms labelled by an original source. Consistent evaluation kills every charged error, also when its refinement sees unrelated gates. Thus all three tests apply to both rules where indicated.

**Cost on restriction.** In the charged rule, if a fixed assignment to the helper bits sends every wrong row to zero or a refinement of an old violation, the minimum equals $`L_0`$. Apply that assignment to the entire proof and retain an old source for each surviving cube. This cannot increase mass. Conversely ignore the helpers. The same argument works for integer minima.

**Cost under substitution.** For each original term $t$, let $`J_t`$ be the indicator of all its helper tests after evaluation. If $`J_t`$ has any signed expansion by ordinary input cubes of mass $`b_t`$, then

```math
L_0\le\sum_t |c_t|b_t. \qquad (1)
```

Indeed multiply each expansion by the original part of its term. Intersections are cubes or empty and the violated clause remains. Separate expansion budgets multiply even with overlapping inputs. Alternatively charge $`2^{s_t}`$ by tabulating just the union of $`s_t`$ original bits needed by these tests, omitting bits already fixed. For fan-in $`a\ge2`$, depth $d$ and at most $w$ helper literals on each original term, $`s_t\le wa^d`$. Thus polynomial mass requires $`wa^d\ge q/2-O(\log n)`$. At bounded positive $w$ and fixed $a$ this forces logarithmic depth. No bound on ordinary refinements or on helper tests in charged errors is used.

**Cost of seeing only a few names.** Suppose $r$ distinct helper bits occur anywhere among the original terms, even if arbitrarily many other gates define them. For each hardwiring $`u\in\{0,1\}^r`$ let $`F_u(x)`$ be their sum after that restriction, with remaining mass $`A_u\le A`$. Drop the charged terms first. For each $x$ at least one $`F_u(x)=1`$, by consistent evaluation. Hence

```math
1=1-\prod_u(1-F_u(x)),\qquad
1+L_0\le\prod_u(1+A_u)\le(1+A)^{2^r}. \qquad (2)
```

After removing the constant, each product contains an original source. Expand and use the triangle inequality. No factor needs to be Boolean or nonnegative. For one arbitrary shared bit, $`A\ge\sqrt{1+L_0}-1`$. For polynomial mass, $`r\ge\log_2 n-\log_2\log_2 n-O(1)`$. This counts *exposed* bits across the whole list, independently of gate size, helper polarity and term width.

## The same definitions under both rules

The first link starts with $`2n+1`$ ones padded by zeros. Let $`M=2^{\lceil\log_2(8n)\rceil}`$, $`m=\log_2 M`$. There are $`512(2m-1)`$ rows of $`M/2`$ two-input, two-output switches. Every switch preserves the count if valid. Final comparisons require two copies of each of $`2n`$ new activities, then zeros. Each nonconstant port value is the XOR of its two private input bits. Thus some first-link violation must occur. Enumerate its $`T=\Theta(n\log n)`$ lifted forbidden patterns as indicators $`V_1,\ldots,V_T`$.

Define $`v_i=V_i(x)`$ by one table each, $`p_0=0`$, $`p_i=p_{i-1}\lor v_i`$. The original terms

```math
\sum_{i=1}^{T} V_i(x)(1-p_{i-1}) \qquad (3)
```

give exactly one on consistent evaluations. Use at most $2T$ gates, $T$ unit terms, width at most nine, at most $T-1$ helper occurrences in the proof and $`O(T\log n)`$ indexed bits. Each gate output has at most two uses counting definitions and this proof. Prefix depth here is linear. For the charged rule set **all** helpers to zero. OR gates become correct and every surviving error for $`v_i`$ is exactly $`V_i`$ before refinement. The restriction test proves equality with $`L_0`$ even after any extra network of zero-preserving gates on these flags. In particular (3) itself overcounts whenever two violations occur, e.g. set the outputs of two full switches in the same interior row to zeros with their inputs all ones. Pulling (3) back term by term must cost at least $`L_0/T`$ for some single term by (1), even allowing cancellations within each expansion.

There is also an economical upper bound for the **total exposed names** in substitution. A balanced binary tree over the flags keeps a nonempty bit and the within-subtree index of the first set bit (arbitrary on empty). Pad to a power of two with zeros. Choose the left index if the left child is nonempty and otherwise the right, prepending the chosen side. With $`O(j)`$ constant gates per node at height $j$, there are $`O(T)`$ gates in all, depth $`O(\log T)`$. Use $T$ terms $`V_i`$ refined by the corresponding full root index. This costs $`O(T\log T)`$ literal occurrences and $`O(T\log^2 n)`$ bits. It exposes just $`\lceil\log_2 T\rceil`$ names, matching (2) in order. This substitution argument alone supplies no charged proof.

## A lower bound even with unlimited definitions

For either rule the mass on original sources alone is at least

```math
64\cdot510(2m-1)M/2=\Omega(n\log n). \qquad (4)
```

Fix any first-link switch in copies 2 through 511 of the network. For each local pattern dropping one unit (four raw patterns, sixteen preimages each) there exists a full assignment violating just this clause.

Choose the two prescribed input bits at that switch within a row of weight $`2n+1`$. Complete every other switch in its row by passing its inputs through. The result has weight $`2n`$. Set the intervening switches before and after this row to pass through their fixed port permutations. There is a complete network on each side. Use permutation routing there to reach the prescribed row input and route the row output onto any doubled target with $n$ active bits. All later layers can have $n$ active bits too, since their main links balance $`n+n=2n`$ and the terminal link balances $n$. The review proves the needed routing property. Lift to the prescribed four pairs and choose any preimages elsewhere.

Extend this assignment consistently. Only terms bearing that one original source can contribute, so each such source needs absolute mass at least one. These disjoint source budgets add. In particular the substitution upper bound has optimal order. This argument is specific to terms carrying a single violated clause. A term certified only by membership in a union of failures need not have this property. Nothing here requires any representation of a forced endpoint colour.

## Formal coverage

[Hardwiring.lean](Hardwiring.lean) verifies the mass bound with the uniform budget in (2). Its inductive ledger uses zero, terms with an absolute coefficient bound, and addition. Induction gives a finite list of at most the stated mass. The code proves multiplication under closure of the indicator family and folds the hardwirings with $`f+g-fg`$. The application supplies the empty cube, closure by intersection, the $`2^r`$ hardwirings and consistent coverage. The CNF, other inequalities and asymptotics are hand arguments. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for both printed theorems. Replay from the repository root with the sibling math checkout.

```sh
set -eo pipefail
root="$PWD"
work="$root/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-extensions"
export PATH="$HOME/.elan/bin:$PATH"
cd "$root/../math"
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/Hardwiring.lean"
```
