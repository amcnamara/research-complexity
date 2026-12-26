# Empty challenges across orders, conditional challenges at one order

**TABLE · reuse · candidate for review.** Under the standing hypothesis of eventual polynomial ordinary size for native HALF-CLIQUE, the proposed independent-law supply **does imply** a common population and polynomial positive bands when available across orders with redesign. It is enough to test the empty challenge at one central weight on specific laws of lifted words. Ordinary size alone has yet to supply even that mean.

## Decision

Use the [fixed filling (1)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/reserve.md), [copy (24)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/product.md#the-test-for-a-given-erasure) and [Boolean acceptance (40)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/cover.md#test). The implications using the additional mean are combinatorial. Fix $`\gamma\gt0`$ and an integer $`p\gt\max(2,2/\gamma)`$ as in the layout. At old order $v$ write $`r=\binom v2`$. Keep $`V=v^p`$, $`N=\binom V2`$, $`w=\lfloor N/2\rfloor`$, $`g=\lceil\sqrt{\log_2 N}\rceil`$ and linear slack $`s=\Theta(g)`$. All polynomial bounds and the positive constants $A,C$ are fixed before orders, weights and laws vary. At each weight require one polynomial signed entry and menu **after the law but before sampling**, rejecting every false layout at $`w+g`$. Average the actual acceptance with challenge $`|I|\le g+s`$ and independent extra suppressions of rate $`2^{-Ag}`$. The required mean is $`N^{-C}`$.

| Available supply | What follows |
|---|---|
| Products at every sufficiently large order, with redesign | Even the empty challenge on each lift law yields [one entry accepting with all live negatives suppressed](projection.md#consequences-at-one-degree) on a common inverse-polynomial population. One polynomial degree suffices for exact positive native bands of span $`\lceil\sqrt{\log_2 r}\rceil`$. |
| Arbitrary joint laws at one order and weight | [A paid OR and menu union](laws.md#combining-sound-entries) give inverse-polynomial mean for every word and challenge. This works with entries from any pool. For linear slack the earlier partition conversion applies at that same order. |
| Products at one weight, restricted to a supplied pool | [Equations (19)–(22)](pool.md) give constant mean for all products on an entire true weight. A deterministic challenge seeing the word defeats every polynomial list and every new polynomial guess menu from those circuits. |

For the joint-law row, write $`\epsilon=N^{-C}`$. If each entry costs at most $S$ gates and permits at most $P$ guesses, [the combining bound (17)–(18)](laws.md#combining-sound-entries) uses $`L=\lceil 2(2r+1)/\epsilon\rceil`$ entries at most. The combined circuit costs at most $`LS+L-1`$ gates, has at most $`LP`$ guesses and has mean at least $`\epsilon/(2LP)`$ on every individual word and challenge. This is a paid enlargement of the pool.

At one order, a product adversary may see the word law. A joint adversary may see the realised word. Neither sees the fresh suppressions, positions or marks. [Equations (10)–(16)](laws.md#reducing-a-challenge-distribution-to-one-set) show that, up to polynomial factors in the mean, **one constant challenge suffices to test products, and one deterministic challenge function of the word suffices to test joint laws**. This works even for the original pool with the same erasure rate. The leading logarithmic loss at constant starting mean can be necessary with a fixed menu by [equations (23)–(24)](pool.md#cost-of-replacing-a-random-challenge-by-one-set). Taking a different entry separately for each sampled pair does not establish either hypothesis.

## Why the extra order changes the answer

For each remaining true subfamily at old weight $a$, use the law of its uniform lifts to order $V$ as the **word law** for the supply at that order, at weight $w$. Use the same layout rule with [the higher parameters (2)](projection.md#two-uses-of-the-same-layout), including $`V'=V^p`$, $`N'=\binom{V'}2`$, $`g'=\lceil\sqrt{\log_2 N'}\rceil`$ and fresh rate $`\beta=2^{-Ag'}`$. Fix one higher copy by averaging. The resulting signed circuit on $N$ labels rejects all the required false inputs since $`g'\ge g`$.

Each lower data group of size $`2d`$ has $d$ or $`d+1`$ highs, with $`d=\Theta(v^{p-2}/\log v)`$. Conditional on a lift, randomly order the zeros in each group. A binomial prefix gives exactly the fresh product hits on those zeros. The first zero of each low group is a uniform live position, and the first $g$ zeros of a guessed high group are uniform marks. With overwhelming probability the hits contain **all** those positions together. [Equation (4)](projection.md#a-coupling-that-hides-every-live-negative) compares the two marginal experiments before conditioning on success. It loses only a negligible additive probability and the constant fraction of compatible high guesses. This uses no rule for recovering the word from the input or selecting a successful proof.

Consequently, [by (7)](projection.md#consequences-at-one-degree), at least a $`(N')^{-C}/32`$ fraction of the subfamily has mean at least $`(N')^{-C}/32`$ for every challenge using the same entry. A fixed positive copy with all live negatives suppressed covers at least a $`(N')^{-C}/16`$ fraction of the original subfamily. Pay for every successive entry on the remaining words, and every start in the band, by (8). Conversely the order-$`V`$ positive band itself supplies every joint law at order $v$. Both directions permit changes of polynomial degree with the fixed parameters. They do not require that the supplied pool be preserved. The earlier [linear slack threshold](https://github.com/amcnamara/research-complexity/blob/3015df3b7da373bc6068a767b588d880c5a05840/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-random/result.md) concerned partition copies of a given implementation. The argument from a larger order bypasses those partitions.

## The outstanding ordinary-size premise

The first missing step is an **existence** statement for survival on partial rails. Even at the empty challenge the truth table of a supplied genuine circuit cannot certify it. Here is a control with the same two orders as (2).

Take a correct ordinary circuit at the primed physical order, make it positive in its two signed rails by De Morgan duplication and conjoin, for each of the $N$ primed data groups, the disjunction

```math
 [\text{at least }d'+1\text{ positives}]
 \ \vee\ [\text{at least }d'\text{ negatives}].
 \qquad (25)
```

Here $`2d'`$ is the primed group size. Each disjunction is true on every genuine input. Charge at most twice the ordinary gate count for the two polarities and $`O(N(d')^2+N')`$ extra gates for the checks and input signs. The high marks never disrupt this disjunction. On a compatible guess $`c',J'`$, a zero coordinate of the order-$`V`$ word outside $`J'`$ loses (25) whenever hit by the fresh mask.

Fix even one old true word $x$ and take its lift law. Among the unprimed data groups there are at least $`z=r(d-1)`$ zero positions. For a fixed $`J'`$ meeting those groups in at least $`z/2`$ positions, compatibility requires all these guesses to be zero in the lift. Sampling without replacement within each group gives probability at most $`2^{-z/2}`$, since at most half of any group is zero and the groups are independent. A smaller guess in those groups leaves at least $`z/2`$ zeros exposed. With $`\beta`$ as in (2), a union bound over a fixed menu of size $P$ gives even for success of any of its guesses

```math
 P\left(2^{-z/2}+(1-\beta)^{z/2}\right)=(N')^{-\omega(1)} .
 \qquad (26)
```

Thus exactness and upper soundness of a **supplied** ordinary implementation coexist with negligible masked mass. Deleting a tautology is permitted under redesign, so (26) leaves the existential problem open. No ordinary-only budget improvement or K3 conclusion follows.

**Next decision.** Check the order change, coupling and weight guards in (3)–(8) independently. The remaining supply test can focus on signed circuits on the order-$`V`$ graph itself, rejecting false layouts at $`w+g`$ and retaining mean (3) on each lifted subfamily. Only erasures of data negatives are needed in this direct sufficient test by (4). It asks for neither a challenge rule nor one proof before the mask.

[Prior work, checks and verification limits](evidence.md)
