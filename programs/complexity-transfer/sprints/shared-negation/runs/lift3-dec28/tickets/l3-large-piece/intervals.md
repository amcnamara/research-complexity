# A lower bound inside every sufficiently wide physical weight interval

Use (1) and all assumptions in [large.md](large.md) at `2a57189b3bc9e38cb0d47acfc32dd726abadf04b`, including the restricted-column argument at the original alphabet. This bound needs **no** change of the sampler parameter.

Let $M$ count the free permissions in the single all-owner installation and $D$ count the fixed physical ones. The positive weights are precisely the integers from $`D+Ln`$ to $`D+M`$. Indeed each socket needs at least one permission for odd total, a coherent row attains the minimum and any permissions can then be added. These words all belong to $Z$.

For any physical interval take its intersection with this positive range. Write the resulting interval as $`[a,a+W]`$ with integer endpoints. Here $W$ counts steps, so there are $`W+1`$ weights. There are fixed positive constants $C,c$ such that for every sufficiently large order, every such interval with $`W\ge C\ell`$ and every $k$, a separator of the required words **in that interval alone**, of size $s$ using $k$ NOTs, satisfies

```math
 \log_2(2s+1)\ge c\left(\ell+W/2^k\right).\qquad (4)
```

The separator may be arbitrary off the specified promise and may use every labelled physical port. It can be designed separately for each interval. Thus a monotone computation there needs $`2^{\Omega(W)}`$ size. At the literal eighth power, increasing the lower threshold $C$ if necessary, **every** such interval exceeds the monotone budget. More generally $`k\ge \log_2(W/\ell)-O(1)`$ at that cap.

## Place a test at an arbitrary starting weight

Choose $r$ packed sets of order $T$ as in [the simultaneous test](large.md#many-tests-in-the-one-installed-cube). Reserve all their sockets, $`m_R=LrT`$ of them. Let $`M_R`$ be the sum of the **original** numbers of permission positions at those sockets, including every tuple we subsequently forbid by padding a crossing coordinate. Then $`M_R\le Lq^3 rT`$.

Use just the row supersets and full surjective columns in the internal label coordinates of each reserved piece, forcing all crossing labels to zero at its end. Every required local word enables at least one tuple at each reserved socket. For a column this follows by adjusting one incident edge table value using surjectivity, possible even with no retained link because both cycle coordinates remain. Thus the occupied count there is between $`m_R`$ and $`M_R`$ in every required combination.

Suppose $`M_R-m_R\le W`$. Fix the exterior permissions to exactly $`p=a-D-m_R`$ ones including the zero-label tuple at each exterior socket. Such a choice exists since

```math
 Ln-m_R\le p\le M-M_R .
```

The first inequality uses $`a\ge D+Ln`$. The second follows from $`a+W\le D+M`$ and $`W\ge M_R-m_R`$. Consequently every required physical word has weight between $a$ and $`a+W`$.

Extra exterior permissions cannot invalidate the test. On successes and on the repaired words for each region use zero labels throughout the exterior. On failure the internal inconsistency at odd total in a negative piece is unchanged. Even an unintended exterior solution cannot change the original odd total at each socket, since the entire installed graph is connected and matching applies on all its edges. No exterior label is ever read as a new variable by the reduction.

## Uniformity at all budgets

Set $`B=Lq^3`$, $`T_*=\lceil C_*\ell\rceil`$, choosing $`C_*`$ large enough for the packing and the local test size conditions of the large-block proof. Require $`W\ge BT_*`$, which follows from $`W\ge C\ell`$ for sufficiently large fixed $C$.

First the circuit has $`\Omega(P)`$ essential physical input ports on this interval. Take a packing of order $`T_*`$ covering at least $`\rho n`$ owners. Test each set **separately** by the preceding placement, with $r=1$. The exterior constants can be different in the different tests. For each retained permission choose a coherent row selecting that tuple, take first-bit edge tables and set logical charges to the induced parities toggled only at this socket. The resulting negative and the positive adding just that permission are both placed in the interval. The tested positions for disjoint sets are distinct. Thus at least $`L\rho n`$ positions are essential to the same circuit on its original ports. The cone count gives $`s=\Omega(P)`$.

Now set $`r=2^k`$, $`\xi=\rho/(2B)`$ and $`T=\lfloor \xi W/r\rfloor`$. If $`T\lt T_*`$ then $`W/r=O(\ell)`$, covered by the linear gate floor. Otherwise

```math
 rT\le \xi W\le\rho n/2,\qquad M_R\le BrT\le W,
```

since $`W\le M\le Bn`$ and $`\rho\le1`$. In particular the packing exists and the entire halving test with its saved positives and negative completions takes place inside the interval. No correctness on intermediate off-promise words is needed. Equation (3) of the large-block proof gives $`\log_2(2s+1)=\Omega(T)=\Omega(W/r)`$. Combining the two estimates proves (4).

With the extra deduction in [face.md](face.md) at `b6c967996f8e5dcee57ae8e75c5613cd22981789`, the same placement works for a **total** face, since even an all-disabled setting retains each inactive tuple and the fixed path permissions. The constants $`C_*,C`$ must also meet that construction's path thresholds. Thus even unfixed logical bits without inverse wires can be exposed within any such interval.

## Boundary of this inference

The gate count in (4) is for one decision, even granting the interval as a fixed design choice. The [selector cost](large.md#what-the-decision-costs-include) applies when assembling multiple answers. In particular a width satisfying $`W/\ell\to\infty`$ cannot work at any fixed polynomial degree, even on one such interval. A sufficiently large constant multiple of $`\ell`$ fails at each particular fixed degree with constants depending on the degree. Widths $`o(\ell)`$ tending to infinity and smaller fixed multiples at the same cap remain open here. The statement is about consecutive **physical Hamming weights**. It does not assume other internal ranks equal those weights.
