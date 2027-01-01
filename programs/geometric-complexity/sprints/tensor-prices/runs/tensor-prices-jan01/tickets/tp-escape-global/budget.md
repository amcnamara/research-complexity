# Deleting on only part of the optional set

ESCAPE · [slack](../../../../../../OBLIGATIONS.md). This is a sufficient condition for collections of intervals on the [signed grid](../tp-escape-plane/plane.md), allowing very long traces of low positive weight. It is useful in conjunction with both [profile tests](profile.md) and a sampling argument on arbitrary overlapping supports.

## One prefix

Let $A$ range over the $r$-mask supports of an intended input, with weights $`w_A`$ normalized to total one. Let $`U_0`$ be a mandatory set of labels, and let $J,L$ be disjoint sets whose union includes the optional labels. Only $J$ is charged in the depth bound. Put

```math
 g(j)=(j-1)(j-2)/2,\qquad
 g_+(j)=\begin{cases}g(j)&j\ge3,\\[0pt]0&j\le2,\end{cases}
 \qquad G(U)=\sum_A w_A g_+(|A\cap U|).
```

Write $E$ for the weight of the masks missing $`U_0\cup J\cup L`$. Let $`s\ge3`$ be an integer cap. Suppose

```math
 B_L=\sum_A w_A (|A\cap L|-s/2)_+\le (s/2)(G(U_0)+E),             \qquad (1)
```

where a subscript plus on a real number means its positive part. Then the whole interval from $`U_0`$ up to $`U_0\cup J\cup L`$ admits a cover of cost

```math
                       k^{O(1+\sqrt{s}+|J|/s)}.                      \qquad (2)
```

The cost measures the interval count and largest expanded square list, as in the assignment. Each test used here is locally sound at zero allowance. It admits the intended input at zero allowance, so the original small allowance also suffices. The masks and weights are used only to prove existence of the cover. They are absent from its tests.

### The rejecting leaf inequality

Use the [checked deletion rule](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-depth/review.md) at `38884242a408962919eee6d5a1d405f4110156ae`. At a node with mandatory labels $`U\supseteq U_0`$ and optional $`D\subseteq(J\cup L)\setminus U`$, call a leaf successful if the true mass, singleton and pair budgets have a witness by nonnegative weights on subsets of $D$ of size at most $s$. Scale these normalized weights back by the input mass when imposing the moment bounds on the grid. For a missed mask, put $`m_A=|A\cap D|`$, $`q_A=|A\cap D\cap J|`$. Ignore masks hitting $U$, omit empty traces, and use each nonempty missed trace with its weight. When $`m_A\gt s`$ distribute its weight over the $s$-subsets as in the depth check, using $`w_A/\binom{m_A-1}{s-1}`$ per subset. Singleton contributions are preserved for missed masks, the discarded hits contributed nonpositive demands, and pair usage never increases.

The mass expense is at most miss probability less $E$ plus $`1/s`$ times the expected missed excess $`(m_A-s)_+`$. For each missed mask

```math
  (m_A-s)_+\le (|A\cap L|-s/2)_+ + q_A\mathbf1_{q_A\gt s/2}.
```

Set $`T=\sum_{A:A\cap U=\varnothing,\ q_A\gt s/2} w_A q_A`$. Since the mass allowance is miss probability plus $`G(U)`$, rejection implies $`B_L+T\gt s(G(U)+E)`$. Here $`G(U)\ge G(U_0)`$ by monotonicity of $`g_+`$. Consequently

```math
     T\gt (s/2)(G(U)+E)\ge(s/2)\sum_{A:|A\cap U|\ge3} w_A.          \qquad (3)
```

In particular if $`J=\varnothing`$, the ordinary leaf succeeds.

### Why the smaller depth suffices

At positive depth run $k$ simultaneous deletion rounds. A label is removed precisely when making it mandatory and leaving the other current labels optional gives an accepting child at the previous depth. Evaluate the leaf on the final set. A rejecting node has a stable final optional set, and every label there has a rejecting child. This needs no monotonicity in the optional set.

