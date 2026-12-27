# Grid observations with adaptive access to the input tables

**Result.** For every fixed $`0\le c\lt1/4`$, allowing $`P\le c d`$ whole-table probes preserves the exponential lower bound on the number $T$ of weighted field replies. The observer can interleave the two kinds of observations and change its partition after every answer. The hard inputs have **exactly two** enabled rows at every site on both sides.

For $`d=n^2`$, group bound $B$, field order $`q=2^b`$ and error at most $`1/3`$ per input, the least worst-case field-call budget $T$ on the one-or-two-row domain satisfies

```math
\log(1+T)=\Theta_c\!\left(1+\frac{d}{Bq}\right).
\qquad (1)
```

The upper bound is inherited by ignoring the probes, using the [checkerboard bound, equation (3)](../bt-local/README.md#a-cover-suffices-for-the-upper-bound). The new lower bound also holds for worst-input expected field calls with a hard probe budget. The coefficient $`1/4`$ comes from a packing. Its optimality is open.

## Model and finite inequalities

Use the [same grid witnesses](../bt-decision/language.md) and [observation model](../bt-local/README.md) as at revision `0d744f84306bd6574e89381675edb68608b13454`. At each site of the ordinary square grid of side $n$, a Boolean table has one bit per tuple of labels on its incident edges. The label alphabet has size $n$. A witness $a$ gives one label per edge, selecting an enabled tuple $`a_v`$ at every site $v$. Let $`W(X)`$ be the set of witnesses of the dense input $X$. The target is existence. Restrict each table to one or two ones. The input length and the length of one witness remain

```math
N=4n^2+4(n-2)n^3+(n-2)^2 n^4,\qquad
2n(n-1)\lceil\log_2 n\rceil
```

bits respectively. Coins are independent of the input. Parameters, computation and query descriptions are free in the query count. A classical observer chooses each action using the previous answers. It can inspect a whole table, inspect one entry if that budget is granted, or receive the exact value

```math
 Z(X)=\sum_{a\in W(X)}\prod_{G\in\mathcal P} w_G((a_v)_{v\in G})
 \quad\text{in }\mathbb F_q.
```

Here $`b\ge1`$ and each $`\mathcal P`$ is an arbitrary partition of all sites with group size at most $`1\le B\le d`$. Groups can contain distant sites. Their weights are arbitrary functions of the indicated tuples. Neither weights nor the observer have any further input access.

Take $`n\ge5`$, let $s$ be the largest odd integer at most $n$, and put

```math
K=s^2,\qquad M=\left\lfloor\frac{n-2}{2}\right\rfloor^2 .
```

Write $P$ for the maximum number of whole-table probes, $E$ for the maximum number of individual bit probes and $T$ for a worst-case field-call budget. Unmarked logarithms are natural. Each bound below applies to every observer meeting the error guarantee. For $`q\le K/4`$ we obtain the following.

**Tables only.** For $`E=0`$ and $`0\le P\lt M`$,

```math
 T\ \ge\ \left(\frac13-\frac{P}{4M}\right)
 \exp\!\left(\frac{(M-P)^2}{384MBq}\right).
 \qquad (2)
```

**Tables and individual entries.** For $`P+24E/K\le M/18`$,

```math
 T\ \ge\ \frac16\exp\!\left(\frac{M}{1536Bq}\right).
 \qquad (3)
```

In particular $`E\le MK/432`$ suffices with no whole-table probes. This tolerates a small constant times $`n^4`$ individually addressed bit probes. We do not claim a sharp cutoff in $E$. Charging each bit probe as a whole table would give only order $`n^2`$ from (2).

## A YES grid and a broken internal edge

Tile a square in the interior by $M$ disjoint two-by-two squares, leaving at least one boundary layer. Each square has four internal edges in clockwise order. Call all other edges external. Every site is incident to at least one external edge. A local state $`u=(x,y)`$ gives the four clockwise edge labels

```math
x,\quad y,\quad x+y,\quad x-y\pmod s.
\qquad (4)
```

Use residues as labels. This labeling arithmetic is separate from the reply field. **Any two** of the four labels determine $u$. For the last two labels this uses invertibility of two modulo odd $s$. In particular a corner tuple identifies the entire state. Two different states agree on at most one edge.

A real row has all external labels zero. A dummy row has every external label one on a black site and two on a white site, using the grid checkerboard coloring. It cannot match a neighbor on an external edge, whether the neighbor chose a real or a dummy row. At each site outside the squares enable just the all-zero row and the dummy row.

Independently for each square choose a uniform **ordered pair of distinct states** $`(u,v)`$ from the $K$ states. Independently draw a word of $m$ square indices uniformly with replacement. A square is active if it occurs at least once. The number $m$ is specified below.

* At each active corner enable the two real rows from $u$ and $v$.
* At each inactive corner enable the real row from $u$ and the dummy row with internal labels from $v$.

Each active square has exactly two compatible fillings. On every edge where the states differ the ends must choose the same state. At least three such edges remain and they connect all four corners. Each inactive square has the unique filling from $u$. External edges are pinned to zero in every witness. Choices on different active squares therefore give a Cartesian product, even for squares that share a grid boundary. Call the resulting YES input $X$.

Select one of the $`4M`$ square vertices uniformly, independently of $X$ and the observer. At this vertex alone change the label on the outgoing clockwise edge in both enabled rows by the same shift $`j\in\{1,2,3\}`$ modulo $s$. Choose the least such shift making the shifted set disjoint from the original set of labels on this edge. Among nonzero shifts at most two differences of the original labels are forbidden, and $`s\ge5`$. The other endpoint of the selected edge still offers the original set. Thus the modified input $Y$ has no witness. The shift preserves distinctness of rows. The broken edge is uniform among the square edges and every table still has exactly two ones.

## A transcript with zero field replies

Fix the coins. Follow the observer with genuine direct answers from $X$ but with **zero substituted for every field reply**. Call this the reference run. It is independent of the location of the broken edge. Use decision trees capped at the budgets on every branch, extending unreachable histories arbitrarily within the caps. This leaves every actual computation unchanged.

Couple the real runs on $X$ and $Y$ with this reference run, using the same coins. They agree until either a direct inspection in the reference run distinguishes the two inputs, or some field address in the reference run has a nonzero value on $X$. Indeed all field values on $Y$ are zero. The gap between the two acceptance probabilities is at least $`1/3`$. Hence the probability of the union of these events is at least $`1/3`$ after averaging over coins, masks and the broken edge.

For whole tables alone the chance of a distinguishing probe is at most $`P/(4M)`$, by conditioning on the reference run. We still need to handle the dependence of **every field address** on the direct answers. Conditioning on actual previous field misses could bias the remaining masks arbitrarily. The reference run imposes no such condition.

## What inspections actually expose

Augment the reference record for analysis. When a square is exposed, record its pair of states and **all positions of that square in the index word**, possibly none. Extra information in this record is hidden from the observer. A table probe exposes its square if necessary. Probes outside the squares have deterministic answers.

For individual entry probes use the following bookkeeping. An unexposed square has an exclusion set of states, initially empty. A probe at one corner specifies two internal labels. Form the set of states that would give these labels after any of the four possible shifts $`0,1,2,3`$ at this corner. Ignore external labels for this test. By (4) this set has size at most four. It covers every state that could make the probed bit one in either input.

1. If adding this set would exclude more than $`K/2`$ states, expose the square.
2. Otherwise, if either of its two candidate states lies in the set, expose it, even if the actual answer would be zero.
3. In the remaining case add the exclusions. Both answers must be zero.

For probes in a square already exposed no new bookkeeping is necessary. Let $J$ count all distinct exposed squares at the end, before any padding. The reference record uses no knowledge of which vertex will be changed. A distinguishing direct probe can occur only in an exposed square, so its probability is at most $`\mathbb E[J]/M`$.

**Conditional law.** Given a possible augmented history, the as-yet unassigned positions of the word are independent uniform indices of the unexposed squares. Independently of these positions, the unexposed pairs are independent ordered pairs sampled without replacement within their respective sets of surviving states. To see this, fix the history and replay it. A fresh exposure fixes a pair and its entire incidence set in the word. It imposes on the other positions just avoidance of that square. A test which leaves a square unexposed restricts both of its states to avoid the tested set. All other replies and decisions, including the choice of each next inspection and partition, are fixed by earlier recorded data. Conversely any completion satisfying those restrictions replays the history. Thus conditioning the original finite product law gives precisely the stated law. This also applies just before each inspection.

Every exposure in step 1 requires more than $`K/8`$ entry probes in that square, counting the current one. In step 2 there are at least $`K/2`$ possible states left and each of the two coordinates of the ordered pair is uniform on them. The conditional probability of a hit is at most $`16/K`$ by a union bound. Summing these charges gives

```math
\mathbb E[J]\le P+8E/K+16E/K=P+24E/K=:D.
\qquad (5)
```

There is no factor $`1/K`$ charged for a test in an already exposed square. A known row elsewhere in that square could make a targeted probe certain to hit.

## Counting the draws that remain

Choose a deterministic $`0\le H\lt M`$ and define

```math
R=M-H,\qquad m=1+\left\lfloor\frac{R}{96 B}\right\rfloor.
\qquad (6)
```

If $`J\le H`$, pad the exposures to exactly $H$ distinct squares in a fixed order, with their full reports. If $`J\gt H`$, charge this event once as overflow. For counting in both cases use the first $H$ exposures of the order extended by padding. Denote by $L$ the number of word positions outside those first $H$ squares. For every real $z$,

```math
\mathbb E[z^L]=\left(\frac H M+\frac R M z\right)^m.
\qquad (7)
```

This identity is **unconditional** with respect to overflow. Its proof uses a different conditioning than the previous paragraph. Fix the coins and **all candidate pairs**. Extend the exposure order to a permutation of all $M$ squares. Before the next exposure, all previous incidence reports determine the next square. Even tests that leave a square unexposed can be replayed from the fixed pairs without seeing its incidence. Once the reference run stops, use the fixed padding order.

Replace each letter of the word by the rank of its square in this adaptive order. This map on words is bijective. From the rank word one knows the positions of the first square to be exposed. Those positions determine the next square, whose positions are again given by the rank word. Continuing recovers every original letter, including repetitions. Thus the rank word is uniform. Each position has probability $`R/M`$ of rank beyond the first $H$, independently of the others. This proves (7) for every fixed choice of pairs and coins, hence also on average. For field hits we condition only on the augmented record, leaving the unexposed pairs random.

## A field address chosen after inspections

Fix the augmented record, including padding, on a branch without overflow. This fixes the entire list of field addresses. Consider any one of them. Conditional on this record, $L$ is fixed and the $L$ residual draws are independent uniform over $R$ remaining squares. The unrevealed pairs have the conditional law above.

The footprint of a square consists of the groups containing its vertices. There are at most four such groups, and at most $B$ square footprints through a group. **Mark every group touching an exposed active square** before processing any residual draws. There are at most $`4(m-L)`$ such groups. An exposed active square still has two possible witness states, even if the observer knows both rows. Treating it as constant would allow a weight to couple a hidden state to that known choice.

Process the $L$ residual draws in position order. A draw counts as isolated if its footprint avoids the initial marks and the footprint of every other residual draw. Repetitions spoil isolation. Let $`I_j`$ count the isolated draws so far after $j$ residual draws. A fresh footprint adds one. A collision can remove at most four, because currently isolated footprints are pairwise disjoint and the new footprint has at most four groups. Given any history with $`j\lt L`$, the chance of meeting an initial mark or an earlier footprint is bounded by

```math
 r_j\le \frac{4(m-L+j) B}{R}
       \le \frac{4(m-1)B}{R}\le \frac1{24}.
```

Now fix all draw positions and the candidate pairs outside the isolated squares. An isolated square occurs once, is active and shares no group with another active square. Every other site in its groups has a fixed tuple in all witnesses. Multiplying all group weights in its footprint yields one function $f$ of its state, incorporating both ends of any shared edge. Its contribution after summing over its two compatible choices is $`f(u)+f(v)`$. The Cartesian product of witness choices factors the field value into these isolated contributions times a residual scalar. No independence is assumed for that scalar's constituent groups.

If $a$ candidate states survived in one such square, $`a\ge K/2\ge2q`$. Its pair is uniform among distinct ordered states of this set. Writing $`c_y`$ for the number mapped by $f$ to $y$ and using characteristic two,

```math
 \Pr[f(u)+f(v)=0]
 =\frac{\sum_y c_y^2-a}{a(a-1)}
 \ge\frac{a-q}{q(a-1)}
 \ge\frac1{2q}.
```

The isolated pairs are conditionally independent. Thus with $`w=1-1/(2q)`$ the conditional hit probability, averaged over the residual draws and states, is at most $`\mathbb E[w^{I_L}]`$ under this record. Since $`3/4\le w\le1`$,

```math
w^{-4}-w=(1-w)\sum_{i=0}^4 w^{-i}\le12(1-w).
```

Given the history through draw $j$, the next conditional moment is at most

```math
 w^{I_j}\big(w+r_j(w^{-4}-w)\big)
 \le w^{I_j}\frac{1+w}{2}.
```

Starting from zero isolated squares proves that the probability of a nonzero value for this address is bounded by $`z^L`$ with $`z=1-1/(4q)`$. This includes $`L=0`$. No distribution of earlier genuine field answers was needed.

## Putting the probabilities together

Take a union bound over the at most $T$ fixed addresses on each record without overflow, then average. Since $`z^L\ge0`$, dropping the indicator of no overflow gives an upper bound. By (6) and (7),

```math
\begin{aligned}
\Pr[\text{some field hit and no overflow}]
 &\le T\,\mathbb E[z^L]
 =T\left(1-\frac{R}{4Mq}\right)^m\\[0pt]
 &\le T\exp\!\left(-\frac{R^2}{384MBq}\right).
\end{aligned}
\qquad (8)
```

For whole tables alone take $`H=P`$. There is no overflow. The probability of inspecting the corrupted vertex is at most $`P/(4M)`$. Subtracting this from the acceptance gap and applying (8) gives (2).

For mixed probes take $`H=\lfloor M/2\rfloor`$. Equation (5) and Markov's inequality give overflow probability at most $`2D/M`$. The chance of a distinguishing direct inspection is at most $`D/M`$. For $`D\le M/18`$ these charges leave a gap of at least $`1/6`$, and $`R\ge M/2`$ gives (3).

For an expected bound, let $A$ denote the exponent in the corresponding lower bound and let $`\beta`$ be its prefactor. Stop the comparison before field call $`t+1`$. If both transcripts have agreed up to this point and that call is requested, the genuine YES run makes at least $`t+1`$ calls. Thus with $F$ the expected number on the YES distribution, the same comparison gives

```math
 \beta\le t e^{-A}+F/(t+1).
```

Choose $`t=\lfloor\beta e^A/2\rfloor`$ to obtain $`F\ge\beta^2 e^A/4`$. The reference prefix is padded separately for this comparison. Both prefactors are bounded below by $`1/12`$.

Finally $`M/d\to1/4`$ and $`K/d\to1`$. For fixed $`c\lt1/4`$ the ratio $`(M-P)/M`$ is bounded away from zero eventually if $`P\le cd`$. For $`q\gt K/4`$, $`d/(Bq)`$ is bounded and the coupling alone forces a constant probability of making at least one field call, since the direct detection charge is below $`1/3`$. This proves the lower side of (1) and retains the polynomial observation threshold $`q=\Omega(d/(B\log n))`$ in this probe regime.

## Checks on the dependence and on costs

**Why an exposed active square must still be charged.** Consider three active squares with all remaining sites fixed, over $`\mathbb F_2`$ with $`B=2`$. Suppose the pair in the first square is known and the other two pairs remain independently uniform. Use two of its corners in different groups, each joined to a corner of a different hidden square. The hidden squares have no group in common. Since every corner identifies its state, the first square can select either of two coordinates in **both** groups. Map the $`K=4k+1`$ states to the four binary vectors of length two with multiplicities $`k+1,k,k,k`$. Give each group the selected coordinate of its hidden state as weight and all other groups unit weights.

After summing over the known square's two witness choices, the result is the dot product of the two hidden vector differences, one difference per uniform distinct pair. Each specified nonzero difference has probability

```math
 \frac{2k(k+1)+2k^2}{K(K-1)}=\frac{K+1}{4K}.
```

There are six ordered pairs of differences with dot product one. The hit probability is therefore $`6((K+1)/(4K))^2`$. A single binary scalar coloring can split a uniform distinct pair with probability at most $`(K+1)/(2K)`$ by balancing the colors. The joint example beats the square of this optimum by a factor $`3/2`$. This local test explains why the initial marks in (8) matter.

**Bit accounting.** For a run with $t$ field replies, $e$ individual probes and whole-table probes at sites $`v_1,\ldots,v_p`$, dense reply traffic in bits is

```math
 bt+e+\sum_{i=1}^{p} n^{\deg(v_i)}.
```

If the table interface instead lists the enabled rows, a fixed-width description needs at most $`1+2\deg(v_i)\lceil\log_2 n\rceil`$ bits per table, using one count bit and padding. It gives the same information. A direct address takes $`\lceil\log_2 d\rceil`$ site bits and for an entry up to $`4\lceil\log_2 n\rceil`$ additional label bits, plus the action type. A partition can use $`O(d\log d)`$ bits and explicit weight tables up to $`bd n^{4B}`$ bits per field address. Description costs and computation of the exact field sums are excluded from the call bound. Any use of an evaluator would require a separate cost for each call or a proof of savings from shared computation.

**Scope.** This is a structural query lower bound for the language obligation. On the visible two-row domain the [signed-equality characterization](../bt-decision/language.md) already puts existence in polynomial time. The result isolates the cost of replacing input access by grouped sums while retaining a limited number of direct inspections. A lower bound for an unrestricted Boolean implementation would require a separate argument. The proof stops being informative as the number of squares left after padding falls too low. No exact probe threshold is claimed.

## Comparisons and verification

The [parent](../bt-local/README.md) at `0d744f84306bd6574e89381675edb68608b13454` gives the grouped lower bound without probes. Its all-disabled NO input can be exposed by one whole-table query against the parent YES distribution. The present variant pairs legal masks differing at a single site, keeps two rows even at inactive sites, and counts incidence reports before bounding an address selected from them.

[Meyer, Swartworth and Woodruff, ICML 2025](https://proceedings.mlr.press/v267/meyer25a.html), [Theorems 18–19 in version 2](https://arxiv.org/pdf/2502.08029v2#page=10), give the finite-alphabet collision and fixed tensor factor comparisons. They do not supply the adaptive direct-inspection argument. [Schramm and Steif, Annals of Mathematics 2010](https://annals.math.princeton.edu/2010/171-2/p01), [version 2, page 14](https://arxiv.org/pdf/math/0504586v2#page=14), use the conditional product law for unexamined bits. Here testing membership of an index reports positions in a common word. Equation (7) uses the adaptive permutation of that word, and entry tests also restrict candidate pairs. The local [adaptive exposure lemma](https://github.com/amcnamara/research-complexity/blob/27a147bfc7943ddffe6c171bcade21849dc0789c/lean/HiddenHitInAPredictedPublicBlock.lean#L153) counts other transcript events after revealing a row. It does not bound the number of independent group factors here.

Shared lexical and vector searches covered direct probes, weighted parity and adaptive revelation. The programs index included the parent family and the local historical vectors were stale. Public semantic results included software and unrelated decompositions. Reference and citation searches used arXiv 2502.08029 and math/0504586, the Kronecker preprint DOI and the Annals DOI. The offline S2AG CS snapshot is from November 10, 2026, Crossref-to-arXiv data from July 2026 and arXiv metadata through December 25, 2026. The Annals identifier had no local match and the preprint citation coverage was partial. We checked the primary papers directly. Priority and independent review remain open.

[Exposure.lean](Exposure.lean) proves `ProbeExposure.reports_iff` and `ProbeExposure.thinning`. It identifies the incidence cylinder and proves the unnormalized sum $`(H+Rz)^m`$ under the adaptive order hypothesis. [Blocked.lean](Blocked.lean) uses the parent's unchanged footprint definitions and proves `ProbeExposure.blocked` for up to four groups per draw with up to $`4(m-L)`$ groups already occupied, $`96(m-1)B\le R`$, and $`3/4\le w\le1`$. Dividing its mass by $`R^L`$ gives the moment bound. The reports theorem uses `propext` and `Quot.sound`. The other two also use `Classical.choice`. The grid realization, coupling, application of the hypothesis on exposure order, pair exclusions, field factorization and cost inequalities are hand proofs.

Replay with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` from the repository root. The parent module is compiled in a temporary directory.

```sh
base="$PWD/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets"
node graph/github_math.cjs "$base/bt-probes/README.md"
(
  set -e
  tmp=$(mktemp -d)
  trap 'unlink "$tmp/Isolation.olean" && rmdir "$tmp"' EXIT
  cd lean
  export LEAN_PATH="$tmp:$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$base/bt-probes/Exposure.lean"
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true --root="$base/bt-local" \
    -o "$tmp/Isolation.olean" "$base/bt-local/Isolation.lean"
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$base/bt-probes/Blocked.lean"
)
```
