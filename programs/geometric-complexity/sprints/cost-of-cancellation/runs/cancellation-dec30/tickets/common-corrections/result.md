# Counting-order common correction rank with genuine selector overlap

**Signed · author candidate.** On one tractable support with all true primary winners, all pair coordinates and selector overlap, the minimum joint correction rank is **asymptotic to $`b^3`$ in one supplied graph and $`\Theta(D\log D)`$ in another**. These statements hold on every constant positive fraction of the length arrays, optimizing over sections, open patches and compatible continuations. The second graph can use one execution per word per array. The support is unchanged. Neither graph establishes counting-order **total** cost.

The common cap $`r=o(D\log D)`$ therefore needs a further premise or a new redesign argument. The example does not refute a theorem that assumes *total* counting cost. Such a theorem, together with [the parent joint count](../all-continuations/joint.md#2-joint-rank-on-the-secondary-prices) at `74b00d2e09151ff17d210fca5b82b5fa0239bcb2`, would rule out that budget. The first missing implication is a resource restriction on sharing or a way to reduce the joint space at comparable cost. There is no unconditional gain beyond counting here.

## What is measured

Use $b$ selectors, $b$ labels on each side and $`D=3b(3b+1)/2`$ prices. Fix one primary partial matching and its weights. The [two-sided second exposure](../incident-pairs/nested.md#second-prices-on-both-sides) at `f31a422817bb69cd07500c71efc079ea02c1b908` has $`p=\lfloor b/\log b\rfloor`$ prefixes per side, $`q=b-p`$ targets and $`N=(2-o(1))b^2`$ variable lengths. Take any fraction $`\eta\gt0`$ bounded below independently of $b$. Include through-minus-before columns and both dummy four-word lists. Concatenate all these columns of actual backward coefficients minus **one** linear section on the gradient columns, then restrict to the tied physical labels at the primary. Write $r$ for the rank. The budget counts binary maxima with unrestricted affine signs, fan-out, depth and all ties. The results use exact all-real supports. For uniform bounded absolute error on all scales take the homogeneous recession graph first.

The [control face](private.md#the-face-in-all-coordinates) fixes one selector in each branch and takes a complete McCormick body on a free side, with the other side fixed as required by the primary price. All original words belong to the global body. Every primary slack is correct. The whole primary face obeys overlap, the individual pair inequalities and the true projection off the within-side pairs. It permits fractional triangles. The construction serves **one** primary price. For the shared upper bounds use one base prefix order per side with a matched prefix moved to the front. All lengths remain independent, and the order among equal-length targets is arbitrary. We have no such upper bound for unrelated prefix permutations across selectors.

## What changes the rank

| Test | Finding and scope |
|---|---|
| [Separate selector blocks](private.md) | The unpriced target pairs record earlier targets. Even ties decided using the other lengths leave rank $`(1-o(1))b^3`$ in every such architecture. The parent all-execution blocks attain the leading order at $`O(b^7)`$ total cost. |
| [Shared queries](routing.md) and [strict branch selection](shared.md) | The same graph with an additional $`O(D\log D+b^3)`$ gates has minimum $`\Theta(D\log D)`$. A common list of $`O(D\log D)`$ gates carries the chosen differences. Private prefix contributions cancel on each comparison, including where both free branches meet. Every compatible choice satisfies the lower bound. Removing these branches restores the cubic rank. |
| [Dense redundant comparisons](tags.md) | In the other direction $`2Nd`$ extra comparisons can force at least $`Nd-p\log(1/\eta)-2pq`$ correction rank for any $`1\le d\lt p`$. The active forms can each meet all variable groups while the total signed contribution of the added block is zero. At $d=p-1$ these cost a vanishing fraction of the separate copies. Erasing them can lower rank by a diverging factor. |
| [Arbitrary supply of the same support](shift.md) | Three calls to any face support of cost $G$ and $`O(D\log D)`$ further gates suffice for strict choices of rank $`O(D\log D)`$. This is within a constant factor of the optimum. The construction flattens connected sets of required words and tests their fixed bits. Two calls suffice with a persistent tie. The upper bound concerns coordinated choices, without bounding all executions taken together. |

## A necessary sharing condition and its limit

The [signed split](split.md) strengthens the parent count. With $m$ common labels and $k$ the maximum dimension of their chosen active slot forms on the joint backward span, put the remaining **net** signed readings in $`B_\lambda`$. Let $`E_i`$ span changes across arrays of the same cell's through column in selector-side group $i$. With $`S=\max_\lambda\sum_i\dim B_\lambda(E_i)`$ one has

```math
\eta p^N\le\left(\sum_{j=0}^k 2^j\binom mj\right)(1+S/N)^N,\qquad k\le 2pq+r .
```

If the residual factors through readings meeting at most $L$ groups each, then $`S\le L(2pq+2\binom q2+r)`$. This allows shared kernels, linear recombination and blocks of zero net contribution. Both complementary and passed slots must be tested. In particular the following conclusions apply after optimizing witnesses.

* At counting size a typical retained array needs $`\Omega_\epsilon(D\log D)`$ independent active readings each meeting more than $`b^{1-\epsilon}`$ groups, for every fixed $`0\lt\epsilon\lt1`$. Blocks of zero net contribution can be removed from this test.
* With no common list the bound is $`r+O(D)=\Omega(b^3/(L\log b))`$. Thus even $`L=o(b/\log^2 b)`$ gives a super-counting result under this restriction. With bounded $L$ and a cap $`r\le N`$, the **common gates alone** must cost $`\Omega(b^3/\log b)`$.
* No argument forces such a cap or multiplicity restriction after arbitrary redesign. A large observed rank by itself is unsafe in both directions of deletion.

## Remaining scalar question

In [the cut comparison](batch.md) let $A(n)$ return a single maximum of offset minus minimum cut over $n$ scenarios on $n$ internal labels, with shared internal capacities and independent terminals. Imposing also selector simplex weights and $`0\le g_{iu}\le g_i`$ on right selector entries, the least control cost is between $A(b)$ and $`A(4b)+O(b^2)`$. This holds for the specified control as well. The lower direction uses the additional marginal assumptions. The upper packs all branches into one doubled-literal cut topology. A counting-size realization of this scalar function would realize the test at counting size. A super-counting lower bound for it would apply also to the true face.

[Disjoint charges](orders.md) give more than the restriction alone. For every left ordering with matched labels first, all right scenarios still survive on the ties. Thus at counting size there must be another $`\Omega(b^2\log b)`$ strict gates beyond $A(b)$ at this same primary price. The scalar problem itself has a similar restriction to fewer internal nodes. The losses obtained on disjoint sets of ordered labels still sum only to counting order.

**Next decision.** Test whether the scalar restriction on the remaining ties can be imposed for overlapping sets of labels with a proved bound on physical reuse. The adverse case is the shared circuit with strict certificates above. Reopen the rank-cap approach on evidence restricting net contributions across these sets or using a property of the exact binary face that excludes this control. Independent review should especially test the sign of the tilted comparison and the common open refinement in [the three-call transfer](shift.md#4-open-executions-and-rank).

## Attribution and verification

* The [two-slot pairing](../ordered-residuals/residuals.md#signed-pairing-and-triangular-coupling) at `5c656217e2a859aea5b65923c7c8701a2c3900ef` and [the parent count](../all-continuations/joint.md) give the active rows and the unpartitioned bound. The residual image charge, dense zero test and two opposite deletion examples are author deductions. The [interval gather](../permutation-masks/local.md#3-reading-all-the-weights-continuously) at `afd67fedbbd6468ca39437bf49dc89e11bb2c117` supplies the reverse comparisons using [Ajtai, Komlós and Szemerédi, 1983, abstract](https://doi.org/10.1007/BF02579338). The moved queries, signed allocation and strict transfer are additional arguments.
* The private estimate adapts the pivot method attributed to Odlyzko in [Eberhard, v2, Lemma 4.3](https://arxiv.org/pdf/2008.01223v2#page=13), allowing real affine spans and correlated choices on tied levels. [Lindgren, Dimakis and Klivans, Theorem 5](https://proceedings.mlr.press/v70/lindgren17a/lindgren17a.pdf#page=5) give the fractional vertex criterion. [Kolmogorov, v2, (12a)–(12c)](https://arxiv.org/pdf/1005.2305v2#page=7) supplies the doubled literals. [Hertrich and Sering, v5, Theorem 2](https://arxiv.org/pdf/2102.06635v5#page=4) supplies a vector flow on one fixed graph. The selector mixture, shared scalar restriction and simultaneous packing require the extra steps in [the comparison](batch.md).
* Credit for the prefix chain and independent orders follows [the earlier attribution](../count-prior/prior.md#exactly-where-independence-enters) at `fd18fb0ad494b1e28d647c5bd72ee58fbcee4774`. See [Castillo and Ferroni, v1, Theorem 3.1, (7)–(8)](https://arxiv.org/pdf/2608.27247v1#page=6) for the permutation equality test. Here the additional assertion is the retained scalar problem on disjoint tied labels at **each** order price.
* Lexical and vector searches of the programs index covered common kernels, residuals, private ranks, simultaneous rows, support shifts and shared cuts. The academic search used arXiv release 316 with selected updates through 29 December 2026, S2AG CS v2 dated 10 November 2026 and July 2026 Crossref links. Checks included both linked preprint and journal identifiers for Eberhard, Kolmogorov and Hertrich–Sering, and both sorting-network publications. S2AG restricts citing years to 2020 onward, abstracts to 2018 onward and links to CS. The two sorting identifiers return 5 and 89 citing records with no outgoing S2AG references. The linked roof duality record has no S2AG citation edges in this view. Refresh requests for this and the pivot comparison remained pending at the check. Coverage is partial and priority remains open.
* All eight Python programs passed. The 36 Lean lemmas compiled with the pinned toolchain and axioms contained in `propext`, `Classical.choice` and `Quot.sound`. Each proof file describes its checks. The main graph, dimension and asymptotic arguments are by hand. No independent review is claimed.

From the repository root run

```sh
ticket=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/common-corrections
for file in split private routing shared tags shift batch orders; do
  python3 -B "$ticket/$file.py" || exit 1
done
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for file in Split Private Routing Shared Tags Shift Batch Orders; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$ticket/$file.lean" || exit 1
  done
)
node graph/github_math.cjs "$ticket"/*.md
```
