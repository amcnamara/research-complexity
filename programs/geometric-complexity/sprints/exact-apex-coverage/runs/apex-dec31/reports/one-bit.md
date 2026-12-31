# A thin part of each wall has the full cost one dimension down

**Supervisor observation for [faces and signed reuse](../../../../../OBLIGATIONS.md).** Fix $`k\ge2`$ and any $`\eta>0`$. In the [exact apex model](../../../SPRINT.md), add one last bit. Test only generic apex walls on which the unique top base word is $`(x,0)`$, its unique runner-up is $`(x,1)`$, and their score gap is strictly between zero and $`\eta\lVert w\rVert_\infty`$ for the full price $w$. Require this for every $x$ and every such price, with a single graph. Denote the minimum cost by $`B_\eta(k+1)`$. Then

```math
 B_\eta(k+1)=L(k).
```

Thus one may try to prove the lower bound using only one prescribed kind of neighboring pair, even with an arbitrarily small upper bound on its normalized margin. The retained prices still vary over the full original wall in the limit. A small collection of approaching rays has no such guarantee.

## Two inequalities with no gate overhead

For the upper bound keep the graph on $k$ bits and leave every price involving the new bit unused. The competitors ending in zero include all the original words. Hence the restricted price is on the required simple wall. All old vertex differences simply acquire zero coordinates, so genericity for this graph is preserved. This proves $`B_\eta(k+1)\le L(k)`$.

For the reverse, take any graph passing the restricted test. At every tested price some maximum face has **positive width in the height coordinate**. Indeed any difference of two distinct exposed vertices is parallel to $`e-c_{(x,0)}`$, whose first coordinate is one. The set of prices with positive height width at some physical maximum is closed for a fixed finite graph. Choose the wire and two vertices of different heights. Requiring both to maximize is a finite intersection of closed half-spaces. Take the finite union over these choices. This permits the supplier and both vertices to change on approach.

Fix an arbitrary original simple wall price $`v=(a,y)`$ for $x$. Its lift $`\iota v`$ sets all prices involving the new bit to zero. This point need not be generic. Give the new singleton price $`-\epsilon`$ instead. Each word ending in one loses exactly $`\epsilon`$ relative to its partner. Taking $`\epsilon`$ smaller than the original strict gap to every other base word and smaller than $`\eta\lVert v\rVert_\infty`$ gives the required order and margin. The norm is positive by strictness. These conditions persist on a relative neighborhood in the large wall hyperplane. For this graph the excluded hyperplanes cut only finitely many proper subspaces there. Thus generic tested prices approach $`\iota v`$, even if the entire unperturbed approach lies in an excluded hyperplane.

By closedness a maximum has positive height width at $`\iota v`$. Substitute zero for every input involving the new bit, once for the whole graph. Every slope polytope projects by deleting those coordinates, since projection commutes with Minkowski sum and convex hull of a union. The maximizing face at $v$ is the image of the maximizing face at $`\iota v`$ by equality of the two price pairings. Heights survive, so the image is nonpoint even if individual vertices cease to be vertices. The same physical maximum still witnesses coverage. This proves $`L(k)\le B_\eta(k+1)`$ with all additions, repeated uses and discarded wires accounted for.

## What the argument actually needs

It suffices that the closure of successful prices of positive height width contains the zero lift of every original simple wall. Even the test requiring positive width **only on those lifts** has minimum cost $L(k)$, by the same projection and by density of generic original prices followed by closedness for the reverse direction. Merely requiring a nonpoint face on the lifts fails. A single maximum of zero and the new singleton price bends on every lift but projects to a point. This explains why actual generic prices before passage to the limit matter.

This comparison transfers the full unknown cost. It gives neither growth between successive dimensions nor a bound on overlap between different restrictions. Adding the costs for different choices of the last bit would require a separate proof about shared physical gates. Arbitrary extra breaks are allowed. The argument needs no output, parity premise or compiler.

**Attribution and checks.** The [earlier signed sections argument](../../../../parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers/sections.md#transport-at-physical-cost) already transports exposed directions and extends generic tests by finite closure. Here a coordinate deletion needs only height width, with no translation gates, and the approach uses a prescribed runner-up and any positive margin cap. This is a specialization with a matching cost comparison. Priority and independent review are open.

[Lean](WallWidth.lean) proves closedness and the restriction implication for finite wire and slope lists with continuous scores, preserving height labels. Repeated entries allow different finite list sizes. The geometry of the lift, generic density, interpretation of the lists and physical accounting are written arguments. Both axiom reports list `propext`, `Classical.choice` and `Quot.sound`. [Exact fixtures](wall_width.py) check 240 prescribed centers and positive gaps for $`2\le k\le5`$ down to $`2^{-256}`$, including the zero word. They check the order and projection before generic perturbation.

```sh
D=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports
python3 -B "$D/wall_width.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/WallWidth.lean")
```
