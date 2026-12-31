# A test for the cost of correcting only the scalar

Author proof for [signed](../../../../../../OBLIGATIONS.md). This tests the [scalar identity (3)](../ir-minority/mixture.md#2-only-the-scalar-has-to-match) at `a5fb9c43d32f58900532adca8eb04054bf233ca1`. It concerns a fixed proposed computation and **arbitrary** additional nonlinear work. The test imposes no span, activation-pattern or word-order condition on that work.

## Precise operation

Write $`p_m(x)`$ for all singles and distinct unordered products of $m$ binary bits, $`D_m=m(m+1)/2`$ and $`h_m(w)=\max_x w\cdot p_m(x)`$. Let $`G(m)`$ be the least number of physical binary maxima for $`h_m`$ on the entire real price space. Allow arbitrary real signed affine maps, depth, fan-out, bypasses and sharing. Dividing the computation at $`tw`$ by $t$ and letting $t$ increase to infinity drops all biases by induction, and removes any uniformly bounded absolute error. We use exact homogeneous graphs.

Take $`k=\lceil2\log_2(m+1)\rceil`$, $n=m-k$, $`p=\lfloor n/2\rfloor`$. The first $p$ retained bits are $x$, the remaining $n-p$ are $y$. The last $k$ bits encode $`Z=\sum_{l=0}^{k-1}2^l z_l`$. Use a common list of $p+1$ affinely spanning weights $`a\in\{0,\ldots,m\}^p`$ and one probe per weight near the price

```math
                       -(a\cdot x-Z)^2.
```

Reduce squares of bits to singles. All retained words have a completion since $`pm\lt2^k`$. The indicated price exposes precisely these completions. Use prices generic in the relative interior of the same normal cone, as close to the indicated price as required. In particular they vanish on all pure $y$ coordinates, by considering $`x=0,Z=0`$ and the empty word, singletons and pairs of $y$. All probes use the same direction map embedding **all** child prices on the retained singles and pairs, zero elsewhere. Both the raw embedding and each directional derivative compute the same scalar $`h_n`$ for all prices.

For $`H(v)=[v]_+`$, replace the positive part at gate $i$ in the proposed mixture by

```math
            \phi_i(v)=(1-t_i)H(v)+s_i v,                            \qquad (36)
```

where $`t_i`$ counts selected probes strict there and $`s_i`$ counts the positive ones. Evaluate successively on the **changed** inputs, with no internal corrections. Choosing the opposite orientation makes no difference since $`v+(1-t_i)H(-v)-(t_i-s_i)v=\phi_i(v)`$. Each $`t_i=1`$ removes one maximum. Count every other site once. Let $Q$ be the actual number of such removals, excluding any restored hinges.

The final repair may use all raw inputs, all signals of this computation including the original linear slots evaluated on its new readings, and any new signed acyclic computation of $r$ maxima. Require only a scalar equal to $`h_n`$ at the end. This is equivalent to recovering its discrepancy from the proposed scalar since that scalar is available for free. There is no charge for choosing a basis or adding linear combinations. All earlier gates made available for free must retain their prescribed functions. An auxiliary may even be interleaved subject to that condition. Feeding changes back into those functions is a separate case.

If the parent uses $`P=G(m)+K`$ maxima, the fixed construction charges $P-Q+r$. The deletion relative to the true minimum is

```math
                      \Delta=Q-K-r .                                 \qquad (37)
```

Removing unused gates or replacing the proposed computation can change this price. The lower bound on $r$ below still holds if any of the free functions are dropped without changing the others.

## Local lower bound

Fix $d$ of the $y$ labels as a group and another as a selector. Let $`u(v)`$ set the selector singleton to one, allow all $`D_d`$ prices $v$ within the group, and set all other coordinates to zero. Then $`h_n(u(v))=1+h_d(v)`$. Suppose the free signals, restricted to a neighborhood of $v=0$, can all be supplied by one graph of $b$ maxima there. Every exact scalar repair satisfies

```math
                       r\ge G(d)-b.                                  \qquad (38)
```

Indeed substitute that graph and differentiate the repaired output at $v=0$ in every direction. Affine gates pass their linear parts, strict maxima pass the winning derivative, and tied maxima use one maximum of derivatives. The same graph works for every direction and uses at most $b+r$ maxima. Positive homogeneity of $`h_d`$ gives the full target everywhere in direction space. This also works when agreement is only local and when a comparison remains tied on an open set. In particular $b=0$ if each free signal is affine on the neighborhood. Raw bypasses are permitted. No vector of discrepancies is requested.

## A six-comparison identity

The following operation will be applied separately to each group price $v$. Write $L$ for the positive part of the raw selector singleton. Given a scalar $F$, form

```math
 \begin{aligned}
 A&=|F-L/2|,\qquad U=L-A,\qquad T_C(v)=\max(-C,\min(C,v)),\\[0pt]
 S(v)&=H(v-A)-H(-v-A)+T_A(T_U(v)).                              \qquad (39)
 \end{aligned}
```

The absolute value uses one shared maximum before processing the coordinates. Each coordinate takes two positive parts and two successive two-comparison operations in the order shown. If $`0\le F\le L`$, then $`0\le A\le U`$. The nested clipping equals $`T_A(v)`$. The tails restore the original $v$ by separating $`v\ge A`$, $`v\le -A`$ and the middle interval. Hence (39) is exactly the identity for unbounded real coordinates.

All the displayed gaps tie at each probe whenever $F=0$ there, since $L$ and every group price vanish there. Now on the mixed execution at $`u(v)`$ suppose $F$ is constant in $v$ and $`|F-1/2|\ge3/2`$. Then $`A\ge3/2`$ and $`U\le-1/2`$. For every $`|v|\lt1/2`$ the two tails are zero, the inner minimum is $U$, its enclosing maximum is $-U$, and both comparisons in $`T_A`$ give $-U$. Thus $`S(v)=-U`$ is constant. **Every individual comparison has a fixed branch** on that open box. Its positive-part version, even if obtained by subtracting a linear slot, is affine. The order of the two operations matters once $U$ becomes negative.

If this is the only route for those group prices into the remaining graph, all its subsequent values are constant on the slice. The raw prices remain available to the repair. Equation (38) applies with $b=0$ if the other inputs and controls are constant there. [Scalar.lean](Scalar.lean) checks the all-price identity, each fixed branch and both threshold tests used below.

## Small excess for the specified mixture

Fix any one spanning list as above **before** building this example. Start from one minimum graph. Use the interval controls of [the interaction example](../ir-minority/interaction.md) at `a5fb9c43d32f58900532adca8eb04054bf233ca1`. Encode each listed weight by the distinct integer $`j=\sum_i (m+1)^{i-1}a_i`$. Put

```math
\begin{aligned}
 \beta&=-w_{z_0},\quad \alpha=\tfrac12\sum_i(m+1)^{i-1}w_{x_i z_0},\\[0pt]
 \mu_j&=\min(\alpha-(j-1/2)\beta,(j+1/2)\beta-\alpha),\\[0pt]
 B_j&=H(L-H(\mu_j)),\qquad F=\sum_j (L-B_j).
\end{aligned}
```

At most one $`\mu_j`$ is positive for any parent price. Every summand lies in $`[0,L]`$ and it is zero unless $`\mu_j\gt0`$. Thus $`0\le F\le L`$. Feed the group prices through (39) before the minimum graph and leave the other inputs alone. This gives an exact all-price parent with excess

```math
                K=3(p+1)+2+6D_d .                                   \qquad (40)
```

This includes the minimum and positive part of each interval test, each $`B_j`$, $L$ and the absolute value. The old graph is used once.

At the square price with code $j$ one has $`(\alpha,\beta)=(j,1)`$. The strict interval signs persist at sufficiently nearby generic probes. The two controls involve only discarded coordinates, so their directional readings in the common embedding are zero. They remain zero under (36) and do not feed any mixed child terms through sign changes. At $`B_j`$ the gap is strictly negative only at probe $j$, and is otherwise tied. On $`u(v)`$ the winning zero there really differs from the hinge of the derivative gap, which would be one.

For any sublist $J$ the resulting $`B_j`$ is zero for $`j\in J`$ and $L$ elsewhere. Consequently $`F=|J|L`$. All comparisons in (39) are tied at the probes, including its absolute value. For $`|J|\ge2`$, the entire graph therefore meets (38) with $b=0$ and

```math
                      r\ge G(d).                                     \qquad (41)
```

This holds simultaneously for every choice of sublist, including choices made after inspecting every gate. The old graph can have any strict signs and dependencies. Its inputs on the test box are constant. No assumption that its downstream comparisons take their old branches enters the proof.

### A positive nominal budget after paying for the construction

Put $`d=\lfloor m/\log_2^{3/4}m\rfloor`$ for sufficiently large $m$. There are enough $y$ labels. By the [reviewed lower bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md),

```math
 K=O(m^2/\log_2^{3/2}m)=o(m^2/\log_2 m),\qquad
 G(d)=\Omega(m^2/\sqrt{\log_2 m}).
```

The full interval of budgets $`Q=\Theta(m^2/\log m)`$ therefore has $`Q-K\sim Q`$ but $`r/Q\to\infty`$ for every such multi-probe sublist. In fact any sublist of at least two probes producing a positive net saving at the price (37) must have $`Q\gt K+G(d)`$.

There really are sublists at the indicated scale in the sparse case. For clarity, the [coverage argument](../ir-minority/mixture.md#3-finding-a-large-deletion-budget-in-the-adverse-family) gives at least $`p^2/2`$ distinct strict labels on this list. In the normalized graph the raw gap map is injective since otherwise the scalar is linear on a nonzero line, contrary to full dimension. On the normal span of each probe its image lies in the span of the two signed columns per actual strict gate, by [weighted (4)](../ir-restrict/weighted.md#3-from-one-physical-graph-to-a-matrix) and genericity. The price forms $`(a\cdot x-Z)(v\cdot y)`$, using any $p$ of the $y$ bits here, belong to that span of normal prices. Differences across weights span all $`p^2`$ mixed coordinates. This proves coverage for the supplied graph itself.

Bin positive multiplicities in dyadic intervals $`[a,2a)`$. In the largest bin select each probe independently with probability $`1/(4a)`$. Each gate in the bin has probability at least $`1/8`$ of exactly one owner by the union bound after specifying that owner. Thus for

```math
              T=\left\lfloor\frac{p^2}{16(1+\lfloor\log_2(p+1)\rfloor)}\right\rfloor
```

some sublist has $`Q\ge T`$. Either a single probe has at least $T$ strict gates already, or take the first prefix of that sublist reaching $T$. Adding a probe increases $Q$ by at most its own strict count, even if some earlier single hits disappear. This gives $`T\le Q\lt2T`$ with at least two probes. Randomness was only used for existence. On a failed near-cubic record, the single-probe case is impossible for large $m$, since the extra size is $`o(T)`$ and the allowed net deletion is $`o(T)`$.

**Limits.** This first example does not exclude larger $Q$ beyond the paid bound or a change to the formula. Restoring all the $`B_j`$ to hinges costs at most $p+1$ comparisons and restores $F=0$ on the mixed input. Indeed, leaving at most one marker selected gives the identity (39). The old mixed graph then gets the ordinary child input again. Its scalar need not be correct, but the local obstruction disappears. A free internal correction can likewise add $L$ at each selected marker, giving $F=0$. This is why the [second example](adaptive.md) allows the choice of which single hits to keep linear. Both constructions can be simplified on the parent. They test final repair with the supplied readings held fixed. Complete redesign remains available.
