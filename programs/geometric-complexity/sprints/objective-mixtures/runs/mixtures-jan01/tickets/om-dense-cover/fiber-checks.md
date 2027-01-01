# Checks of exact first observations

Author checks for [the prescribed matching fiber](fiber.md) at `f961d0115314dbc7ec023047331db658a7375bcd`. The [earlier comparison](checks.md#comparisons) applies. The simultaneous subspace estimate is the argument pinned in the new proof, outside the scope of the earlier independent review. The two allocation steps use only the prefix argument in that proof. Priority and independent review are open.

With pinned Lean 4.19.0 and the adjacent Mathlib build, run

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover
python3 -B "$d/fiber.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Fiber.lean")
node graph/github_math.cjs "$d"/*.md
```

## Direct finite realization

[fiber.py](fiber.py) uses 504 labels $`(a,b,t)`$ with $`0\le a,b\lt6`$ and $`t`$ modulo fourteen. The class is $a$ and its opposite is $`a+3`$ modulo six. Match $`(a,b,t)`$ to $`(b,a,t+7)`$ and monitor both cyclic neighbors in the last coordinate. Thus there are 756 measured edges. The class multigraph on any $u$ classes contains $`7u^2`$ edges. The program checks the small sets, forward and reverse forbidden neighborhoods and their numerical bounds. This direct example uses the deterministic events of section 2 at a size well below the sufficient asymptotic threshold for simultaneous existence.

Each endpoint sends equal mass to the nine available destinations $`(a+3,b,t+h)`$ for $`h=0,1,2,3,4,9,10,11,12`$, using its matched edge. Each shift is a bijection. This puts zero mass on the additional monitored edges. Mix a fraction $`10^{-9}`$ of the uniform law on all 8,869,392 tight triples. The size is the count of opposite pairs times $`N-2`$ with triples using two opposite pairs subtracted once. Each opposite edge occurs $`N-2`$ times, an edge in the same signed class $s$ times and each edge across distinct bits $`2s`$ times, where $`s=84`$. These counts give exact positive weights without storing the full list.

All singletons equal three in the scaled units. The measured masses met the hypotheses with $`\delta=104959/209500000000`$. Every unmatched entry stayed below $`1/2`$ at the background. Both global reversals and fourteen choices of the last coordinate give 112 four-atom changes preserving all measured edges and all singletons. The moving mass is half a uniform preload atom. This example checks feasibility and movements. It does not model an arbitrary collection of response spaces.

## Formal scope

[Fiber.lean](Fiber.lean) passed with trust zero and warnings fatal. All five `#print axioms` reports use only `propext`, `Classical.choice` and `Quot.sound`. The results `small_cut`, `cap`, `supply` and `large` check the bounds on class cuts, individual capacities and the summed lower bound given the permitted source totals. The lemma `fixed` gives the comparison subspace implication from trivial intersection with the annihilator and inclusion of the fixed observation space. The random placement, the allocation criterion, the identifications of the subspaces, the genericity argument and the full face conclusion remain hand proofs.
