# Every strict comparison can have zero actual output influence

This obstruction concerns **all actual continuations at once**. It applies to the whole target, to all assignments of roles and orders jointly, and to every mixed perturbation of the weight matrix in the tested price families. It even survives an individual slot-fixing test on the old labels. It uses redundant comparisons, and so does not decide the same question at global minimum size.

## Statement and identity

Take any homogeneous signed graph on the ambient space with $`G`$ physical binary maxima. Call a test price any price having at least one zero single coordinate. In particular this includes every original price (11), on any split, since payload single prices vanish. For each fixed $`\epsilon\gt0`$ there is an equivalent expression using at most

```math
                       5G+2n-1                                         \qquad (25)
```

physical comparisons with the following properties.

1. Fix **any** test price $`w`$. In **every** full-dimensional open continuation incident there, no comparison strict at $`w`$ is reached by tracing the output backwards through selected slots and nonzero affine inputs. This holds for every compatible resolution of persistent ties on the open cell. In particular both slot coefficients at each such label are zero on each genuine continuation, before differencing any two endpoints.
2. For any finite list of tested centers, choose $`\epsilon`$ sufficiently small once. If fixing either specified slot of an old comparison would spoil agreement on neighborhoods of the listed centers, fixing that same slot in its physical counterpart still spoils it. This can be required simultaneously on each of finitely many lists and for all such individual fixes.
3. At the original graph's output all values on all inputs are preserved. Consequently for exact support every incident gradient is still a binary vertex with all pair products, and all the original winners remain incident. Supplying any correct strict signs at a center and making the induced substitutions preserves the local equality and the absence of influence at the remaining strict labels.

The construction is an identity on a **supplied expression**. It requires no identification of which inputs are tested and no computation of winning vertices. Define one shared signal

```math
          r=\epsilon\min_{1\le i\le n}|w_i|.
```

Absolute values use $`n`$ maxima, the minimum uses $`n-1`$. Given an old maximum with slots $`a,b`$ after earlier replacements, retain the old comparison $`p=\max(a,b)`$ and use the reading

```math
 \begin{aligned}
        v_1&=\max(a,p-r),\qquad v_2=\max(b,p-r),\\[0pt]
        z&=\max(v_1,v_2),\qquad
        z'=\min(z,p+r) .                                                 \qquad (26)
 \end{aligned}
```

Use $`z'`$ at all old consumers. The linear maps to $`p-r`$ and $`p+r`$ are shared as needed. Count a minimum by negation. For $`p\le m=\max(a,b)`$ we have $`z=m`$ since $`p-r\le m`$. At $`p=m`$ the cap leaves $`m`$ unchanged. Induction gives global identity and (25). Omitting the cap would suffice for part 1 at $`4G+2n-1`$, but would let one lower $`p`$ to either slot at no cost in correctness.

## Actual paths

In any incident open cell there are points with $`r\gt0`$ since finitely many coordinate hyperplanes have empty interior. Use such points arbitrarily close to the test price. At each, the final minimum chooses $`z`$ strictly. Each selected $`v_i`$ must equal $`m`$. Since $`p-r\lt m`$, the only way to do so is to read its own old slot strictly. This holds even if both slots attain $`m`$ and either is used. Thus no backward path enters $`p`$ or the radius computation. Within a visited group the only comparisons reached are the cap, the maximum giving $`z`$, and one or both winning $`v_i`$.

At the tested price $`r=0`$, both $`v_i=m`$, so the maximum giving $`z`$ and the cap tie. Any visited $`v_i`$ uses a slot attaining $`m`$ at prices approaching the tested price. By continuity this slot still attains $`m`$ there, so **that $`v_i`$ ties too**. The remaining strict comparisons are never visited. Induction backwards over original labels proves the assertion, allowing arbitrary signed coefficients and reconvergence. This also covers all genuine winners by taking open cells after common refinement. A resolution possible only on the hyperplane $`r=0`$ need not have this property.

