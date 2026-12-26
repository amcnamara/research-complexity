# What a signed lower bound measures

**Candidate decision for [reuse](../../../../../../OBLIGATIONS.md).** Reject the general implication from polynomial size after one deletion to a polynomial signed sum of literal certificates. [The exact costs](exact.md) and [the uniform error tradeoff](error.md) allow every wiring of one common helper DAG. The latter even exhibits an adjacent polynomial versus superpolynomial gap for signed proofs with two exposed bits while both decision costs on the same $N$ inputs are $`N-1`$. The true inputs, false inputs and raw length are identical at the two budgets.

The exposure cap is a **proof restriction**. The permitted number of NOTs bounds how often the exposed word can change along an increasing chain. A circuit has no obligation to expose only two signals in an attempted translation. The constructions charge every auxiliary gate, including the complemented signal, once. The smaller-budget lower bound permits arbitrary gate count. If desired, all helpers can occur in the output cone by ANDing the decision with each helper OR one, paying two binary gates per bit. The minimum decision size in the comparison concerns the bit alone.

## Two stronger tests

**1. Cancellation on false inputs.** The individual raw witnesses in the lower bounds can be dropped. Allow all raw literal cubes, including the empty one, and require just

```math
|F_{h(x)}(x)-1|\le\epsilon\quad(f(x)=1),\qquad
|F_y(x)|\le\eta\quad(f(x)=0,\ \text{every word }y),\qquad
\epsilon+\eta\lt1 .
```

The parameters are fixed and nonnegative. At zero error use both equal to zero. On true inputs even unbounded values at incorrect words remain legal. The terms may cancel on false inputs, as in $`uv=u-u(1-v)`$. In this variant charge after merging as functions of **independent** raw and visible bits. A change of representatives on the graph must preserve the extra false-input constraints. Arbitrarily merging first on the graph could change them.

Put $`\delta=1-\epsilon-\eta`$. Restrict to the $d$ pairs. Choose a base with a random missing bit independently in each pair. For every $i$, activate pair $i$ by filling that bit. The helper word on this new input may depend on $i$ and the entire base. Freeze this word at **both** inputs. The resulting sum changes by at least $`\delta`$, so some raw column distinguishes them, and distinguishing columns have absolute mass at least $`\delta`$. Ignore code tests in both necessary conditions.

For a cube touching $`w\ge1`$ pairs, only those $w$ changes can matter. The other $`w-1`$ pairs it tests must already pass at the base, independently with probability at most half each. Thus its expected number of distinguished activations is at most $`w2^{1-w}\le1`$. A constant distinguishes none. Sum over columns to recover $`T\ge d`$ and $`M\ge\delta d`$. This replaces the private-input estimate even though a column may now hit many private inputs.

