# A bit face deletes additions as well as comparisons

**Author result for [faces](../../../../../../OBLIGATIONS.md), supporting signed reuse.** Use the [published contact test](../../reports/contacts.md#three-measurements) at `978fd5441f3777fe0ca4cfb7cf0e59fbc59bf71f`. Let $D=d(d+1)/2$. Write $p(x)$ for the $D$ singles and distinct pair products of a binary word, and $h_d$ for the support of their hull. The pyramid has an apex with price $a$ and these base points with prices $y$.

Fix **one** acyclic graph of binary maxima and additions on these prices and zero. Repetitions, arbitrary depth and reuse are allowed. Each physical gate costs one. Two distinguished wires $U,V$ have respectively even and odd coefficients of $a$ in **all** their formal terms. These are the terms obtained by union at maxima and all pairwise sums at additions, even with repeated slots. Require $`U(h_d(y),y)=V(h_d(y),y)`$ at all real $y$, including ties. No further sign, equality, slope bound or output condition is imposed. Let $J(d)$ be the minimum over all such graphs, with full redesign.

For every $`d\ge2`$, **each** bit and **either** fixed value $e$ admit a restriction to this very contact problem on $d-1$ bits. The deletion guarantees for any supplied graph are

| Physical operation | Every relative interior center | Generic center on the same face |
|---|---:|---:|
| Maximum | at least one | at least $d$ |
| Addition | at least $d-1+e$ | at least $d-1+e$ |

Both rows hold at the **same** center. Consequently

```math
                J(d)\ge J(d-1)+2d,\qquad J(d)\ge d(d+1)-1.                 \qquad (1)
```

This is an additive bound. The proposed larger fractional loss remains open.

## The entire set of centers

Fix bit $i$. Let $t=y_i$, $`u_j=y_{ij}`$ for $`j\ne i`$, and use $z$ for the remaining bits. A center exposing exactly the apex and the full side $`x_i=e`$ has

```math
  a=et,\qquad y_j=-e u_j,\qquad y_{jk}=0\quad(j,k\ne i),
  \qquad (1-2e)(t+u\cdot z)\lt0 \quad\text{for every }z.                   \qquad (2)
```

Indeed substituting $e$ gives the equalities by evaluating at zero, singleton and pair words. The last expression is the score of the opposite word minus the tied value. For $e=0$ this means $`t+\sum_j\max(0,u_j)\lt0`$. For $e=1$ it means $`t+\sum_j\min(0,u_j)\gt0`$. The prescribed $`(a,t)=(0,-1),(1,1)`$ at $u=0$ both give a unit gap. The normal parameters $(t,u)$ range over an open cone of dimension $d$ in both cases. They need not be rational.

**Restriction and cost.** At the center $c$ replace each strict maximum everywhere by its winning input. Retain both original slots at ties, and both slots of additions. The direction on $a$ remains a price. Send the directions on $t,u$ to the zero input, retaining the other raw directions. Propagate literal zeros through sums and identify a maximum of identical wires with that wire, including $`\max(0,0)`$. Finally remove everything unreachable from the two new distinguished wires. These rules redirect references for free. No new arithmetic, copying of subgraphs, division of coefficients or comparison of functions is needed.

At every wire the center winners in its formal expansion are the union of the winners on the best arms of a maximum and the full Cartesian sum of the winners at a sum. The projected terms have the same height as before. Pruning to identical wires and removing literal zeros preserves formal heights. These rules also give the exact one-sided derivative. At a fixed direction $v$ and sufficiently small $`\epsilon\gt0`$, every wire has its center value plus $`\epsilon`$ times the new value. Strict gaps persist simultaneously by finiteness. The interval can depend on $v$.

On the retained coordinates the base support at the perturbed price is $`et+\epsilon h_{d-1}(y')`$, since the opposite words lose strictly at $c$. Thus in the projected directions the boundary condition is **exactly** $`a'=h_{d-1}(y')`$. At all such directions the original equality at the center and along the perturbation implies equality of the derivatives. Every residual tie is included. Extra coincidences remain allowed. The graph satisfies the defining condition of $J(d-1)$ without an overhead factor.

## The comparison payment

At a relatively generic price of the apex facet for word $x$, the base word is unique, and any two selected maximizing terms of $U,V$ have difference

```math
                         k_x(1,-p(x)),\qquad k_x\text{ odd}.                 \qquad (3)
```

The equality of a term from each output holds on an open patch of that facet. Exclude all finitely many term equalities whose hyperplanes do not contain the facet span, including cross-output equalities. Every word has such a patch by strict single rewards and penalties. The height difference is odd. Choosing just one winning input per physical maximum is enough to obtain the terms used here.

At $c$ choose one consistent reference slope at each wire, taking any one winner at a tie. Form an integer row for each maximum from its two child reference slopes by subtraction. **Every** formal slope of any wire differs from its reference by an integer combination of rows. At additions the deviations add. Changing arms adds the difference row up to sign. This argument permits independent choices in the two occurrences of any repeated term.

Take $c$ generic in (2), avoiding the finitely many formal equalities not forced on its span. The tied rows and the difference of the two output references vanish on that entire span. The **strict** rows restricted to $(t,u)$ therefore generate all restricted vectors (3) over the integers. Writing $x=(b,z)$ in bit-first order, the restriction of $`(1,-p(x))`$ reads

```math
                           (e-b)(t+u\cdot z).
```

Taking $b=1-e$ and $z$ zero and the free singletons gives rank $d$ even modulo two. In particular $d$ different physical maxima are strict, irrespective of how many labels a maximum could have at other prices. At a nongeneric center at least one is strict by evaluating (3) for an opposite word at the center itself. No summation over the word prices was used. The same reference proof at the origin, retaining the one output difference as an extra generator, forces at least $D$ maxima in the full graph. Indeed zero, singleton and pair words give rank $D+1$ there.

## An independent payment in additions

Call the held fields $H$. Take all the incident pair fields and, only on side one, the fixed single. There are $d-1+e$ such fields. Each held direction projects to zero.

1. **Raise prices.** There is an apex contact $b$ for the all-ones word agreeing with $c$ on $H$ and **strictly larger on every other coordinate**, including the apex. Give all other base fields the same sufficiently large positive price and set the apex price to the score of all ones. Any word missing a free bit loses a large single. The only remaining competitor misses just the fixed bit. On side zero it loses a large single too. On side one it loses $`t+\sum_j u_j\gt0`$ by (2). At $d\ge2$ the apex price increases.
2. **Get one trace.** At a generic all-ones contact one output has a selected slope positive in **all** base fields, by (3) and nonnegativity of every slope coordinate. This holds at $b$ as well for some consistent trace. Approach $b$ on that facet and take a fixed subsequence of the finitely many choices. The chosen arms still maximize by continuity. Follow both children at sums and the chosen child at each maximum in this trace. Every held field and some free field occur in the one output.
3. **Preserve pure wires.** Call a traced wire pure if its chosen slope is supported on $H$, allowing zero. That term has unchanged value from $b$ to $c$. Every term involving any other field loses strictly because coefficients are nonnegative. Thus at $c$ the entire winning expansion of each such wire is supported on $H$. This statement concerns all ties, including changes of the selected path. The wire becomes literal zero under the rules above. To see this syntactically, a winning expansion projecting entirely to zero requires the same of both factors at a sum and every winning arm at a maximum, by nonnegative coefficients.
4. **Count physical slots.** Trace from each held input toward the chosen output, stopping at the first mixed wire on each path. The first mixed wire must be a sum with one pure slot and one mixed slot. A selected maximum inherits its chosen child's slope. In the union of these paths let $A$ count pure sum gates, $M$ pure maxima and $B$ first mixed sums, always counting distinct nodes. Every held input and every pure node on these paths feeds at least one slot of the union. Choosing one such slot each gives an injection since each slot has a unique source. Pure sums offer at most two slots each, pure maxima one selected slot each, and the terminal sums one pure slot each. Therefore

```math
                   |H|+A+M\le 2A+M+B,\qquad A+B\ge |H|.                   \qquad (4)
```

All $A+B$ additions disappear, either by literal zero simplification or by lack of reach. This proof allows repeated slots and sharing, with no path multiplicity on the left. The upper price provided a trace to prove **deletion at the lower price**. No cost at the upper price has been added. The comparison charge uses disjoint operation types.

Take a generic side-one center to obtain (1). The one-bit bound $J(1)\ge1$ follows from the comparison argument. Alternatively at the original all-ones price, the traced output needs $D$ distinct base inputs. Counting selected slots through the output gives at least $D-1$ additions in the original graph.

## Sharp comparison with a matching projection

Use the [published matching join](../po-glue/triangles.md#a-matching-control-with-exponential-splitting-at-every-word) at `ec708f5403aee44e4b9dbf0f13eb89e02d647813`. Keep one option arc per diamond on a specified branch, setting every other price to zero. The projected incidence vectors are exactly the $d$-cube, including zero from other branches. The supplied branch formula becomes the sum of $d$ positive parts. Its formal height is zero, and the other contact wire can be the raw apex. Thus the comparison minimum on this **projected** matching family is at most $2d-1$. A single retained option gives the same statement for $d=1$.

It is exactly $2d-1$. Zero and singleton normals force $d$ maxima and the all-ones trace needs $d-1$ additions. There are no incident pair fields. Every allowed center at a bit fix projects to the smaller cube contact, so **every minimizer**, every bit, both sides and every center lose at most two gates even with arbitrary valid residual redesign. The displayed branch trace loses exactly one maximum and one addition for $d\ge2$. The proportion $2/(2d-1)$ fails the proposed exponent gain for any fixed $`\eta\gt0`$. The cube lacks the varying incident-product fields and their ranks. This is a control only. No bound for full matching is inferred.

**Other controls.** The [invisible terms and varying directions](../../../../SPRINT.md#what-could-break-the-lower-bound) test two different errors. The common addition of $`\max(0,w,2w)`$ on base inputs preserves both formal height classes and boundary equality while inserting formal residue choices. The proof uses actual winning traces and deletes only certified zeros or unused work. One maximum comparing $`w_1`$ against $`\sum_{j\gt1}\max(0,w_j)`$ can exhibit exponentially many difference labels. Here the strict rows are all formed at **one** center with one reference per wire. They receive at most one pivot each.

## Comparison and checks

The [strict comparison argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/full-reading/strict.md#how-to-charge-disjoint-gates) and [surviving cut argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/common-corrections/orders.md#same-price-disjoint-gates) at `664994a9c9c255c5ac7de1137296fed17a5113a0` already reserve the directional graph at the price being charged. The former works with exact scalar responses and free signed affine steps. The latter uses prescribed maximizing scenarios and cut orders. Neither hypothesis on the scalar response follows from an unoriented equality of two supports. The [shared-face rows](../../reports/shared-face.md#prices-and-physical-rows) at the same revision track exposed changes. Here the odd normals of the two-wire contact supply rank across the discarded fields, and nonnegative coefficients pay separately for physical additions. Signed affine cancellation would invalidate the pure-wire step. Priority and independent verification are open.

[Exact tests](cuts.py) check both canonical centers and the signed chart grid, including 726 centers, 37,320 raised-price comparisons and 248 binary functionals. They check 108 prescribed matching traces with and without the invisible common bank, 28,428 residual tests including ties, and 512 labels for one comparison. [Lean](Cuts.lean) checks the two margins over integers, cancellation of the common value, the chart normal identities, the odd pivot separation, exclusion of mixed terms, the finite slot injection bound and simultaneous accounting. Projection of the graph, genericity, the choice of trace and the construction of the injection are hand arguments. No external class premise or computation of the target is used.

```sh
d=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-glue-cuts
python3 -B "$d/cuts.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Cuts.lean")
node graph/github_math.cjs "$d/restriction.md"
```
