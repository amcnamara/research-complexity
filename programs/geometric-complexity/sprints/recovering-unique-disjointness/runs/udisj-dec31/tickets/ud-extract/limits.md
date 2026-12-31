# A simultaneous obstruction to the selector test

**EXTRACT · Limit on [the homogeneous reduction](selector.md).** Even when the negative body has interior, the test at a fixed positive presentation can fail simultaneously for every choice of labels, bit complements and XOR reference. This includes the [complement mixtures](mixtures.md). Here the obstruction uses measured **pairs**, and survives projection onto just the row prices. It allows arbitrary target mixtures and row scales consistent with the two prescribed levels.

## 1. Scope

Start with any $`R_0=C_n+Q_0`$ at costs $`b_0,a_0`$ and any finite desired loss $`\tau\ge0`$. For all sufficiently large $n$ we add one body to both sides at additional cost **at most $`130D`$ negative and $`258D`$ positive**, including a box for interior. There is one supplied positive lift with the following property.

Use all $`n+1`$ sign labels, including a fixed one $`s_0=1`$, with $`s_i=1-2X_i`$. Use coordinates $`S_{ij}=s_i s_j`$ on distinct unordered pairs including those at zero. This is the usual invertible affine change of correlation coordinates. Use its linear part on additions, assigning the constant to the target and the positive sum. Choose all the following **after** the lifts.

* Choose $`k\ge\lceil24\log_2 D\rceil`$ distinct data labels, a different reference $h$, and arbitrary $`\sigma_i\in\{-1,1\}`$. Use logical bits $`Y_i=(1-\sigma_i S_{ih})/2`$. Use either $`z=1`$ or a further distinct label with the same reading rule for $z$. Thus this covers ordinary labels and complemented labels as well as changing reference.
* In **one group** take all nonempty rows, with prices given by the linear parts of the affine extensions of

```math
                  w_A=-\left(z-\sum_{i\in A}Y_i\right)^2 .             \qquad (19)
```

  We use the affine scores including constants for calculations. Their supports are zero on the whole target. Positive multiples with the corresponding rescaling have the same residuals. For $`z=1`$ these are exactly the ordinary prices. Permit any linear projection through which the prices factor, including projection onto their span.
* Choose arbitrary points of the projected target, one per subset, and any positive row scales giving the two prescribed slack levels at intersection zero and one. Use arbitrary common translation, feasible shared preimages, simultaneous tightening and fresh support optimization as in [the brief](../../../../SPRINT.md). Use the induced lift with no prior face equation.

Then **some normalized residual exceeds $`\tau`$**. The assertion assumes no initial cost bound. It preserves asymptotic counting order if such starting pairs exist. It need not preserve a strict total ceiling. The designer can replace this presentation with a product of the same cost, removing all the new motion.

## 2. Consequences of the two levels alone

For each chosen column take any target representative and decompose it into physical words. For nonempty $B$, the singleton rows indexed by $`i\in B`$ have zero slack, so $`Y_i=z`$ almost surely. The optimal pair row $`\{i,j\}`$ for $`i\in B,j\notin B`$ then forces $`Y_j=0`$ almost surely. Thus the logical data word is $`z1_B`$. For each $`j\notin B`$ the singleton slack is $`\mathbb E_B z=\lambda_{\{j\}}`$. Comparing two singletons using a third label's singleton column shows that all singleton scales coincide at some $`\epsilon\gt0`$. Consequently $`\mathbb E_B z=\epsilon`$ on every proper nonempty column. Each pair row has this same scale by a singleton column outside the pair. For constant selector $`\epsilon=1`$. This reasoning uses no values specified in advance for intersections of size two.

For data edges $`e=\{i,j\}`$ write $`\sigma_e=\sigma_i\sigma_j`$. If a nonzero array $`c_e`$ has zero sum at each incident data label, then $`\sum_e c_e=0`$. The functional

```math
 \sum_e c_e Y_iY_j
   =\tfrac14\sum_e c_e\sigma_e S_e
   =-\tfrac12\sum_e c_e(w_{\{i,j\}}-w_{\{i\}}-w_{\{j\}})              \qquad (20)
```

is a combination of the prices. Here $`Y_iY_j`$ denotes the stored product reading, the affine extension from words, and $`i,j`$ in each summand are the endpoints of $e$. Indeed the reference terms in the product cancel by the incident sums. In the price difference the selector term is common. Thus this contrast of physical measurements is available after **every** allowed projection, whether or not any individual single or pair is available.

## 3. A fixed family of directions

Mark each of the $D$ edges independently as measured, positive or negative with equal probabilities. For each measured edge choose 64 independent random subsets of all labels, including each label independently with probability one half. For a subset $U$ the associated vector $d$ has entry zero on measured edges and edges not entirely inside $U$. On the other edges it is the mark $`+1`$ or $`-1`$. We can fix these choices once so that for every label and sign choice in Section 1 the following hold.

1. There are two data edges $`e_+,e_-`$ with nonzero marks giving respectively $`+1,-1`$ after multiplication by their $`\sigma_e`$.
2. For these two edges there are **more than $k$** measured data edges, each with some assigned subset containing all endpoints of both edges and excluding the reference and the optional selector label.

