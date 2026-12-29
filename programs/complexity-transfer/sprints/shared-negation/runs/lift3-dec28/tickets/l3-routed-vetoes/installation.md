# A routed system inside the same residual

**GUARD · reuse · candidate.** Here is a law with correlated switching of whole groups, fixed counts at each switch, an indispensable cancellation and a growing number of positions at which permissions can be added without changing the answer. It also admits a cheap test which follows the routes. All routes and indices used in sampling are hidden from the physical circuit.

## Fixed setting

Use the [revised brief](../../../../SPRINT.md#remaining-work-in-lift3-dec28) and [Lift2 comparison](../../reports/2026-12-29-003129-hour-one.md#one-fixed-comparison) with baseline `c060812c806717c8acbca153a2de1d39121b3dfc`. Fix the labelled four-regular ordered split graph, constants, trees, request order, matching and first-core singleton charge before choosing circuits. Put $`P=16v`$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$. A decision must accept all supersets $U$ of coherent binary edge-address rows and reject all subsets $V$ of common two-entry parity-table words. The gap is free. Count binary AND, OR and unary NOT gates once each, including complements and shared producers. Wires, inputs, constants, depth and fan-out are free. All implementations are deterministic nonuniform circuits.

Use the [reviewed pair](../l3-review-projections/review.md) at `e19221cea2f5b9a84a12e56f9555f32cd008740c` with its actual logarithmic catalogue. Let $`Z=\{F_-=0,F_+=1\}`$, $`X=U\cap Z`$, $`Y=V\cap Z`$. Let a bank consist of whole-cube positive pairs $`B_t\le A_t`$, with hits $`D_t=A_t-B_t`$ and veto count $`G=\sum_t B_t`$. The observation for the selected test is the raw word. In particular neither an input-dependent permutation nor a side choice, count, branch, offset or projection is supplied.

For lower estimates retain induced packing on the skeleton at every integer scale from ceiling log of its order to the full order, with a fixed covered fraction and positive expansion. Retain full Index lifting at $`q=2^{32784}`$ to rational degree and the connected odd Tseitin degree exclusion on the split socket graph, with the [same numerical conventions](../l3-independent-bins/result.md#comparison) as at `c80a2355b02ae48f859d9c97c5b211158f274afb`. Fix any price exponent $`a\ge8`$. Laws and constants may depend on the price, never on the chosen bank. All statements below hold eventually at every order.

## The two sequences and the carrier

Use the [equal-length installation](../l3-independent-bins/crossings.md#putting-the-two-directions-in-the-reviewed-residual) at `cccc4a98ef8371a9bebed30c497c1ae04fdd42ce`. Keep its left branching tree, long stem and three large expanding owner sets. On every permission assignment the active graph gives

```math
       C_R\ \lor\ (C_L\land Q\land\bigwedge_i D_i^{\rm small}). \qquad (1)
```

Here $`C_R`$ is always failed in the experiments. The two necessary sequences have length $`h=\Theta_a(P/\ell)`$ each, one on the external small systems and one internal to $Q$. Both are conjunctions of direct problems of logarithmic order. We change **only the permission settings inside** $`C_L`$. The whole installation remains in $Z$. A success supplies a coherent physical row. At failure the closed affine equations imply covering edge tables with the prescribed charge, even with the exterior padding full. This is the [joint placement](../l3-weak-guards/law.md#install-three-large-pieces-alongside-the-sweep) at `f66132a6eb37430e34608bad61d558f500c8b1bb`. In particular, the stem still permits a missing equality outside any catalogue region, and prevents a locally supported success with the exterior zero.

Recall [the direct model](../l3-product/product.md#the-map-and-constants) at `86682b0a0c758623998ecc4f32f4378a58c4789a`. Each enabled label tuple at a socket has one individual raw permission port. Unit feasibility means choosing binary coefficients on enabled tuples with total one at the anchor and equal marginals for each label on each edge. Connectivity forces total one at every socket. Zero demand always works with zero coefficients.

In the socket expander of $`C_L`$ take a simple path of linear length. Its existence follows by depth-first search. When a third of the vertices have finished, their boundary meets only the current stack, which therefore has linear size by expansion and bounded degree. The stack is a simple path. Socket expansion follows from [cycle rounding](../l3-review-band/placement.md) at `eaf79faedb8adf3edb909bf08cb5a9e0538ff0e5`. Use zero on all incidences away from the path, including chords, and zero tuples elsewhere. The path positions can be fixed before all draws. Their successive transition tables depend on the raw word. Position labels are part of the fixed host.

## Route and payload switches

Choose constants $`0\lt\beta\lt1`$ and integer $`d\ge2`$. Set $`w=\lfloor P^\beta\rfloor`$ and $`m=\lfloor cP/(dw)\rfloor`$ with $`c\gt0`$ sufficiently small. Use $m$ groups of $d$ factors of $w$ independent fair bits $`x_{ijk}`$ each. For each group use two further payload banks of $w$ bits, with parities $`p_i^0,p_i^1`$. Choose them uniformly subject to $`p_i^0+p_i^1=1`$. Choose independent fair mask bits $`r_i`$ and a fair final offset $e$. All sums in this part are in the binary field. Define

```math
 \begin{aligned}
 s_i&=r_i+\prod_{j=1}^d\left(\sum_{k=1}^w x_{ijk}\right),\\[0pt]
 F&=e+\sum_{i=1}^m\left((1+s_i)p_i^0+s_i p_i^1\right)\\[0pt]
  &=e+\sum_i(p_i^0+r_i)+\sum_i\prod_j\left(\sum_k x_{ijk}\right). \qquad (2)
 \end{aligned}
```

Thus one route bit controls a whole payload bank. It is the output of the switches. It is never a permission bit. Toggling the mask or changing a factor parity when all the other factors are one exchanges the bank used. This changes the answer while preserving every local list size.

Carry three bits $`(s,y,a)`$ on each path edge together with a tag bit. All other label coordinates are zero. Initialize at $`(1,0,0)`$. For each group use the following successive affine updates. A switch bit $b$ is fixed in its local table, so multiplying a state coordinate by $b$ is linear on that table.

1. For each factor start with $`y=0`$ and update $`y\gets y+b s`$ at each of its $w$ switches. After the factor put $`s\gets y`$ and reset $y$ to zero.
2. At the mask update $`s\gets s+r_i`$. At each first-bank switch update $`a\gets a+b(1+s)`$ and at each second-bank switch use $`a\gets a+b s`$. Reset $`(s,y)`$ to $`(1,0)`$ for the next group.
3. At the end require $`a=e`$. The chosen final parity thus requires $`F=0`$.

Use all eight input states for each update, with its uniquely prescribed output. For each state transition allow the consecutive tag pairs $`00,01,10`$. These are exactly 24 tuples. A packet adds all eight tuples for tag pair $`11`$ on the same transitions. There are $`n=mdw=\Theta(P)`$ factor switches. Give their packets any order fixed independently of the switch bits, even a random order. Add the first $J$ packets at uniform $`J\in\{0,\ldots,n\}`$. Put spare identity transitions before and after the series with the original three tag pairs. End tags are zero. There are $`O(md(w+1)+mw)`$ positions, fitting the path. Every actual port changes with at most one factor bit once the exterior and the packet order and length are fixed. Conditional on $J$ all switches at each site have the same count for either bit. The $`C_L`$ count varies by $`8J`$ over the prefix experiment.

An individual added packet can participate in a success. Run the prescribed states, put tag one on both edges of the selected transition, and zero elsewhere. Its neighbors use $`01`$ and $`10`$. These are extra permissions in the active system. The proof uses no assumption of unique tags. The positions with packets do not need to be identified to evaluate the state transitions.

## A forced cancellation and exact projection

Just before initialization put three sockets on the path. The first forces the intervening edge label zero. The next has precisely the scalar pairs $`00,10,11`$ with no other enabled coordinates. The following socket forces the shared label one and starts the prescribed state. For coefficients $`u,v,z`$ in the displayed order the four marginal equations are

```math
        u=1,\quad v+z=0,\quad u+v=0,\quad z=1 .
```

All three coefficients must be one. Any one deletion causes failure. In particular looking for individual tuples matching both neighboring pins would delete everything on **every** successful trial. This tests the first failed premise in [ordinary tuple pruning](../l3-independent-bins/dimensions.md#collapse-of-the-data-layouts).

On every other path edge take the state bits of its labels and sum them with the corresponding binary marginal coefficients. The resulting vector is common to the two ends. Each local affine state update is satisfied on these vectors because total one preserves its constant term. Thus the unique propagated state sequence is necessary even if some coefficients cancel or some tags disagree at the level of individual tuples. Conversely, at $`F=0`$ take that sequence with all-zero tags, all three marker coefficients and one tuple everywhere else. Unit feasibility holds. This proves $`C_L=1`$ exactly at the even sign.

## One pair of laws on the two closures

Each of the two sequences starts full and successively replaces one fresh system by an independent coherent row of its hard law. Choose a uniform post-step index in each sequence. The corresponding failing substitution replaces only the current fresh system by a column of its failing law, leaving all preceding and exterior choices unchanged. By the [hard-law proof](../l3-independent-bins/crossings.md#why-both-drops-are-necessary) choose the logarithmic size constant large enough for directed positive-test error $`P^{-8}`$ at price $`P^a`$. Auxiliary right and data prefixes may retain their independent broad distributions. Use independent draws for this exterior and (2).

* $\mu$ takes both successful steps and the law of the carrier conditioned on $`F=0`$.
* $`\nu_R`$ takes both successful steps and the carrier conditioned on $`F=1`$.
* $`\nu_1,\nu_2`$ keep the carrier at the even sign and substitute one failure in the indicated direction.
* Use $`\nu=\nu_R/2+\nu_1/4+\nu_2/4`$.

These distributions belong to $X,Y$ respectively by (1). Both signs of the carrier have probability one half before conditioning, even given the packet order, prefix length and both sequences. No conditioning changes the distribution of $J$. For any one positive pair $`B\le A`$ of the allowed price the hit $`D=A-B`$ satisfies

```math
 \mu D-2\nu D \le
       \tfrac12(\mu D-\nu_1 D)+\tfrac12(\mu D-\nu_2 D)
       \le 1/h+P^{-8}. \qquad (3)
```

Indeed the directed estimate applies to $A$ on each fresh system. The substituted veto is at most the veto on the preceding full state of that system. Its drops along a sequence with the other trajectory fixed sum to at most one. This argument uses the two separate one-direction estimates. The previous simultaneous-drop charge would require different negative weights.

## A physical escape from hiding the routes

Require the fixed one pins of the subinstallation, including the three cancelling permissions and the inactive zero tuples. The marker may use the displayed fixed combination in the proof of soundness. On the state path compute reachability from its initial state to an allowed terminal by taking ORs of a previous reachability bit AND the corresponding raw transition permission. Use just zero tags. This requires $`O(P)`$ positive gates, shared across **all** possible routes. On an arbitrary hit this gives a real witness, whether or not a switch has one legal orientation. No traversal outside a fixed carrier path is needed for this particular calculation.

On both sequences use [the equalized joint count](../l3-independent-bins/crossings.md#diagonal-escape-on-exactly-these-laws) with step $`D_*\ge w_0`$, where $`w_0=\lfloor c_0\ell\rfloor`$ is the small clipping width. Repeat each system's full-permission AND $`D_*-d_i`$ times alongside all active raw permissions, where $`d_i`$ is the fixed loss going from the top to a row. The count $W$ on positive cells is $`W_{00}-D_*(i+j)`$. Choose the bin of width $`w_0`$ starting at $`W_{00}-D_*(h+1)`$. Compute true success of every small system inside that bin by its local positive clipping and an outside prefix table retaining all marker copies. Use the overflow as veto. OR it into the acceptance together with the lower cut AND the successes, pins and carrier reachability test.

The small-system cost remains $`O_a(P^3)`$ gates per test. In particular each local success of ordinary cubic cost on at most $`H\ell`$ variables has at most $`P^{1/2}`$ cleared subsets per local cut for $`c_0\log_2(eH/c_0)\lt1/2`$ and $`c_0\lt H/2`$. The individual outside counts cost $`O(P^2)`$ each. Every hit restores a successful subinstallation below the word, hence avoids **all** $V$. Exactly the central $h$ cells hit on the positive grid. Thus (3) is sharp in order, with $`\alpha=1/h`$, $`b=1`$ and zero individual penalties. The construction ignores the growing extra packets.

[Route.lean](Route.lean) checks the marker, affine projection and state identities. [switches.py](switches.py) checks 2,048 odd projections, 12,800 correlated route changes and 1,793 tag witnesses. The graph placement, probability estimates and gate count are hand arguments.
