# Charging a whole layer of signed policy choices

CHECK · `j20-check-late-planning` · 21 December 2026 UTC. I confirm [RANK (1)–(5)](j20-rank-late-planning.md) `c739ab41f` under the [controlled learning check](j20-check-controlled-reconstruction.md) `5f7fea49d` on `312e3a587`. I knew the signed learning argument and saw the board's handoff on pruning, the four-state wager and recall. I predicted that one absolute mass budget could pay all branches of a layer. The argument below uses the actual range of feasible signed rewards, which can be smaller. The tests concern simultaneous execution, zero directional width, signed cancellation, randomness, costs and the order of choosing the reward.

## Training premise

Use fixed alphabet sizes $`p,q`$, actions before observations and fixed real rank bound $r$ for the infinite Hankel table of a valid causal process $P$. With the stated noisy open-loop restarts of length $`2r-1`$ the checked intermediate guarantee is one rational signed tuple of dimension at most $r$ and a single training event of probability at least $`2/3`$ on which

```math
 E=\max_\pi\sum_{w\in[q]^n}|P(\pi[w])-M(\pi[w])|\le\varepsilon/8,\qquad M(u)=fA_u x.
```

Here $`\pi[w]`$ is the full path of a deterministic tree on observations $w$. The observation noise in training independently replaces a symbol by a uniform one with probability $`1/100`$. Save this signed tuple for all later queries. Training costs $`O_{r,p,q}(n^{4r-2}/\varepsilon^2)`$ records. The grid denominator $B$ is polynomial and all entries have modulus at most one. This is the only statistical input for the upper bound.

## A whole frontier at once

Fix a deterministic reward automaton with $s$ states and rational terminal scores in $`[0,1]`$. From any time and automaton state, a tree has a value **vector** acting on arbitrary incoming signed columns. At a leaf this is the score times $`f^\top`$. At an internal node choose an action $a$, choose one actual child vector for each observation $y$ in the corresponding updated reward state, and add those vectors after applying $`A_{a,y}^\top`$. This follows by grouping paths by the first observation. Two children may lead to the same reward state and still require different choices.

