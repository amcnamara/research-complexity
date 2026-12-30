# Cubic cost for an inverse-polynomial total shift

**SWITCH · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** This sharpens [Bounds §3](bounds.md#3-a-cubic-bound-at-positive-tolerance-for-controlled-prices) by accounting for the total numerical slack on misses. In particular for an ordinary mixed permutahedron it gives cubic order at $`\eta\le m^{-2-\gamma}`$ for every fixed $`\gamma\gt0`$ and sufficiently large $m$. The previous threshold there had exponent $`5+\gamma`$.

## 1. Statement

Take $`p=m\ge2`$, $`N=pm^2`$ and **independent earlier prefixes at the labels** as in [the exact experiment](../mf-mixed-motion/prefix.md#2-one-translate-and-a-family-of-faces) at `81c6d816d11722ce51576c148fd810c5cf6df6aa`. A row specifies a position $(a,b)$, two earlier prefixes per label and a mask bit $`u_j`$ per label. A column is a label $j$ and two binary words $x,y$. On eligible entries agreeing with those prefixes at their own label let $`M=[x_a=y_b=u_j]`$. Suppose $B$ common nonnegative products sum to values in $`[M,M+\Delta]`$ at all eligible entries and at most $`L\ge1`$ at **every** entry, including ineligible ones.

For fixed $`\epsilon\gt0`$, put
```math
 s=m^{\epsilon/2},\qquad \tau=1/s,\qquad \lambda=64s/\tau,\qquad
 h=\lceil\log_s(16NL)\rceil .
```
Then
```math
 \Delta\le 1/(512m^\epsilon)\quad\Longrightarrow\quad
                    B=\Omega_\epsilon(N/h).                           \qquad (20)
```

Thus polynomial $L$ and any inverse-polynomial total error give cubic order. The geometric application uses $`\Delta=K\eta+\zeta,\ L=K+\Delta`$ exactly as in [Bounds](bounds.md#3-a-cubic-bound-at-positive-tolerance-for-controlled-prices), with one fixed translated preimage per atom. For the ordinary permutahedron use unit prices, $`K=m^2,\ \zeta=0`$ and $`\epsilon=\gamma/2`$. Neither an exact zero at misses nor a fixed shift within a row is needed. The estimate requires independent label prefixes. The shared prefixes of [Haar §1](haar.md#1-the-same-earlier-bits-at-all-labels) alone do not give this experiment.

## 2. Scoring one band

For each position sample independent uniform pairs of words, one pair per label, and independent uniform mask bits. These specify a row from their prefixes and one eligible column per label. Sum scores over positions and labels and take expectation over these samples. Score each hit at its value and each miss at $`-\lambda`$ times its value. The sampling is only for analysis of deterministic factors.

Assume $`B\lt N`$ since otherwise (20) holds. Normalize each nonzero column function $g$ to have maximum one over all columns. Its row multiplier $f$ is at most $L$. Discard readings $`g\le1/(16NL)`$ in every term. Each eligible hit retains at least $`15/16`$ in total and each eligible miss retains at most $\Delta$. The hit probability is $`1/4`$ and $`\lambda\Delta\le1/8`$. Thus the retained score is at least $`N/8`$.

Split each remaining column function into at most $h$ geometric bands of ratio $s$, keeping the actual values. It suffices to bound the expected score of a single band by a constant depending only on $\epsilon$. Let $`S_j`$ be its support at label $j$. All nonzero readings of $g$ in this band lie between $z$ and $sz$ for some $`z\gt0`$.

Fix a sampled row and condition on the prefixes and mask. At label $j$ write $`w_j`$ for the conditional probability of membership in $`S_j`$, and $`H_j,D_j`$ for its portions at hits and misses. Use capitals $W,H,D$ without subscripts for their respective sums over labels, so $`W=H+D`$. A positive conditional expected score requires
```math
       sH\gt\lambda D,\qquad D\lt \tau H/64 .                          \qquad (21)
```
Indeed $f$ is shared and use the upper band endpoint on hits and the lower on misses. The score is at most $`(1+\Delta)H`$ by the pointwise payment bound. We next bound the likelihood of (21) at the other labels, then bound the hits that can contribute at the chosen label.

## 3. Risk of a miss at another label

At this position let
```math
   q_j=\min(1,w_j/\tau),\qquad Q_{ab}=\sum_j\mathbb E q_j,
   \qquad B_j=[2D_j\ge w_j] .
```
Use $`Q_{ab}`$ also for $a$ or $b$ equal to $`m+1`$ by conditioning on the entire corresponding word, with no mask needed. These **expected** quantities are nonincreasing in each index by concavity of the clipping function and the tower property. Given the prefixes at label $j$, the probability over its mask of $`B_j=1`$ is at least half. The two choices of hit set are disjoint.

On (21), $`\sum_j B_j q_j\le2D/\tau\le\sum_j q_j/32`$. Therefore
```math
   \prod_j(1+q_j/8)(1-B_jq_j/2)\ \ge\ 1
```
on that event. Take logarithms and use $`\ln(1+q/8)\ge q/9`$ and $`\ln(1-q/2)\ge-q`$ on $`[0,1]`$. At each label the expected factor given its prefixes is at most $`(1+q_j/8)(1-q_j/4)\le1-q_j/8`$. Consequently **even fixing the whole draw at one label**, the probability of (21) is at most
```math
     (9/8)\exp(-(Q_{ab}-1)/8)\ \le\ 2\exp(-Q_{ab}/8).                  \qquad (22)
```
Here we used independence at the other labels. This is why the choice of prefixes matters.

## 4. Predictive bits in a supported word

For one label and a supported pair of words, use the **full opposite word** and the earlier prefix of the current word. Mark the next bit if the two child densities of the support split at least four to one, in either direction. Call the indicators $`I_a,J_b`$ on the two sides, respectively, setting them zero outside the support. A hit with an unmarked left bit has at most four times the conditional mass of its sibling misses. Indeed fix the whole right word and the left prefix. The requested left child, when unmarked, has support density at most four times the opposite child, and both children have equal ambient weight. All support on the opposite child misses the same mask. Exchange sides for unmarked right bits.

Thus at most $`8D`$ of the hit mass lacks one of the two marks. On (21) at least half the hit mass has both. Define
```math
 R_{ab}=\sum_j\mathbb E_{x,y} I_a J_b,
```
suppressing the label argument on the marks. Using (22) after fixing each contributing label's draw and dropping its hit requirement gives an expected score at this position of at most
```math
                  4(1+\Delta)e^{-Q_{ab}/8}R_{ab}.                     \qquad (23)
```

**A one-word bound.** Start at any fixed prefix of one word, with the other word completely fixed. Write $w$ for the conditional support density at that node and $Z$ for the number of marked steps remaining. Use the original fair-word measure and write $S$ for this support event. For $`\beta=21/20`$ we have
```math
                   \mathbb E[{\bf1}_S\beta^Z]\le\sqrt w .
```
Prove this from the leaves upward. At an unmarked split use concavity of the square root. At a marked split with child densities $`x^2,y^2`$ and $`x\ge2y\ge0`$, the inequality $`\beta^2(x+y)^2/4\le(x^2+y^2)/2`$ absorbs the charge. A zero-density node is trivial.

Set $`\alpha=\min(1/2,\epsilon/(2+\epsilon))`$. By Hölder interpolation between the last bound and $`\Pr(S)=w`$, and $`z^2\le C_\alpha\beta^{2\alpha z}`$ on nonnegative integers,
```math
        \mathbb E[{\bf1}_S Z^2]\ \le\ C_\alpha w^{1-\alpha}.           \qquad (24)
```
At $`\alpha=1/2`$ the square-root bound alone suffices.

## 5. Summing over positions

For any $`t\ge0`$,
```math
                \sum_{a,b:\ Q_{ab}\le t} R_{ab}
                     \ \le\ C'_\epsilon(1+t) .                          \qquad (25)
```
As in [the exact prefix estimate, §3](../mf-mixed-motion/prefix.md#3-a-binary-prefix-estimate), if there are any such pairs take $A$ least with $`Q_{A,m+1}\le t`$ and $`B_0`$ least with $`Q_{m+1,B_0}\le t`$. Every counted pair lies in the rectangle $`a\ge A,\ b\ge B_0`$. The sum of products on this rectangle at a word is bounded by half the sum of the squares of the two remaining mark counts.

For the first square use (24) starting at $A$, with the whole opposite word, then sum over labels and average over those starting nodes. Densities $`w\ge\tau`$ contribute at most $`C_\alpha Q_{A,m+1}`$ since their clipped value is one. For the others Hölder gives
```math
 \sum_j\mathbb E[w^{1-\alpha}{\bf1}_{w\lt\tau}]
 \le p^\alpha\big(\tau Q_{A,m+1}\big)^{1-\alpha}
 \le t^{1-\alpha}.
```
The last inequality uses $`p=m`$ and $`p^\alpha\tau^{1-\alpha}\le1`$ by the choice of $\alpha$. The second square obeys the same bound with the sides exchanged. This proves (25).

Integrate (25) against $`e^{-t/8}/8`$ on the nonnegative half-line. Each position receives exactly the exponential weight in (23), so one band has expected score at most a constant depending only on $\epsilon$. Comparing $`Bh`$ such bounds with $`N/8`$ proves (20).

## 6. Coverage

This uses the sampled eligible columns of [SWITCH](../mf-mixed-motion/prefix.md#4-one-inequality-covers-constant-mass-across-all-labels-and-positions) and the weighted hit and miss strategy of [RED §3](../mf-red/masks.md) at `7a727ed4a36aaa6705ef7c572cacb35fd9669ea1`. The changes are the clipped density in place of nonempty continuation, the conditional product test (22) and the two-sided use of (24). The argument bounds actual nonnegative products. No rounding of their coefficients or of a preimage is assumed.

[Bands.lean](Bands.lean) verifies contraction and the neutral step, the clipped loss implication, the conditional product inequality, the marked fraction given the sibling bound, and the retained score. All six declarations passed with only `propext`, `Classical.choice` and `Quot.sound`. [bands.py](bands.py) checks both monotonicities and the unmarked hit bound for all 65,536 supports on two-bit words, then 6,496 conditional square-root estimates on 58 three-bit supports. It tests the product majorant on all target masks for 13,824 triples of cell distributions at $`\tau=1/4`$. These are exact finite checks. The probability arguments, interpolation, summation over levels and geometric transfer rely on the hand proof. Independent review and novelty remain open.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-near-masks
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Bands.lean")
python3 -B "$d/bands.py"
node graph/github_math.cjs "$d/bands.md"
node --test graph/test_markdown_math.cjs
```
