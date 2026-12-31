# Any simultaneous list of supports lifts to stable identities

**Question.** Count, separately for each physical comparison, the distinct sets of words with positive coefficients in the [chamber identities](switch.md). Count on **one simultaneous choice** of a full high chamber $`T_A`$ incident to each [subset price](../po-sum-centers/levels.md), allowing the same chamber more than once. The identities themselves must hold on all high chambers. Include sets of comparisons whose gaps vanish at the price but are nonzero in the chamber.

**Result.** After polynomial redesign, imposing stability across **all** strict links costs at most one extra distinct set per gate compared with allowing arbitrary changes. In fact the selected cost reduces to a condition on finite sets alone, given a supplied graph for the full wall test. We use the wall and price definitions at `3383abdb236b32a7d2bcea2534994f72bce66141`. The [cost separation on a fixed graph](components.md) explains the redesign qualification.

## The two implications

For each $`A\subseteq[k]`$ let $`U_A=\{x:|A\cap x|\ne1\}`$. Take $h$ lists of subsets of words, with at most $Q$ distinct members per list. Ask only for simultaneous selections $`B_{Ai}`$, one member of list $i$ for each $A$, such that

```math
                         U_A=\bigcup_{i=1}^{h} B_{Ai} .                               \qquad (1)
```

Empty members are allowed and counted. There is no encoding bound on the selections or lists, just as there is none on the chamber coefficients.

* A full graph with $g$ maxima and cost at most $q$ sets per gate, **even allowing changes**, gives (1) with $`h=g`$ and $`Q\le q+1`$. Keep the positive word set on $`T_A`$ when the comparison gap at $`w_A`$ is positive, and use the empty set otherwise. Nonnegative evaluation of the identities gives precisely (1).
* Given **any** size $s$ full graph and (1), a graph of size $`s^{O(1)}+O(h)`$ has stable identities on every high chamber, with the **prescribed** $`B_{Ai}`$ at $h$ dedicated labels on the chosen approaches. Each remaining gate has at most one set on these approaches. Thus the cost is at most $Q$. In particular using the first implication gives the claimed polynomial redesign.

