# A joint selector for sparse veto counts and paths with hidden ends

**GUARD · reuse · candidate.** Work on the [fixed physical graph and both full closures](installation.md#fixed-setting). The following constructions are independent of the three lower inputs. They use no route labels or random gates. In particular they need no assumption about the cost of a response in [the obstruction](persistence.md).

## Select only the levels that matter

Suppose a bank of positive pairs $`B_i\le A_i`$ is given. Put $`G=\sum_i B_i`$, $`H=\sum_i A_i`$. Assume the producers and all needed positive count thresholds cost at most $`P^6`$ jointly. Let $S$ contain $`b=O(P)`$ veto levels selected in advance, possibly with large gaps or all near the top. Define the correction to be $`G\in S`$ and $`H\gt G`$. Assume it vanishes on $Y$. Then **one circuit** rejects $V$, accepts $`U\setminus X`$ and accepts all of $X$ covered by the correction, for at most

```math
 \left\lceil\log_2\big(1+\lfloor P/w\rfloor+b\big)\right\rceil
 \qquad\text{NOTs},\qquad w=\lfloor c_0\ell\rfloor. \qquad (12)
```

The rest costs $`O(P^{7/2}\ell^2)`$ beyond the bank. Thus coverage of all $X$ would give the upper midpoint for $`b=O(P/\sqrt\ell)`$ and upper endpoint for $`b=O(P/\ell)`$, at the literal $`P^8`$ cap. For $`b=o(P)`$ the saving would be $`\log_2(P/(P/\ell+b))-O(1)`$. This is an exact coverage implication independent of the relative-margin argument for laws.

To see this, set $`f(g)=\#\{s\in S:s\lt g\}`$, $`q=\lfloor |x|/w\rfloor`$, $`j=q+f(G)`$. All cuts of $j$ are positive, using the raw weight cuts and the $b$ predicates $`[G\gt s]`$. Use the [reviewed selector](../l3-review-projections/review.md#paying-for-the-two-outputs-together) at `e19221cea2f5b9a84a12e56f9555f32cd008740c` on this range. Pad to a power of two. At each depth split the active intervals with their positive midpoint comparisons. OR all right children, invert once to mask each parent's left child, and share this one NOT across the level. Exactly one leaf is active.

At that leaf, for each $`s\in S`$ compute

```math
       [G\ge s]\ \land\ [q+f(s)\ge j]\ \land\ [H\ge s+1]. \qquad (13)
```

The first two cuts together specify $`G=s`$, since $f$ increases strictly just beyond $s$. OR over $s$ and gate by the leaf. Computing these terms for every possible leaf is quadratic in $P$ given the thresholds. Sparse levels pose no ambiguity.

For each local increasing predicate $D$ of the reviewed pair, use the same positive local cuts of local raw weight plus $`wD`$, append every outside raw bit once, then append $w$ copies of each $`[G\gt s]`$. The final count is $`|x|+w f(G)+wD`$ even if the bank reads all the same raw inputs. At the active leaf its cut at $`(j+1)w`$ is $D$. No copy of a bank predicate is recomputed on a locally cleared input. The [reviewed local calculation](../l3-review-projections/review.md#paying-for-the-two-outputs-together) applies with the same sufficiently small $`c_0`$, at most $`P^{3/2}`$ predicates and count length $`O(P\ell)`$. The cost including all count tables is as stated. Form the output

```math
                  F_-\ \lor\ (F_+\land {\rm correction}).
```

Both projections use those same levels of NOTs. On $U$ the upper projection is one, on $V$ the lower projection is zero, so the only obligations for the correction are on $X,Y$. This proves (12).

### Cross an interval even if its first count is unlisted

There is a stronger transfer with overhead $`O(P^{7/2})`$. Order $`S=\{s_0\lt\cdots\lt s_{b-1}\}`$ and choose thresholds $`v_0\le\cdots\le v_{b-1}`$. Use as correction $D$ the union of

```math
                   [G\le s_i]\ \land\ [H\ge v_i].
```

Require only that this union miss $Y$. For $`v_i=s_i+1`$ it covers every hit whose interval of thresholds contains a listed level, even when $G$ itself is unlisted. Thresholds $`v_i=s_i+1+c`$ tolerate up to $c$ simultaneous individual errors at **every** negative. For any list of integer pairs of thresholds, dominated terms can be dropped to give the displayed ordering.

The cut at $`2i+1`$ of $`2 f(G)+D`$ is

```math
          [G\gt s_i]\ \lor ([f(G)\ge i]\land[H\ge v_i]).
```

Indeed when $`f(G)=i`$, the first eligible threshold is $`s_i`$ and it has the smallest remaining requirement on $H$. At $`f(G)=b`$ there are no eligible thresholds and $D$ is zero. Even cuts are immediate. Apply the [shared sum of ranks](../l3-moving-schedules/fusion.md#positive-production-with-all-thresholds-shared) at `d0d9a4dd08e764bf50db06a1d90981dd4a2d43a0` to $`2 f(G)+D`$ and the positive cuts of $`2q+F_\pm`$. Taking the maximum of $`2 f(G)+(2q+F_-)`$ and the minimum of $`2 f(G)+(2q+F_+)`$ and $`(2 f(G)+D)+2q`$ yields twice the common rank plus the desired answer. This costs quadratic addition tables above the reviewed $`O(P^{7/2})`$ price and uses (12). This form only requires thresholds at the specified pairs. The literal score selector (13) is useful when a hit outside a particular set of counts could be unsound.

## A score on the unmodified binary host

Here is a source of such banks. We give a single positive pair **per chosen score** with $`O(P^3)`$ gates, exact for the binary affine test at that score, sound on all $V$. The score counts only local flags at the vertices where ambiguous paths branch. There can be arbitrarily many controls, long paths and disjoint cycles. Even the set of branch vertices can change with the input.

For each vertex take the binary affine hull of its enabled four-bit stars, empty for an empty list. This is a table of 16 positive flags, by enumerating odd sums. An assignment of one point per vertex with equal bits at the two ends of every edge suffices for the test. A coherent row witnesses it on $U$. On a subset of a covering table column, every point obeys the local charged equation because a two-entry binary table is affine. The sum of these equations cancels every edge and contradicts the first-core singleton charge. This proves soundness on all $V$ as in [the affine argument](../l3-window/proof.md#model-and-consequence) at `eeb35dde75116c6810c5b5b0054146a5b5e6c319`.

**Table consistency.** Simultaneously retain each point which has a point with the same bit at the neighboring vertex on every edge. Take $16v$ rounds. This reaches a fixed point $`E_u`$ at each vertex $u$. Every nonstationary round deletes a point. Each updated table is an intersection with inverse images of affine projections and remains affine or empty. Keep a positive guard requiring nonemptiness everywhere. Projections now agree at both ends of each edge. Also, for **each** vertex, require that at least one of its possible pins to a single point passes the same nonemptiness test after rerunning the rounds from these tables. Pins intersect the old table with the indicated singleton. These are only necessary tests so far. Every full solution survives with its own pin. One run costs $`O(P^2)`$ gates and all trials $`O(P^3)`$.

An edge is ambiguous if its projection has both bits. On the ambiguous graph compute its 2-core by repeatedly retaining edges with at least two remaining incident edges at each endpoint. This takes $`O(P)`$ rounds of positive local tests. Call a vertex with at least three core edges a branch. Its core incidences will be called terminals. Ambiguity, core and branch flags are all positive. The noncore ambiguous edges form trees attached in at most one place to the core. Off the ambiguous graph every bit is fixed and already agrees. On a tree one can extend greedily from any indicated supporting point, by consistency. In a component of the core with no branch there is only a cycle. Pin a cycle vertex using the successful pin trial. The remainder of that ambiguous component after removing the pinned vertex is a forest, with edges to the pin already fixed by the trial. Extend greedily there. Thus these components need no other decisions. This proof does not require the trials in different components to choose compatible values on ambiguous edges between them, since such edges would join the components.

**Which equalities can be relaxed?** Write $`W\subseteq\mathbb F_2^{E}`$ for the image of all local homogeneous variations under the map taking the difference of endpoint bits at each physical edge. A local variation is a difference of two points of the fixed table $`E_u`$. These form a subspace whenever the nonemptiness guard passes. Start with no marked edges. Repeatedly mark an edge $e$ if some difference at one endpoint toggles $e$ and every other toggled edge is already marked. Enumerate pairs of points and AND just the required old marks. The closure takes at most the number of edges in rounds and $`O(P^2)`$ gates.

Inductively the unit vector of each marked edge lies in $W$. Subtract previously available unit vectors from the image of the indicated local difference. Consequently one may ignore **all** marked equalities simultaneously. Any assignment of table points satisfying the remaining equalities has error supported on marked edges. Its error is in $W$ by summing the units with those coordinates. Adding a preimage of that error preserves membership in the affine tables and fixes all equalities. Local repairs may overlap. There is no disjoint-path assumption on their supports.

All ambiguous tree edges are marked. Proceed in order of leaf deletion toward the core. At a deleted leaf the two possible values of the remaining edge have supporting points. Their difference is zero on every fixed edge, and the other ambiguous edges are already marked. This proves the claim by induction. The same argument handles components with no core.

**What traverses a path?** Split the remaining core with branches into maximal paths with terminal ends, allowing two different incidences of the same branch as ends. At each interior vertex the projection of $`E_u`$ to its two core coordinates is an affine plane or an affine line projecting onto both bits. In the plane case both core edges become marked by the rule above, since differences can toggle either alone on the core. In the line case the bits have a unique fixed parity and a difference toggles both, propagating any mark in either direction. Thus each path has all edges marked, or all unmarked and a single parity between the terminal bits. A direct edge between terminals has parity zero if unmarked.

At a branch keep its table on the terminal coordinates. Drop every marked path. For each unmarked path enforce its one parity between the two terminal bits. This smaller system is feasible exactly when the original one is, subject to the guards. Necessity follows by projection. Conversely, choose extensions of the accepted branch points, follow all unmarked paths using their bijections, and take arbitrary available points inside dropped paths. Handle pure cycles as above. All fixed incidences agree. Any remaining errors on trees and dropped paths are marked, so simultaneous repair completes the assignment.

## All endpoints and both signs at one score

Count the following positive signals. At each vertex emit one branch flag, the 16 table flags AND the branch flag, the four terminal flags and the four terminal flags AND their corresponding edge marks. Their sum $T$ obeys

```math
             r\le T\le 25r, \qquad
             r=\#\{\text{branches in the ambiguous 2-core}\}. \qquad (14)
```

At a selected score $s$ the cut at $s$ omitting one counted flag equals that flag's complement. All such tables cost $`O(P^3)`$ even by separate prefix counts. Thus we have the exact signed branch status of every vertex, terminal status of every incidence, all branch tables and both signs of the mark at every terminal. Every conditional operation below is implemented in positive gates using these wires only where valid.

Start at each possible terminal that is present and unmarked, with initial bit zero. Traverse its edge, keeping only core edges. On arrival at a branch record the incoming incidence and bit and stop. At any other vertex take a different core edge and transmit each output bit supported by some surviving point with that input bit. All continuations use positive table entries, the positive core flags and the branch or nonbranch wire. There is exactly one next edge at an interior vertex, and its bit is unique by the path argument. From a branch incidence the path must terminate, since a repeated interior cycle would require an entry vertex with three core edges. There are at most the number of physical edges many steps. A direct edge simply transmits zero. The arrival bit is exactly the desired parity. A return to the same branch still uses two distinct incidence variables.

Use Boolean reachability on directed edges and the bit, at most $`O(P)`$ states with constant outgoing degree, unrolled for $`O(P)`$ steps from each of $`O(P)`$ starts. Keep arrival flags by OR. The total is $`O(P^3)`$. For each start there is exactly one active option among the possible destination and parity pairs and a dummy option for absent or marked starts. The dummy has a positive wire by the counted flags. Thus even the negative literal of a particular option is an OR of the others, still within cubic cost. No assumption of a known matching is made. In particular no sum over all candidate paths enters (14).

Use one variable per potential incidence. At each genuine branch impose the projected table with a constant-size list of affine equations from its signed finite table. Impose at most one further equation per potential start using the selected destination and parity, or a tautology for a dummy. All coefficient bits and complements are positive functions of the supplied rails. There are $`O(P)`$ rows and variables. Use ordinary binary elimination with both orientations of every wire, including pivot and consistency bits. Updating a row at each of linearly many pivot positions costs quadratic size per incoming row and cubic overall. No NOT is used in this representation.

Let $`C_s`$ be the result AND the guards. Set

```math
          B_s=[T\gt s],\qquad A_s=B_s\lor([T\ge s]\land C_s).
          \qquad (15)
```

These are whole-cube positive circuits, of cubic joint size. When a guard fails, including empty lists, the affine test must fail. At $`T=s`$ with all guards true the path proof gives exact affine feasibility. Thus (15) hits **every** positive with that score and no negative anywhere. All $`O(P)`$ possible score pairs together cost $`O(P^4)`$ gates by repetition.

## Changing the alternatives after the laws

One may first apply any positive filter to the raw word, with output a subword. For example omit some anchored choices, or retain a star only if a separate local test supports its use. Use its own tables, core and (14) for this alternative. Hits remain sound on $V$ by downward closure. On positives, a surviving coherent witness suffices. A separate choice can even follow each of several proposed patterns of raw access. All gates used to form each filter are paid.

At most $`P^2`$ such alternatives of price $`O(P^3)`$ each, including their chosen pairs, fit in $`O(P^5)`$ positive gates. All veto and acceptance thresholds cost another $`O(P^4)`$ gates by unary counting. For any laws chosen first, let $\alpha$ be the positive union mass at $b$ selected counts of their **actual** $G$. The individual penalties vanish on $V$. Thus a selected pair has relative margin at least $`\alpha/b`$. This uses only a subset of the allowed $`P^6`$ price eventually. If for every $\mu$ there were such a construction with $`b/\alpha\le D`$, the [relative receiver](../../reports/2026-12-29-014629-two-laws.md#from-a-relative-margin-to-the-literal-cap) at `286ea4a5045cc5bb4b229b3f4002f02ecc89fc5b` would use $`O(PD)`$ trials and quadratic counting. For $`D=O(P)`$ this costs $`O(P^6D+P^2D^2)`$ plus the reviewed work. At $`D=O(P/\sqrt\ell)`$ or $`O(P/\ell)`$ even a literal seventh power suffices eventually, with respectively the upper midpoint or endpoint. No uniform premise of this kind has been proved.

With the identity filter, if positive mass $\gamma$ has at most $R$ branches, selecting the $`25R+1`$ scores in (14) gives margin at least $`\gamma/(25R+1)`$. This works for **every** negative law at once, including negatives outside the installation. A stronger exact statement holds for any list of $t$ occupied scores, however large or separated. Take one pair per listed score. At any listed positive score its veto count is the number of strictly smaller listed scores. Apply (12) with $`b=t`$. The result costs $`O(P^4)`$ gates and rejects all $V$. It accepts every $U$ outside the reviewed residual and every positive residual word with a listed score. It reaches the corresponding savings in (12) on this restriction for any fixed degree above four, at all sufficiently large orders. The comparison with arbitrary laws requires covering all remaining failures.

## Why this does not give uniform coverage

Pick an edge $ab$ of the host. Fix just one star at each of $a,b$, with a one on this edge and zeros elsewhere. At every other vertex allow all combinations on a growing set of edges disjoint from $a,b$ and zero elsewhere. Each word contains the same coherent assignment. The free-boundary tests all pass. The unit response at $a$ fails even with all vertices present. An odd choice there contributes one on $ab$, and the even requirement at $b$ contributes zero, including if $b$ is omitted. Thus every word lies in $X$ for the actual reviewed catalogue.

All these tables are already affine and consistent. Their ambiguous graph consists of the growing set of edges, all of which are marked. Add the edges one at a time, ending with the graph induced away from $a,b$. There are linearly many branches at the end. For example removing two vertices of the four-regular host removes at most eight edges, so the final edge count minus vertex count is linear, and peeling does not reduce this difference.

The sum of $`\deg-2`$ on core vertices increases by at most two per added edge. Indeed half this sum equals edges minus vertices plus the number of tree components of the ambiguous graph including isolated vertices. Leaf deletions preserve this expression, and adding an edge cannot increase the number of tree components. Core degrees only increase, and new vertices of core degree two have zero excess. At most two units of branch excess can thus be added per step. Old branch tables change only at the two endpoints. With all marks true on ambiguous edges this bounds the increase of (14) by an absolute constant. Hence there are $`\Theta(P)`$ distinct scores on this sequence in $X$. A uniform choice of one representative per distinct score prevents any sublinear list catching constant mass by the identity score. A positive test of the common row handles the entire example. The missing implication is a general way of selecting filters or veto levels which also handles the cases without such a common row.

## Provenance and coverage

The table rounds follow [Mackworth, pp. 104–106](https://www.cs.ubc.ca/%7Emack/Publications/AI77.pdf#page=6). For the pin test compare [the definition of singleton arc consistency on p. 4](https://arxiv.org/pdf/1704.06215#page=4). Here it suffices that **some** value per vertex passes the individual trial. We do not require a fixed point of singleton trials. The underlying graph reduction is the standard kernel of the 2-core as in [Ding, Lubetzky and Peres, Section 2.1](https://arxiv.org/pdf/1202.6112#page=4). The deduction here is the use of positive unit-error marks to recover hidden partners and both signs at a score linear in the **actual** branch count, followed by joint selection with the two projections. Neither the pins nor the graph definition alone supplies that gate bound.

[Branches.lean](Branches.lean) checks the unit-vector induction, simultaneous repair, parity under the bit-support hypotheses, omission and the sparse jump in (13). [branches.py](branches.py) checks 307 affine tables, 13,120 path cases, 3,072 graphs with 172 directed returns to the same vertex, 16,384 single-edge additions 196,608 selector cases and 324,408 interval cuts. The general decomposition, the positive implementations and the asymptotic accounting are hand proofs.