For clarity apply the [shortfall proof](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-depth/review.md#a-deletion-invariant-for-the-exact-recursion) just to $J$. Let $`N=|J|`$, $`z=s/2`$, and start with zero charges $`c_A`$. At each rejected node use the final optional set. Maintain $`c_AT\le Nw_A`$ and zero charges on masks still missing $U$. Charges with fewer than three hits are active. On an optional label of $J$, let its load be the sum of active charges containing it. Keep each such load at most two and keep

```math
      \sum_{A:\,|A\cap U|\lt3} c_A (z-q_A)_+
                         \le 2(N-|D\cap J|).
```

If some load is at least one, choose that label. Otherwise choose a label in $`J\cap D`$ on missed traces contributing weight at least $`T/N`$ to its incidence, possible by (3) and summing incidences. For those missed traces contributing to $T$ at the chosen label, assign charges proportional to their weights with total one. This keeps the charge bound, the loads and the shortfall inequality since $`q_A\gt z`$. Make the label mandatory. The score $`\sum_A c_A\min(|A\cap U|,3)`$ rises by at least one. Third hits retire charges. The new $T$ never increases. Removing any labels from the optional set, including the chosen label, increases shortfall by at most the total of their loads on $J$. Labels outside $J$ do not enter that calculation.

At a rejecting endpoint active mass $P$ satisfies $`zP\le2N`$ by adding shortfall and load, and retired mass $R$ satisfies $`RT\le N\sum_{A:|A\cap U|\ge3}w_A`$. Thus $`zR\lt N`$ by (3) when $`N\gt0`$. Rejection through $h$ steps requires $`zh\le z(2P+3R)\lt7N`$. Depth $`\lceil14N/s\rceil`$ suffices.

For a successful root, keep the accepting final leaf and the successful subtrees used to remove labels. Any subword either lies in the final interval or has a first removed label and is covered by that child. Each positive node uses at most $k$ such children. Replace the retained leaves by the [capped moment tests](../tp-escape-plane/hit.md) through base degree $`O(\sqrt{s})`$. Actual weight witnesses give these moments. At zero allowance they imply all extension losses by the hit identity and the signed budgets. This proves (2) with no branching choices depending on the subsequently tested point.

## A polynomial example with all masks present

Fix $`H\subseteq[3r]`$ of size $`2r`$ and write $`L=H^c`$. Take any mixture with weight at least $`1-\delta`$ on the uniform $r$-subsets of $H$ and the remaining weight on an arbitrary law on all masks, where $`0\le\delta\le 4^{-10}/r`$. All labels of $H$ have marginal at least $`1/3`$. One **fixed** polynomial cover works on all required arrays with these laws.

Use the full interval with degree two for (3) of [the profile proof](profile.md#what-one-additional-scalar-test-can-impose). For every three labels in $H$ use a scalar lower test of one on their sum. A negative word then has at most five labels in $H$. For every $`P\subseteq H`$ of size at most five use the ordinary leaf with $`U_0=\varnothing`$, optional set $`P\cup L`$ and cap 12. At the baseline the probability of avoiding $P$ is $`\binom{2r-|P|}{r}/\binom{2r}{r}\ge4^{-5}`$ for $`r\ge10`$, by multiplying the successive avoidance factors. Thus $`E\ge(1-\delta)4^{-5}`$ when all optional labels are taken as the uncharged set in (1). The baseline has trace size at most five. The excess above six is at most $`\delta r`$ in expectation, so (1) holds with no charged labels. The same list of constant-cap leaves suffices in every case. Small sizes may use all words.

For example the contamination can assign positive weight to every mask, with different very small marginals on every label outside $H$. No exact block coincidences are necessary. This illustrates the role of the empty traces. A claim for every law would require a separate argument when no such slack or other compensation exists.
