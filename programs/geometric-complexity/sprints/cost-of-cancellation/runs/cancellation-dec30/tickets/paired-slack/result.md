# One paired table for all splits and parity layouts

**SLACK · candidate for the [slack obligation](../../../../../../OBLIGATIONS.md).** On the named numerical tests a designer can keep one common factorization at the counting scale. This remains true when the experimenter sees the factors first and chooses any of the covered rows and any point of the negative term at each word. The cost of the full positive lift beyond that scale remains open.

## Decision

Write $D=n(n+1)/2$. There is **one** polytope $Q$ with $O_\Delta(D)$ lift inequalities for which the table

```math
 h_{C_n}(w)-w\cdot p(x)+h_Q(w)-w\cdot q,\qquad
 x\in\{0,1\}^n,\quad q\in Q
```

has width $O_\Delta(D\log D)$ in nonnegative factors on the following union.

* All $2^n-2$ nontrivial selector splits, all ordered-prefix centers, all orders at every selector.
* All the simultaneous [Göös–Jain–Watson](https://arxiv.org/pdf/1604.07062v1#page=9) parity truth-table menus for every layout in [the relabeling theorem](layouts.md). This includes every assignment of selectors and payload labels, every number of blocks, all connected loopless source graphs of fixed maximum degree $\Delta$, all permutations of their tables, and the corresponding rank-selected subfamilies. The conflict penalty can be any $\rho\ge(n^2+1)\lambda$ at scale $\lambda$. The menus alone cost $O_\Delta(D)$.

On **all columns**, the orders of these upper bounds are optimal over all $Q$, for $\Delta\ge2$. Indeed projecting row zero sets onto the words retains every genuine winner and no others, even at ties. Counting the different sets gives the factorial lower bound for prefixes and the cycle lower bound for menus. The upper bounds also hold for every choice of one fixed $q_x$ per word. Restricting columns can lose the lower comparison. All results are exact, deterministic and nonuniform, with arbitrary real factors, arbitrary sharing, free equations, unbounded lift fibers allowed and no charge for the number of possible row choices. The constructions admit polynomial-bit coefficients for fixed $\Delta$.

The factorization yields a polyhedron containing $C_n+Q$ with the correct **values** on the tests. A large coordinate box makes it bounded at $2D$ extra inequalities. It can have extra winners. There is no small formulation of the actual sum established here. To get a lower bound for that formulation one must use restrictions beyond the rank of this table, such as obligations imposed by other directions. To exclude the table counterexample by changing the negative term, one needs a property forced on **every** redesign.

## How the costs fit together

1. [Price cone](cone.md) and [maximum gates](mixtures.md#a-linear-test-at-exact-evaluations-of-maxima). Certify the target bound by a linear system only where the negative support height is exact. A single scale absorbs the finitely many generating-ray errors elsewhere. Farkas supplies one lifted point per sum, independent of the row. Conversely a factorization on all vertex pairs gives such a cone at the extra cost of the negative lift. A circuit for testing discrete price conditions can be enforced at exact height by two inequalities per binary maximum on each side.
2. [Ordered centers](prefix.md). A sign test on singles shares the permutahedron certificates over all splits. The earlier single-split construction stacked over $L$ balanced splits costs $O(LD\log D)$. The [intersection in the brief](../../../../SPRINT.md) with zero summand costs $O(n^2\sum_s t_s)$ for selector counts $t_s$. Here even exponentially many splits need no factor of $L$. The prefix summand by itself leaves every adjacent within-order change $2y_i(x_j-x_k)$ intact on the same column.
3. [One conflict layout](conflict.md). A second zonotope suffices at cost $O(D)$. A change with original surplus two can give $2-2ML$ or $2+2ML$ at a fixed column for $L$ changed mask entries and scale $M$. Its whole negative term survives the primary exposure. [All layouts](layouts.md) use a more general lift with an explicit recovery of the local groups from the price. The secondary tables follow by sufficiently strong primary penalties, with the actual surviving face at each layout. No common primary winner is required. These surplus calculations refer to the respective summands. Additional summands may change them.
4. Use [the sum rule](cone.md#using-several-absolute-values) once for the two families. One decomposition of each $q$ works throughout. The same rule allows a further common addition of lift size $a$ at most $a$ extra factors. Nonnegative row padding takes one more factor. A padded result does not justify subtracting the padding. We do not cover general unsatisfiable masks, nonzero pivot corrections or arbitrary hard levels of other constructions.
5. [Open balls](balls.md). A separate cubic outer lift agrees on the **whole** exposed faces throughout the open radius-four neighborhoods in sum norm for every eligible split. It permits simultaneous parity **values** by combining controls. This proof uses $2n^2$ negative inequalities for the neighborhoods. [RED's switches](../expanded-probes/switches.md) at `40d1ad33cf946045afa6559c94461936705553f8` give the stronger $2n$ negative cost with an explicit scale at that cubic positive order. The strengthened branches are from [RED's intersection](../expanded-probes/intersection.md) at `303343aaeb7b71ffb2e56d747475ff6754f0423b`.

## What survives as a lower bound

For an actual sum with $b$ positive inequalities the rank $r$ of every test table is at most $b$ by optimal LP dual certificates. Each of the following inequalities holds for **any** summand and **every** fixed choice of the column points. Errors off the named layer may be arbitrarily large. Random choices only define averages in the proof.

| Test | Sufficient small-error hypothesis | Forced rank |
|---|---|---|
| [One split, one payload edge per row](edges.md), all independent endpoint choices | Under the uniform experiment, average added slack at original zeros at most $1/54$ | $\Omega(tm^2)$ for $t$ selectors and $m$ payload labels |
| [One center per distinct selector set](sunflowers.md), $L$ sets of size $k$ | On a singleton intersection with inclusion probability $1/(1024k)$, average added slack in units of $m^2+1$ at most $1/(16k)$ | $\Omega_k(L)$ for fixed $k$, cubic for all triples |
| [Balanced traces](balanced.md), one representative of every $\ell$-set on $4\ell-1$ labels | On the uniform singleton layer, average added slack in units of $m_A^2+1-\ell^2$ at most $1/8$ | $`2^{\Omega(\ell)}`$ |

The first proof bounds the maximum excess over all initial segments in an arbitrary ordering of the rows, then integrates the capped rank-one terms. It needs no control on the positive target entries. Minimizing the mean added slack separately for each column gives an explicit necessary convexity gap of $h_Q$ in [equation (11) and its consequence](edges.md#all-factors). For balanced splits the capped-product argument uses random thinning and the first differing bit. It permits column-dependent points with unbounded disjoint entries, beyond the fixed-point shattering comparison in RED's switches. At $Q=0$ even one center per balanced trace forces exponential size. The intersection really can be expensive and still [fail on every balanced menu](../expanded-probes/parity.md) as RED shows at `9b51717f00180baf5320fd569985e19986627c8f`.

The one-edge test, although cubic without an addition, admits $O(D)$ factors after a sign addition. [Star forests](stars.md) can include every partial matching at this cost. [Sparse mixtures](mixtures.md) with $O(m)$ active edges, positive weights in a prescribed interval after scaling, and arbitrary fractional assignments still admit $O(D\log D)$ factors on a fixed split. Here the addition ignores the assignments. **Every** numerical difference as the assignments change survives. The fixed-split cost alone does not add across tests.

**Next decision.** Review the one-order maximal inequality (12) first, with (7) a separate claim. Then test dense simultaneous weights on the same split. A direct certificate uses $O(tm^2)$ endpoint amounts. To force a gain one would have to exclude *every* cheaper admissible cone or directly bound rank after arbitrary common additions. Failure of a particular sparse certificate on dense weights supplies no such implication. The cone converse charges the negative lift as well. It cannot by itself give a positive-only lower bound when that lift is unrestricted.

## A near-unit necessary gap on smaller columns

Here is a further deduction using [RED's deletion of low-deficit columns](../expanded-probes/columns.md#applying-the-inequality) at `b451c37bac18107506ca3dea39042eb10964c802`. That proof uses a binning estimate in place of the random thinning in [the balanced argument](balanced.md). We can also vary the two subset sizes independently.

Take all $k$-selector splits with $m=n-k$ payload labels, choosing one order tuple for each. For a column supported on an $s$-set $B$, write

```math
 j_B=\min_{q\in Q}\mathbb E_{A:\,|A\cap B|=1}
 \frac{h_Q(w_A)-w_A\cdot q}{m^2+1}
```

with uniform conditional rows. Choose each minimizing point once, and let $r$ bound the paired rank on those columns. In particular take $r=b$ for an actual positive lift. For $1\le s\le k$, $3s\le m+1$ and any fixed $0\lt\epsilon\lt1$, a uniform $s$-set satisfies

```math
 \Pr_B\left[j_B\le (1-s/m)^2-\epsilon\right]
 \le r\,2^{-\Omega_\epsilon(s)}.                                    \qquad (15)
```

To prove it, choose $k-s$ fixed selector positions and a disjoint set of $4s-1$ positions uniformly as an ordered pair of sets. There is room since $k+3s-1\le n$. On the latter set take the two balanced layers, with the fixed positions adjoined to each row only. After averaging, permutation invariance gives exactly the uniform disjoint and singleton laws on $k$-sets against $s$-sets. On each restriction use (10) with the rectangle parameter changed to $\epsilon/2$, so the left coefficient is $1-\epsilon/2$ and the error per factor is $`2^{-\Omega_\epsilon(s)}`$. The same rank bound applies to every restriction.

Keep the columns in the event of (15), filling the rest with zero. Multiplying by this column indicator cannot increase nonnegative rank. Divide by $m^2+1$. On retained disjoint pairs the capped slack is at least $1-(s/m)^2$. On singleton pairs the original normalized slack is at most

```math
 \frac{2(s-1)(m-s+1)}{m^2+1}\le 2(s/m)(1-s/m)
```

since $s\le m/2$. The added term on the retained columns has conditional mean at most the threshold in (15). Both averaged laws have the same column marginal. Subtracting in the capped estimate therefore leaves at least $\epsilon/2$ times the retained fraction, giving (15) after adjusting the exponential.

On balanced splits with $s$ growing faster than $\log n$ but $s=o(m)$, every polynomial positive budget thus forces a normalized loss of at least $1-\epsilon$ on almost every such column for each fixed $\epsilon\gt0$ (apply (15) at half the tolerance). This is a bound on a numerical loss. Scaling the summand can make that loss large without a new inequality.

## Why the spanning-tree comparison fails

[The tree example](trees.md) gives a quadratic factorization for every subtour size and every translated tree column together. Root at the column's sign set and pay for a missing root with a sign mismatch. The single-omission minus double-omission surplus can reverse. The **actual sum** still has a face projecting onto the tree polytope on $N-3$ vertices. The corresponding near-cubic cost for it uses the indicated external preprint bound. The factorization and projection do not.

Compare [CROSS's layer](../comparison-scope/layer.md) at `82b8e1093f967fcc432a0040fd266a687dd0bd5a`. Two inequalities there suffice on one layer with a chosen completion. Its weighted surplus increases, and a constant price shift recovers the original entries. Even this repair can be disabled in (5). Use centered readings $N\deg_i(w)-2\sum_e w_e$, where degree means the incident price sum. They vanish on constant edge prices. Equation (5) holds with $U_s=2(s-1)(N-s)$ and $V_s=2s(s-1)$, both at least two. The same rooted factors, surplus reversal and three-leaf projection apply. A price constant over complete-graph trees is itself constant on edges, since exchanging two edges in any triangle and keeping all outside attachments fixed equates the two prices. Thus no translation constant on all target trees changes these defects.

## Comparisons and priority

These are author deductions. No priority or independent verification is claimed. Parent evidence includes the [negative faces](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/result.md) and [small-defect](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/small-defect/defect.md) records at `3fd99ebb189017c28d3c74b81a08be85f2eaead3`, the [prefix report](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2` and the [single-split audit](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-audit.md) at `09b64bef1871e1a1f9d278a7c80f05f67efc3b2e`. The edge probes change the weights in [BRIDGE's comparison](../scalar-records/blocks.md) at `9f502ec5368aaa2bdb8b3c03918d33f8b8bcf59e`. That comparison's overlapping recursive order tuples are outside the all-split theorem here.

[RED's contacts](../expanded-probes/contacts.md) at `559c7f292e3ab3e9477d54d11f54eb2fc6f5fd53` also combine separate local controls at additive cost. [COVER's parity construction](../conflict-cover/parity.md) at `c8b4ae67a7bdb1efe9e72d24947b448d7569e14b` gives a sharper explicit count on the fixed-layout test and addresses full ties for its chosen term. The fixed-layout cone here was published at `b621d6fa7a62ce89ef536a48787dd8c8b16b14f1` before seeing that comparison. The later relabeling extension is not an independent review. It uses the price cone and compressed neighborhood checks, with a single cost across all labelings.

I searched the program, cumulative and public indexes for paired slacks, price cones, parity menus, corruption, lopsided disjointness, permutahedra, virtual extension complexity and the tree comparison. The academic graph snapshot used S2AG CS v2 of 10 November 2026 and Crossref to arXiv links from July 2026. Local arXiv changes were covered through 29 December. I checked identifiers, reference and citation leads where resolvable, semantic matches and primary texts. Edition matches and incoming counts are search coverage only. A missed source or a more recent version could change attribution.

| Primary comparison and locator | What carries over | Local coverage and limits |
|---|---|---|
| [Braun, Fiorini, Pokutta and Steurer, v3](https://arxiv.org/pdf/1204.0957v3), Theorem 1 and Lemma 4, [journal](https://doi.org/10.1287/moor.2014.0694) | Sandwich rank and rectangle bound. The bounded two-layer maximum does not handle arbitrary column-dependent deficits directly. | 17 S2AG incoming leads and one Crossref lead |
| [Sinha, v1](https://arxiv.org/pdf/1711.10145v1), Theorem 1.3, [SODA 2018](https://doi.org/10.1137/1.9781611975031.104) | Lopsided lower bound with prescribed disjoint entries. See (7) for the ordered subfamily argument. | Nine incoming leads |
| [Göös, Jain and Watson, v1](https://arxiv.org/pdf/1604.07062v1), sections 4 and 5, [journal](https://doi.org/10.1137/16M109884X) | Specific parity rows and conflict graph. None of the upper bounds requires their hardness theorem. | 30 incoming leads |
| [Goemans](https://doi.org/10.1007/s10107-014-0757-1), Theorem 3 and following paragraph, linked in [the prefix proof](prefix.md) | Sorting network size and the permutahedron lift for the ordered cost vectors | 35 incoming leads |
| [Hertrich and Loho, v4](https://arxiv.org/pdf/2411.03006v4), Theorem 4.1, [journal](https://doi.org/10.1137/25M180130X) | Exact support networks imply virtual formulations. Here gate exactness only checks a set of prices and a separate linear certificate. | 12 incoming leads and 45 references under arXiv, journal coverage incomplete |
| Pelleriti and Pokutta, [arXiv v2](https://arxiv.org/pdf/2612.14834v2), [Hexagon v1](https://hexagonmath.org/pdf/2612.04008v1) | The ordinary numerical lower bounds lose seven and three logarithms respectively. See [the exact hypotheses](trees.md#comparison-and-precise-failure). | Separate hosts. The arXiv record was unresolved in S2AG. The local PDF and OpenAlex requests remained pending at handback. |

## Verification

[checks.py](checks.py) and [routing.py](routing.py) use integer arithmetic. Run `python3 -B checks.py` and `python3 -B routing.py` in this directory. These check identities, masks and finite examples. They do not compute nonnegative ranks or establish asymptotic results.

* The first script checks 565 prefix rows, 18,080 gaps, 65,280 swaps, the sign margins through $n=200$, 256 parity masks, 32,768 changes, 7,168 tree decompositions in each convention, 640 cap tests, all 65,536 orientation masks on four selectors, two full prefix orderings, the balanced identity through $\ell=49$ with $m\le300$, and 19,033 digit certificates.
* The second checks 5,552 balances including perturbed demands. Four relabeled examples with alphabet eight and two reduced-alphabet examples include multiple blocks, leaves, triangles, parallel edges and truncated neighborhood lists. The insertion network there checks the switch identities at small sizes. The size proof uses the asymptotically smaller sorting networks.
* [Scale.lean](Scale.lean), [Prefix.lean](Prefix.lean), [Moments.lean](Moments.lean) and [Gates.lean](Gates.lean) check the scaling inequalities, capped summation by parts, moment arithmetic and gate accounting given their stated premises. Use [the pinned command](cone.md) with each filename. Lean 4.19.0 with trust zero and warnings as errors reported only `propext`, `Classical.choice` and `Quot.sound` for the twelve declarations. The mass identity assumes the summed balance equations. The selection of multipliers, Farkas applications, combinatorics, probability and rank arguments remain hand proofs.
