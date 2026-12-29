# Independent raw counts in three large systems

**GUARD · reuse · candidate.** The [previous law (3)](../l3-weak-guards/law.md#the-sweep) and its [eight-choice data](../l3-weak-guards/cuts.md#one-large-piece-and-eight-choices-per-owner) are pinned at `f66132a6eb37430e34608bad61d558f500c8b1bb`. Remove all compensation, including correlations of any exterior padding with the large counts. **For that law with the specified data layouts, one positive pair achieves the upper endpoint scale** $`\Omega(\ell/P)`$ for arbitrary counts and even arbitrary successful left and failing right controls. A second version is sound on all negatives and works when all three systems have independent linear ranges and the successful branch can change. It uses a condition on the surviving local ranks. Arbitrary residual laws remain open.

## Fixed experiment

Use the [brief](../../../../SPRINT.md#remaining-work-in-lift3-dec28) and [same-family comparison](../../reports/2026-12-29-003129-hour-one.md#one-fixed-comparison) at the Lift2 baseline `c060812c806717c8acbca153a2de1d39121b3dfc`. Fix the ordered labelled split graph, constants, matching, request order, trees and singleton first-core charge before any circuit. Put $`P=16v`$, $`\ell=\log_2P`$ and $`L=\log_2\ell`$. Accept every superset of a coherent binary edge-address row in $U$ and reject every subset of a common two-entry table word satisfying the prescribed parities in $V$. The gap is free. Count physical binary AND and OR and unary NOT gates, including raw complements, once each. Inputs, wires, constants, depth and fan-out are free. Use deterministic nonuniform circuits. The literal comparison is at $`P^8`$.

Use the [reviewed pair](../l3-review-projections/review.md) at `e19221cea2f5b9a84a12e56f9555f32cd008740c` and its fixed region catalogue. In $`Z=\{F_-=0,F_+=1\}`$ write $`X=U\cap Z`$ and $`Y=V\cap Z`$. A test consists of positive circuits $`B\le A`$ on the **whole** cube with hit $`D=A-B`$ and score

```math
                 \Phi=\mu D-2\nu D
```

for arbitrary probability laws on $X,Y$ respectively. A test can depend on both laws. No labels of cells, input-dependent partitions, witnesses, chosen steps or coins enter the circuit. All choices depending only on the laws and graph are fixed in the wiring.

Keep the [joint placement](../l3-weak-guards/law.md#install-three-large-pieces-alongside-the-sweep) and [direct equations](../l3-product/product.md#the-map-and-constants) at `86682b0a0c758623998ecc4f32f4378a58c4789a`. They use the induced packing premise. The other two lower inputs are full rational Index lifting at $`q=2^{32784}`$ and connected rational Tseitin degree on the split socket graph. No lower estimate enters the following gates. In this placement all permission words with fixed pins and arbitrary allowed padding lie in $Z$, and land in $U$ or $V$ exactly according to

```math
          C_R \lor (C_L \land Q \land \bigwedge_i D_i). \qquad (1)
```

Here the first three systems are large and the $`D_i`$ are direct systems on logarithmically many owners. The homogeneous zero demand is always possible. At unit demand the binary tuple coefficients at each socket have odd total and the two ends of each edge agree in the sum for each label. Each permission is a distinct raw positive port. To justify lifting a sound test to arbitrary raw words, AND the fixed one pins into its acceptance condition. On any hit, restoring fixed zeros and deleting optional padding yields a placement word below the actual word. Success there implies membership in $U$ by closure.

## A score computed from surviving spaces

Use any chosen subset of the three large systems. At each socket choose a projection on each incident label, common to the two ends, fixed in advance. Keep a permitted tuple only if at every neighbor there is a remaining tuple matching its projected label on that edge. Update in parallel for the total number of possible tuples, which bounds all strict rounds. Taking the trivial projection or skipping all rounds is allowed. At fixed alphabet and degree there are $`O(P)`$ tuples. Each update uses an AND of the old bit and the required ORs of neighbor bits, so all rounds cost $`O(P^2)`$. Every consistent assignment survives. The surviving system is a submask, hence solving its **coefficient** problem is sound even on arbitrary permissions.

Encode each surviving tuple by concatenated one-hot blocks for its original labels. Let $`E_u`$ be the affine hull over the binary field of these columns at socket $u$, empty if no columns remain. Exactly the odd sums of columns occur in this hull by the affine combination formula. Consequently feasibility is equivalent to choosing one point from every hull with matching blocks on every edge. This explains both why label bits alone would be insufficient for general masks and why the test with no pruning is exact. Another exact option applies the same support updates to **points of the initial hulls** matching entire blocks. All feasible point assignments survive. Hulls stay affine or empty since one intersects with inverse images of projections of affine sets. Both alphabets have constant size here.

Set $`d_u=\dim E_u`$, assigning $`-1`$ to the empty hull, and $`r=\sum_u (d_u+1)`$. Use $z$ for the raw permissions of the small systems being tested. Fix $`w=\lfloor d\ell\rfloor`$ with small constant $`d\gt0`$. Select one bin $`[jw,(j+1)w)`$ of

```math
                          S=w r+|z|. \qquad (2)
```

The unary cuts of $`d_u+1`$ and each bit $`[W\subseteq E_u]`$ for a possible affine space $W$ (including empty) are increasing fixed tables. For each true containment require also the positive cut

```math
      S_{\setminus u}+w(\dim W+1)\ \ge\ jw,
      \qquad S_{\setminus u}=w\sum_{v\ne u}(d_v+1)+|z|. \qquad (3)
```

Inside the bin a strict loss of dimension costs at least $w$. Thus the only alternative passing both tests is the actual hull, including at an empty site. This supplies both signs of every table entry by ORs of exact alternatives. Ordinary binary elimination on $`O(P)`$ equations and variables now gives large-system success (empty hull fails) using both rails throughout. One can represent each hull by a padded equation list from its finite table. Charge $`O(P^3)`$ gates for elimination, including pivot search, swapping, consistency checks and both orientations. Counting the weighted unary bits by repetition and a prefix threshold table costs $`O(P^2\ell^2)`$ per omitted socket, hence $`O(P^3\ell^2)`$ total.

For each small $`D_i`$ use [single-bin clipping](../l3-weak-guards/computed.md#a-positive-pair-for-a-range-of-signed-computations) at `316488dc01033a6cb3dc5b011f2754de21bc34ff`. For local inputs of length at most $`H\ell`$, choose $`d\lt H/2`$ with $`d\log_2(eH/d)\lt1/2`$. Each local cut of Hamming weight plus $`wD_i`$ requires at most $`P^{1/2}`$ cleared subsets eventually and polynomial cost in $\ell$ per state (ordinary local elimination costs $`O(\ell^3)`$). Form the omitted outside score by a prefix table and OR over splits of the cut $`S+wD_i\ge(j+1)w`$. This gives the exact local answer on the bin. All small pieces together still fit $`O(P^3\ell^2)`$.

Write $`\widehat F`$ for the resulting implementation of the selected formula $F$ on these answers and the required fixed ones. Set

```math
 B=[S\ge(j+1)w],\qquad A=B\lor([S\ge jw]\land\widehat F). \qquad (4)
```

Both positive circuits cost $`O(P^3\ell^2)`$ including the veto, even counted separately, below $`P^6`$ eventually. Their difference is exactly the selected hit on the bin and zero outside it. For (1) with all three tasks tested, hits are sound on every negative. If mass $\tau$ of positives passes these tests with $r$ in an interval of $b$ integers, one choice of $j$ yields

```math
           \Phi\ge\frac{\tau}{b+\lceil P/w\rceil}. \qquad (5)
```

For a union of selected intervals use the number of occupied bins in their image, counting a bin just once. For a test with errors, replace $\tau$ by the net score over the selected bins before picking one. These choices can use the two laws together.

## Collapse of the data layouts

Apply the tuple version to the [actual data construction](../l3-weak-guards/cuts.md#one-large-piece-and-eight-choices-per-owner). At each nonreserved edge in the connected parity graph $H$ forget just its parity bit. Keep every other coordinate, including the full connection to each reserved socket.

* At a sender the first connection bit is one. Of the two tuples at its reserved neighbor only the nonzero tuple can support it. This fixes its three-bit symbol and the value of the outgoing payload.
* Support transmits this value along the vertex-disjoint reader path by the internal equalities. At the receiver the arriving bit forces the first connection bit, hence the entire connection by the two alternatives at the reserved socket. Idle readers already require zero. Every unused payload is zero.
* Conversely these data values are locally present at each socket. Every vertex of $H$ has positive degree, so each required parity has a full nonempty fiber. All tuples in those fibers support one another under the projections and remain after every round. This holds even on the failing sign of the global parity.

Thus every reserved socket contributes one to $r$. At $u$ in $H$ all data are fixed and the free parity bits form a complete coset of dimension $`\deg_H(u)-1`$. One-hot encoding of a bit in two fixed labels is an affine injection, so this socket contributes $`\deg_H(u)`$. The sum depends only on the graph. Success is preserved on legal layouts because even total demand gives a consistent parity assignment along a spanning tree, and failure is preserved by deletion. No path, symbol, linear form or sign is supplied.

**First application.** For the previous (3), test just $`Q\land\bigwedge_i D_i`$, dropping both controls. Throughout the two laws $`C_R=0`$ and $`C_L=1`$, so every positive passes and every negative fails before binning. This works with the complete hidden-layout experiment, independently of which padding is present, the raw weights or the probabilities of control words. The test can err on other negatives. The constant $Q$ contribution in (2) gives $`\Phi=\Omega(\ell/P)`$. Keeping the original hard small sweep, with exterior independent of the fresh replacement, still gives the [unrestricted upper estimate (4)](../l3-weak-guards/law.md#the-sweep) for the score, so this order is sharp there.

**Second application.** Allow all three signs and any correlation. Use the full formula and pins. On positives supported on three legal layouts and arbitrary small words the rank sum is constant. Equation (5) now gives the same margin **against every negative law**, even one outside the installation.

There are examples with genuine independent linear ranges in this second application. In each owner expander take a matching of linear size by greedy selection (bounded degree and at least order minus one edges). Use a uniformly chosen prefix of those one-link paths with any fixed orientations. A lift between readers has bounded length. Activating a path changes only its endpoint owners. It strictly increases the number of permissions by a bounded amount independent of signs and symbols. Indeed a sender permits eight possible tails in place of the fixed zero connection, a receiver permits both payloads with eight tails each, and an internal vertex admits both common payloads. Each choice has the same number of parity completions. Reserved counts are unchanged. The extra parity coin can set either global sign for every prefix. Independent prefixes in the three pieces therefore yield independent counts with linearly many levels, bounded gaps and maximum atom $`O(1/P)`$, even after imposing any required pattern of signs chosen independently of the prefixes. If desired, fill gaps of bounded size using extra permissions at reserved sockets whose other edge has a high bit fixed to zero at its opposite endpoint. Use as many distinct unused edge labels and reserved sockets as the constant gap bound requires. They vanish in the first update. This gives consecutive levels. There is no compensating prefix in another system.

**First failure of a generalization.** A middle socket with tuples $`00,10,11`$ on two binary coordinates and neighbors respectively forcing $0$ and $1$ admits the odd sum of all three, with matching marginal blocks for $`01`$. Raw label support deletion with identity projection erases the entire middle list. Extra incidences can be pinned to zero. This proves that completeness of raw support deletion cannot be presumed on the coefficient model. The exact marginal version avoids this loss. Neither version bounds the occupied rank interval on arbitrary laws. For example take a matching of linear size in the socket graph and independently allow just zero or both binary labels on each matched edge, with all combinations at the endpoints and all other incidences fixed. Every choice survives and succeeds, while the total dimension varies by two per free edge. A law uniform over prefixes makes this score broad. The zero label assignment solves these particular systems, so broad rank alone gives no obstruction to other pairs.

## Consequence and provenance

The [relative receiver](../../reports/2026-12-29-014629-two-laws.md#from-a-relative-margin-to-the-literal-cap) at `286ea4a5045cc5bb4b229b3f4002f02ecc89fc5b` needs a margin for **every** pair of residual laws. If (5) were available uniformly with constant $\tau$ and $`b=O(P/\sqrt{\ell})`$ or $`O(P/\ell)`$, it would give respectively $`K_8\le\ell-L/2+O(1)`$ or $`K_8\le\ell-L+O(1)`$. More generally $`b=o(P)`$ would save $`\log_2(P/(b+P/\ell))-O(1)`$ at fixed degree. The conditional cost is $`o(P^8)`$ since the receiver uses $`O(P(b+P/\ell))`$ trials and a quadratic count. With the smaller price in (4), even degree six suffices for this conditional construction. No general or subsequence gain is inferred here.

The support rounds are the consistency operation of [Mackworth, 1977, pp. 104–106](https://www.cs.ubc.ca/`mack/Publications/AI77.pdf#page=6). See also [Bessiere, Katsirelos, Narodytska and Walsh, Theorem 2](https://arxiv.org/pdf/0905.3757#page=4) for monotone circuits and decompositions of consistency checkers. The [rank selectors](../l3-merge/gates.md#local-lists-ranks-and-signed-consistency) and weighted clipping cited above are prior here. The deduction uses projected consistency **before** the local dimension count and proves its behavior on the actual hidden layout. Priority is open.

[Dimensions.lean](Dimensions.lean) checks the bin equality, odd sums in a coset and positivity of support. Lean 4.19.0 with trust zero and warnings as errors reports at most `propext`, `Classical.choice` and `Quot.sound`. [dimensions.py](dimensions.py) checks 2,016 reader paths with two-bit symbols, the cancellation example and 24,750 dimension tests. The layout and gate arguments are hand proofs.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-independent-bins
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Dimensions.lean")
python3 -B "$d/dimensions.py"
node graph/github_math.cjs "$d/dimensions.md"
```
