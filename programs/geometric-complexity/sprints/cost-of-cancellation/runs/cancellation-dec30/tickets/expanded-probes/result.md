# One pair for all the prefix neighborhoods and all the parity scores

**Candidate for [faces](../../../../../../OBLIGATIONS.md).** Use $`D=n(n+1)/2`$ singles and distinct products, $`n\ge5`$. Count the inequalities of real lifts of two nonempty polytopes, with affine equations free. All tests below use the **same** pair fixed first, $`C_n+Q\subseteq R`$, with one preimage per sum across all prices. The support test is $`h_R-h_Q=h_{C_n}`$. A full tie also requires $`F_R=F_{C_n}+F_Q`$ at the price. A projected tie requires this equality after the specified linear projection. These last two tests do not require every pair of arbitrary maximizing labels to subtract correctly.

There is a single pair with $`O(n^3)`$ positive and $`O(n^2)`$ negative inequalities giving the following guarantees simultaneously.

| Prices | Guarantee |
|---|---|
| All eligible prefix splits, all order tuples, all perturbations of sum norm less than four | Full ties and values |
| All graphs of independence number at most two, conflict penalty $`L`$ and perturbations of sum norm less than $`L`$ | Full ties and values |
| One fixed bounded-degree parity layout, all its simultaneous menus, every penalty $`L\ge n^2+1`$ | Values |

