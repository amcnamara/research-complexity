# What repeated adaptive choices cost

**Candidate comparison to [the 09:15 report](../../reports/2026-12-27-091544-choices.md)** at `b8b8b3b4a0b3fd0147b221f07893de26c60c7225`. In its low-bill regime many **distinct** exposed words are necessary, even after excluding any fixed polynomial-size library. A separate information bound replaces the rank of the stacked maps by the min-entropy of their joint output on the uniform cube. Distinctness does not force that min-entropy to add.

## A condition on entire submitted words

Use [the fixed parameters and machine](transfer.md), with $`z=Z(X)\oplus W`$ from either construction. In this section there is initially **no menu at all**. Set $`q=2/\sigma+1`$ and fix constants

```math
1/q\lt\eta\lt\sigma/2,\quad 0\lt\delta\lt(q\eta-1)/(q+1),\quad b=2^{\lceil\delta n\rceil}.
```

The letter $`b`$ here denotes an integer weight multiplier. Let $`\mathcal P`$ be the set of **whole** length-$`M`$ strings obtained by choosing from $`q+1`$ positive words of $`B`$ with at most $`s`$ changes of the word index in physical order. By specifying those words, change positions and indices,

```math
\log|\mathcal P|\le(q+1)\log|B|+O_j(sn)=O_j(sn).
```

Put a word $`y`$ in $`\mathcal H`$ if for **every** nonzero vector of nonnegative integer weights on the $`M`$ positions there is a pattern in $`\mathcal P`$ whose mismatch weight against $`y`$ is at most $`1/b`$ times the total. Say $`y`$ is *exposed* as in the report if on every set of at most $`h`$ positions it agrees with some positive word, allowed to vary with the set. Write $`\mathcal E`$ for these words. All positives are in $`\mathcal H\cap\mathcal E`$.

For a class $`\mathcal C`$ let $`\mathcal Q_{\mathcal C}`$ be the set of distinct words in that class actually submitted on the path. Fix any constant $`C`$ and any library $`\mathcal L`$ of at most $`N^C`$ full words. For sufficiently small constants $`c,c'\gt0`$, uniformly even **conditional on any fixed shift**,

```math
\Pr[D\lt c n S^2,\ |\mathcal Q_{\mathcal H}\setminus\mathcal L|\le c'S/s\mid W]\le 2^{-\Omega(Sn)} . \qquad (17)
```

This allows any call count. For every fixed $`\epsilon\gt0`$ we also have

```math
\Pr[G_j\le N^{2\mu-\epsilon},\ |\mathcal Q_{\mathcal H\cap\mathcal E}\setminus\mathcal L|\le c'S/s\mid W]\le 2^{-\Omega(Sn)} . \qquad (18)
```

Here $`G_j=T+RM\max(2,a,s)^j`$ for total steps $`T`$ and $`R`$ submissions. A library may be fixed as a function of $`W`$ before seeing the independent row seed $`X`$. There is no union over all libraries. Both bounds are on the original seed mass with that shift, without conditioning on a fast computation.

### Why membership in the weighted class allows a short description

