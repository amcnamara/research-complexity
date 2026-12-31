# An exposed cut with an exact zero-or-one repair cost

One family of signed circuits for the [actual support](../../../../SPRINT.md) exhibits three effects at the **same** cut.

* The old readings remain independent modulo raw prices even with a particular one-gate repair supplied. Their global suffix slopes span every coordinate.
* On the exposed child that repair allows all readings to change at once. Any one retained reading would otherwise keep a whole shared computation alive.
* Erase the entire prefix and freeze the suffix. The exact minimum number of new maxima for scalar equality is **one at odd width and zero at even width**. The [full-fiber certificate](fibers.md#switching-after-the-change) requires one for both.

The family is deliberately redundant. It tests a rule applied to a supplied graph. It cannot price the difference of optima.

## A parent with shared ramps

Let $`m\ge4`$. Take $J$ bundles of $L$ readings each, $`l=JL\ge3`$, and $`N\ge1`$. For real prices $w$ write

```math
 b=w_1,\qquad a=-w_2,\qquad t=-w_3,\qquad d=w_m,\qquad
 A=[a]_+,\qquad s=[\max(-a,d)]_+ .
```

Here $s$ is a ramp height. Keep in the suffix a supplied homogeneous circuit for $F$, the support on all words except $0$ and $`e_1`$ (only the first bit set). Count its entire cost. All pair prices remain unrestricted. We have $`F\ge d`$ and $`h_m=\max(F,[b]_+)`$.

For positive integers $j$ take

```math
 R_j(s,t)=[t-2js]_+-[t-(2j+1)s]_+ .
```

Each ramp takes two physical maxima and lies in $`[0,s]`$. Assign $N$ distinct indices $`U_g`$ to each bundle $g$, and one private index $`p_i`$ to each reading $i$, all disjoint. For $i$ in bundle $g$ the old prefix supplies

```math
 E_i=\frac{\sum_{j\in U_g}R_j(s,t)+R_{p_i}(s,t)}{N+1},\qquad
 v_i=\max(b,E_i).
```

Compute each common sum once. The suffix receives $z$ and the raw bypasses, including those used by $F$. Put

```math
 C_A(x)=\min(A,\max(-A,x)),\qquad
 S(w,z)=\max\left(F(w),\ [b-A]_++\frac1l\sum_{i=1}^l C_A(z_i)\right). \qquad (10)
```

Use two maxima per clip by signed negation, one each for $A$, the residual hinge and the final comparison. With $K$ gates for $F$ the parent count is

```math
 \underbrace{2+J(2N+3L)}_{\text{prefix}}
 +\underbrace{K+2l+3}_{\text{suffix}} .
```

**Parent identity.** If $`a\le0`$ the clips vanish and the residual is $`[b]_+`$. Otherwise $`s=[d]_+`$. Each $`v_i`$ lies between $`[b]_+`$ and $`\max([b]_+,F)`$. The average of the clips lies between those same bounds capped at $A$. For $`b\ge A`$ all clips are $A$ and the residual restores $b$. For $`b\lt A`$ the residual is zero, and the comparison with $F$ gives $`h_m`$. Thus the original graph is exact at all prices.

## Fix the last label to zero

Expose by $`q_m=-1`$ on the last single and zero on everything else. Project onto the remaining singles and all their pairs. Since the two omitted words have last bit zero and $`e_2`$ is available, $`F(q)=0`$ and its derivative $`F_0`$ is the corresponding support excluding the same two words on the retained labels. The outer comparison ties. At the prefix, $`\max(-a,d)`$ chooses its first slot strictly. All other prefix maxima tie. Thus (10) survives with $`F_0`$ and the same readings with height $`s=[-a]_+`$. Every statement below uses *all* child prices simultaneously.

**No recovery of the readings.** Fix $`a=-1`$ and $`b=-1`$ in this child and vary $t$. Each $`v_i`$ equals its ramp average. At $`t=2p_i`$ only reading $i$ has a slope change, of size $`1/(N+1)`$. Raw prices along this line are affine and $`[b]_+`$ is zero. Hence the readings are independent modulo all raw coordinates and this extra feature. [Equation (13) of the earlier rule](../ir-redesign/readout.md#a-determinant-formula-for-the-best-guaranteed-count-at-the-cut) at `59b922a8000842df1834ec8af3b8b3c74e4e6f9f` earns no additional deletion at this cut.

**Scalar change.** For $`a\gt0`$ all $`v_i=[b]_+`$. For $`a\le0`$ the entire fiber is constant. Feed every suffix coordinate the same new $`[b]_+`$. This passes (3) of [the rule](fibers.md) with zero correction. It costs one new maximum. After strict choices the surviving prefix has $`1+J(2N+3L)`$ gates, so the *additional* net loss is exactly $`J(2N+3L)`$ if all other gates stay paid. Equivalently, if the derivative of $F$ costs $`K_0`$, the child costs $`K_0+2l+4`$. Any fixed polynomial number of shared gates can be released by choosing $N$. The proportion of this supplied graph can even tend to one by taking $N$ sufficiently large compared with the other costs. The full parent already admits the same cheap endpoint replacement by (10), so this gain can be entirely excess cost.

## Which signed witnesses survive?

1. **Before exposure, every reading has a singleton obstruction even with the repair.** Set $`a=2,b=-1,d=1`$, other singles apart from $`w_3=-t`$ strictly negative, and all pairs zero. Vary $`t\gt0`$. Then $`F=1`$ and $s=1$. In the independent fiber set $`z_i=0`$ and all other coordinates to three. The clipped mean is $`2(l-1)/l\gt1`$, so on an open ball the slope is the $i$-th coordinate vector divided by $l$. Take rows (4) at $`t=2p_i-\tfrac12,2p_i,2p_i+\tfrac12`$ with this slope. Their combination with weights $`(1,-2,1)`$ kills all features and every reading except $i$. The difference in $`v_i`$ is $`1/(2(N+1))`$. Multiply the combination by $`2l(N+1)`$. It has first coordinate one and support just $i$. This also proves the singleton claim for each bundle. Even here the **endpoint** works with the repair, illustrating the extra demands of (3). Parent obstructions of this type are necessary for minimality at this cut and cost, yet they do not certify minimality.

2. **After exposure, global slope span is still full.** Fix $`a=2`$, all other singles except $b$ strictly negative, and all pair prices zero. For $b$ in a small two-sided neighborhood of zero, $`F_0\lt0`$. Use the same independent fiber points to obtain every coordinate slope divided by $l$. Taking all inputs to the clips above two also gives slope zero. Thus (3) forces the correction to vanish and every $`z_i'=[b]_+`$ on this line near zero. Raw linear forms alone cannot do this. By contrast, any one old reading suffices in (3), by copying it everywhere using the same two cases in $a$ as for the paid repair. Each retained reading needs all $`2N`$ shared gates of its bundle. Without repair the only minimal support at this cut is the set of **all** bundles. With the one-gate repair there are none. This tests the strictness of (7) with identical feature lists on both sides.

## Exact cost for endpoint equality at the frozen cut

Erase every old prefix gate. Allow signed linear maps of all child raw prices into all suffix inputs $`z_i`$ and a raw linear correction at the output. The other bypasses, computations in (10) and the location of the cut stay fixed. Affine maps give the same lower test by taking the homogeneous limit. Pulling internal signals from the suffix up to a different cut or changing suffix operations is outside this particular cost statement.

**Even width.** Feed half the coordinates $a$ and half $`2b-a`$. For $`a\le0`$ both clips vanish. For $`a\gt0`$ their mean is zero for $`b\le0`$, is $b$ for $`0\le b\le a`$ and is $a$ for $`b\ge a`$. Hence

```math
 [b-A]_+ + \frac{C_A(a)+C_A(2b-a)}2=[b]_+ .
```

There is no new maximum. This change fails (3) despite its exact scalar output. It uses switches into new chambers of the fixed suffix.

**Odd width.** A raw linear correction must vanish on the nonempty open set $`F_0\gt[b-A]_++A`$ and therefore everywhere. For example a large positive third single with small first two prices gives strict domination. Fix $a=1$, all singles besides the first strictly negative, and pairs zero. Vary $b$ over the whole line. Each competing word has some negative single besides any contribution from the first bit. Thus $`F_0\lt[b]_+`$ for every $b$. The mean of the clips must be one for $`b\ge1`$ and zero for $`b\le0`$.

Write the new inputs on this line as $`u_i b+r_i`$. Each clip is at most one. On the positive tail they must all equal one, hence $`u_i\ge0`$, with $`r_i\ge1`$ whenever $`u_i=0`$. On the negative tail each clip is eventually $-1$ if $`u_i\gt0`$ and one otherwise. An odd number of signs cannot sum to zero. This rules out zero cost, and the paid replacement proves cost one.

## Checks

[Clip.lean](Clip.lean) checks the ramp bound, the scalar sandwich given the clipped bounds, the two-input identity and the parity consequence given the limiting signs. The circuit construction, limits and signed witnesses are hand proofs. [check.py](check.py) tests 11,200 tuples with an abstract competing branch, 20 normalized witnesses including all cross columns and their private child kinks, and the sign condition through width 12. These checks use exact rational arithmetic.
