# Counting every helper in charged terms

Use the [same two rules](batches.md#model-and-dimensions). Strengthen the rank convention for a charged proof. Require that every helper name actually read in a nonzero term, including as a parent or output in a wrong row, evaluates to an affine bit on consistent settings. Let $`r_{\rm all}`$ be the joint rank of their linear parts. Hidden gates may be nonlinear. Suppose each gate used as a wrong-row source has at most $a$ direct original input bits. Refinements can mention arbitrarily many other bits.

**Claim.** If $A$ is the mass on original terms and $`L_0`$ is the original minimum with no helpers, then

```math
L_0 \le 2^{a r_{\rm all}} A . \qquad (4)
```

In particular, polynomial charged mass at constant arity needs $`r_{\rm all}=\Omega(n)`$. Here we use the [reviewed bound](https://github.com/amcnamara/research-complexity/blob/5bad9b799fbfa3db64b75300a2e76ddd89aaa3cb/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seventeen/review.md) at `5bad9b799fbfa3db64b75300a2e76ddd89aaa3cb` for the unextended switched chain. It gives $`L_0\ge 2^{q/2}`$ for $`n\ge2^{24}`$, $`q=\lfloor\lfloor n/(64\cdot4097)\rfloor/8\rfloor`$. The [batched construction](batches.md) achieves sublinear rank when only original terms count. The two claims use different sets of readings.

## Local consistency on a small set of coordinates

Write the vector of exposed values as $`F x+c`$ over $`\mathbb F_2`$ with row space $U$. Let $J$ be the union of supports of **all** vectors in $U$ of Hamming weight at most $a$. A basis for their span chosen from that same collection has at most $`r_{\rm all}`$ elements. Its support union contains every one of the supports, so $`|J|\le a r_{\rm all}`$. For instance $11111$ and $11110$ both have weight above two, but their sum reads a single coordinate. Using only the short members of the given list could miss that coordinate.

For each $x$ put $`y=x`$ on $J$ and zero elsewhere. Assign every exposed helper the value in $`F y+c`$. Choose any values for hidden helpers. Fix a gate used as a source and let $p$ project onto its direct original inputs. There exists an original assignment $z$ such that

```math
p z=p x,\qquad F z=F y. \qquad (5)
```

Indeed every common linear observation in the row spaces of $p$ and $F$ has weight at most $a$, hence is supported on $J$ and agrees on $x,y$. Thus $`x-y`$ annihilates the intersection, equivalently $`x-y\in\ker p+\ker F`$. If $`x-y=u+v`$ with $`p u=0`$ and $`F v=0`$, take $`z=x-u=y+v`$.

The entire gate row on our assignment is now identical to its row on the consistent evaluation at $z$. Its direct helper inputs and output are all included among the exposed names. This gate is correct regardless of how many other inputs a refinement fixes. Each charged source may use a different $z$. The **one** assignment of helper values at $x$ makes them all correct. Therefore the original terms alone still sum to one under these truncated readings. This conclusion uses correctness of the identity on the entire augmented cube.

Each remaining helper test depends only on $J$. Tabulate the conjunction in each original term by at most $`2^{|J|}`$ ordinary cubes and intersect with the original literals, keeping its one source. This proves (4). Equivalently one may keep the new affine readings, all supported on $J$, at original mass $A$. For a residual times a cube count its input and output names too. Expanding into the corresponding wrong rows then gives the same argument. No bound on the number of definitions, reuse, error mass or signed precision was used.

## Verification

[LocalRow.lean](LocalRow.lean) proves (5) over a field from the common-observation hypothesis and rules out any wrong predicate on the resulting mixed view, including an affine offset. The support bound, source translation and mass calculation are by hand. Both printed declarations report only `propext`, `Classical.choice` and `Quot.sound` under Lean 4.19.0. Run from the repository root with the sibling math checkout.

```sh
set -eo pipefail
root="$PWD"
work="$root/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-budget"
export PATH="$HOME/.elan/bin:$PATH"
cd "$root/../math"
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/LocalRow.lean"
```

[rows.py](rows.py) tested all 342 binary row spaces of dimension at most three on five coordinates. It verified the bound on $J$ and (5) for each choice of up to two input positions and each input, 175104 cases. Freezing both dense readings in the example to zero fails the local view test at a one in their distinguishing position.
