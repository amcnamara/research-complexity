# Crediting the probes on both sides of a path

On the [single-positive square](cone.md), write $`H=4a=2W`$, $`F=3a`$, $`A=W+1`$ and
```math
T=\lfloor(a-9)/4\rfloor,\qquad M=4T+6,\qquad g=2T-10.
```

**Unrestricted theorem.** Every deterministic adaptive reader of at most $`W+g-1`$ vertex colours, with no supplied face or circuit access, has a transcript admitting two completions. They differ only at one unread seam vertex and have their sole positive full triangles on opposite sides, with no other full triangles. This raises the necessary count to $`5H/8-O(1)`$. It leaves the last-probe question open.

Retain the [geometry and ordering of the returns](ranked.md#geometry-of-the-options). There are $`2(T-1)`$ candidates, each with $r$ opportunities, ordered by decreasing $r$. The [earlier depth count](ranked.md#a-depth-count-that-changes-by-at-most-one) credited probes eliminating turns at a rate of one per four layers in total. We prove a separate count on each side of the common path. The difficulty occurs when the incoming probe destroys many possible starts in one step.

## Trigger and probes to be credited

Use the same provisional left rule and right background as in [the two-direction construction](overlap.md#adaptive-replies). Let $u$ count all probes at possible left sites through the seam, $b$ all probes of the right middle band in layers zero through $M$, and $c$ all other probes. Let $L$ be the **actual** number of initial middle heights having no path through layer $M$ avoiding the $b$ probes. This uses just the right middle band. If $`b+c`$ has reached $g$, continue the provisional play forever. There will be fewer than $W$ left probes, so use the two first stops. Otherwise commit just before a probe that would first make $`u+L\ge W`$. If the play stops without commitment, use the same two first stops.

At commitment $`u+L\lt W`$ for the counts **before** the probe. As in the [earlier count](ranked.md#commitment), choose an available left path with matching right middle path $`i_d`$ avoiding the earlier middle probes. Use the first candidate whose marks missed all earlier probes. Of the $`k\le b+c\lt g`$ candidates preceding it, select one distinct probe per candidate hitting its marks. There are $s$ selected probes from the $c$ class. By the ordering, these do not exclude any possible sites on the chosen return path before its join. The other $`p=k-s`$ selected probes are from the $b$ class. We call those probes marked here.

Each marked probe lies in a layer **strictly** between $D$ and $`D+6`$ of its candidate since the provisional return is outside the middle band and the shared middle path avoids all earlier probes. In an upper join the mark is strictly above $`i_d`$, and in a lower join strictly below it. The starts $D$ on each side have spacing four. Thus in any interval of $m$ consecutive layers, the number of marked probes on **each** side is at most
```math
\lfloor m/4\rfloor+2.
```
Indeed the possible starts have spread at most $`m+3`$.

Put $`e=1`$ for a triggering right middle probe and zero otherwise. Compute $`L'`$ for the right band with all $`b+e`$ prohibitions, temporarily including the new one if applicable. The choice of $`i_d`$ is still the one **before** this last prohibition. The trigger gives
```math
W\le u+1-e+L'.
```
We need the following estimate even if $`L'-L`$ is large.

## Split count

**Claim.** $`L'\le b+e-p+14`$.

Write $`I_d=[l_d,h_d]`$ for the interval of possible middle heights and $`S_d`$ for those still eligible from layer $d$ to $M$, after all $`b+e`$ prohibitions. Every set is nonempty since $`b+e\le g`$ is less than each interval size, by the [weak count](tilt.md#counting-possible-starts). At a backwards step from $`d+1`$ to $d$, expand $`S=S_{d+1}`$ to
```math
(S\cup(S+1))\cap I_d
```
before deleting the new prohibitions. Write $`\ell=l_d-l_{d+1}`$ and $`v=h_d-h_{d+1}`$. Both are zero or one. We have $`\ell=1`$ once per four layers and $`1-v=1`$ twice per four layers. The path satisfies $`i_d-i_{d+1}\in\{0,1\}`$.

Classify each backwards step by the status of its **starting** layer $`d+1`$. We give the increase of the number missing over any run of consecutive steps of each type. Each bound charges all unmarked probes at their new layers, plus the stated allowance. Deleting a site more than once causes no problem because only one probe there can be marked.

1. **The path site is present.** Split at $`i_{d+1}`$ and count missing sites strictly below and strictly above it. For the lower count use the available set in $`[l_{d+1},i_{d+1}]`$, including the path. The missing number cannot increase before deletions and decreases by at least one if positive and $`\ell=1`$. Indeed expansion gains the successor of the maximum and can lose it if the path stays level. If the low endpoint moves up and was absent there is no loss there. If present with any site missing between the two endpoints, there is an additional new predecessor at a gap. This proves the decrease. For the upper count use $`[i_{d+1},h_{d+1}]`$. The same argument gives a decrease if the count is positive and $`1-v=1`$. In this case either the top endpoint is absent and the new successor fits or an interior gap gives an extra site. The path site itself remains present before deletions.

   For either side let $z$ be its missing count. The update is bounded by $`\max(0,z-c_d)+f_d`$ with $`c_d=\ell`$ below or $`1-v`$ above, and $`f_d`$ the corresponding deletions. Over a run the increase is at most the unmarked count plus two on that side. To see this, if the subtraction never resets the count to zero, use the spacing bound and subtract at least $`\lfloor m/4\rfloor`$ in $m$ steps. Otherwise take the suffix starting at the last reset, counting the deletions in that step too. On $m$ such steps this subtracts at least $`\lfloor(m-1)/4\rfloor`$ after the reset. The mark bound needed there is $`\lfloor(m-1)/4\rfloor+2`$, which follows from the spread $`m+3`$ above. A deletion of the path itself at the last step of the run is unmarked. The total allowance is four.
2. **The path site is absent and both sides have available sites.** There is a gap. Expansion adds at least two sites before clipping. At most $`\ell+1-v`$ are clipped, while the interval length changes by $`v-\ell`$. Thus at least one missing site is recovered per step before the deletions. In $m$ steps the two sides together have at most $`2\lfloor m/4\rfloor+4\le m+4`$ marked probes. The allowance is four.
3. **All available sites are strictly on one side.** With sites only above, none below the path can be reached in the next step, so all lower marks are ineffective. The lower endpoint is absent. A gain of one before clipping, with no loss at the lower end, recovers at least $`\ell`$ missing sites. With sites only below, all upper marks are ineffective and at least $`1-v`$ missing sites are recovered because the upper endpoint is absent. Thus the allowance is two.

There can be at most two runs of type 1, one of type 2 and one of type 3. The path can cease to be available only at the new prohibition. Once it is available again all preceding layers contain it. During absence, once one side has no available heights it cannot reappear before recovery, since a step stays level or rises by one and the path does likewise. This also covers loss at the first or last layer. The initial layer of the backwards count, $M$, has no marked probes. Adding the allowances gives $`4+4+4+2=14`$, proving the claim.

## Available heights after commitment

Every candidate with more opportunities than the chosen one precedes it. Thus
```math
k\ge T-\lfloor r/4\rfloor+\max(0,T-\lfloor r/2\rfloor),\qquad k\lt g.
```
These imply $`r+1+k\ge g+14`$, as checked by `capacity` in [Split.lean](Split.lean). In particular the constant fourteen is paid for even when nearly all turns are excluded.

Now use the [same return rule](ranked.md#finishing-the-transcript) as before. At most $`c-s`$ earlier probes can forbid sites in this return family. The triggering probe is outside the possible return sites. For $w$ further probes we have $`u+b+c+1+w\le W+g-1`$. The split count and trigger give $`W\le u+1+b-p+14`$. Therefore
```math
r+1-(c-s)-w\ge1.
```
Each opportunity gains at least one height before deleting forbidden sites while the family is nonempty. Probes are forbidden if possible, otherwise the switched answer is forced. The displayed inequality for every prefix ensures that no probe at layer zero or its seam copy is forced to switch. Both [return stops](collar.md#all-the-returns) work on every answer. The cost per grid is unchanged at $`O(HP)`$ bounded fan-in gates and $`O(HP\log(HP+1))`$ printed bits for $`P=\lceil\log_2(H+1)\rceil`$.

[Replay](split.py) checks 106,168 local transitions with arbitrary nonempty eligible sets on short intervals. It scans both completions on 32 full-budget transcripts at $`H=1152,2304`$ covering 424,673,280 triangle positions and comparing all responses. There are 30 commitments, fourteen lower returns, 5,108 off-seam calls, 2,806 eliminated candidates and 1,184 marked middle calls. The largest increase in missing starts at one trigger is 96. The runs include every step type, including a single probe that destroys the path while both sides retain heights. [Split.lean](Split.lean) checks the finite-set gap gain, endpoint separation and scalar bounds. The run decomposition, charge argument, geometry, adversary and resource count are hand proofs.
