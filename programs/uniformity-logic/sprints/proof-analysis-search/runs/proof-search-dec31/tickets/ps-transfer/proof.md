# Counting final lists on the unit-clause family

**Decision.** The bound holds at each fixed size with a global limit on distinct final lists. A separate limit for each input fails already on one variable. The inequality is necessary for universal success and does not guarantee it.

## Where the quantifier goes

Fix an integer $n\ge 1$, real $h,b\ge 0$ and an integer $0\le r\le n$. Write $`X=\{0,1\}^n`$ for all sign choices of one unit clause on each of the same $n$ named variables. A list entry $`p\in\{0,1,*\}^n`$ agrees with $x$ when $`p_i=x_i`$ at every specified position. Let $C(p)$ be the set of agreeing words and $u(p)$ the number of stars.

Test the weaker reading first. At $`n=1`$ take $`h=b=r=0`$. The two rows $`0\mapsto[0]`$ and $`1\mapsto[1]`$ each use one list of length one and both succeed. The proposed inequality would say $0\ge 1$. The rows together use **two** distinct lists.

Now fix the whole table of final lists $L(x)$, in the same variable names. Its range $`\mathcal R=\{L(x):x\in X\}`$ counts equal lists once. Order and repetition may distinguish lists. Length counts every occurrence. Set $`A=\lfloor 2^h\rfloor`$ and $`B=\lfloor n^b\rfloor`$. The hypotheses are

```math
\begin{aligned}
|\mathcal R| &\le A,\\[0pt]
\forall \ell\in\mathcal R\quad &|\ell|\le B \quad\text{and}\quad \forall p\in\ell,\ u(p)\le r,\\[0pt]
\forall x\in X\quad &\exists p\in L(x),\ x\in C(p).
\end{aligned}
```

Equivalently, one collection of at most $A$ allowed lists must contain every $L(x)$. The successful entry can vary with $x$. The same count applies if only a cover by that common collection is assumed. Such a cover alone does not certify the assigned rows. Swapping the two lists in the one-variable example preserves the cover and makes both rows fail.

## Count distinct entries

Let $D$ be the set of distinct entries across $`\mathcal R`$. Each specified coordinate permits one sign and each star permits two, independently. Thus $`|C(p)|=2^{u(p)}`$. Every sign choice belongs to the union, so

```math
\begin{aligned}
2^n &= \left|\bigcup_{p\in D} C(p)\right| \le \sum_{p\in D} 2^{u(p)} \le |D|\,2^r\\[0pt]
 &\le \left(\sum_{\ell\in\mathcal R}|\ell|\right)2^r \le |\mathcal R| B\,2^r \le AB\,2^r \le 2^h n^b 2^r .
\end{aligned}
```

Dividing the integer bound by $`2^r`$ gives the first test below. Taking base-two logarithms of the real bound gives the second.

```math
2^{n-r}\le \lfloor 2^h\rfloor\lfloor n^b\rfloor,\qquad n\le h+b\log_2 n+r .
```

The proof uses only upper bounds. **If success holds at equality in the logarithmic bound**, every comparison above must be tight. Both real caps must be integers, the range and every list must be full, every entry must have exactly $r$ stars, and the agreement sets of all occurrences must be pairwise disjoint. A repeated entry anywhere wastes a position since its agreement set is nonempty.

## Boundary checks

* At $`r=0`$, each distinct entry accounts for one word. At $`r=n`$, a single all-star entry agrees with every word. At $`n=1`$, the length cap is one for every $b$. An empty list cannot succeed on its row.
* Take $`n=2`$, $`r=1`$, $`h=0`$ and $`b=1`$. The common list $`[0*,1*]`$ covers four words. The list $`[0*,*0]`$ covers three because the two sets share $00$. The list $`[0*,0*]`$ covers two. Identical numerical caps allow all three outcomes.
* At $`n=2`$, $`r=1`$ and $`h=b=1/2`$, the logarithmic inequality is tight, yet both real caps are $`\sqrt{2}`$. Their floors give $`AB=1\lt 2^{n-r}=2`$. Even the largest permitted union has size at most two.

## Verification

[UnitClauseCount.lean](UnitClauseCount.lean) represents the named positions by `Fin n` and uses `none` for an unset position. It proves the face size, the implication from assigned success to a common cover, the weighted count, the integer bound and the real logarithmic bound. The real exponents need no sign restriction in the formal proof since the two bases are positive. The stated nonnegative regime follows directly.

`local_range_only`, `endpoints`, `overlap_counts` and `rounding` check the finite controls exactly. The equality conditions and the swapped rows are hand deductions. This is an author verification of the count. Independent review is separate.

Replay from the repository root with the pinned Lean 4.19.0 and a prebuilt mathlib v4.19.0 (commit `c44e0c8ee63ca166450922a373c7409c5d26b00b`). The command assumes a sibling mathlib workspace named `math`.

```sh
cd lean
export LEAN_PATH="$(printf '%s:' ../../math/.lake/packages/*/.lake/build/lib/lean)"
lean -DwarningAsError=true ../programs/uniformity-logic/sprints/proof-analysis-search/runs/proof-search-dec31/tickets/ps-transfer/UnitClauseCount.lean
```

All nine `#print axioms` reports list only `propext`, `Classical.choice` and `Quot.sound`.

## Scope and attribution

The [sprint statement](../../../../SPRINT.md#statement-for-check) and [section C of the original note](../../../../TRANSFER.md#c-what-a-fixed-proof-template-cannot-supply-alone) at `bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699` already state the logarithmic bound. This audit supplies the quantifier test, integer refinement and equality checks by direct counting. It makes no literature priority claim.

A common template counts as one list only if the **final** list is common. Variation with the source, including changes of variable names, must be counted in the final range. To exclude universal success by the integer test one still needs a justified global range cap and $`AB\lt 2^{n-r}`$. No such premise for a particular proof system follows here. This control leaves the program's clock obligation open.
