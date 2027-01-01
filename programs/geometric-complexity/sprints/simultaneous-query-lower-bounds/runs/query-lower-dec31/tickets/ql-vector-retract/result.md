# Common random retractions on dependent families

**VECTOR · [slack](../../../../../../OBLIGATIONS.md) · author results, unrestricted decision open.** On $u$ uniform signs write $`\mathcal H=\{x\mapsto W^\top x\}`$ for all $`u^2`$ dimensions of linear functions with $u$ real outputs. Let $`\mathcal H\subseteq V`$, $`\dim V\le u^3`$ and $`F\subset V`$ finite. Use $`p(f)=\Pr[f(x)\ne0]`$ on whole vectors. Write $`B(V,F)`$ for the least factor in [the proposed test](../ql-vector/layers.md) with **one distribution** of linear maps $`P:V\to\mathcal H`$ fixing $`\mathcal H`$ pointwise,

```math
                    \Pr[P f\ne0]\le B(V,F)p(f)\qquad(f\in F).
```

Equivalently for every nonnegative weighting, compare the minimum weight removed until the remaining span meets $`\mathcal H`$ trivially to the weighted mean activity. Randomness here is only in the proof of a support bound. The underlying measurement problem retains a single fixed dictionary, one list per request, exact real coefficients independent of the unknown matrix, and worst-case cost on the full grid.

## Decisions

| Question | Evidence |
| --- | --- |
| Can counterexamples require unlimited family size? | [Constant rescaling](prefixes.md) shows that the unrestricted and cubic-size square-root assertions are equivalent. A violation at arbitrarily large factors survives on generating sets of size at most $`(Lu)^3`$ for an absolute integer $L$ at size $`Lu`$. |
| Can dependence change the scale inside a single space? | [Mixed arities](schedule.md) give $`B(V,F)=\Omega(u^\beta)`$ with $`\beta\gt0.37`$ on a generating set of at most $`u^3`$ functions, while **every independent list** in that same space admits $`O(\log u)`$. The whole space admits $`o(\sqrt u)`$. |
| Does a small nonlinear dimension suffice? | [Conditional reconstruction](entropy.md) gives $`O(1+\sqrt{r\log(2u)})`$ for all finite families when $`r=\dim V-u^2`$. This reaches the requested scale for $`r=O(u/\log u)`$. |
| Can separately good refinements work together? | [Compatibility](glue.md) prices the union of lists with local guarantees $C$ on all finite tests at $`O((1+k)C)`$, where $k$ counts independent relations between the nonlinear parts. A single shared core can be charged once per group. |
| Can the local projection argument force a larger loss? | [The full table count](schedule.md) limits propagation by universal sparse-row estimates to $`O(N^{1/6})`$ for $N$ entries, fixed alphabet and arbitrary arities. [The sign test](anchors.md) proves a corresponding fixed-arity obstruction even with true retractions and only incoming marginal ranks. |

For independent lists the weighted test integrates intersection ranks over thresholds, as explained in [the first note](retention.md). The polynomial separation rules out transferring the same order to dependent lists in general. A generating set whose common factor is large need not have low activity relative to its surviving rank. Thus none of these constructions gives a faster scheme for the full grid. A universal $`O(\sqrt u)`$ bound would price a generating list by $`u^2\le B(V,F)\sum_f p(f)`$ and give the milestone via [the sign transfer](../../../../TRANSFER.md). No such conclusion follows from the restricted upper bounds.

## Why recording active positions can still be expensive

Here is a failure test for applying the entropy estimate directly, even after trying to separate the supplied family into groups with few relations. It also has a low-cost retraction by an independent calculation.

Let $`u=4^s`$ for an integer $`s\ge4`$, and take

```math
     d=s+\lfloor\log_2 s\rfloor-1,\quad q=2^d,\quad
     n=\lfloor u/d\rfloor,\quad N=nq.
```

Use $n$ disjoint blocks of $d$ signs. The $N$ individual functions are indicators of one of the $q$ words in one block, times the first output unit vector. Take all of them **and all pairwise sums of different indicators** as $F$. Here $`s\sqrt u/4\le q\le s\sqrt u/2`$ and $`N\le u^{3/2}/2`$. The indicators are distinct and so are their pair sums. Indeed a relation between linear combinations from different blocks requires each block contribution to be constant, impossible for a nonzero difference involving at most four indicators in a block. Thus $`|F|=N(N+1)/2\le u^3`$. Every activity is at most $`2/q=o(1/\sqrt u)`$. Take $`V=\mathcal H+\mathop{\mathrm{span}}\nolimits F`$, with dimension at most $`u^2+N`$.

The individual indicators alone cost $n$ in activity and span at least $`nd`$ linear functions, so $`B(V,F)\ge d`$. A partition by positions within a block gives $`B(V,F)\le d+1`$ even on the entire space by [joint first differences](../ql-vector/layers.md). Any leftover signs can join one layer because they enter only linearly.