Use the multiplicative weights argument underlying [boosting by weighted examples](https://www.schapire.net/papers/FreundSc96b.pdf). Start each coordinate at weight one. Choose a pattern promised by $`\mathcal H`$ and multiply each mistaken weight by $`b`$, keeping the rest. The total weight at most doubles each time. After $`t`$ steps it is at most $`M2^t`$. Fix an odd integer $`t\gt 2\alpha/\delta`$. Then $`b^{(t+1)/2}\gt M2^t`$ for large $`n`$. No coordinate was mistaken in a majority of the steps. Hence each member of $`\mathcal H`$ is the bitwise majority of a constant number of whole patterns, so it has a description of length $`O_j(sn)`$. This is an existence argument. The machine need not perform any weighting or find any description.

### Proof of the movement and bill bounds

Fix the shift and use [the packet fields and grouping](../tape-scale-affine/movement.md#local-records-on-a-fast-reference) at `be90b8b1520965cb5089e817bb0e3b55fd216cbe`. The number of visits and packets on either event satisfy

```math
V_*\le 1+O(D/(Sn)+N/(Sn))\le O(cS)+o(S),\qquad P_*\le O(N/(Sn)).
```

For (18) we have $`D=o(nS^2)`$. A named query crosses a visit boundary or enters pending at the common cut. Internal submissions follow their donor and cost nothing extra. Use tags of constant length, and the following rules for named queries.

1. A library word may be identified at each nonempty incidence by its full index in $`O_C(n)`$ bits. For (18), any unexposed word outside the library can instead be preserved by [a negative certificate](../tape-scale-queries/polarity.md#another-price-for-unrestricted-negative-calls) at `69e938735126c4e58ee2eac0151020e14805ebc2`. Mark the actual positions and bits only where written, omitting the common pending prefix. The bill gives $`R=O(N^{1-\sigma-\epsilon})`$, so the total cost $`O(Rhn)=o(N)`$ fits. Even if all marks precede the cut, those bits are fixed.
2. Among remaining names with more than $`s`$ contributing visits, use full positive projection labels at every incidence. There are at most $`2V_*/s`$ such names. Their total cost is $`O(snP_*V_*/s)=O(NV_*/S)=O(cN)+o(N)`$. This is the reason for the movement ceiling in (17).
3. For each packet list once the distinct remaining words of $`\mathcal H`$ that it touches. In (18) all of these are exposed by step 1. Record their short descriptions and refer to the list by an index at each incidence. There are at most $`c'S/s`$ distinct such words on the path by hypothesis. The total description cost is $`O(snP_* c'S/s)=O(c'N)`$. Matching an index and the local list reproduces the reference fragment exactly, regardless of what other packets were used. Each local list size and each index costs $`O(n)`$ bits, since the number of names is at most $`1+2V_*`$. Empty lists are permitted. All tests of availability here are retrospective record choices.
4. Every remaining named word has at most $`s`$ contributing visits and lies outside $`\mathcal H`$. Flag whether each actual whole fragment extends to a positive word, as in the earlier replay. Take a witnessing weighting on which every pattern has **more** than $`1/b`$ relative mismatch. Give positions to their writing packets, with a fixed dummy owner before the cut. Duplicate slots according to integer weights. By further duplication make every total equal to a common multiple $`R_*`$. No duplication enters the machine or its records.

For step 4 color all the owners with $`m=\lceil N^\eta\rceil`$ colors by [the grouping lemma](../tape-scale-affine/Grouping.lean). For $`Q\le1+2V_*`$ such queries, its condition holds since

```math
Q R_*^{q+1}\lt m^q \lceil R_*/b\rceil^{q+1}
```

provided $`Q b^{q+1}\lt m^q`$. This follows from $`Q=O(N)`$ and the chosen slack $`1+(q+1)\delta\lt q\eta`$. Skip the coloring when $`Q=0`$, using any assignment.

Replace one color while retaining the complementary packet visits. In each step 4 call, after setting aside at most $`q`$ owners of that color, the remaining slots have total weight strictly less than $`R_*/b`$. If the assembled word were positive then the reference fragments of the set-aside owners would each extend to a positive word by the flags. Use those extensions on their intervals and the assembled positive elsewhere. This defines a pattern on the **original entire word**, including positions of weight zero. Its index changes at most $`s`$ times by the visit bound and the common pre-cut interval. It disagrees with the reference on at most the residual weight. This contradicts the chosen weighting. Such a reference is itself negative since every positive belongs to $`\mathcal H`$. Thus actual answers survive each one-color substitution.

The chosen weightings and the coloring depend on the reference only. Equal packet records supply all tags, flags, descriptions and ranks needed for the substituted fragments. A pending query submitted with no new writes is already fixed. Use the earlier name, pending count and reply fields, preserving the current symbol at pauses, the marker and the final decision as in [the earlier replay](../tape-scale-affine/movement.md#why-one-color-at-a-time-preserves-the-replies). List lengths and fixed or count-delimited fields keep records prefix-free. There are at most $`2V_*`$ incidences. Thus the ordinary fields and library references cost $`O_C(nV_*)=o(N)`$. The two copies of slab snapshots and the deficiency slack still cost at most $`3L/16+o(L)`$. Soundness for each color costs at most $`m\log|A|=o(L)`$ altogether.

For each fixed shift the independent polynomial rows give the same deficiency probability $`2^{-\Omega(Sn)}`$ before any event conditioning. A remaining reference would satisfy

```math
L\le3L/16+O((c+c')N)+o(L).
```

Choosing both constants sufficiently small proves (17) and (18).

One consequence of (18) concerns the **actual set** of words. Let $`E_0`$ be the low-bill event there, of mass $`p\gt0`$. Given only $`W`$, any proposed value for $`\mathcal Q_{\mathcal H\cap\mathcal E}`$ has probability at most $`2^{-\Omega(Sn)}/p`$ of being correct conditional on $`E_0`$, averaged over $`W\mid E_0`$. The guessed set may be trimmed to size $`N`$ since $`R\le N`$ eventually on this event. Use the guess as the library for each fixed shift, average the joint bound, then divide by $`p`$. In particular the conditional Shannon entropy of this unordered set given the shift on $`E_0`$ is at least $`\Omega(Sn)+\log p`$, by Jensen's inequality. This cost is about the variability of the submitted words across the row seeds.

## Information about the independent shift in selected descriptions

For an arbitrary positive-probability event $`E_1`$ of mass $`p`$, select $`u`$ calls in $`\mathcal E`$ and a list $`J`$ of polynomial descriptions agreeing with their $`h`$ indicated bits. Include positions, polynomials and constants in $`J`$. No fixed menu bound is used. This includes selection from the distinct words in (18) on the corresponding events. The polynomial degree is bounded by the degree ceiling used for the shift. Let

```math
\Lambda(J)=-\log\max_y\Pr_U[(F_1(U),\ldots,F_u(U))=y],\qquad H_B=\log|B| .
```

Here $`U`$ is a fresh uniform cube point common to the maps. These individual descriptions need not even satisfy (1). Suppose the shift has sign error $`\xi\le2^{-b_0}`$ in (3), with $`b_0=7sn`$ for the basic law or $`b_0=7u_0sn`$ for [the enlarged walk](walk.md#the-cost-of-seeding-a-larger-comparison) within its gate budget. Then

```math
I(W;J\mid X,E_1=1)\ge \mathbb E[\min(\Lambda(J),b_0)\mid E_1=1]-uH_B-1+\log p . \qquad (19)
```

In particular the stacked rank in the affine report is exactly $`\Lambda`$ for those maps. Here a list of $`u`$ individually admissible nonlinear descriptions need not have $`\Lambda\ge 7usn`$.

**Proof.** Fix $`X=x`$ and the proposed list before sampling $`W`$. By the same parity average as (4), each joint atom has probability at most $`2^{-\Lambda(J)}+2^{-b_0}`$. Exposure allows at most $`|B|^u`$ tuples for those positions. Thus the conditional law of $`W`$ given $`x,J,E_1=1`$ is supported on a set of prior probability at most

```math
2^{1+uH_B-\min(\Lambda(J),b_0)} .
```

The relative entropy to the prior law of $`W`$ is at least minus the log of this bound, by restricting the prior to that set and using nonnegativity of relative entropy. Conversely, writing $`p_x=\Pr[E_1\mid X=x]`$, the conditional law given just $`x,E_1=1`$ has density at most $`1/p_x`$ relative to the prior since $`X,W`$ were independent. Its average relative entropy is at most $`-\log p`$ by convexity of $`z\log z`$ with weights from the original law of $`X`$. The difference of the two mean relative entropies is precisely the conditional mutual information in (19), by cancellation of the prior log densities. This derivation permits a nonuniform shift law and an adaptively selected list.

For $`u\le u_0`$ and joint output min-entropy at least $`7usn`$, (19) charges at least $`(7-\sigma-o(1))usn-1+\log p`$ bits. For calls selected merely in $`\mathcal H`$ use the indicator weights on their $`h`$ tested positions. Each selected tuple is within $`h/b`$ errors of a pattern with at most $`s+1`$ runs on these positions. The projected list costs at most $`(2+2\sigma+o(1))sn`$ bits by (5) with radius $`\lfloor h/b\rfloor`$ instead of $`\lceil\gamma h\rceil`$. Thus (19) also works for this weaker exposure with that quantity replacing $`H_B`$.

## The first missing premise

For a fixed $`j`$ the gate allowance for (19) with $`u_0`$ descriptions is $`O_j(d^2u_0s n^2)`$. Even with $`d=1`$ this particular estimate cannot reach $`u_0=\Theta(S/s)`$ at once. More importantly, even many distinct positive words with a large joint entropy need not give independent tests.

Take a collection of distinct words from $`B`$ all zero on the first half, by masking a function with at most $`s-1`$ gates on the remaining address bits by the high bit. The [packed table construction](../tape-scale-stream/cut.md#an-identity-with-freedom-in-the-last-quarter) provides $`2^{\Omega_j(sn)}`$ choices. Indeed $`\log(s-1)+O(\log n)\lt a-1`$ leaves room for its rows and columns. Pick $`u=\Theta(S/s)`$ of these words. Even the log number of possible **unordered** selections is $`\Omega_j(Sn)`$. One may realize this much entropy from the original uniform $`X`$ by taking the constant in $`u`$ small enough, assigning disjoint blocks of its bits to independent choices from disjoint subfamilies.

On each observed tail $`z`$, all these words match the **same** first $`h`$ positions with the **same** description $`x\mapsto x_{[h]}\oplus z_{[h]}`$. Each fixed map has uniform outputs on the cube. The stacked min-entropy is only $`h`$ and the list of chosen descriptions requires at most $`h`$ bits once the rule and positions are fixed. This uses an adaptive offset outside the small fixed menu. The words can vary with the row seed while the measured bits remain identical. This is a control for the information implication, without claiming a fast machine issuing the words.

Thus distinctness in (18) improves the count premise of the report. It does not ensure an additive joint min-entropy, a good fixed menu or a charge for actually producing the descriptions. In particular one cannot add the entropy of the real word set given the shift to the information about the shift given the row seed as independent movement costs.