A post-comparison perturbation at a strict label therefore has zero coefficient in the linear reading for each of these continuations. Both incoming slot coefficients vanish. Contracting signed affine chains and normalizing the maxima give the same total coefficients by substitution. Formal paths can appear in the normalized equations because a maximum reads one slot plus a hinge difference. Such paths still sum to zero at each affected output coefficient. True strict substitution simply contracts parts of the original selected graph and cannot create a new selected path through a remaining strict label.

In particular the active sources of (30) in the parent can still be forced in this graph under the counting-size hypothesis. All have zero direct backward coefficient from the true scalar on **every** incident open continuation. They must not be identified with nonzero actual output sensitivities. At a tie of a receiving comparison the upstream effect on its *gap* can matter for the test despite this absence of output sensitivity.

## Slot fixing is a different test

Fix $`p`$ to a specified slot $`p'\le m`$ in just one group. At every input, (26) gives
$`p'\le z'\le p'+r`$.
All other groups remain exact on their own incoming data. Hence the output differs from that of the original graph with the same single fix by at most $`K r`$, for some finite $`K`$ depending on the graph and gate. Indeed the original remaining affine and maximum expressions are globally Lipschitz in this one supplied scalar, including repeated uses. One may bound the sensitivity by propagating absolute coefficients at sums and the larger input bound at maxima.

If a fix fails on a center, it fails there for all $`\epsilon`$ since $`r=0`$. Otherwise, failure on all neighborhoods for a finite list gives a center $`w`$ and a fixed direction $`d`$ with discrepancy $`c\tau`$, $`c\gt0`$, in absolute value at $`w+\tau d`$ for all sufficiently small $`\tau\gt0`$. This follows from the exact local directional formula for the two finite piecewise linear functions. Along this ray $`r\le\epsilon\tau\lVert d\rVert_\infty`$ by one vanishing single at $`w`$. Take $`\epsilon`$ small enough that $`K\epsilon\lVert d\rVert_\infty\lt c`$. A minimum of finitely many such positive choices works for all requested individual fixes. This proves part 2. It uses neither a lower bound on the angular size of a cell nor a uniform bit-length bound.

Apply this to [the minimum on the centers](germs.md) or [the ordered version (24)](ordered.md). The same $`\Omega(D\log D)`$ old labels each still fail both slot-fixing tests near the centers in **each copy**. Each old comparison $`p`$ now has zero outgoing influence on every incident open cell even when $`p`$ is tied at the center. The larger graph is within a constant factor of the global minimum. Since the whole replacement can be undone, this is no lower bound on individual label necessity under wholesale redesign. In particular one must distinguish (i) which labels are needed to sustain a local minimum at a fixed interface, (ii) failure of a specified one-gate substitution, and (iii) nonzero derivatives with respect to internal readings.

## Comparisons and checks

The [negative-terminal control](../negative-path-packing/controls.md) at `24a8df667a026128ef580e85039f58ecaea3beda` adds tied residuals and can choose a compatible mask so that negative comparisons have almost no nonzero earlier transfers. The [gradient masking example](../gradient-fibers/controls.md) at `62128dd487eb4b6660a7ef5fbc253ca7c6578e19` already loses individual influences. Here even the full two-slot response of **every strict label** vanishes for **every genuine continuation**, on the specified union of prices. There is no conclusion for arbitrary formal masks at the center. The vanishing single, dense complement and cap are all used for the stated combination of conclusions.

[Bypass.lean](Bypass.lean) checks the local identities in `keep`, `agree`, `bypass` and `afterFix`. [bypass.py](bypass.py) uses the support of matchings of a three-edge star, with one extra ignored coordinate for the radius. It tests 125 centers with that coordinate zero, each with 240 generic perturbations. It traces both branches of any tie, checking the reached raw coordinates against the original. In 28,480 of 30,000 tests the original reaches a strict comparison of the center. The altered expression never does. All six single-slot substitutions of the old three comparisons fail somewhere at the centers in both graphs. This finite example tests the identity and paths. The arbitrary graph, ambient incidence and simultaneous small-radius argument are hand proofs.
