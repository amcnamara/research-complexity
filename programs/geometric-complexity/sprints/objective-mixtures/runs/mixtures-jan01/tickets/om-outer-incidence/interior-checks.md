# Checking the fixed-frequency restriction

Author checks of [the face and neighborhood transfer](interior.md) at `32c4c17a3585320440d08412bb2078f263859b2b`.

* [Exact arithmetic](interior.py) checks the singleton and pair formulas and their incident sums for $`8\le r\le100`$. It tests the second moment minus $`\mathrm{diag}(p)/48`$ on the within-pool deviations including the two matching subspaces, then the three-dimensional constant-on-pools section by exact elimination. The stronger covariance estimate in (2) is proved by hand.
* The same file tests the hit ranges on 42,567 mode $01$ selection orbits at $`8\le r\le16`$. There is one tight orbit per size. The orbit data are the counts in $T,N$ and the numbers of pairs selected zero, once or twice. For the last type, fix the hit count on the full pair, then take both possible extremes outside it.
* At $`r=16,17,22`$ the file uses every smaller mask, including a reversed orientation at the odd size. It checks 114 reweightings with 2,808 atom bounds, all singleton cancellations, 202,461 fixed exterior pairs and all 179,712 smaller mask and word losses, collapsing unused bits. The step in the fixture is $`1/(8(q+1)M)`$, where $M$ is the maximum number of masks in one type. The universal conclusion permits arbitrarily smaller steps.
* [Lean 4.19.0](Interior.lean) checks the type variance and centering bounds, the double sum of the singleton changes, exterior cancellation, the scaled loss, the deficit scaling and persistence of a winner on contraction. Its seven axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The mask embedding, full-support approximation, selection of global winners tied on the slice, geometry, arbitrary lift arguments and asymptotics remain hand proofs.
* I compared the program and semantic indexes for fixed marginals, pair frequencies and incidence moments. See [the earlier fixed-frequency order bound](../om-outer/orders.md), [the simultaneous one-contact controls](../om-kernel-radial/contacts.md) and the [aggregate moment comparison and primary statement](symmetry-checks.md). The point of (4)–(7) is preservation of **every** smaller row with one physical body at a single center, beyond a finite list of orders. The argument uses no external comparison bound. The [same coverage limits](incidence-checks.md) apply. Priority and independent verification are open.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence
python3 -B "$d/interior.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Interior.lean")
```