To check existence let $`m=\binom{k}{2}`$. Failure of the first condition has probability at most $`2(2/3)^m`$. For **any fixed two** distinct candidate edges a subset works with probability at least $`2^{-6}`$. Among the 64 tries the probability of success exceeds $`1/2`$. Each of the $`m-2`$ other data edges is independently measured with a successful subset with probability at least $`1/6`$. Having at most $k$ successes has probability at most

```math
                  \binom{m-2}{k}(5/6)^{m-2-k}.
```

This union bound designates $k$ positions outside which all trials fail. Multiply by at most $`m^2`$ candidate pairs. Both errors together still sum to $`o(1)`$ over all choices. For detail there are at most $`2^{k+1}(n+2)^{k+2}`$ choices per $k$ before the candidate pair. In base two the logarithm of the bound is at most $`k\log_2(n+2)+O(k\log_2 k)-k^2/8`$ since $`\log_2(6/5)\gt1/4`$. For sufficiently large $n$ the first term is at most $`k^2/24`$ throughout the indicated range. Thus one family suffices. Fix it.

## 4. The coupled lift

Add a box $`[-1,1]^D`$ by a product to both starting bodies in the signed coordinates. Denote the new base positive body by $X$, its output by $x$, and let $W$ be the largest coordinate width of $X$. For every measured edge $l$ use the affine scale

```math
          f_l(x)=\frac{x_l-\min_{p\in X}p_l}{\max_{p\in X}p_l-\min_{p\in X}p_l}.
```

All widths are finite and positive. For each of its 64 associated vectors $d$ add a segment $`[0,Md]`$ to both bodies, with $`M=(\tau+1)DW`$. Use two inequalities on the negative side. Use four on the positive side, with fresh variables per segment,

```math
       0\le s\le f_l(x),\qquad 0\le t\le1-f_l(x),
       \qquad\text{added output } M(s+t)d .                            \qquad (21)
```

At every base point the image is exactly the entire segment. These lifts work for all prices. The box uses $`2D`$ inequalities per side, giving the asserted totals. The construction uses the split intervals of [DUAL](../ud-dual/dual.md) at `c079dc0c15125e47f46647f472f0d4f8c64b1cc9`. Here the measured edges, contrasts and simultaneous choice of directions address a different projection issue.

## 5. Unavoidable motion

Fix the test and the two data edges given by Section 3. On the successful measured data edges choose a nonzero array with incident sums zero. There are more unknowns than the $k$ homogeneous equations. Extend by zero, normalize $`\max |c_e|=1`$ and choose an edge $`e_0`$ attaining it. From (20) the contrast on the column $`B=e_0`$ differs in absolute value by $`\epsilon`$ from that on a singleton column. Both are proper nonempty columns. A common translation cancels. Every added segment vanishes on the measured coordinates. Thus the same contrast difference is realized on the **base outputs** of the chosen positive preimages. At least one successful measured edge $l$ has range at least $`4\epsilon/m`$ on those outputs, by the first equality in (20). Its scale has range at least $`4\epsilon/(mW)`$.

Use a successful subset for that edge $l$ and its segment in (21). At **each** selected column keep the entire base and other segments fixed. For the selected segment let $p,q$ be the minima across columns of $s$ and $`f_l-s`$. The tightened interval for $s$ has width $`f_l-p-q\ge f_l-\min_B f_l`$ at the current column. The interval for $t$ likewise has width at least $`\max_B f_l-f_l`$. They vary independently. The available displacement of $`s+t`$ therefore has total length at least the range of $`f_l`$.

Take a column intersecting both $`e_+,e_-`$ exactly once. Use a shared endpoint if present, otherwise one endpoint of each. At that column both pair prices are originally at their target optima plus the common translation. As the subset excludes the reference and selector, the linear price readings of $d$ are $`-\sigma_e d_e/2`$ on these two rows, hence opposite halves. Moving to the two interval endpoints and adding the resulting support gains gives

```math
 \delta_{e_+}+\delta_{e_-}
   \ \ge\ \frac{M}{2\epsilon}\,\frac{4\epsilon}{mW}
   \ \ge\ 2(\tau+1).
```

This proves the claim even for arbitrarily small scales and all fresh dual choices. The two rows are chosen using the common columns and presentation. Nothing is added across different tests.

## 6. Remaining freedoms

Replacing the two capacities in (21) by constants $`1/2,1/2`$ uses exactly the same number of inequalities and gives the same whole positive sum. Take the same added preimage across columns, also for the box. Tightening removes all of these additions by [the product argument](transfer.md). With $`Q_0=\{0\}`$ this gives an exact ordinary witness, whereas the coupled test still fails. That starting pair is expensive.

For the original selector coordinates, the box ensures interior, so the failure implies failure of (13) and (15) in [the exact test](selector.md) at each specified projection onto the price span. It does not rule out taking a common face first, changing the price family, using different groups or redesigning the lift. For example a face equation could remove the segment motion. The result is local to the stated family and gives no cheap counterexample to the sprint question.
