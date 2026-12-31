# Can disjoint groups pay for the independent losses?

**Open for the [cubic decision](../../../../SPRINT.md). The local charging step fails.** The [faces obligation](../../../../../../OBLIGATIONS.md) concerns what simultaneous exposures force in both real lifts. The flag forces independent changes in slack. Even so, a group of physical rows can lack the information to distinguish a losing word from a surviving one.

## The proposed implication

Write $`D=n(n+1)/2`$ and $`p=t=m=\lfloor n/3\rfloor`$. Count $a$ inequalities for a lift of $Q$ and $b$ for a lift of $`R=C_n+Q`$, with equations free. Fix a binary tree on those rows. A selector flag tests $p$ labels at $t$ steps. Within each of the $pt$ cells, $m$ free coordinates force independent changes on newly tight positive rows. The same terminal negative point translates every tested word.

For each fixed tree, the [flag bound](flag.md) gives **one flag** on which at most $`12a+13b`$ pivots can be charged, simultaneously for all prunings and all choices of terminal point, preimages and row bases. A charge uses one pivot per group per cell. The negative zeros in that group alone must force the pivot to vanish for all surviving words. No width hypothesis enters the bound. The [opening interval test](flag.md#what-would-complete-the-lower-bound) explains why a width product would be insufficient.

If some tree always retained a fixed fraction $`\eta\gt0`$ of the $pmt$ pivots under this rule, the total would be at least $`\eta D^{3/2}/832`$ for $`n\ge12`$. The counterexample concerns precisely this retention step on arbitrary supplied presentations.

## Why the implication fails

* [Boundary necessity](boundary.md) shows that one locally forced pivot already confines the available negative translations to a proper face. On the common segment test with independent negative interval factors, at most **one** disjoint group per cell can do that at a shared preimage. This holds at every start even with an arbitrary positive lift.
* [Joint records](masks.md) allow a group to observe the zero or strict status of rows on both lifts. On the independent products, suppose it reads at most $`M/2`$ physical rows at an anchor maximizing a nonzero starting price. One alternative negative point works simultaneously for the entire target hull, preserving all observed values. The point can depend on the record and need not maximize. At every nonzero start, even overlapping separating records with fractional weights and capacity one per physical row have total weight at most **ten per cell**. This uses $`M=\max\{s,4D\}`$ intervals for original total cost $s$ and charges $`s+4M\le17s`$ since $`s\ge D`$.
* With **both lifts replaced**, use the [sign cells](boundary.md#enough-distinct-prices-on-the-same-selector-face) with $`L=\lceil s/D\rceil+2`$ and $`M=\binom n2(L-1)`$. Total comparison cost is at most $`5s+8D`$. On a hypothetical $`s=o(D^{3/2})`$ sequence the reviewed counting bound gives $`L\to\infty`$ and the hypothesis gives $`L=o(m)`$. For replacements costing at most $KDL$ with fixed $`K\ge1`$, the [record count](masks.md#a-count-that-survives-arbitrary-replacements) leaves at most a fraction $`L^{-D/64}`$ of the listed starting cells exceptional for each selector bank, eventually. Elsewhere the fractional weight is at most $`128KL=o(m)`$ per cell for every continuation. The exceptional set depends on the lifts.

The two interval counts above are separate tests. Neither supplies an initial cheap pair. The padding test applies also after the common addition giving $`(Q+R,2R)`$, taking $s$ to be the full cost at that stage. The [face-count challenge](../sf-red/faces.md) at `12fcbeb6a0e28400ddc758bef0b836baf10aabf8` addresses net vertex loss. The present argument concerns the rows needed for local separation. The shared record-minimum inequality is unaffected.

**Decision.** Retire the uniform local charge on supplied presentations, including the fractional variant. A reopening would need a bound on simultaneous reuse with one globally fixed maximizing translation, or a proof of retention on minimum bodies. The proof leaves exceptional starts after redesign and the rank inside a single crowded group uncontrolled. It yields no improved unrestricted asymptotic lower bound.

## Verification

The [flag](flag.md#coverage), [boundary](boundary.md#checks-and-attribution) and [record](masks.md#why-overlap-does-not-fix-this-charge) notes distinguish hand arguments from exact finite tests and fourteen local Lean lemmas. The geometric and probabilistic proofs still require independent review. Priority remains open. The three evidence revisions are `d4c9a3ce842877664036ec14304cceef430820ff`, `66681e70dea602319ab8bc9d7204b014924460ad` and `db609b45c4726c8b4befd59992a36a19d92308b9`, respectively.

Replay from the checkout root with the pinned Lean toolchain and local Mathlib build.

```sh
set -e
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-partition
for proof in replay boundary masks
do
  python3 -B "$d/$proof.py"
done
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" --version
  for proof in Holdout Boundary Masks
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$proof.lean"
  done
)
node graph/github_math.cjs "$d"/*.md
```
