# Hiding the parity choice from a whole catalogue of tests

The [common reservoir product](reservoir.md) has a simple repair if the tested vertex sets are known in advance. Change only which incidences enter the even-star equations. This defeats a stronger rule, even when the location of the reservoir is public. It also identifies what extra observation is sufficient to repair **this** example.

## Quantifiers

Use the same host, signs, cost and lower assumptions as [the original product argument](residual.md). A mask chooses a subset of physical edges, sums both incident bits on each chosen edge and demands zero modulo two. Such a check is automatic on an actual row. This includes the check in [the catalogue repair](reservoir.md#an-exterior-test-that-does-work) since testing one further bit at its two ends for equality can be done by conditioning.

There exist fixed $`\alpha,\gamma\gt0`$ with the following property. Fix an arbitrary family of systems of masks, with at most $`2^{\gamma P}`$ masks **including all the linear combinations within each system**. This allows any polynomial family of systems with $`o(P)`$ equations each. Choose the placement, including a hidden pattern of free edges, **after** the family. Use one placement for all permissions.

* As before, a compatible family of local assignments survives extensions through $`\lfloor\alpha P\rfloor+1`$ vertices on **every** completion, including global failures.
* Additionally, at any surviving assignment of at most $`\lfloor\alpha P\rfloor`$ vertices, take the marginal list at each vertex consisting of stars supported by the surviving family under that conditioning. For **each system simultaneously within the test**, one can choose one star per vertex from these lists satisfying that entire system. Choices for different systems need not agree. This holds even if a different system is selected at every test or on every assignment.

Thus interleaving these tests with repeated local consistency does not remove the family. For pruning a specified local star or an edge value include its vertex in the conditioning budget. The guarantee uses *individual* marginal lists with the linear system as the cross-vertex requirement. No promise is made about systems with larger joint span, computing a new mask from the input, or requiring the choices themselves to be locally consistent in additional groups.

## A stable supply of chord endpoints

In the [fixed cubic core](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#complete-to-the-prescribed-order-and-fix-the-charge) keep aside one matching chord of each replacement cycle. Each cycle has at least four unused places before matching and bounded length at most $J$ for a fixed constant. The graph $G$ without the chosen chords has edge expansion at least $`\sigma/2`$. A crossing chosen chord can be charged to a crossing edge of its own cycle. No cycle is charged twice. This graph is used only to construct witnesses.

Choose the small connected core set $D$ as in [the reservoir proof](reservoir.md#geometry-and-actual-answers). Let $R$ be the giant of $`G-D`$ and choose one attachment from $D$ into it along $G$. For a set $S$ of at most $`\alpha P`$ observed physical vertices remove the core vertices in $`D\cup S`$ from $G$, leaving $`G_S`$. Use $N$ for the full core order. The graph $`G_S`$ and each further deletion of a single vertex have unique giants of size greater than $`N/2`$ for sufficiently small fixed $`\tau,\alpha`$ by expansion. The same is true with up to $`\alpha P+1`$ observations. All these giants lie in $R$.

Call a vertex stable if it is in the giant of $`G_S`$ and stays in the giant upon deletion of **any other one** vertex. There are $`\Omega(N)`$ stable vertices uniformly in $S$. Here is a proof. In the giant $C$ of $`G_S`$, write $`U_y`$ for the vertices of $`C-\{y\}`$ outside its giant after removing $y$. If $`y\in U_z`$ then

```math
 \{y\}\cup U_y\subseteq U_z .
```

Indeed $`C\setminus U_z`$ consists of $z$ joined to the giant after deleting $z$. It is connected, has size greater than $`N/2`$ and misses $y$. Thus it survives in the giant when $y$ is deleted. It follows by strict growth that every nonstable vertex of $C$ belongs to $`U_z`$ for a stable $z$. After removing all stable vertices every remaining component has size at most $`N/2`$. Those inside $C$ are trapped in some such $`U_z`$. The others were already small. If $B$ denotes the stable set and $p$ the number of core vertices removed for $`D\cup S`$, expansion gives

```math
 (\sigma/2)(N-p-|B|)\le 3(p+|B|).
```

This proves the asserted bound, uniform as $`\tau,\alpha`$ decrease.

A cycle intact in $`G_S`$ meeting $B$ is entirely stable. Let $y$ be one of its stable vertices. Removal of any other vertex leaves the surviving cycle vertices connected to $y$. If removing $y$ separated the rest of the cycle from the giant, $y$ would have just one neighbor leading to that giant, since it already uses two cycle neighbors and the degree is at most three. Deleting that neighbor instead would trap $y$ outside the former giant, of size greater than $`N/2`$, contradicting stability. At most $`Jp`$ vertices belong to damaged cycles. Hence, decreasing the fixed fractions if needed, at least $`\beta P`$ intact cycles are entirely stable, for a uniform fixed $`\beta\gt0`$.

## The hidden choice

For each reserved chord with both ends in $R$ independently choose whether to count it. At $R$ impose even parity of the internal edges of $`G[R]`$, the attachment at its endpoint and the counted chords. On an uncounted chord allow the bit freely at each end, omitting it from both equations. All remaining unused incidences stay zero. Globally the counted chord bits still cancel, so the common lock, actual signs and forced-tree obstruction are unchanged. The stars are still linear. For proving local consistency pretend the attachment is one, as before.

Use the following local family. For any observed set $S$, project the assignments with a single defect in the giant of $`G_S`$, with the same fixed choices off $R$ as in [the local strategy](reservoir.md#why-the-primal-tests-fail-on-every-completion). Defects can be moved inside that giant using just edges of $G$. This proves restriction and extension as before. For a fixed assignment on $S$, the possible stars at any vertex $i$ obtained by extension to $`S\cup\{i\}`$ form a nonempty affine set. Indeed prescribe **one** defect location in the giant for $`S\cup\{i\}`$. Any other location there can be moved to it without changing those observations. With the location prescribed, all equations and the conditioning are affine. In particular this argument retains the uncounted chord variables as free shared bits in the witnesses.

Fix one combined mask and $S$. The mask has one guess on each entirely stable chord. Except with probability at most $`2^{-\beta P}`$ at least one of these guesses disagrees with whether the chord was counted. For small enough $`\alpha,\gamma`$,

```math
 2^{\gamma P}\sum_{i=0}^{\lfloor\alpha P\rfloor}\binom vi\,2^{-\beta P}\lt 1
```

eventually by the binomial bound. Choose such a common pattern against every mask and conditioning set. The mismatch depends on neither the conditioned values nor the permissions.

## Why disagreement suffices even after conditioning

Fix a surviving assignment on $S$. If an uncounted stable chord is selected, its bit may be flipped at just one end in the product of the marginal lists. In a witness for that endpoint, flip both ends of this free chord, which misses $S$. Therefore the mask sum can take either value.

Otherwise a counted stable chord $`uv`$ is omitted. Realize the conditioned values by an assignment with defect at $u$, moving it there in the giant. All stars except at $u$ already belong to their conditional marginal lists. Indeed $u$ remains in the giant on deleting any other observed vertex. Toggle the chord to move the defect to $v$, and take **only the new star of $u$**. That star is a valid extension since $v$ remains in the giant upon deleting $u$. Now the only unmatched edge is the omitted chord. The mask sum is zero.

Finally the image of the product of the conditional affine lists under the vector of mask sums of any one system is affine. If zero were missing, some linear functional would be identically one on the image, by separating the translate from the direction space. That combination was itself tested and attains zero, impossible. This proves simultaneous satisfiability for the stated family. The supported partial assignments survive all rounds because the very same family supplies every required extension and marginal witness. Region tests may also use a bounded number of additional observed vertices or $`O(\ell)`$ at once by reserving room in the linear budget.

## A concrete escape at the same cap

Contract the two ends of each reserved chord internal to $R$ **for the purpose of the parity test only**. Use a joint choice of enabled stars agreeing on the chord. The pairs are disjoint. With these choices, sum just the internal edges of $`G[R]`$ and the single attachment on its inner side. On the constructed inputs the result must be zero. At every vertex it equals the sum of the incident counted chord bits by the even equation. Whether a chord is counted is the same at both ends, so those terms cancel on the joint choice. No knowledge of the hidden pattern is needed.

Equivalently try each value of the attachment, requiring the sum to equal that value for a potential coherent row. Compute possible parities per singleton or per pair by enumerating at most $`16^2`$ choices with agreement, and combine by binary sum of sets as in [the previous test](reservoir.md#an-exterior-test-that-does-work). This costs $`O(P)`$ per candidate set and attachment, preserving all coherent rows. Only zero can pass on the correct candidate. The same positive propagation and reviewed regional test give one separator on all $U$ against all these failures and their downward changes at $`\ell-L+O(1)`$ NOTs and $`O(P^6)`$ total for a fixed catalogue of at most $`P^4`$ locations, including all winning runs. Matching pairs from the graph are known before the placement. Their equality contributes linearly many independent equations if appended to a single global system, outside the joint dimension guarantee above.

Consequently a fixed list of long parity masks with separate star choices misses a common product even with high-order consistency. Joining the choices in known pairs evades this obstruction cheaply. Neither result yields a growing lower gain for unrestricted physically minimized separators.

## Check

[masks.py](masks.py) uses a six-vertex complete bipartite backbone and two optional internal edges with four choices of the counted subset. It checks the empty and single-vertex conditionings, common defect projections and affineness of their independent sums. Of 335,872 mask cases, 2,308 reject the trial value one. All 186,368 disagreements on stable chords admit zero mask sum. Imposing equality on the two reserved pairs always restores the backbone parity obstruction. This tests the local linear step only. The expansion, catalogue count and circuit costs are hand arguments.
