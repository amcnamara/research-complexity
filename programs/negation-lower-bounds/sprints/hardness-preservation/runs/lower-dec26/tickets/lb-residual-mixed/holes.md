# Forcing a fresh point beyond every insufficient set of coordinates

In the [simultaneous comparison](capacity.md#one-stage-satisfying-all-requirements) one can force a bounded list of hits in the fresh part of the **same** support that supplies the graph deletions. Here is the precise variant needed in the projection application. It uses the symmetric minimum-size images of [the sampling lemma](sparse.md). It does not need the weighted rows.

For each eligible source $i$ suppose we have at most $B$ deterministic sets of omitted coordinates $H$ with $`|H|\ge\alpha k`$, for constants $B$ and $`\alpha\gt0`$. In addition one may have $`O(m)`$ sets each of size at least $`m/2`$. Require the fresh set $`Z'_t`$ to meet every one of these sets in word $i$ at the sampled stage. The selected support $`S'_t`$ and its fresh part $`Z'_t`$ are taken **before** deleting any covered positions. On this event,

```math
h(S'_t\setminus H)=0\qquad\text{for every listed }H. \qquad (25)
```

Indeed, on a collision the experiment uses empty sets. Otherwise any qualifying support left after such a deletion would have fewer fresh positions than the minimum at the **current** mask. The fixed affine map respects the family of qualifying supports. Thus (25) does not require that the minimizing support have minimum cardinality or be drawn from a polynomial law.

## Hits for one covered position

Shrink each of the first $B$ sets to $`\lceil\alpha k\rceil`$ points. There is a uniform constant $`\theta\gt0`$ such that, conditional on any one of the $s$ evaluations being any prescribed $j$, with probability at least $`\theta`$ the evaluations are distinct and hit every shrunken set. For independent draws the distinctness probability is bounded below since $`s^2/m=O(1)`$. Given distinctness use a separate block of $`\lfloor(s-1)/B\rfloor`$ remaining draws for each set when $`B\gt0`$. If the set has not been hit yet it still has its full size available. The chance of missing it in that block is at most $`(1-\lceil\alpha k\rceil/m)^{\lfloor(s-1)/B\rfloor}`$, bounded away from one since $`k^2/m`$ is bounded below. Multiply the successive bounds. For the polynomial law apply inclusion-exclusion over the fixed list of sets. Each term requires distinctness and avoidance of a union of size $`O(k)`$, and hence differs from its independent counterpart by $`o(1)`$ by [the conditional Bonferroni bound](sparse.md#one-weighted-word). If the prescribed point belongs to the forbidden union that term is zero in both models.

Use a reserve requirement for $j$ with probability at least $`\beta\gt0`$ as in [the affine reserve argument](sparse.md#combining-with-deletions-paid-for-by-a-reserve). In particular its within-word coordinates omit $j$. For all but $`O(k)`$ choices of $j$, namely outside the union $`H_*`$ of the shrunken sets, we have

```math
\Pr[j\in Z'_t,\ \text{reserve requirement met},\space
 Z'_t\text{ hits every shrunken set}]
 \ \ge\ \frac{\beta\theta s}{8m}. \qquad (26)
```

To see this, repeat (5) with $`v_x={\bf1}_{x\in H_*}`$ and $C$ large enough that $`|H_*|\le Cm/s`$. The same two concentration bounds hold since they only use that total, $`0\le v_x\le1`$ and the bounded overlap of the preimages of the reserve coordinates. Condition on the outside masks and call the reserve success probability on the chosen word $b$. Retain $`b\ge\beta/2`$. Sum over members $a$ of the untransformed image $Y$ the fractions of maps taking $a$ to $j$ with reserve success, distinct evaluations and all shrunken sets hit by $`Y'`$. By the preceding conditional estimate, affine invariance and independence of $Y$ and the masks, this has expectation at least $`b\theta s`$.

Take $`\nu\gt0`$ sufficiently small, then $p$ sufficiently small for (3) there. Off events costing $`o(s)`$ in this expectation, at most $`\nu s`$ points of $Y$ are missing from $`Z_t`$. Discarding those choices of $a$ loses at most $`2b\nu s`$ by the first bound of (5). For each remaining $a$ the fraction with reserve success that sends **any** discarded point into $`H_*`$ is at most $`3bC\nu`$ by the second bound of (5) and a union bound. Both bounds apply even though the discarded points depend on the original mask. Choose $`(2+3C)\nu\lt\theta/2`$ to leave at least $`b\theta s/4`$ in expectation for large lengths. Divide by $m$ and integrate over the outside masks. This gives (26). In particular $`\nu,p`$ were fixed independently of the eventual $`\beta`$.

Each of the additional large sets contains at least $`s/4`$ evaluations of $`Y'`$ with probability $`1-O(s^{-6})`$. Indeed the twelfth centered moment of their count is $`O(s^6)`$ by expansion, since any index occurring just once gives zero and the evaluations have twelve-wise independence eventually. The mean is at least $`s/2`$. The union bound over $`O(m)`$ sets gives $`o(1)`$ failure. On distinct evaluations and (3), taking $`\nu\lt1/4`$ gives all these hits also on $`Z'_t`$. This is an unconditional error estimate imposed after averaging (26).

## Applying the count

Use the proof of [(11)](capacity.md#accounting-for-the-extra-positions) with any $`N_*=O(Q)`$ extra positive signals besides the graph. The desired contradiction starts from a fixed excess $`\xi Q`$ of source positions over $`Q/4+N_*`$. The additional requirement here is that the signals to be preserved, the sets of omitted positions and any excluded words are deterministic before the probe. We may exclude up to $`\xi Q/8`$ positions in whole words from the random choice in addition to the two density cutoffs. The words remain inputs. The support law has exactly the independence used in the comparison, including after fixing a single evaluation.

Use (26) in place of (4), removing the $`O(k)`$ forbidden candidates per word from the reserve count at total cost $`o(Q)`$. As before at least $`\xi Q/8`$ candidates remain. The expected number of covered fresh candidates on probes hitting all the shrunken sets is at least $`\gamma k`$ with $`\gamma=\xi\beta\theta/128`$. This constant is independent of the number of stages. Take the same fixed $`T\gt4/\gamma`$, exception tolerance $`\gamma/4`$, and set the deletion count to zero if the hits fail. The telescoping comparison still gives a probability bounded away from zero of strictly more deletions than the drop in the support minimum. This forces distinct evaluations and the required hits. We may impose all large-set hits and any other events with unconditional failure probability $`o(1)`$ at each fixed stage.

Consequently with positive probability the isolated positive wins, the joint negative loses, the two cofactors in (10) have values zero on the positive and one on the negative respectively, the original passing clique if present survives, every passing extra signal persists, and (25) holds. For a contradiction it suffices to preserve the true tree answers under just these circumstances. No claim about simultaneous hits after conditioning on the final deletion event was needed.
