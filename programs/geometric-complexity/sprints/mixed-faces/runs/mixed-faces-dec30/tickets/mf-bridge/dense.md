# Close modes with no load on the supplied graph

**Second BRIDGE obstruction · author candidate.** The [first obstruction](proof.md) at `9132ebb445b6698809536c0d741bdb6712d3fe20` pays for two matrix products so that even arbitrary atom executions see no mixed slopes inside the supplied graph at the indicated references. Here we restrict **the executions** and leave the reference completely arbitrary. The cost drops to counting order or less in *additional* work. There is no matrix exponent premise.

## 1. What one graph can do

Keep the [exact test](../../../../SPRINT.md), notation of [§2](proof.md#2-one-certificate-for-all-the-labels) and $`0\le t\le m`$. Reserve $t$ positions in each bank in advance. Let $J$ denote the union of these positions and $C$ the other bank positions. Use one unchanged supplied exact graph of cost $G$ plus the following numbers of physical maxima.

| Prices | Additional work | Sufficient simultaneous pattern on the probes |
|---|---|---|
| Projected, computing $`h_P`$ | $`O(D+pmt)`$ | At each label the opposite bank can vary independently on its reserved positions. Elsewhere on that bank use the common signs of the bank singles with the margins in §3. Fixed sides and words can differ arbitrarily. |
| Ambient, computing $`h_{C_n}`$ | $`O(D+pt^2)`$ | At each label permit arbitrary private sign choices on $J$, with common signs on $C$ and margins in §4. All within-bank prices may be nonzero. |

Both output graphs are exact on **all real prices**, including every tie. With uniformly bounded absolute error on all real inputs use the homogeneous limit first as in [§4](proof.md#4-two-ways-to-finish-the-graph). There is no randomization or cost-free call. The new maxima alone give a lower estimate everywhere and equality on the certified probes. The cheap estimate in isolation also agrees at the test centers, with no claim of general neighborhood equality there.

On **all** certified probes every original hinge has net adjoint zero before multiplication by any reference slopes. This holds for the union over every center and all eligible branch refinements. Thus both the number of potentially contributing physical columns and the rank of the switched coefficients, even before deleting zero slopes, are at most the additional work. The same holds for differences of the rows. One generic price preserving the whole winning face can be chosen last.

These are open probe regions. At $`p=m`$ the projected construction with $`t=\lceil\log_2 m\rceil`$ admits **all** $p$ modes tied and $`2^t`$ freely tied words per mode, at any prescribed profile and with dense mixed prices. One may perturb the reserved bit fields and mode offsets independently while staying certified. The ambient construction with $`t=\lfloor\sqrt m\rfloor`$ allows all $p$ modes tied with distinct bank pairs and dense interactions, at profiles as in §5. The overhead in these examples is respectively $`O(D\log D)`$ and $`O(D)`$. Taking $`t=1`$ in the projection gives linear overhead too.

Crucially, **in both models for every profile and every winning word** there are certified unique exposures of that word arbitrarily near the test, even when other labels disagree with the common pattern. Their gaps can all be arbitrarily small compared with the norm of the price. One may therefore fix one such dense execution for each one-selector word before choosing the common reference. This asserts existence of a rich probe set. It leaves other choices open. No count here bounds $G$ itself.

## 2. A lower estimate and a strict comparison

Use $`k,E,P_0`$ from [equation (1)](proof.md#2-one-certificate-for-all-the-labels) on the **original** price. Let $H$ be the sum of absolute prices of bank-bank pairs (including within-bank pairs when present), $`\lambda_i`$ the bank singles, and $`v_{ji}=\lambda_i+b_{ji}`$ the fields at label $j$. Write $`f_j`$ for the best one-selector score with that label, and $f$ for the supplied output. Then

```math
 B_j=a_j+\sum_i[v_{ji}]_+,\qquad\space
 B_j-H\le f_j\le B_j+H .
```

It suffices to produce a candidate $`S_j`$ and a margin $`R_j`$ such that $`R_j\gt 0`$ implies $`S_j=f_j`$. Each formula is evaluated on all inputs. Form

```math
\begin{aligned}
 T_j &= \min\{S_j,B_j-H+2[R_j]_+\},\qquad g=\max_j T_j,\\[0pt]
 d_* &= \left[\min\left\{P_0,\min_j\max(R_j-H,g-B_j-H)\right\}\right]_+,\\[0pt]
 {\rm out} &= f-d_*+[g-f+d_*]_+ .
\end{aligned} \qquad (5)
```

Always $`T_j\le f_j`$ by the lower end of the interval when the margin is nonpositive. For $`R_j\gt H`$ it equals $`f_j`$ by the upper end. When $`d_*\gt 0`$, (1) excludes other selector counts. Every label either has $`T_j=f_j`$ or loses strictly to $g$. Hence $`g=f`$. This proves exactness of (5) even at zero margin. Call the set $`d_*\gt 0`$ certified.

On this set the last bit is strictly one. Its unit load gives **net** coefficients $`1-1=0`$ on $f$, $`-1+1=0`$ on $`d_*`$ and one on $g$. Use a separate supplied copy whose only exit is its scalar output. Backward substitution gives zero adjoint at each gate inside it, even with opposite paths or persistent ties. Explicitly, with [the bits and adjoints of (4)](proof.md#5-the-actual-switched-coefficients), compute $`a_i=o_i+\sum_{l\gt i}N_{li}u_l a_l`$ first. For every original gate the coefficient $`(u_i-t_i)a_i`$ is zero for **every** reference bit $`t_i`$. The last gate itself is charged. At a multiple maximum any coherent adjacent execution is still certified locally. For the fixed-word experiment an exposed word can be approached by a unique choice where the certificate stays strict.

When $`H\gt 0`$ we need flags valued in $`\{0,H\}`$ only for reads used to justify a positive label margin. Write $`L(z)=\min(H,[z]_+)`$ and

```math
 {\cal R}(w,b)=[w+2(2b-H)]_+-[2(2b-H)]_+ .
```

For $`|w|\le H`$ this reads $w$ at flag $H$ and zero at flag zero. Its two load contributions to the control cancel on a discrete read. Even with fractional flags its magnitude is at most $`|w|`$ by the Lipschitz inequality. All reads of zero give zero. This handles $`H=0`$ directly throughout.

## 3. Projected competitions with independently free positions

Use the alignment margin for each position in $C$,

```math
 A_{ji}=\max\{\min(\lambda_i,v_{ji}),\min(-\lambda_i,-v_{ji})\}-H,\qquad\space
 R_j=\min\left\{P_0,\min_{i\in C}\max(2|b_{ji}|-k,A_{ji})\right\}.
```

Omit empty minima. If $`R_j\gt 0`$, (1) makes each fixed field robust. The same score comparison applies separately to the one-label maximum since that label has intended words. Each position in $C$ on the opposite bank has $`2|b_{ji}|\lt k`$, so its effective field agrees with the single's sign and dominates all interactions. Set $`c_i=L(\lambda_i)`$ and $`Q_{ja}=L(2b_{ja}-k)`$. At positive margin the latter equals $H$ on positive fixed entries and zero on the others, because $`k\gt 16E`$ and $`H\le E`$.

Start with $`S_j=B_j`$. For each ordered bank pair $`(X,Y)`$ and $`(Y,X)`$ use the corresponding table $Z$ or $`Z^\top`$, denoted by $W$ with indices $a$ in the first bank and $b$ in the second. Add the following expression to $`S_j`$ for each orientation.

```math
\begin{aligned}
 w_a &= \sum_{b\in C\ {\rm on\ second}}{\cal R}(W_{ab},c_b),\qquad\space
 z_{jb}=\sum_a{\cal R}(W_{ab},Q_{ja})\quad(b\in J\ {\rm on\ second}),\\[0pt]
 &\sum_a{\cal R}(w_a,Q_{ja})+\space
 \sum_{b\in J\ {\rm on\ second}}\left([v_{jb}+z_{jb}]_+-[v_{jb}]_+\right).
\end{aligned} \qquad (6)
```

When the first bank is free its flags vanish, making the whole addition zero. Otherwise the first sum adds exactly the interaction with the forced common bits on the opposite bank. The second reoptimizes each of the remaining independent bits, with its exact field shift and either choice at equality. This proves the margin implication. Compute $`w_a`$ once for all labels. Its absolute value is at most $H$. All its reads together cost $`O(m^2+pm)`$, and the individual $`z_{jb}`$ cost $`O(pmt)`$. Formula (5) and all other flags and margins cost $`O(D)`$. The expression at $`H=0`$ is $`B_j`$ regardless of any ambiguous flags.

## 4. Ambient competitions with variable positions

Now $`W_{ab}`$ denotes the actual price of each unordered bank pair. Use

```math
 R_j=\min\left\{\min_{i\in C} A_{ji},\ \min_{i\in J}(|v_{ji}|-H)\right\}
```

with empty groups omitted. For $`R_j\gt 0`$ the maximizing bank bits at label $j$ are the field signs, since changing any nonempty set loses more than $H$ on fields. Their flags are $`c_i=L(\lambda_i)`$ on $C$ and $`r_{ji}=L(v_{ji})`$ on $J$. Add to $`B_j`$ the pair sum on this assignment as follows.

* For both ends in $C$, compute the double read of each pair with the two common flags once. Sum and reuse for every label.
* For $`a\in J`$ precompute $`w_a=\sum_{b\in C}{\cal R}(W_{ab},c_b)`$, using unordered indices. Its magnitude is at most $H$. At each label add $`\sum_{a\in J}{\cal R}(w_a,r_{ja})`$.
* For both ends in $J$, use the two corresponding private flags for each pair at each label.

This gives $`S_j`$, exact when required, again equal to $`B_j`$ at $`H=0`$. The first two steps cost $`O(D)`$ with $`|J|=2t`$. The last costs $`O(pt^2)`$. Changes of selector need no new copy.

## 5. How close the probes can be

Fix a test at scale one. Give every bank pair a small nonzero price and let their sum norm $H$ decrease to zero. All the following changes approach the test for each fixed size, hence $`P_0`$ tends to one. Each condition with strict slack persists under sufficiently small arbitrary perturbations.

**Any winning word.** Choose bank singles $`\pm4H`$ according to the desired bank pair at its label $j$, retaining all original private prices. At that label all effective fields have the required signs with magnitude at least $`4H`$ for small $H$. Its margin exceeds $H$ in either construction. Boost its selector price by $`(10m+6)H`$. The uncoupled label scores before the boost differ from one by at most $`8mH`$ each, and more precisely their changes are sums of selected singles with coefficients zero or one (take positive free entries). Hence their pairwise differences are at most $`8mH`$. This gives $`g\gt B_l+H`$ on all other labels $l$, so the probe is strict and the specified word wins uniquely. Every other label has score within $`O(mH)`$ of best. This also shows why an incompatible label need not corrupt a winning one. One can fix these executions at arbitrarily small positive distances **before** taking the reference. For any additional words outside the one-selector experiment one can include the strong-singles lower estimate $F$ from [§4](proof.md#4-two-ways-to-finish-the-graph) on all retained pairs, with the same proof for the ambient model. Use $`\max(g,F)`$ in the last comparison and increase $`d_*`$ to its maximum with $`[\min_i|\lambda_i^{\rm all}|-\sum_{i\lt l}|w_{il}^{\rm all}|]_+`$ using all singles and retained pairs. This extra trigger is positive only when $`F=f`$, so it costs $`O(D)`$ and preserves all conclusions.

**Simultaneous ties.** In the projection take all singles $`-4H`$ on the banks, with arbitrary prescribed sides and fixed words. Leave opposite private entries in $C$ at zero. On the opposite reserved positions set the effective field to minus its interaction with the fixed word. This costs $`O(H)`$ per entry and ties all those positions independently. Adjust selector offsets to make the true modal scores equal to one. Each margin exceeds $H$ and there are exactly $`p2^t`$ winning words. In the ambient model choose fixed words zero on $C$ and arbitrary on their reserved positions. Again use bank singles $`-4H`$. On each opposite reserved position set the effective field to either sign of $`4H`$. Adjust offsets to equalize scores. All margins exceed $H$ with independent chosen bits on those positions. This allows, for example, distinct payloads at every label for sufficiently large $`p=m`$ and $`t=\lfloor\sqrt m\rfloor`$ by choosing distinct nonzero reserved patterns on both banks. Each tie uses one price with all entries of the pair table nonzero, and the adjusted offsets vary continuously with that table.

**A genuine change of best mode.** For $`p\ge2,t\ge1`$ split labels into two nonempty classes. Use arbitrary sides, fixed words zero in the first class and ones just on their reserved positions in the second. Set every bank pair price to $`\delta\gt 0`$, take bank singles $`-4H`$, leave opposite common private entries zero and use effective fields $`4H`$ on the opposite reserved positions. Choose offsets so that $`B_j`$ is one in the first class and $`1-\delta/2`$ in the second. With bank pairs set to zero the first class wins. On restoration the second gains at least $`t^2\delta`$ more than the first in either display. Both inputs are certified for sufficiently small $`\delta`$, including every label in either class. The graph cannot ignore the price table.

**First missing step.** These controls do not ensure a positive margin for all perturbations of every face. In the projection many opposite positions outside $J$ may demand different signs at different labels. In the ambient model the same problem already appears on fixed positions in $C$. At $`H=0`$ all candidates equal $`B_j`$ and the center value is correct, but a supplied copy can still carry load. The unrestricted physical count still includes that copy. A test of necessity should force such incompatible responses on all but a small set of possible earlier word executions, or count the gates computing the responses even when their mixed slopes or probe adjoints vanish.

## 6. Evidence and dependencies

The combination in (5) uses [adaptive references, (29)](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/adaptive-references/result.md) and the read in [secants, (15)](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/adaptive-references/secants.md) at `0f8a285888c5de3e74e594e385eb1804f06609de`. [The earlier review](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-modes/review.md) at `51a6a8bb576d4ee9eb38d7ed754c51f9572e5432` concerns a different chart, a bound on close modes and multiple charged evaluations. Here the cap tests each label against the common lower estimate, allowing a growing number of arbitrarily close competitors with the specified alignment. [Sources and search limits](evidence.md) apply. No outside exponent, sorting, or virtual formulation theorem enters (5)–(6). These are author proofs with priority unresolved.

[Integer tests](dense.py) cover $`(p,m,t)=(2,2,1),(3,3,2)`$ in both models. The first size uses every test profile and every associated winning word. Of 1,730 input checks, 1,072 are designated probes, four are simultaneous competitions tying every label, and four reverse the uncoupled winning class. On 280 certified ambient inputs some margin does not exceed $H$. The replay expands shared sums and enumerates the small supports to audit values. It does not measure asymptotic graph size. [Lean](Cap.lean) checks the cap bounds, the label coverage implication, the strict final comparison and cancellation of its two auxiliary loads. All five lemmas report only `propext`, `Classical.choice` and `Quot.sound`. The margin constructions, branch interpretation, asymptotics and quantified examples remain hand arguments.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-bridge
python3 -B "$d/dense.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Cap.lean")
```