In [the exact proof](exact.md#exact-lower-bounds) only the whole frozen sum needs to vanish at the all-missing input. In [the tree test](error.md#the-tree-test) use the new $`\delta`$ throughout. On dropping width above $`D_i`$ the frozen evaluation at zero changes by at most $`\delta/4`$, just as at the nonzero words. All integer magnitudes stay below two and $`p(1)-p(0)\ge\delta/2`$, contradicting the same derivative bound. This proves the same orders in both models. The original upper constructions already meet the stronger zero condition at false inputs. The general exact helper count lower bound still uses the product of residuals, which yields the decision exactly on the raw cube even when individual expanded terms have no witnesses.

If $`\epsilon+\eta\ge1`$, a constant can meet both tolerances. If false inputs are also tested only at their actual words, exposing the decision itself as one positive helper suffices for the pair example. This is the first failure when dropping the condition on all false words.

**2. More gates in each term.** Additionally allow a column to test simultaneous outputs of a local Boolean DAG on $`x,y`$. Its requested gates and their ancestors use at most $p$ distinct binary gates, in addition to the computation of the common $y$. Unary negations in these local tests can even be granted for free. Use the independent-word false-input condition above, or retain an explicit raw witness. Apply the [shared-gate expansion, equation (5)](https://github.com/amcnamara/research-complexity/blob/7b27e624edb64455af28eb99bcdfb189abcd9ac7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share/barrier.md#how-much-can-one-term-save) **before** evaluating the common helper. Process requirements backwards, merging occurrences of a wire after all its consumers. NOT flips a requirement. An AND forced false branches on the first failed child, and an OR forced true on the first true one. In the other two cases both children are fixed. This gives at most $`2^p`$ disjoint literal cubes on the independent variables. Copy the coefficient once per cube. Repeating a physical gate within a term incurs its factor at most once. Expansion preserves all evaluations, even at wrong words.

Hence either cost after expansion is at most $`2^p`$ times the respective original one. In particular both [adjacent examples](error.md#a-polynomial-source-and-a-superpolynomial-target-in-the-proof-model) still work for $`p=O(\log N)`$, even when the extra local computations differ by term. The log loss is additive. In the two-bit example one can allow $`p=o((\log N)^{7/6})`$. This is a cap on each extra cone. The common helpers can still use arbitrarily many gates for the lower bound. The construction of cheap lists does not require those local gates. If counting a global DAG as well, shared gates there are paid once globally.

## What remains transferable

A weaker universal circuit implication is available. For a circuit with $s$ binary gates, apply the same disjoint expansion to the requirement that its output be one, through every ancestor. This gives an exact sound raw list with $`T,M\le2^s`$, separating repeated gate uses from literal occurrences. The [more selective sign count](https://github.com/amcnamara/research-complexity/blob/7b27e624edb64455af28eb99bcdfb189abcd9ac7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share/projection.md#what-does-transfer-to-physical-gates) also prices individual gate types in its model. For the raw signed costs a logarithmic inference has the right order already on the $`2d-1`$ gate positive formula. Merely having an adjacent gap in the list costs cannot provide the missing polynomial extraction. A proposed stronger transfer needs a separately proved restriction on what all cheap decision DAGs can hide, or a different proof measure with a polynomial construction and an obstruction in that same model.

**Suggested independent test.** Freeze the two-helper statement at error $`1/3`$, including the extension allowing arbitrary signs on false inputs with $`\eta=0`$. Try a non-symmetric helper with many different activation thresholds on incomparable inputs. Check whether the tree controls every node before choosing the path, and whether the same code is forced on all nonempty unions of children. For the upper bound check the mass in the last bin before converting it to simultaneous support. The upper and lower proofs do not assert an optimal tradeoff at every positive NOT budget.

## Antecedents and scope

* The [selector](https://github.com/amcnamara/research-complexity/blob/3767d3bd71a56ef941ee8c1496e8b82d7b61fbb5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/selector.md) and [winnerless review](https://github.com/amcnamara/research-complexity/blob/6cc19c7b636334ebc47c44d2caac9c798dd56303/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-approx/review.md) were assigned controls. The [earlier paid-output model](https://github.com/amcnamara/research-complexity/blob/20926929dff9a393ce9ec9da667c78fc191627a7/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-outputs/checks.md) tests one comparison per unordered pair. Its arbitrary-one-bit question at error $`1/3`$ stays open. The comparisons on the larger independent-arc cube use points outside that domain. The new lower bounds need no tournament law.
* I predicted the raw failure before testing, then found the identical tournament lift and pair restriction in [lower-dec26/lb-share](https://github.com/amcnamara/research-complexity/blob/7b27e624edb64455af28eb99bcdfb189abcd9ac7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share/projection.md) during the signed-subcube search. Count that test and the unassisted exact result once. Its per-term gate charge and this ticket's bound on the number of common exposed values allow different operations. The second test above composes the two.
* Compare [Potechin and Zhang, ICALP 2024, Appendix C](https://doi.org/10.4230/LIPIcs.ICALP.2024.117) for the ordering principle and [Göös et al., v3, §4.1](https://arxiv.org/pdf/2205.02168v3#page=13) for approximate real identities. Here the object is the one-set of a total decision bit. No resolution or simulation of a general propositional proof system follows.
* [Chattopadhyay, Dahiya and Lovett, v1, Theorem 1.8](https://arxiv.org/pdf/2507.13963v1#page=4) compare generalized sparsity and weight without helper inputs. See also [Restriction Trees for Sparsity and Applications, STOC 2026](https://doi.org/10.1145/3798129.3800895). [Liu, v1, Theorem 2.5 and Lemmas 3.1–3.2](https://arxiv.org/pdf/2608.06256v1#page=7) give an exponential restriction potential for a raw subcube and transfer from degree. These are close precedents for weighting by live width. Here the per-variable weight changes with depth, one injection must serve a whole tree, and the helper can still read every raw input after restriction. A rank drop, combined with [classical polynomial symmetrization and Markov's inequality](https://web.vu.lt/mif/s.jukna/boolean/Nisan-Szegedy.pdf#page=8), yields the helper-dependent cost. The approximation proof is independent of those recent theorems. The bin construction uses the elementary Chebyshev recurrence.
* [Cslib's adjacent transfer](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.html) uses an attached function that need not be increasing. [Kardeş, v1, `5–6](https://arxiv.org/pdf/2612.00464v1#page=11) addresses decision circuits, fixed savings and a separate class threshold. No conclusion about those budgets is inferred from the signed proof comparison.
* Checked program and historical indexes, available semantic vectors, primary statements, the academic graph and pinned Lean library on 26 December 2026. Queries covered signed subcube representations, generalized sparsity, approximate rank of disjointness, restriction trees and ordering identities. Citation and reference probes included arXiv 2205.03577, 2205.02168, 2507.13963 and 2608.06256 and the ICALP, FOCS and STOC identifiers. S2AG CS is dated 10 November 2026, arXiv updates through 25 December and Crossref-to-arXiv through July. Some vectors and the historical index were stale. The ICALP DOI had no S2AG match. Preprint and venue editions need not agree. No independent audit or priority claim.

## Verification

* [Tail.lean](Tail.lean) proves low coefficient vanishing, the high coefficient sum and both local exact prices from the frozen evaluations, individual degree and expansion bounds. [Descent.lean](Descent.lean) proves transcript rank ordering, the numerical contradiction, child selection and descent. It takes the sandwich property for unions and the analytic inequalities in the flat case as inputs. The weaker gap in the cancellation extension is handled by hand. The rank construction on circuit syntax, random embedding, expansion and truncation estimates, symmetrization, interval inequality, asymptotics, constructions and padding remain hand arguments. All seven axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. No end-to-end Lean result.
* [Exact tests](pairs.py) cover the tournament lift, weighted samples and binary/unary helper codes. [Uniform tests](uniform.py) checked 4,590 node expectation bounds, 7,380 arbitrary raw columns at common false inputs, 3,003 rational count evaluations, a merged 700-column four-bin example on 1,024 patterns, and 564,480 two-output one-NOT tables on three bits. The rational tests check the expanded polynomial before sampling. The existence of a fixed sparse sample is a hand argument. The finite enumeration establishes no asymptotic lower bound.

Run from the repository root with the built sibling checkout.

```sh
set -e
ev="$PWD/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-signed"
python3 -B "$ev/pairs.py"
python3 -B "$ev/uniform.py"
node graph/github_math.cjs "$ev/"*.md
node --test graph/test_markdown_math.cjs
(
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  for file in Descent Tail
  do
    lean -t0 -DwarningAsError=true -j 2 --root="$ev" "$ev/$file.lean"
  done
)
```
