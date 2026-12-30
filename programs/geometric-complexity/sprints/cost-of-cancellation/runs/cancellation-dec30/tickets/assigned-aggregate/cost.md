# The cost of the labels carrying the target

**Signed · author corollary.** The [record and edge argument](information.md) prices a specified set $I$ directly. Other gates can be arbitrarily numerous. This also isolates changes on many independent data rows.

## A bound in terms of the average number changing

Suppose (21) holds at balanced sizes for the specified set, with fixed $`\delta\gt0`$. Use exactly the measurement $`\nu`$ of (25) on $I$, after arbitrary separate subtractions and a shared record of entropy $`o(n^2)`$ bits. Write $`m_I=|I|`$ for the number of distinct physical labels in that set. For some $`C_\delta\gt0`$ depending only on $`\delta`$ and the size proportions, and all sufficiently large $n$,

```math
     \boxed{\displaystyle
        m_I\ \ge\ \frac{\delta e}{8}
                  \left(\frac{\delta d}{8}\right)^{1/(1+C_\delta\nu)} .}    \qquad (31)
```

First $`m_I\gt\delta e/2`$. Otherwise the whole list $`4\widehat Y_I`$ lies in one linear space of dimension at most $`dm_I\le\delta N/2`$, using all possible output vectors times the fixed forward rows. Equations (21) and (22) with a one-element list contradict each other for large sizes.

Now put $`g=\max(e,m_I)`$, so $`m_I\ge \delta g/2`$. Run (23)–(25) with $g$ as the number of available labels. To see why this change is valid, the list of exceptional subsets is drawn only from $I$, the retained lines cost at most $`8m_*m_I`$ dimensions, and $`g\ge e`$ suffices in the binomial estimate. Every other use of the total graph size in those steps is as an upper bound on $`m_I`$. When $`g\le\delta N/32`$, use $`m_*=\lfloor\delta N/(32g)\rfloor`$. Since $`r+s=\Theta(n^2)`$, (25) gives

```math
   \log_2\!\left(\frac{\delta N}{32g}\right)
       \le C_\delta \nu \big(1+\log_2(1+g/e)\big)
       \le C_\delta \nu \log_2(4g/e).
```

This also holds when $`g\gt\delta N/32`$ by the sign of the left side. Adding $`\log_2(4g/e)`$ and exponentiating proves (31).

* A sufficiently small **constant** mean, $`\nu\le1/C_\delta`$, forces $`m_I=\Omega(e\sqrt d)=\Omega(D^{3/2})`$. Any fixed bound on the mean gives a polynomial gain over counting. The constants come from concentration and the subset count. No numerical threshold for a given size is asserted.
* With $`\nu=0`$ one obtains $`\Omega(N)`$ labels even if the shared record chooses different lines on different settings. In the [folded product](https://github.com/amcnamara/research-complexity/blob/045dc46dc0f371c6a6c05674581ddcac9f98a8fc/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/matched-flips/folds.md) all indices can be constant with an empty record. The whole graph costs $`3N+o(N)`$. Its eligible labels alone have $`u\le e`$. Projecting off that aggregate as in (21) leaves at least $`(d-1)e`$ dimensions for the omitted labels, which therefore cost $`\Omega(N)`$ by (31). The parent's direct fixed-line argument gives the sharper coefficient in this case.
* In the [simultaneous graph](simultaneous.md) the designated assignment has full dimension and admits $`\nu=0`$ by recording only the address. It uses at most $`4e`$ labels. Thus it cannot satisfy (21) at any fixed positive fraction for large sizes. The original subset of the omitted labels still satisfies (21) exactly. In the [packed case](packed.md), (31) applies within the particular assignment when (8) retains a fixed fraction. This separates paying once for a calibration from paying for a whole target.

## Changes cannot be confined to a small forward subspace

Suppose first that $`4P_*\widehat Y_I=P_*\widehat Z`$ with probability at least $`3/4`$, including the case of the entire graph. Remove any fixed subset $`H\subseteq I`$ with forward row span of dimension at most $`\delta e/2`$. This subset may be chosen after inspecting all edge frequencies. Project further onto the intersection of the range of $`P_*`$ with the orthogonal complement of

```math
     \mathbb R^d\otimes
              \mathop{\mathrm{span}}\nolimits\{u_g:g\in H\}.
```

The dimension falls by at most $`\delta N/2`$. All removed contributions vanish, and the projected equality still holds. Thus (24), (25) and (31) apply with $`\delta/2`$ to $`I\setminus H`$ alone. The same proof works for the approximate case when the original error in (21) is at most $`\sqrt{\delta N/2}/8`$ on the success event.

In particular suppose $`G\le C D\log D`$ and fix **any** description of the whole graph's participating labels allowed in (25). Set $`\pi_g=\Pr_{w,j}\{J_g(w)\ne J_g(w^{(j)})\}`$. For some $`c\gt0`$ depending on $C$ and the proportions, the forward rows with

```math
                   \pi_g\ge \frac{c}{n^2\log\log n}                       \qquad (32)
```

span more than half the data space. Otherwise remove all of them. The remaining mean is at most $`Gc/(n^2\log\log n)`$, contradicting (25) at fraction $`1/2`$ for small enough $c$. Hence at least $`\Omega(n^2)`$ **linearly independent** rows must each have such movement, even after a common record has named arbitrary shared behavior.

The first missing step for an unconditional lower bound is to produce a sufficiently stable description on a target-carrying subset of every competing graph. A single bit of a bank may change many comparisons and many of their reverse coefficients. There is no locality hypothesis in the signed model.
