# Agreement on how to group contact payments

**Supervisor test · faces · candidate.** Separate choices by the measurement price and by the word can each make the contact vectors constant, using the **same** lifts, duals and witnesses. Requiring the two sides to agree on a successful grouping from short lists has a different consequence. At polynomial width it forces exponentially long lists in the regime below. This tests a possible missing implication in the [hour-three decision](2026-12-31-202418-hour-03.md). It supplies no unconditional bound on either original minimum.

Use the [grouped contact test](grouped-variation.md#measurements-and-claims) on a prescribed list, with $`d=n-2\lfloor\log_2 n\rfloor-1`$. The positive face projects to $`K+J`$ for the correlation pyramid $K$ and projected negative face $J$. At price $`z_A`$ the loss along $`b_X=(1,c_d(X))`$ is $`(1-|A\cap X|)^2`$. On each nonempty disjoint probe $`(A,X)`$ take a crossing of direction $`b_X`$ at each surviving contact price $`z_C`$, $`|C\cap X|=1`$. Weight the slack differences on a positive-rise segment by one dual fixed at $`z_A`$ and divide by the rise. Use the grouped signed vectors or clip after grouping. Motions, equations, real coefficients and unbounded fibers are as in the linked test.

## How often can two lists agree?

Fix a lift with $b$ positive inequalities and a dual per price. A grouping is one partition into blocks of size at most $s$. Let the price side name up to $u$ partitions using only $A$ and the word side up to $v$ using only $X$. They can depend on the entire fixed presentation. A probe passes if **some** common member satisfies the test on that probe. Permit fresh witnesses per probe, fewer than $`T=2^{\lfloor d/8\rfloor}`$ deleted contacts and up to $L$ classes with dimension at most $`h-1`$ per class and coordinate envelopes of total error below half as in the previous test. One common partition serves every class of a passing probe.

Under the uniform law on all $`3^d`$ disjoint probes, the passing fraction is at most

```math
 \sqrt{uv}\,\rho^{1/4},\qquad
 \rho=\min\{1,(1+4T((b+1)2^s)^{hL})(2/3)^d\}.                         \qquad (1)
```

In particular, if $`hL(\log_2(b+1)+s)=o(d)`$, a constant passing fraction requires $`uv=2^{\Omega(d)}`$. The same conclusion holds with public randomness independent of the probe, by conditioning on it.

**Proof.** For any one fixed partition the [block and subset count](grouped-variation.md#which-rows-must-be-identified) bounds the passing probability by $`\rho`$. This uses the support zeros on contact faces and the [Kaibel–Weltge rectangle bound](https://arxiv.org/pdf/1307.3543v6#page=3). A union over the partitions actually used could be enormous. Instead, for events on the two sides of marginal probabilities $p,q$, their joint probability is at most $`(pq)^{2/3}`$.

Here is a direct proof of that product estimate. A single coordinate has states $`00,01,10`$ equally likely. Conditional expectation from the first bit to the second sends nonnegative values $`x^2,y^2`$ to $`(x^2+y^2)/2,x^2`$, with $`x,y\ge0`$. Its output norm of order three is at most the input norm of order $`3/2`$, both with marginal weights $`2/3,1/3`$. Cubing and clearing denominators gives

```math
 4(2x^3+y^3)^2-3((x^2+y^2)^3+4x^6)=(x-y)^4(x^2+4xy+y^2)\ge0.
```

Hölder gives the bilinear inequality $`\mathbb E[f(A)g(X)]\le\|f\|_{3/2}\|g\|_{3/2}`$ in one coordinate. Condition on the remaining coordinate pairs and apply this inequality first. The resulting two slice norms depend only on their respective remaining bits. Induction gives the same inequality in every dimension since iterating norms of the same order gives the full norm. Use indicators.

For each partition let $p,q$ be the probabilities that it is named on the respective sides. Its successful common use has probability at most $`\min(\rho,(pq)^{2/3})\le \rho^{1/4}\sqrt{pq}`$. Sum by Cauchy–Schwarz, using that the two sums of marginal probabilities are bounded by $u,v$. This proves (1). Only agreement on the partition is required. The two sides need not anticipate the actual winning witnesses or the classes.

## Both separate readings on one pair

Start from **any** admissible pair of total cost $B$ with $a$ negative rows, keeping the full sum if given. Put $`l=\lfloor\log_2 d\rfloor`$, $`m=\lceil d/l\rceil`$ for large $d$. At cost $`B+a+O(d^3)`$ one presentation admits both of the following simultaneously, with block cap $`s=m`$.

* A partition per $A$ makes the payment vector constant across contacts for each disjoint $X$.
* A partition per $X$ makes it constant across contacts for each disjoint $A$.

No deletions or approximation are used. The very same dual per measurement and lifted endpoints per hit work in both statements. This is a favorable selection on a redesigned pair.

Use [the block identity (C)–(D)](block-contacts.md#the-lift-and-the-shared-coordinates) and [the exact substitution](exact-variation.md#proof-on-the-true-sum). On a binary corner $C$ let $`r=|A|`$, $`F=|C\setminus A|`$ and $`M=(d+1-r)|A\setminus C|`$. The original equation spends $`M+rF`$ of the moving box loss, and another $`M+rF`$ comes from interval bounds. Increase the left side of (C) by $F$, affine in the box variables. Leave $`M+(r-1)F`$ on the interval bounds. This is nonnegative with nonnegative row coefficients since all measurements are nonempty. Its strictness is unnecessary here because the true sum is retained.

On a top witness let $p$ be the unit vector at a pivot in $`X\cap C`$ chosen as in (D), or zero if none. Divide the labels into $m$ bundles $D$ of size at most $l$. For each bundle and subsets $`S,T\subseteq D`$ write

```math
 a_S=[A\cap D=S],\quad x_T=[X\cap D=T],\quad
 f_S=|(C\cap D)\setminus S|,\quad p_D=\sum_{i\in D}p_i.
```

Replace just the second term of (D) by the following slots. Each row of the display gives a family, dual weight, top slack and bottom slack. At the apex use the same word index $X$ as at the top, which is permitted for a selected preimage on this crossing.

```math
 \begin{array}{c|c|c|c}   &\text{weight}&\text{top}&\text{bottom}\\[0pt]
 P_S & a_S & \sum_{i\in D\setminus S}p_i &0\\[0pt]
 Q_T & [A\cap T=\varnothing] & x_T p_D &0\\[0pt]
 R_{ST} & a_S & x_T(f_S-[S\cap T=\varnothing]p_D) & x_T f_S\end{array}                                                         \qquad (2)
```

Every entry is nonnegative. In the only case with a debit and $`x_T=1`$, the pivot lies in $`C\cap T`$ outside $S$. Summing the weighted $Q,R$ terms gives $`f_{A\cap D}`$ at both ends. The $P$ terms supply exactly the old second term at the top and zero at the bottom. This proves the new equation for all corners and words, even when $`X\cap C`$ has several members. For an arbitrary bottom corner any word index works. Convexity gives containment of the entire required auxiliary sum. The certificates are tight at the apex corner $`C=A`$, so the tested supports agree. All slot entries fit the old upper bounds. There are $`O(m4^l)`$ new slots, each with two bounds.

As in [the face allowance](exact-variation.md#paying-in-the-original-coordinates), add the moving box by the same section on both sides. Attach the auxiliary output plus a copy of $J$ to the true projected face, with allowance proportional to the face gap elsewhere. The original output after addition is unchanged by that attachment. This preserves both whole-face inclusions at all eligible prices, with no condition on other prices, and preserves the full sum when supplied. Only the auxiliary description needs to pay at the measurements. Keep the copy of $J$ stationary on the selected unit segment. The allowance rows have zero change. The box interval payments do too. All unchanged terms of (D) have zero weighted change on a disjoint probe by the [previous pivot calculation](exact-variation.md#proof-on-the-true-sum).

At a singleton contact on a disjoint probe the only bundle with nonzero payments is the pivot bundle. There the three nonzero payments are

```math
             P_{A\cap D}=1,\qquad Q_{X\cap D}=1,\qquad
             R_{A\cap D,X\cap D}=-1 .
```

Here the symbols name the lower bounds of the slots. For the price reading, pair every $`Q_T`$ with $`R_{A\cap D,T}`$ in its bundle. Group the $m$ positions $`P_{A\cap D}`$ across bundles into one block. For the word reading, pair every $`P_S`$ with $`R_{S,X\cap D}`$ and group the $m$ positions $`Q_{X\cap D}`$ together. All unused rows are singletons. Both partitions leave one coordinate unit for every contact, also after clipping. The two partitions need not agree.

## Scope and checks

For polynomial starting budgets, $`h=L=1`$ and $`s=m`$, the two separate properties therefore coexist while the probability of successful agreement from two subexponential lists is exponentially small by (1). A general implication from affordable redesign to such agreement would have to exploit more than the availability of both separate readings. A cheap starting pair is **not** asserted. The unrestricted minima remain open.

Compared main `d122717cd60a60876ae9115766b10a6a2f84394d`. The [earlier pivot identity](../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/translations.md) and [price-dependent grouping](grouped-variation.md) are inputs. [Adaptive orders](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-weak-orders/proof.md) charge information about one chosen order. Here two lists need a common member under the disjoint law. The [independent CHECK](../tickets/uw-check-02/review.md) concerns a fixed measurement and a different hull. No independent review or priority claim for this supervisor deduction.

[Exact replay](agreement.py) checks 175,520 full row identities, both pairings on 15,320 contacts, 29,860 mixed slots and all 65,808 pairs of events over one through three labels. [Six Lean statements](Agreement.lean) cover the scalar norm inequality, interpolation, the reserve, signs and cancellation. Geometry, induction, Hölder, counting and asymptotics are hand arguments.

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/reports
python3 -B "$d/agreement.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Agreement.lean"
)
```