### Every large basis from the list leaks almost all input bits

In each block omit the all-positive word and its $d$ single flips. The $`t=N-n(d+1)`$ remaining indicators are independent modulo $`\mathcal H`$. Indeed a linear combination in $`\mathcal H`$ must be affine separately on each block and each block contribution vanishes at an affine basis. Thus $`t\le r\le N`$.

Take any $l$ members of $F$ independent modulo $`\mathcal H`$. Their coefficient rows on the $N$ indicators have rank $l$. Observe the activity pattern $T$ of these members. We can recover all $`nd`$ input bits on the blocks given $T$ together with

* one extra bit per active position, distinguishing value one from two,
* the values of the $`N-l`$ indicators outside any fixed set of $l$ independent coefficient columns.

Indeed this determines the full vector of member values, so the remaining indicator values follow by linear independence. Each individual indicator is Bernoulli with mean $`1/q`$. The binary entropy bound gives

```math
   H(T)\ge nd-2n-(N-l)h_2(1/q),\qquad
                    h_2(1/q)\le(d+2)/q .
```

Whenever $`l\ge N-O(u)`$, this is $`(1-o(1))u`$. In particular it applies to **any** basis selected from the whole list modulo $`\mathcal H`$. The initial entropy in [conditional reconstruction](entropy.md) includes this pattern before any refinement.

### Small relation count leaves a large group

Assign the members to local lists spanning their local spaces together with $`\mathcal H`$. Let $`r_i`$ be their dimensions modulo $`\mathcal H`$, $`r_*=\max_i r_i`$ and $`k=\sum_i r_i-r`$. Consider only the $t$ independent classes above and their pairwise sums. A local space contains at most $`r_i(r_i+1)/2`$ such elements. Intersect it modulo $`\mathcal H`$ with the span of these $t$ classes and project injectively onto at most $`r_i`$ of their coordinate positions. A counted class still has either one or two ones and stays distinct and nonzero.

Consequently

```math
          t(t+1)\le \sum_i r_i(r_i+1)\le (r_*+1)(N+k).
```

For $`k=O(\sqrt u)`$ this implies $`r_*\ge N-O(u)`$. Thus some group still has the large entropy for all its bases from its assigned members. For a sole shared core of dimension $`O(\sqrt u)`$ modulo $`\mathcal H`$, directness outside that core also forces a large group. Every individual indicator with nonzero class outside the core must belong to the same summand there, since a pair sum across two different summands cannot belong to the union. The assigned individual indicators in that group span at least $`t-O(\sqrt u)`$ dimensions modulo $`\mathcal H`$.

This example limits a direct combination of the two estimates on the supplied lists. It does not require that an inclusion-minimal witness for a large factor preserve the pair sums, nor rule out other ways to use the row structure. The affine layers are one such way.

## Handback

The bounds proved here range from polynomial loss with exponent above $`0.37`$ and the elementary universal bound $u$ from interpolation on a uniform sign basis. Both sides of the square-root question remain possible. After the reductions a counterexample would survive on cubic lists. On passing to a minimal subset with unchanged optimum $B$, every member has activity at most $`1/B`$, by the deletion argument in [the entropy estimate](entropy.md). When $`B/\sqrt u`$ is unbounded the relevant subsequence must have growing $`r\log(2u)/u`$. Small activity alone cannot control the cost of recording active positions.

A distinct test worth pursuing is to use **only patterns forced by optimal deletion** in the entropy argument. For any optimal positive weighting on a minimal witness, every retraction of minimum hit weight kills a family spanning the full list modulo $`\mathcal H`$. Otherwise it could kill another positive-weight member by extending the retained span independently modulo $`\mathcal H`$. The remaining question is whether choosing the zero equations with this additional optimality information can cut the expected missing dimension to $`O(\sqrt u)`$. The block test above challenges a proof that uses only the sizes and activities of the supplied lists.

**Coverage.** These are author proofs. The notes linked in the table describe the exact claims and scope, with [the underlying propagation lemma](retention.md) and [the elementary sampling fallback](sampling.md) separate. The supporting Lean files check individual steps under the premises specified in the notes. The literature comparisons, including the two external convex results for the size equivalence and the direct sum test for compatibility, are separate from the verification claims. Priority and independent verification remain open.

[blocks.py](blocks.py) checks the recovery information for all 4,572 independent choices of three entries on two two-sign blocks, with 16 words per choice. It checks the growth inequalities through $`s=100`$ using integer comparisons. The asymptotic claims are hand proofs. To replay all ticket tests use

```sh
D=programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-vector-retract
for f in "$D"/*.py; do python3 -B "$f" || exit 1; done
node graph/github_math.cjs "$D"/*.md
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 for f in "../$D"/*.lean; do "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$f" || exit 1; done)
node --test graph/test_markdown_math.cjs
```