For the second implication one has to dispose of the old coefficients even at gaps vanishing on $`w_A`$. Vanishing only at the price as in [the previous example](components.md#independent-coordinates) need not make those sets empty. We make the entire old image zero on an open portion incident to the price.

## Decomposition inside the cone

Use [polynomial stabilization](stability.md) on the given graph. Retain its identities for use at a transformed price. Use the independent coordinate notation $`q_l\in\{1,-2\}`$, $`E,\beta,t_l`$ from [the coordinate test](components.md#independent-coordinates). In particular $`\beta=(\alpha-4E)_+`$. Put

```math
 \begin{aligned}
 c_l&=(t_l)_+-(t_l-\alpha_+)_+,& d_l&=q_l c_l-y_l,& L&=\sum_l(-d_l)_+,\\[0pt]
 \eta&=\min\{2\beta,(\alpha-L)_+\},&
 \xi_l&=\min\{\eta,(d_l-L)_+\},&
 \Phi(w)&=(\alpha-\eta,(y_l-q_l\min(c_l,\eta)+\xi_l)_l).
 \end{aligned}                                                                       \qquad (2)
```

When $`\beta=0`$, all $`c_l\ge0`$, $`\eta=\xi_l=0`$ and $`\Phi(w)=w`$. When $`\beta\gt0`$, write $z$ for the unique nearby code. The thresholds give $`q_l c_l=\alpha z_l`$, $`d_l=\alpha z_l-y_l`$, $`E=\sum_l|d_l|`$ and $`L\le E\lt\alpha/4`$. Hence $`0\lt\eta\le\alpha-L`$ and $`q_l\min(c_l,\eta)=\eta z_l`$. With $`v_l`$ the price having only a negative unit in ordinary coordinate $l$,

```math
                         w=\Phi(w)+\eta z+\sum_l \xi_l v_l .                           \qquad (3)
```

All $`v_l`$ lie in $X$. If $`w\in X`$, then also $`z\in X`$ by the integral separation in [the coordinate test](components.md#independent-coordinates). This holds even if $z$ has pair entries inconsistent with its single entries.

**The residual $`\Phi(w)`$ belongs to $X$.** Let $`J(x)`$ list the singles and pairs contained in $x$. For $`m=H_xz`$,

```math
 H_xw=\alpha m+\sum_{l\in J(x)}d_l,\qquad
 H_x\Phi(w)=(\alpha-\eta)m+\sum_{l\in J(x)}(d_l-\xi_l).
```

The negative terms together have magnitude at most $L$ and are unchanged. Whenever $`\xi_l\gt0`$ the remainder $`d_l-\xi_l`$ is at least $L$. Thus if any amount is removed in this particular sum, the remaining sum is nonnegative. If none is removed and $`m=0`$, the original inequality suffices. For $`m\ge1`$ the first term alone covers $L$. This proves the assertion at all prices, including multiple zero walls and the transition where $`\eta=2\beta`$.

## Stability on the full fan

All operations in (2) use $`O(N)`$ [signed pair operations](stability.md#physical-comparisons). Use a copy of the stabilized graph on $`\Phi`$, with all its sharing, as in the [full chamber pullback](components.md#two-facts-about-full-chambers). Include dedicated comparisons with gaps $`\xi_l`$ and $`i\eta`$ for $`1\le i\le h`$. Build the multiples by adding another copy of the two slots each time. Count all physical gates, including this linear cost and every auxiliary maximum. There is no evaluation of (1) by the graph.

On each full chamber meeting $`\mathrm{int}\,X`$ use the inherited weights for $`H_x\Phi`$. Give the comparison of gap $`\xi_l`$ weight one for $`l\in J(x)`$ and zero otherwise. As always drop identically zero gaps. For active codes $`z=w_A`$ prescribe $`B_i(z)=B_{Ai}`$. At other active codes in $X$ take $`B_1(z)=\{x:H_xz\gt0\}`$ and the other sets empty. When $`m=H_x z\gt0`$ give each comparison $`i\eta`$ with $`x\in B_i(z)`$ coefficient

```math
                         \frac{m}{\sum_{p:\,x\in B_p(z)}p}.
```

The denominator is positive by the union property. Give all remaining comparisons zero coefficients. On inactive chambers there are only the inherited contributions. Equation (3) proves the identity on the full chamber by linear extension from its open portion inside $X$. The pullback argument gives full wall coverage and stability of inherited supports. The coordinate supports are fixed wherever the gaps are positive. A strict link for $`i\eta`$ remains in one active code, so the prescribed sets also agree. This verifies the global compatibility requirement before counting any approaches.

## Simultaneous chambers for counting

For a prescribed $`z=w_A`$ use the open region given by

```math
 \alpha\gt0,\qquad y_l=\alpha z_l-d_l,\quad d_l\gt0,\qquad 8\sum_l d_l\lt\alpha .
```

Here $`E=\sum_l d_l`$, $`L=0`$, $`\eta=\alpha`$, $`\xi_l=d_l`$ and $`\Phi=0`$. The region lies inside $`\mathrm{int}\,X`$ since every nonempty word has a positive single contribution in the displayed gap formula and the empty word has gap $`\alpha`$. It approaches $`w_A`$. Take generic points tending to that price and pass to one fixed full chamber along a subsequence. Every inherited gap vanishes on an open portion of this chamber, hence identically on it. Every $`i\eta`$ and $`\xi_l`$ is positive in its interior. Different codes cannot occur in the interior of the same selected chamber since $`\beta`$ is positive there and the code is locally constant. The choices thus work simultaneously for every $A$. The only varying sets are exactly those in (1).

## First unpaid step

Every list member gives one rectangle by taking all rows selecting it, times that member. By [the disjoint-pair bound](../po-sum-centers/levels.md#simultaneous-lower-bound), $`hQ\ge(3/2)^k`$. Conversely lists of width $`1+\lceil2^k/h\rceil`$ suffice just by distributing the rows among lists and using empty selections elsewhere. These arithmetic bounds do not relate the required list width to the size of a supplied full graph.

In particular a physical upper bound on the selected support count of $`2^{(1+\log_2(s+2))^a}`$ after polynomial redesign would give $`\log_2(s+2)=\Omega(k^{1/a})`$ for $`a\ge1`$. The same would follow from lists of that width with $`h=s^{O(1)}`$. Neither estimate follows here. Any full graph family with $`\log_2(s+2)=k^{o(1)}`$ would falsify both estimates by the rectangle bound. The lift means that a restriction derived solely from stable gluing on chosen approaches, valid after all redesigns, must tolerate arbitrary union choices (1). It leaves open how whole-wall coverage might force a large graph. No objective, decision rule, bound on an added summand or output correctness is used.

## Verification

[Residual.lean](Residual.lean) proves the residual bound for each finite subset with a common $L$, the scalar identity and collapse on the open region. [Lists.lean](Lists.lean) checks the support restriction, one extra empty set and simultaneous splitting among overlapping suppliers for a word. [Exact replay](lists.py) checks all 64 independent three-bit codes with signed perturbations at two heights. Its 539,648 active scalar identities include 42,390 tests with zero code slack, some negative difference and a positive removal, and 41,196 tight zero entries. There are also 25 overlapping word payments among 64 row and word pairs and 128 selected identities. The geometric, resource and graph claims use the written proofs. This is an author candidate with independent review and priority open.
