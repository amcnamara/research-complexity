# The first offset switch can be indispensable in both full children

ADVERSARY · [Signed obligation](../../../../../../OBLIGATIONS.md) · Author obstruction. The unrestricted rates remain **Open**.

**All real prices are required.** A single comparison can be the first and only switching maximum at the true transition for **every** generic pair of opposite winners. After either fixing, that very comparison can be the last maximum of the same minimum child graph. Even fixing other surviving slots at the same time cannot then remove it. There is a cost for the construction. The parent is within a linear additive term of computing the two opposite values jointly. Its global minimality is open.

## Model and conclusion

Take $m=n+1$, $`n\ge2`$. For retained words $`x\in\{0,1\}^n`$ let $`p(x)=(x_ix_j)_{i\lt j}`$ and $`L_x(a,J)=a\cdot x+J\cdot p(x)`$. Put

```math
 A=h_n(a,J)=\max_x L_x(a,J),\qquad B=h_n(b,J),\qquad
 H=\max(A,s+B).
```

The new bit has price $s$ and its stars have prices $b-a$. Thus $H$ is the [sprint's full support](../../../../SPRINT.md) in independent coordinates. The output slope on each offset line changes exactly once from zero to one, at $`s=A-B`$. The previous [one-sided example](../ir-opposite/result.md#where-the-promise-first-fails) at `f844f54f461cb246063ecaa42fd98f80ec6cd379` falls below $A$ just before this point. Correct values for $`s\le L`$ with $`L\le A-B`$ and for $`s\ge A-B`$, together with nondecrease, already force the entire function by equality of the endpoint values. [Transfer.lean](Transfer.lean) checks this implication.

Count each physical binary maximum once with affine operations of either sign, raw inputs, shared wires and arbitrary depth free. Use the homogeneous graph. Scaling all prices by a positive scalar, dividing the output by it and taking that scalar to infinity removes every bias and all uniformly bounded absolute error on the whole space, by induction through either slot. $`G(j)`$ denotes the exact minimum for $`h_j`$. Let $K$ be the comparison count of **any supplied graph** giving both $A$ and $B$ as linear readings, sharing $J$ and permitting arbitrary interleaving. Each maximum is a free slot plus the positive part of its gap. A reading is linear in raw inputs and earlier positive parts.

There is a homogeneous graph of cost at most

```math
 K+5n+17                                                     \qquad (5)
```

with one marked physical comparison $Z$ satisfying the following facts.

* At a generic point of **each** open wall $`L_x(a,J)=s+L_y(b,J)`$ with $x,y$ respectively unique, the input gap of $Z$ is $`s+B-A`$ throughout a neighborhood. The output is locally $`A+Z`$. Every other gap is strict or identically zero in that neighborhood. Thus $Z$ supplies the full unit slope jump and the full gradient difference $`(-x,y,p(y)-p(x),1)`$. This includes $x=y$. Generic excludes proper hyperplanes in each wall. All $`4^n`$ pairs occur, by using sufficiently large independent fields and setting $s$ to tie.
* Use **any** center of either kind in coordinate order $`(a,b,J,s)`$,

```math
 q_-=(0,b_0,0,s_0),\quad s_0+\max_y b_0\cdot y\lt0,
 \qquad q_+=(a_1,0,0,s_1),\quad s_1\gt\max_x a_1\cdot x.
```

At either center the projected derivative in directions $`(v,v,F,0)`$ gives $`h_n(v,F)`$ on the whole price space. After fixing strict slots and linear simplification, the same prefix of the joint graph on identical fields suffices for both children, with its final needed comparison now performed by $Z$. It is indispensable even allowing every linear rereading of the unchanged earlier signals.
* For $`K=2G(n)`$ supplied by two separate copies of any homogeneous smaller minimum, the two resulting children use precisely the **same** $`G(n)`$ physical maxima. No simultaneous choice of slot substitutions in either projected derivative after strict substitution can remove $Z$ and keep the scalar correct. This stronger conclusion uses minimality of the smaller graph.
* With one extra comparison any prescribed real fraction of the wall charge, even negative or zero, can be assigned to the first switch, and the remainder to a coincident later one. The last two child assertions are unchanged.

The argument concerns a supplied graph. A rebuilt minimum can change gate identities entirely. Neither the extra slots nor the cost of computing both readings are free.

## Separate affine germs at the true transition

Use $`[u]_+=\max(u,0)`$. Set $`d=a-b`$, $`u_i=[d_i]_+`$, $`v_i=u_i-d_i`$, $`U=\sum_i u_i`$, $`P=\sum_i(u_i+v_i)`$, $`t=U-s`$. For a word define

```math
 z_i=(1-x_i)u_i+x_i v_i,\quad r_i=x_i u_i+(1-x_i)v_i,\quad
 z=\sum_i z_i=U-d\cdot x,\quad \sum_i r_i=P-z.
```

The larger score for this word is $`L_x(b,J)+U-\min(z,t)`$. Use the cap $`C(w,l)=\min(0,l)+\sum_i\min(w_i,[l]_+)`$ on nonnegative entries. It is at least $`\min(\sum_i w_i,l)`$, with equality if their sum is at most $l$ or if $`l\le0`$. For positive $l$ either one entry reaches it or the sum is unchanged. This is the [earlier cap inequality](../ir-opposite/result.md#two-affine-majorants-of-a-single-cap).

Set $`e=|J_{12}|`$, $`\delta_j=\lambda_j e`$ for two positive constants to be chosen. Use different buffers on the two sides. Define scores, affine in the word apart from the common pair term, by

```math
 \begin{aligned}
 c_0+L_x(f_0,J)&=L_x(b,J)+U-C((z_i)_i,t+\delta_0),\\[0pt]
 c_1+L_x(f_1,J)&=L_x(a,J)+P-t-C((r_i)_i,P-t+\delta_1).
 \end{aligned}                                               \qquad (6)
```

For example the clipped $`z_i`$ term is $`(1-x_i)\min(u_i,[t+\delta_0]_+)+x_i\min(v_i,[t+\delta_0]_+)`$. This specifies the price transform through linear operations on clipped real prices. No word is an input. Supply $`(f_0,f_1,J)`$ to the joint graph, and let $`H_j=c_j+h_n(f_j,J)`$ and $`g=H_1-H_0`$.

Relative to $`L_x(b,J)+U`$, the two subtracted amounts are at least $`\min(z,t+\delta_0)`$ and $`\min(t,z+\delta_1)`$. If $`z\le t`$ the first equals $z$, and if $`z\ge t`$ the second equals $t$. Thus $`\max(H_0,H_1)=H`$ everywhere. For positive buffers, a word strictly better on just one side has strict loss in the other transformed score. When $`z=t`$ both scores are their original affine expressions through an open neighborhood, since both caps have slack. The same slack holds in the relevant cap for a strictly winning word. Finiteness then shows at every true wall with unique side winners and $`e\gt0`$ that **throughout a neighborhood**

```math
 H_0=A,\qquad H_1=s+B.                                      \qquad (7)
```

On the two dominance margins (6) instead gives

| Condition | Both fields | $`c_0`$ | $`c_1`$ | $g$ |
|---|---|---|---|---|
| $`t\ge P+\delta_1`$ | $a$ | $0$ | $`-\delta_1`$ | $`-\delta_1`$ |
| $`t\le-\delta_0`$ | $b$ | $`s-\delta_0`$ | $s$ | $`\delta_0`$ |

These follow by taking one cap at a nonpositive threshold and the other above the full sum. For example in the second row the first cap is $`t+\delta_0`$ while the second is $`P-z`$. Overlap of the rows forces $`P=t=\delta_0=\delta_1=0`$, so their readings agree.

## Routing the physical comparison

On identical joint inputs $`(v,v,F)`$ take the **shortest prefix in a fixed topological order** whose raw and positive-part signals linearly give $`h_n(v,F)`$. Such a prefix exists. Its final gap is called $h$ and the reading is $`R+\kappa[h]_+`$ with $`\kappa\ne0`$, where $R$ uses only preceding signals and raw inputs. Evaluate $h,R$ on the actual transformed joint inputs throughout. Only when the fields coincide is the diagonal identity needed.

For $`l\ge0`$ let $`C_l(w)=\max(-l,\min(w,l))=[w+l]_+-[w-l]_+-l`$. Use exactly the latter implementation. It passes $w$ by two strict selections if $`|w|\lt l`$ and returns zero by strict choices if $`l=0`$ and $`w\ne0`$. Now set

```math
 \begin{aligned}
 T&=\max(t-P-\delta_1,-t-\delta_0),\qquad r=[T]_+,\\[0pt]
 d_*&=\beta e,\qquad u_*=h-g+d_*,\qquad L=|u_*|+2d_*,\\[0pt]
 G_*&=g+C_r(u_*)-\min(d_*,r),\qquad Z=[G_*]_+ ,
 \end{aligned}                                               \qquad (8)
```

with $`\beta\gt0`$. There is only one physical marked positive part $Z$. When $`T\le0`$ its gap is $g$. When $`T\gt L`$ its gap is $h$. Always $`|G_*-g|\le 2r`$.

Use a scalar $o$ which equals $`[g]_+`$ when $`T\gt0`$, and is strictly positive at the true wall when $`e\gt0`$. The following formula uses only a ratio of constants.

```math
 o=\frac{2\lambda_0}{\lambda_1}
       \big([P+\delta_1-t]_+-[P+\delta_1/2-t]_+\big).
```

Indeed $o$ is zero on the first dominance margin and $`\delta_0`$ on the second. At a true wall $`0\le t\le P`$ by pointwise comparison, so $`o=\delta_0`$. Form

```math
 \begin{aligned}
 Q&=H_0+Z-C_{2r}(Z-o),\\[0pt]
 W&=c_0+R+\kappa Z+o+\alpha(r-T),\\[0pt]
 Y&=Q+C_{[T-L]_+}(W-Q).
 \end{aligned}                                               \qquad (9)
```

Here $`\alpha`$ is a free real constant. If $`T\le0`$ then $`Q=H_0+[g]_+`$. Otherwise $`|Z-o|\le2r`$ by the unit Lipschitz bound for the positive part, so the same equality holds. Consequently $Q=H$ everywhere. If $`T\gt L`$, the two fields coincide, $`G_*=h`$, $r=T$, and $`W=H_0+o=Q`$. When $`T\le L`$ the final clip has zero radius. Thus $Y=H$ for all inputs, including every interface and $e=0$. In particular all oscillations that the helpers may have along $s$ preserve the exact scalar.

The cost through (6) is $`5n+3`$ maxima outside the joint graph. Pay $n$ for $u$, one for $e$, two for the positive thresholds and $`4n`$ for the clipped entries. In (8) pay one each for $`T,r,|u_*|`$, two for the clip, one for the minimum, one for $Z$. Pay two for $o$, two for the correction in $Q$, one for the last radius and two for the final clip. This gives (5).

### Why nothing earlier has to switch at the wall

Choose the constants once for the finite graph, before choosing test prices. For each winner pair take the open wall where these two words are uniquely optimal on their respective sides. The coordinates $`(a,b,J)`$ are free on an open set there, with $`s=L_x(a,J)-L_y(b,J)`$. In particular $`e=0`$ and any zero single difference can be avoided. On fixing the sign of $`J_{12}`$ and **any formal resolution**, the only $s$-dependence in (6) or the joint computation is through

```math
 t+\lambda_0 e,\qquad P-t+\lambda_1 e.
```

More explicitly, any resolved comparison gap in this part is a linear form in $`(a,b,J)`$ plus constant multiples $`l_0,l_1`$ of these two expressions. Resolve the shared elementary terms consistently with the signs of $d$ and $`J_{12}`$. All constants in the linear form and the multipliers are independent of the two parameters. If a multiplier is nonzero, vanishing identically on that wall imposes a proper affine condition on the two parameters by the coefficient of $`J_{12}`$ after substitution. Avoid the finite union. With both multipliers zero, vanishing identically on the wall means the row is identically zero in ambient space. This argument includes the two dominance depths and their comparison. In particular no cancellation of the $s$ coefficient by mixing the fields defeats the test. By induction all those gates have stable choices or persistent ties near generic points. In this order, an identically zero resolved gap on a neighborhood permits either slot.

At the true wall $`T\lt0`$, $r=0$, $g=0$. Choose $`\beta\gt0`$ avoiding the finitely many identities $`h+\beta e=0`$ on a wall patch. The two comparisons of the first clip and the minimum in (8) are then strict at generic points. The marked gap alone changes sign, by (7). The gates for $o$ are strict there, as are the correction clip comparisons since $`Z-o=-\delta_0`$. The radius comparison is strict. Finally choose $`\alpha`$ avoiding the finitely many identities $`W-Q=0`$ on wall patches. This is possible since $`r-T\gt0`$ there. Both final clip comparisons are strict. Thus every other comparison is stable or persistently tied near a generic wall point, including those downstream of $Z$. Their selected linear slots reduce the output to $`H_0+Z`$ in that neighborhood. This is a unit collected coefficient for $Z$.

### Both derivatives, including joint slot attempts

At either fixing center $`e=0`$, $`T\gt0`$, and both transformed fields and the pair vector are zero. Thus $`h=g=u_*=L=0`$. The final clip passes $`W-Q`$ strictly, eliminating $Q$ at all consumers of the output. The earlier clip passes $`u_*`$ strictly, and the minimum passes $`d_*`$ strictly. Linear cancellation gives $`G_*=h`$ and $`r-T=0`$. These identities follow from strict substitutions alone and persist under **any** further choices at remaining tied gates.

In the child directions the differences $d$ have variation zero. All positive parts of these differences and their complements have zero variation, even with slot choices on ties. On the first dominance margin the first threshold exceeds every entry strictly and the second threshold is strictly negative before its positive part. In the opposite case their roles reverse. Hence (6) feeds $`(v,v,F)`$ in the derivative, even if a tie between two zero-variation terms in a clipped entry is further fixed. On the first margin $`c_0=o=0`$. On the other $`c_0=s-\delta_0`$ and $`o=\delta_0`$. The same physical $e$ is used in both buffers, so the cancellation holds even for a further slot fix in $e$. The variation of $s$ is zero. It follows that strict substitution and linear collection leave precisely

```math
 R(v,v,F)+\kappa Z',\qquad Z'=[h(v,v,F)]_+ .                \qquad (10)
```

Here $`Z'`$ uses the marked physical gate. The old copy of the last prefix gate and all later joint signals are disconnected. The chosen shortest prefix excludes an affine repair of $`Z'`$ from its unchanged predecessors. With two smaller minima ordered first copy then second, the shortest prefix ends at the last gate of the first copy. Any shorter reading contradicts minimality. In that case any simultaneous slot substitutions removing $`Z'`$ in (10), even with new free linear wiring, would give fewer than $`G(n)`$ maxima. Disconnected computations cannot reappear just by fixing remaining ties because the strict substitutions above canceled them algebraically. Adding new gates or globally redesigning can of course replace a named label. The smaller minimum is still the lower bound on total cost.

### Signed cancellations at equal offsets

Order an extra $`[g]_+`$ **after** $Z$ and replace the formula for $Q$ by

```math
 H_0+(1-c)\big(Z-C_{2r}(Z-o)\big)+c[g]_+
```

for arbitrary $`c\in\mathbb R`$. This leaves $Q$ unchanged identically. At generic true walls only the two designated positive parts switch. Their collected contributions to the unit jump are $`1-c`$ and $c$ in either telescoping direction, since the clip corrections are identically zero with strict resolved choices there. At $c=1$ the first comparison supplies no net jump but is still indispensable in both minimum children. At $`c\gt1`$ its contribution is negative. At the fixing centers the final strict selection still eliminates $Q$. The extra comparison is charged even when a different graph would remove it.

## Comparison and checks

The [earlier concentration theorem](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/surviving-jumps/concentration.md) at `dad4c31cace66934cc2ac8824d8dfb26b0b2b414` already concentrates generic scalar wall contributions for arbitrary supplied convex functions by extrapolation. It allows quadratic overhead in general, linear under a simple-switch assumption, and distinguishes net influence from the first switch. Even two ordinary smaller calls and their final maximum already concentrate this particular transition, but that maximum is strict on the two far cones. The additional requirements here are the **first** switch with stable surrounding gates and its reuse as a necessary comparison in both exact smaller graphs, with the cost in (5). The [signed edge calculation](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records/adjacent.md) at `4912abeb9d7a7895ca7728534c7d49556113ffff` allows a change at several gates with signed coefficients.

[Gagneux et al., preprint v2, Proposition 6.3](https://arxiv.org/pdf/2501.03017v2#page=12) treats the sign restriction from convexity at an isolated switch. The coincident example deliberately leaves isolation. The [earlier cap comparison and references](../ir-opposite/result.md#attribution-and-verification) apply to (6). I searched program and cumulative evidence including semantic retrieval on slopes, first switches, cancellation, offsets and joint readings. The local history index warned of staleness. I checked the primary preprint and the offline scholarly citations and references of `arxiv:2501.03017` and `doi:10.1007/s10851-025-01253-x`. They matched the same records, 13 S2AG citations and 32 references with one Crossref citation and three references. The CS snapshot of 2026-11-10 has citing years from 2020 and abstracts from 2018, arXiv 316 metadata through 2026-12-29 and Crossref links through July. Edition differences and priority remain open. No external result is needed to verify the identity.

[Transfer.lean](Transfer.lean) proves the positive-part clip formula, the near and far gap identities, the exact intermediate correction, final selection given the far reading, and the monotonicity observation. All six axiom reports give only `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19.0. The two score lists, genericity and slot and resource arguments are hand proofs. [offset.py](offset.py) tests two supplied four-entry score lists. It checks all 16 ordered winner pairs at the transition and adjacent offsets, with the marked switch alone and with three signed splits. It also checks 1,372 projected directions at four scaled centers and 15,625 grid prices including ties. These tests establish no minimality or asymptotic bound.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-offset
python3 -B "$d/offset.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Transfer.lean"
)
node graph/github_math.cjs "$d/switch.md"
```
