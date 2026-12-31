# What must still vary after freezing measurements

MIX · [Recourse](../../../../../../OBLIGATIONS.md) · [Section theorem](sections.md) · Structural lower bounds, author candidate.

**Decision open.** One mixture per word suffices to freeze almost a full output dimension of prescribed affine readings while retaining a hard table with a small row shift. Even in the resulting single fiber, the slack changes across translations must have high nonnegative rank. The rank is measured with both the inequality and the translation indexing a row. This is the precise point where an inference to the number of physical inequalities can fail.

## 1. A lower bound across translations, with arbitrary recourse

Take **any** pair $`R=C_n+Q`$ with the real lifts of the [brief](../../../../SPRINT.md), of costs $b,a$ respectively. Fix any affine measurements of $`C_n`$ whose joint direction kernel $V$ meets (1) in [the proof](sections.md). There is one simultaneous value of the measurements and a list of mixtures $`c_B`$ with that value satisfying the following conclusions. Fix a finite generating list $`q_j`$ for $Q$. For every $B,j$ take **any** positive preimage of $`c_B+q_j`$ and let $`s_i(B,j)`$ be its slack on physical inequality $i$. Arbitrary fibers, equations and different choices even at coincident outputs are allowed. The same preimage is used across prices. The mixtures and prices precede these choices. In particular one can mix the preimages of the underlying word images plus $`q_j`$ with the word probabilities from the proof.

Split the slack in any way as
```math
   s_i(B,j)=m_i(B)+e_i(j)+G_{(i,j),B},
           \qquad m_i(B),e_i(j),G_{(i,j),B}\ge0.
```
One choice takes $`m_i(B)=\min_j s_i(B,j)`$ and then the minimum over $B$ of the remainder as $`e_i(j)`$. Every such split satisfies
```math
                 b+\mathrm{rank}_+(G)+1\ge 2^{k/16}.                 \qquad (7)
```
The term $b$ can be replaced by the nonnegative rank of the matrix of the $`m_i(B)`$, including zero when all of it is zero.