For the balanced layouts below, the last line fails even the **projected** tie at every menu. There are numerical errors arbitrarily close to each such price. This last assertion is about the displayed pair. For redesigned pairs, the [nested layout bound](parity.md#a-single-price-with-many-surviving-negative-vertices) gives a separate necessary cost inside **one** exact projected winner.

## Which obstruction survived

* The [original intersection](intersection.md) misses the two-clique value one by a factor at least $`n/8`$ for equal sides. Its [unit boundary](boundary.md) has an exact list criterion. At least two selectors require the split plus exactly one more label somewhere on the list. A maximal eligible split of that kind still has a false tie. The [strengthened branches](intersection.md#open-radius-four-at-the-original-order-of-cost) repair this issue.
* The first two lines together cost just $`2n`$ on the negative side by [matching switches and the triangle restriction](switches.md). Even one order per balanced split forces $`n-O(\log^2 n)`$ negative inequalities for polynomial positive budget. With [points varying by column](columns.md), the normalized conditional mean deficit must exceed $`1/4`$ on all but an exponentially small fraction of columns of a linear-size trace in that test. These lower bounds allow large losses on a cheap cube.
* On a [balanced parity layout](parity.md) one common point of **every** original split relaxation scores $`grt/(4n)`$ against the correct $`k-1`$, where $`k`$ is the number of base vertices. Correcting these values is inexpensive. Preserving projected ties recovers the base graph through the two residual bits on each edge, even on an individual prescribed menu. With polynomial positive budget, the specified nested layout forces $`\Omega_p(n^2/\log\log n)`$ bits of vertex index on that single projected negative face. Arbitrary common addition preserves the defects of the original pair and does not remove this necessary vertex cost. A redesign can change which prices fail.
* The [shared display](display.md) compares two size-four matching winners and the two cubic completions on exactly 3,003 coordinates. The latter have 96 and 8,975 winning readings with identical projected choices. The fixed three-test control costs at most 27,100 inequalities. Adding 360 silent intervals on both sides multiplies winning vertex counts by $`2^{360}`$ at the centers. It leaves the support difference unchanged on all prices. This is a finite control only.

## Direct check of the third line and its ties

The scalar mechanism is the [binary mask control](../paired-slack/conflict.md) at `b621d6fa7a62ce89ef536a48787dd8c8b16b14f1`. Here is a direct scale bound and a check on a spurious point through the combined positive lift.

Use the notation of [the parity test](parity.md#the-tests), $`d=grt`$, $`B=k-1`$. Let $`\mathcal S\subset[0,1]^d`$ be the cited relaxation at scale one in every slot. Explicitly, take a probability distribution at each vertex on its local charges and incident coefficient choices. The mask entries are the mean local truth table. Equate both coefficient-bit marginals at the ends of each edge. Require the charge marginals in a slot to be those of a distribution on odd strings. A unit flow on a layered two-state parity graph does this by starting at zero, ending at one and recording the flip probability per layer. Path decomposition proves the marginal condition. All valid menus occur. This costs $`O(d)`$ inequalities at fixed degree. Every $`s\in\mathcal S`$ has sum $`d/2`$ since each local truth table is half full.

Put $`e=\sum_j\min(s_j,1-s_j)`$. If $`e\lt1/2`$, coordinatewise rounding gives a valid menu. Indeed the expected Hamming distance of each local table from its rounded table is the corresponding part of $`e`$. The rounded table has probability greater than one half, and its local choices are unique by evaluating the affine parity test on zero and the individual input bits. The resulting majority bits agree at the ends of each edge by the marginal equations. Within a slot the expected number of differing charges from the rounded charges, under the flow distribution, is at most $`e`$. If the rounded string were even, every odd string would differ in at least one charge. This proves the assertion without assuming a global joint distribution on the table choices.

Use $`M=n^2`$, $`L_0=n^2+1`$ and the linear reading $`Tz=2z-(2/d)(\sum_j z_j)\mathbf1`$ in cross coordinates. Take

```math
 Q_g=M\pi^\top T^\top[-1,1]^d .
```

Let $`R_g`$ consist of points $`y`$ in the box $`[-4M,1+4M]^D`$ with $`u\cdot y\le0`$ and

```math
 (L_0u+\pi^\top s)\cdot y\le B+Md
 \quad\text{for every }s\in\mathcal S.                         \qquad (1)
```

Dualizing the maximum over the nonempty bounded lifted relaxation costs $`O(d)`$ inequalities for the dual signs and objective bound, plus equations. The total including the box is $`O(D)`$. This uses ordinary linear programming duality. The printed constants have $`O(\log n)`$ bits at fixed degree, with shared sums for the dense reading. This is an inequality count, without a bound for support evaluation.

The negative support here is $`M\sum_j|2s_j-1|=M(d-2e)`$. When $`e\lt1/2`$ the target support at this fractional test is at most $`B+e`$ by rounding and the unit cube bound. Otherwise it is at most $`d\le2Me`$. Thus $`C_n+Q_g\subseteq R_g`$, including the box and primary constraint. At a binary menu $`w`$ the unique negative optimum is $`q_w=M\pi^\top T^\top(2w-\mathbf1)`$. Equation (1) is tight on the winning sums. The primary constraint gives the same conclusion at every $`L\ge L_0`$.

In fact for **any** cube point $`x`$ with $`u\cdot x=0`$ and $`w\cdot\pi x=B`$, the sum $`x+q_w`$ belongs to $`R_g`$ and wins. Relative to $`w`$, the gain in the score on $`x`$ at $`s`$ is at most $`\|s-w\|_1`$, while the score on $`q_w`$ decreases by exactly $`2M\|s-w\|_1`$. This is why a correct scalar certificate can leave room for extra winners.

## The same false winner after combining the tests

Combine this pair with the [strengthened switch pair](switches.md) using [the shared variable construction](contacts.md#combining-local-pairs) at `559c7f292e3ab3e9477d54d11f54eb2fc6f5fd53`. Its negative term is the sum of the two negative terms. The positive witnesses test both memberships at the **same** $`x`$. The inclusions proved there give all three rows of the table, including all unperturbed and perturbed contacts in the first two rows.

Suppose $`n=gr+t`$, $`gr\le t\le2gr`$ and $`r\ge2\Delta_K+4`$ where $`\Delta_K`$ is the maximum degree of $`K(G)`$. These conditions hold eventually for the nested graphs when $`g=\lfloor n/(2r)\rfloor`$ and $`t=n-gr`$. The counting proof uses only $`gt=\Omega(n^2/r)`$ at this substitution.

At a parity price the incident-total classifier in the switch pair picks precisely the selector labels. Indeed the conflict degrees are $`t-1`$ on selectors and between $`gr-r`$ and $`gr-r+\Delta_K`$ on payload labels. The mean degree is at least $`(t-1+gr-r)/2`$, at least one above every payload degree by the assumptions. It is at least $`(gr/n)(r-1-\Delta_K)\ge1`$ below the selector degree. Multiplication by $`-L`$ reverses this comparison. At most $`n`$ total binary reward per label cannot reverse it again. All switch signs are strict.

Take a true winner occupying a slot with all $`k`$ local labels, including the losing one. Choose an accepted occupied label $`a`$ and another **unaccepted** label $`b`$ in its clique. In the unshifted reading turn on just the single $`b`$ and its cross pair with the occupied selector, leaving every other coordinate unchanged. Call the result $`x`$.

* The point has zero charged conflict and the same binary reward $`B`$, so $`x+q_w`$ is a positive winner for the mask control.
* At the optimal switch vector it is in the count-one branch naming the occupied selector. Pairs still obey both endpoint bounds, and its cross row is the payload single vector. The original winning word has at least three active bits, so one unchanged triple still witnesses the extra triangle restriction. Hence the switch membership also holds with its maximizing negative point.

Consequently the combined positive face contains this sum. Both negative optima are unique. In the projected target face the two cross coordinates for $`a,b`$ in the chosen slot sum to at most one. Their sum on $`\pi x`$ is two. Perturbing the price by a small positive $`\epsilon`$ on each of these two coordinates keeps the negative optimizers by strict signs. The true score rises by at most $`\epsilon`$ while the support difference rises by at least $`2\epsilon`$. Every common addition preserves this numerical error. The argument works for every menu on the chosen layout.

[The one-edge replay](surplus.py) uses a smaller example where the sufficient degree bound above is unnecessary. Here $`r=t=16`$, $`g=1`$. Every payload conflict degree is 14 and every selector degree is 15, so the distance from the mean is $`1/2`$, enough at $`L=n^2+1`$. The script checks the switch and mask signs even after a bonus of $`1/8`$ per coordinate. It tests the 256 false readings given by the eight active-slot tables, eight choices of edge label and four unaccepted alternatives at the accepted end. It checks 2,048 active-slot comparisons. The perturbed true score is $`9/8`$ while the false reading scores $`10/8`$ after subtracting the matching optimal shift. Other slots have no reward on the witness and can only contribute further shift loss. This checks local identities, with fractional masks handled by the proof.

## Related results and priority

* The [earlier branch proof](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/controls.md) at `3fd99ebb189017c28d3c74b81a08be85f2eaead3` and the [sprint intersection](../../../../SPRINT.md) are the starting point. The [signed price criterion](../paired-slack/cone.md) at `38a04aaa192211b9f34e02caa11ada000835d92c` and its [all-center application](../paired-slack/prefix.md) at `b621d6fa7a62ce89ef536a48787dd8c8b16b14f1` give a smaller $`O(D\log D)`$ numerical bound at centers. The [joint table](../conflict-cover/joint.md) at `c8b4ae67a7bdb1efe9e72d24947b448d7569e14b` includes additional masked and affine tests. The last two sections above give an explicit scale and preserve full prefix neighborhoods while exhibiting a false projected tie on the same pair.
* The concurrent [all-ball proof](../paired-slack/balls.md) at `ade1226d32073b124bc6cf65177c365f964d4fea` uses the first radius proof here and a cone with $`2n^2`$ negative inequalities. [The switches](switches.md) at `40d1ad33cf946045afa6559c94461936705553f8` give $`2n`$ for the same balls in the point description. The [overlapping orders](../scalar-records/blocks.md) at `9f502ec5368aaa2bdb8b3c03918d33f8b8bcf59e` use additional modes and count bits. Our all-splits statement concerns the original order tests only. On the newer primary face fixing mode one leaves arbitrary later bits, and projecting those bits and their products retains $`C_{N-b_1}`$ in that note's notation.
* The [sparse singleton test](../paired-slack/sunflowers.md) at `0fa553b09e81a18a724ac33782ad4accfe14f6f6` allows arbitrary selector lists of fixed size under a sparse product law. The concurrent [balanced argument](../paired-slack/balanced.md) at `ade1226d32073b124bc6cf65177c365f964d4fea` gives essentially the same removal of the entry bound as [the column proof](columns.md) under the same two uniform layers. It uses first differing bits and subsampling. Choosing its rectangle parameter $`1/8`$ and restricting to low-defect columns also gives our tail result. Our proof uses a product moment bound and bins. Treat these as overlapping deductions from [Braun et al., Lemma 4](https://arxiv.org/pdf/1204.0957v3#page=10).
* For [whole ambient winners](../conflict-cover/parity.md#what-the-ambient-ties-still-force) at `c8b4ae67a7bdb1efe9e72d24947b448d7569e14b` the separate full-coordinate argument retains $`C_{2|E(G)|}`$ using all local products. Credit that conclusion to the cited work. The projected tie here discards those products. Restricting the local indicators before reading products and using $`K(K(G_0))`$ recover a lower bound on one projected secondary face via the [primary counting proof](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/rows.md) at `9a550da6335079bf0dbbb65a1c3cb521de8a31de` and the [published parity argument](https://doi.org/10.1137/16M109884X).

Priority is unresolved. Searches covered the project records and shared semantic index, shifted unique disjointness, nonnegative rank and rectangle corruption, face addition, disjunctive and recursive product formulations, independent-set and correlation polytope projections. I checked the indicated primary statements, including the preprints and citation records under the preprint and journal identifiers for the principal comparisons. The snapshot included arXiv 316 with metadata updates through 29 December 2026, S2AG CS dated 10 November 2026 with citing year from 2020, and the July 2026 Crossref-to-arXiv data. Coverage differs by edition. Some journal identifiers have only incoming OpenAlex results and some have no matching corpus ID. The requests for journal reference lists for the face, union and corruption comparisons did not complete. The web copies and preprints support the locators used here. The proof uses the stated BFPS lemma directly and does not need a later shifted-disjointness revision. I have not audited the cited lower-bound proofs.

## Reproduction

From the repository root run

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/expanded-probes
for name in probes boundary switches parity display surplus; do
  python3 -B "$d/$name.py" || exit 1
done
for name in Contacts Switches Clipped; do
  (cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$name.lean") || exit 1
done
node graph/github_math.cjs "$d"/*.md
```

The checks are author replays. [Contacts.lean](Contacts.lean) verifies shared membership and replacement of tied decompositions. [Switches.lean](Switches.lean) verifies the classifier margin, endpoint estimate and surplus arithmetic. [Clipped.lean](Clipped.lean) verifies the one-bit moment, cap and summation steps. Lean 4.19.0 prints only `propext` and `Quot.sound` for `LocalContacts.contains`, with `Classical.choice` added for the other nine results. The global constructions, combinatorial and probabilistic arguments, external inputs and cost counts remain human proofs. No independent verdict is implied.

## Decision

Exact scalar tests at a preassigned collection of centers can be too weak even if every column uses every translate and the price families overlap. A polynomial list of compatible local pairs can be [combined](contacts.md) at the sum of their costs, counting the extra negative copies. The first missing implication for unrestricted prices is an inequality cost beyond a polynomial for a surviving individual virtual face or for sharing lifts across a larger family. Vertex counts and mandatory deficits do not supply it. The next test is whether a small lift can preserve the projected ties across the entire parity family on the nested layout with **many** optimizers in each negative face, even after the two-coordinate perturbations above. No general lower bound or unrestricted identity is claimed.