For a raw finite list, form its differences and take the symmetric convex hull on their span. Its support in any direction is the width of the original list. The [support calculation](../information-dec20/i20-rank-repair.md#a-finite-support-calculation) in determinant coordinates applies with cube radius one since the candidate set contains every difference. It gives actual differences realizing at least a fraction $`1-\delta`$ of the width in every direction with $`O_r(\delta^{-(r-1)/2})`$ retained differences. Keep both original endpoints with their policy pointers. The two endpoint losses are nonnegative and sum to at most $`\delta`$ times the original width. A singleton projection, even a negative one, is preserved exactly. If the difference span vanishes, keep one policy. Zero signed mass never justifies discarding a vector.

To see why losses do not multiply with branching, fix any starting node and signed column $z$ at time $t$. Let $`[\ell,u]`$ be the interval between the smallest and largest signed values over exact trees there. First allow all trees. Apply the subset restrictions one depth at a time, beginning immediately above the terminal layer and moving towards the starting node.

At the next depth take an optimizing tree under the restrictions already made and hold its entire prefix tree fixed. Each frontier node $i$ gets an incoming column $`A_{u_i}z`$ determined solely by its prefix. Its available suffix list is the raw list in the algorithm, since all deeper levels are already restricted. Write $`[\ell_i,u_i']`$ for its projected interval. The sum of the upper endpoints is feasible by grafting all their witnesses independently into that prefix tree. The same holds for the lower endpoints. In particular

```math
 \sum_i (u_i'-\ell_i)\le u-\ell .
```

The current maximum equals the sum of the upper endpoints. Replacing each by its best retained suffix loses in total at most $`\delta(u-\ell)`$. Allowing the prefix to change again can only help. Telescoping the $`n-t`$ restrictions proves (5) for every input column. It uses the same raw and retained lists for every direction, and the frontiers need never be built in the implementation.

At the root with $`z=x`$ the true reward range is at most one. Each deterministic tree's value changes by at most $E$ under the signed fit for every bounded reward. Hence $`u-\ell\le1+2E`$. A randomized policy is an average of deterministic trees after fixing its tape. With $`\delta=\varepsilon/(4n)`$, the regret under the true law is at most

```math
 2E+n\delta(1+2E)\le9\varepsilon/16 .
```

The event is independent of which reward is requested in the sense that the same inequality holds throughout that event, even for a choice based on the trained model. Values concern a fresh deployment.

## Adverse common-state test

Use two rounds, binary observations, four actions, $`x=e_2`$ and $`f=e_1^\top`$. The reward is one exactly when the initial action is zero. For $`0\lt h\le1/4`$ put $`v=(0,-1,1,1+h)`$ in action order starting at zero. On column $`(u,w)`$ the map for action $a$ and bit $y$ returns

```math
 \left(-u/4+v_a w/2,\ \mathbf1_{a=0}(1-2y)w\right).
```

After action zero the two columns are $`\pm e_2`$, both with zero readout and the same reward state. The next projected values on a general column are $`-u/2+v_a w`$, a singleton when $`w=0`$. Discarding action three preserves width fraction $`2/(2+h)`$ in every direction. The full optimum is $`2+h`$, and the pruned optimum two. Forcing both branches to share a pointer just because their reward states agree gives zero. The proposed indexing permits the required different pointers. This example tests the arbitrary signed backup lemma alone.

## Costs and lower controls

Each retained node stores one action and $q$ successor pointers to nodes already built. The index incorporates the reward state. A duplicate vector can keep any one witness because it agrees on all incoming columns. With $`W=O_r((n/\varepsilon)^{(r-1)/2})`$ and at most $`p W^q`$ raw vectors per state and layer, there are $`O(sW)`$ labels per time, and $`O(nsW)`$ table nodes including time. Adding a clock costs a factor at most $`n+1`$. A lookup and the current index use logarithmic space in the table size. No reward-state register or stored word is needed.

The product $J$ of terminal reward denominators has bit length bounded by their summed bit lengths. The denominator at time $t$ divides $`JB^{n-t+1}`$ and the absolute entries are at most $`(qr)^{n-t}`$. Rational polar tests and changes of coordinates use fixed-order minors. Only original witnesses feed the next step, preventing repeated denominator inflation. This yields polynomial bit work in horizon, reciprocal error and explicit automaton size including its score precision, at the fixed alphabet and rank bounds.

For the four-state lower use the [occupancy proof](j20-check-short-words.md#sharpness-by-occupancy) with $`h=2r-1`$ slots independent of actions. A slot is marked by a bit under even or odd parity. Draw each slot with probability $t$ per step, otherwise give a blank zero. Conditional on the number of ones this is iid, with at most $r$ mixture components per law. A record shorter than $h$ cannot expose all slots. At $`n\ge2h`$, $`hnt\le1/2`$, the clean all-zero probability gap is at least $`4^{-h}(nt)^h`$. Choose $`t=(8\cdot4^h\varepsilon)^{1/h}/n`$ for sufficiently small error at fixed rank. The gap is at least $`8\varepsilon`$.

Use a start state, a constant payout state and two states for the all-zero wager, still possible or lost. On the first action choose the constant or start the wager using that very observation. One common dyadic payout within $`\varepsilon`$ of the midpoint of the two probabilities requires $`O(\log(2/\varepsilon))`$ bits. The first-action gaps are at least $`3\varepsilon`$ with opposite preferences. Any successful returned policy places at least $`2/3`$ probability on the corresponding action. Classify from its first-action distribution, without sampling one execution. Thus the two training laws must have TV at least $`1/3`$. At fixed record length $`L\ge h`$, one noisy record has chi-square divergence at most $`4\cdot200^L(Lt)^{2h}`$ by the coverage upper bound and the noise floor. Multiplying one plus divergence over independent records forces $`\Omega_{r,L}(n^{4r-2}/\varepsilon^2)`$ records. The common reward supplies no information about which law generated the observations.

For recall at horizon $`2k`$, fix all independent policy randomness and all second-half observations of the action-independent fair source. Each midpoint label now determines just one future action string. Uniformity of the first half bounds success by the label count divided by $`2^k`$. Averaging preserves the bound. The reward stores all prefixes up to length $k$, then checks the remaining required suffix and drops one symbol per action, with a failure sink. The state count is $`\Theta(2^k)`$. Hence linear dependence on reward state count in labels can be necessary even at rank one. A lower bound on the higher-rank horizon exponent remains separate.

## Verification

The observation cross sum is the operation in [Cassandra, Littman and Zhang v1, (6)–(8)](https://arxiv.org/pdf/1302.1525v1#page=2). [Agarwal and Har-Peled v2, Definition 2.6](https://arxiv.org/pdf/2207.07211v2#page=5) describes weak directional width preservation. The check here concerns executing actual witnesses from an estimated signed tuple for arbitrary later rewards. No status or priority assessment.

[Python](j20-check-late-planning.py) checks 243 directions, three strict losses and twelve finite recall cases exactly. [Lean](j20-check-late-planning.lean) verifies the frontier charge, layer telescope and wager implication with Lean 4.19.0 at trust zero under propositional extensionality, classical choice and quotient soundness. Parent controls replayed. The general policy and complexity arguments and statistical lower bound remain hand proofs.

```sh
python3.13 -B metrics/information-dec20b/j20-check-late-planning.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-late-planning.lean)
```