**Proof.** Use the row scores of (2) with linear parts $`l_A`$. Choose $`j_A`$ maximizing $`l_A`$ on $Q$. The support slack in $R$ at $`c_B+q_{j_A}`$ is exactly $`-w_A(c_B)`$. By linear programming duality at an attained support it is $`\sum_i f_{Ai}s_i(B,j_A)`$ with $`f_{Ai}\ge0`$ independent of $B$. The equation multipliers vanish on differences. Thus the normalized table equals
```math
  \frac1\lambda\sum_i f_{Ai}m_i(B)
  +\frac1\lambda\sum_i f_{Ai}G_{(i,j_A),B}
  +\frac1\lambda\sum_i f_{Ai}e_i(j_A).                               \qquad (8)
```
The first term uses at most $b$ products. In the second, nonnegative row combinations of $G$ need only its original factors. The last term is a nonnegative row constant. Increase this constant by $`1-\delta_A`$, using (2), and include the empty row with constant two, setting all other factors to zero there. This uses just one constant-column term. The resulting table has entries two and one at intersection sizes zero and one, respectively. The [same rank theorem as for the section](sections.md#statement) gives (7).

This also works with a joint factorization on the original word columns, using the right vectors for $`p(x)+q_j`$ as slacks and averaging with the same probabilities. Only the positive block is used. The negative generator list can be replaced with any list containing an optimizer for each displayed row. No sharing between factor blocks is required.

**What the budget buys.** With $`k=\lceil24\log_2 D\rceil`$ a hypothetical $`a+b=o(D^{3/2})`$ forces $`\mathrm{rank}_+(G)\ge D^{3/2}-b-1`$ even after every allowed replacement and split. With $\dim V$ a fixed positive fraction of $D$ and $b$ polynomial the lower bound becomes $`2^{\Omega(n^{1/7})}`$ by choosing $k$ in (1). This holds for the same level set against every such positive presentation. For the minimum split it requires at least that many distinct translation profiles $`G_{\cdot,B}`$ in that fiber. For $Q$ a point take $`m_i(B)`$ equal to the whole slack. This recovers the ordinary rank test. Padding replaces the counts by at most $a+2b$ and (7) applies afresh, including to separate lifts for the two terms.

This strengthens the scope of a common-rule test. In particular if the differences $`s_i(B,j)-s_i(B,j_0)`$ depend on $B$ only through the fixed measurements, the minimum split makes $G=0$ in the selected fiber. The dependence on $j$ need not be affine. The [earlier containment audit](../../../../../../SECOND-LOOK.md) at `a5aaee55e9f1cfc20e8d7f804727ce1673a881d6` instead allows dependence on the vertex but assumes affine rules over shared domains of uncertainty. Neither restriction follows from the other. A rule prescribed only for individual binary words need not retain a common value after mixing nonlinearly in their measurements.

## 2. One preimage per mixture at a common translation

This tests which physical readings can be made constant **without** restricting their dependence on translations elsewhere. Take a positive lift in its affine hull with direction space $L$ and linear output part $P$. Let $J$ be any linear measurements of the lift variables, including any subset of physical row readings. Assume $Q$ has interior, or first use [padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `9a6915411e271543cc4797fdfd0969ec83aba1d9`. The negative term then contains $`C_n`$ as a summand. Write $Q,R,b$ for the terms and positive count after this optional step.

Suppose $`V=P(\ker(J|_L))`$ satisfies (1). In particular this holds if the rank on $L$ is at most $`D-CNp^7`$, since $P$ is onto. Pick any interior translation $q\in Q$. Use a relative interior preimage $`y^0`$ of $`c^0+q`$. Such a preimage exists since $`c^0+q`$ is interior to $R$. Extend the segment from the output of any relative interior point past $`c^0+q`$ a little, lift there and interpolate. A coincident starting output needs no extension.

Choose $`v_{\star}\in L`$ projecting to $`c_{\star}-c^0`$ and $`v_B\in\ker(J|_L)`$ projecting to $`c_B-c_{\star}`$. For a sufficiently small **common** $t\in(0,1]$ all
```math
 y_B=y^0+t(v_{\star}+v_B)
```
are feasible, by relative interior and finiteness. Their readings $`Jy_B`$ coincide. Their outputs are $`q+c'_B`$ with $`c'_B=(1-t)c^0+t c_B`$. Equation (2) persists with scale $t\lambda$. The target mixtures are physical. The chosen lifted points may use any part of their fibers, with no assumption of affine recourse on target words.

The same reasoning works after any common exposed face and projection leaving a $`C_n`$ target, with $n$ now the retained size. Apply the argument on the induced affine hull. If the projected target has a translation, assign it to the target and positive term consistently. Padding commutes with these operations. Additional equations fixing $J$ at the chosen value preserve all displayed lifted columns. No inequalities are charged for them.

If $J$ includes readings of a set $I$ of physical inequalities, these can be made equations and discarded. Tighten all other rows to the maxima at the chosen points, and let $T$ be the projected body. It is bounded by the untightened body. Define the gain in row $A$ as
```math
       g_A=\max_{y\in T}w_A(y-q)/(t\lambda).
```
The normalized attained slacks on the columns are $`(1-|A\cap B|)^2+\delta_A+g_A`$. Single hits imply $`\delta_A+g_A\ge0`$. If every $`g_A\le 1-\delta_A`$, the [grouped bound](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/review.md) gives $`b-|I|+1\ge 2^{k/16}`$. Thus in a subcubic pair, at the logarithmic scale, **some** gain exceeds $`1-\delta_A`$ even when one freezes all those readings and imposes their values as equations. This bound permits reoptimization. It leaves open which other inequalities would have to absorb these gains across many choices of $J$.

One concrete application is to the [measured-pair obstruction](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/limits.md) at `8647f8ee2d78c23f94331abf62fb4b2fa0730884`. If the measurements leave a positive fraction of the edges unmeasured, choose their kernel in the section theorem. The random marking in that proof permits this simultaneously with its stated conditions, by concentration of the number marked. In fact (1) suffices for **arbitrary** real measurements. With one fixed base translation the base columns now have identical measured readings, even with the extra box treated as a fixed product point. Use the [freezing lemma](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/mixtures.md) at `594fd602220e6fbd72ac01eaf55c79ed240f4120`. Fix the same preimages on all added segments at these common scales. Tightening removes their motion and the independent box entirely. The original base loss still has to be paid. For zero original addition the normalized shift is at most $`\delta_A`$. This changes the allowed prices to block sums with bounded initial shifts. It respects the older obstruction for the prescribed coordinate selector prices and exact target zeros.

## 3. Why this does not yet force cubic size

The [opening report](../../reports/2026-12-31-063034-startup.md) at `0d59c9391e62a2940e636c7e09af15873fcf95e4` gives the shared record-minimum argument. If $`\liminf V(n)/n^3=0`$ for the cost of the brief, take successive record lows of that ratio and minimizing pairs, using the integer minimum. For any common exposed face projecting to $`C_{n-d'}`$, $1\le d'\lt n$, let $Z$ count the physical inequalities tight throughout the two lifted faces. Converting them to equations gives
```math
   Z\le V(n)-V(n-d')\le V(n)(1-(1-d'/n)^3)\le 3d' V(n)/n.              \qquad (9)
```
This invokes exact minimization over bodies. [RED](../sf-red/faces.md) at `12fcbeb6a0e28400ddc758bef0b836baf10aabf8` shows why one cannot demand a positive net saving on all comparable-cost pairs after padding. No step of (7) assumes such a saving. For fixed $d'$ these are $`o(n^2)`$ readings, far within the freezing allowance. But different prices may use different faces. Freezing their readings in one lift at one translation does not give common preimage differences across translations. Even (7) at exponential scale bounds a matrix with an extra translation index, which can have many rows for a single physical inequality.

The exact missing implication for the supervisor is a joint bound $`\mathrm{rank}_+(G)=o(D^{3/2})`$ for **one** choice in (7) on the logarithmic section, or a uniform $`g_A\le1-\delta_A`$ in Section 2, each on an assumed subcubic sequence and with any paid changes included. Either would contradict the stated cost. The [earlier translated table](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/translations.md) at `4508d253cdbcad025c179c64da823afbc0fe6a4b` warns against bounding a matrix after changing which indices share a factor. A single product on prices versus translated columns need not be one product when the translation moves to the price side. There is no such rank-preservation premise in (7).
