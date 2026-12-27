# How many available labels can a short proof omit?

The [pattern bound (7)](patterns.md#the-simultaneous-test) also tests **every enabled proof** under changes of the test functions and both proof circuits. Here is a version that avoids the size overhead of converting to systematic majority. All choices can depend on the source.

## Cost and quantifiers

Fix the restriction to the arrays and $h,u,v,L$ in (7). For a price cap $t$ set

```math
\epsilon=\frac{16(t+1)(1+n\ln(2L))}{S_0(h)} .
```

Use the [two positive proof circuits](statement.md) for $g$, with $`a+b=m-1`$. Let $p$ be the gate count of the left tests and $`c_U,c_V`$ the sizes of the two circuits separately. Use the cap

```math
m+p+c_U+c_V+1\le t.
\qquad (19)
```

Counting separately here permits copying. If the given joint cost is $`s'`$ including the labels, $`3s'+1`$ always suffices. The right tests can be arbitrary subject to the covering and disjointness conditions. They need no gates in this bound, since replacing them by duals of the left tests preserves all old proofs.

Select any retained tests in $P$ with certificate sizes at most $`u/16,v/16`$ for zero and one respectively on the restriction. Denote the rest by $Z$ and group these remaining labels by equality of their left test functions on the restriction. Let $k$ be the number of groups. A group is available for a true input if its value is one and for a false input if its value is zero. This uses the dual convention on the right. Every old enabled right proof still uses only available groups. Denote the available group set by $D$. For an enabled short support $S$ on the appropriate side write $`I(S)`$ for the set of groups touched by $S$. Thus $`I(S)\subseteq D`$. Put

```math
\mathcal I=\bigcup_{\text{enabled short }S}
\{P': I(S)\subseteq P'\subseteq D\},
\qquad
\Delta=\max_{\text{enabled short }S}|D\setminus I(S)|.
```

These depend on the input. There are nonempty true and false sets $X,Y$ as in (7), chosen **before all systems, splits and group patterns**, such that for the uniform choice on either set

```math
\Pr[P'\in\mathcal I]\le\epsilon
\quad\text{for each fixed }P'\subseteq[k],
\qquad
\mathbb E\,2^\Delta\le\mathbb E\,|\mathcal I|\le 2^k\epsilon .
\qquad (20)
```

A single occurrence of a group in the support counts it as touched even if it has many labels in the system. The same conclusions apply to all short supports after enlarging the right tests to the duals.

## Proof

Run (7) with **all integer cutoffs** on the independent labels instead of only majority, allowing arbitrary positive encoders and charging ports, encoder and both branches. Omit the cost of the cutoff from this intermediate cap. The proof is identical because it freezes the comparison at tree leaves, uses totality on independent words and pays only for the resulting positive branches and masks. In particular it works simultaneously over this larger class. The original total codes of price at most $t$ are included by charging the given joint branch implementation. The omitted cutoff is only for proving a lower bound. A constructed total code in the original model still pays for its threshold.

Use [(5)](criterion.md#totality-on-all-label-words) with zero rounds, at cutoff $`a+1`$. Its positive branches are $`V^*`$ and $`V^*\lor U`$, fitting (19), and its value on $P$ is $g$. The proof of (5) shows that **every independent word** containing any short left support gives one. Every word missing an entire short right support gives zero. For instance if the left support is present and the word is high, a high rejection would give a disjoint short right support in the complement. The other cases follow by the low formula or its dual.

On the true side set the groups of $P'$ to one and the other groups to zero. Whenever $`P'\in\mathcal I`$, this setting is below the actual one and, with the retained tests unchanged, still contains an accepting support. Thus the first event of (7) occurs. On the false side set exactly the groups of $P'$ to zero. This setting is above the actual one and misses a full rejecting support, giving the second event. This proves the first assertion in (20). Sum over all $`2^k`$ patterns. The largest interval alone contributes $`2^\Delta`$ patterns. No selection of a preferred proof has to be fixed before sampling.

For a deficit $`d\ge0`$ the same reasoning applies with the two pruned circuits in (5) and their actual gate counts in (19). Only the cap changes. No assertion of polynomial cost for growing $d$ is needed.

## Consequences

* The fraction on either set with **some** enabled short proof omitting at least $j$ available groups is at most $`2^{k-j}\epsilon`$. The fraction with some enabled short proof touching at most $j$ groups is at most $`\epsilon\sum_{i=0}^j\binom ki`$. For the latter take the pattern $`I(S)`$ itself. Both bounds also hold with certificates of a total coded bit as in [(8)](patterns.md#reading-the-obstruction).
* For the [family of (9)](patterns.md#a-one-not-family-with-an-actual-total-code) use its stated price premise. Fix $`1\le\alpha\lt2`$, let $`\gamma=2-\alpha`$ and take $`t=s^{\alpha+o(1)}`$. Then $`\epsilon\le s^{-\gamma+o(1)}`$. In particular $`k\ge(\gamma-o(1))\log_2 s`$ since $`\Delta`$ is nonnegative. For **any** constant $`C\gt0`$ and $`k\le C\log_2 s`$, almost every word of each set requires $`\Omega(\log s)`$ groups in **every** enabled short proof. Indeed take $`j=\lfloor\delta\log_2 s\rfloor`$ with $`0\lt\delta\lt\gamma/2`$ so small that $`\delta\log_2(\mathrm e C/\delta)\lt\gamma`$. Use the binomial bound from [(12)](gap.md#a-lower-bound-against-every-redesign). The exceptional fraction is at most a negative power of $s$ for large $s$.
* At $`k=(\gamma+o(1))\log_2 s`$, for every fixed $`0\lt\eta\lt1/2`$ the fraction admitting any short proof omitting at least $`\eta k`$ available groups is at most $`2^{-\eta k+o(k)}`$. Also each particular $D$ has probability at most $`\epsilon`$, since it belongs to its own interval family. Thus $`\big||D|-k/2\big|\ge\eta k`$ has probability at most $`2\epsilon\,2^{kH_2(1/2-\eta)}`$, exponentially small in $k$. Here $`H_2(q)=-q\log_2 q-(1-q)\log_2(1-q)\lt1`$ for $`0\lt q\lt1/2`$. The tail count follows by expanding $`(q+(1-q))^k`$, in which each pattern of weight at most $qk$ has mass at least $`2^{-kH_2(q)}`$, and using symmetry. Thus near this lower bound, about half the groups are available and every enabled short proof must touch almost all of those.

The last regime is conditional on that number of groups. [The exhibited total code](patterns.md#a-one-not-family-with-an-actual-total-code) need not attain it. The sets work for all systems at the given price but the rare inputs can change with the system. The [previous count (26)](https://github.com/amcnamara/research-complexity/blob/ab90b056fcf6bedc13bbb690bac801c51a3add12/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-cells/history.md#a-few-unrestricted-inputs-to-the-comparison) already charges exponentially in the number of exceptional wires. The interval and omitted-group bounds refine that count for one total call on these restrictions.
