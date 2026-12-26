# Which rows can be omitted?

These are two consequences at the boundary of the [signed transcript bound](proof.md). They concern the same zero-diagonal inputs and exact deterministic endpoint model. A transcript means a consistent leaf with **nonzero** imbalance. Zero leaves have no effect in the signed identity.

## A fixed omitted row

Fix a site $i$ and a context consisting of all other block rows and their target bits. Leave $`B_{i,*},b_i`$ unrestricted. For each off-site word $`u=z_{-i}`$ consider the set of values $`a=z_i`$ such that the tag $`(u,a)`$ passes every test away from $i$ in this context.

**Criterion.** One can realize unit directed balance on the whole context without reading row $i$ exactly when, for some $u$, that set contains zero and at least one nonzero value.

For necessity, sum the signed contributions of all labels with off-site word $u$. This gives a function $`g_u(R_u)`$ of just

```math
R_u=b_i+B_{i,-i}u.
```

Indeed the other residuals at any fixed tag are fixed by the context. Even if a tree reads row $i$ only on some zero leaves, those need not be included because the sum of its signed nonzero leaf indicators already determines its status. With the free row and target uniform, each $`R_u`$ is uniform, and two different words give independent residuals. Condition on one residual. The row blocks remain uniform, and a block multiplying a nonzero difference makes the other residual uniform. Hence conditioning the constant identity $`\sum_u g_u(R_u)=1`$ on each of the four values of $`R_u`$ shows that $`g_u`$ itself must be constant. At least one constant is nonzero. For that word a valid tag is needed at residual zero, forcing a nonzero $a$, and also at nonzero residual, forcing zero. This includes cancellations among arbitrarily many positive and negative labels.

Conversely choose such a pair by a fixed ordering on each qualifying context. Its two tags have identical residual at $i$ because the diagonal block vanishes. Exactly one passes the last test. Give that tag the only sink. Each label can reconstruct the context from the other rows and its own residual, check membership in the chosen pair and test validity. This uses $`t-1`$ rows and can use $`O(t^2 8^t)`$ bit operations per label by enumeration, with one label per tag plus the source. The edge from the source is specified globally as in the frozen model.

For $t\ge3$ take all other targets zero. Let the only nonzero blocks in the observed rows read the first two bits and the third bit (padded with zero) of $`z_i`$ at two distinct sites. With $a=0$ all other blocks of the tag must be nonzero. With $a\ne0$ at least one must be zero. No pair exists. Consequently **every** row is read on some nonzero transcript of any scheme for the full family. At two sites the kernel choice in the proof supplies a pair in every context.

## Varying the omission

For $t\ge4$ and **each** set $T$ of three sites, some nonzero transcript must inspect every row outside $T$. This statement concerns one transcript at a time, even if different labels or residual values use different row sets.

Put $`S=[t]\setminus T`$. For the three rows in $T$ set the targets to zero and give their residuals the three respective bits of

```math
\bigoplus_{j\in S} z_j,
```

each padded with a zero bit. These are legal zero-diagonal rows. Keep all rows and targets in $S$ free, including blocks reading the tags in $T$. Call a tag eligible if it passes the three fixed tests. Two different eligible tags cannot differ only at one site of $S$. Such a change would flip a bit of the displayed sum. The required zero or nonzero status of a fixed tag block in $T$ would then flip as well.

Use the same contrast rows as in the proof, now with

```math
D_S=1-\sum_{z\ \mathrm{eligible}}\prod_{i\in S} h_{z_i}(r_i(z)).
```

Its mean on the free inputs is one since $S$ is nonempty. A nonzero leaf on this restriction has an eligible tag $w$, whose product equals one. If it misses a free row $i$, then **every** other eligible tag $z$ differs from $w$ at some $j\ne i$, possibly in $T$. With $r(w)$ fixed, varying $`B_{ij}`$ and compensating $`b_i`$ makes its product sum to zero as before. Thus the signed test annihilates every leaf missing any free row. Unit balance forces a leaf observing all of $S$.

In particular suppose the budget is $`t-1`$. Form the family of nonempty sets of rows omitted by nonzero transcripts. Every triple contains an entire such set. Any set of rows meeting **all** the omission sets must have size at least $`t-2`$, since its complement contains no triple. For example, after padding every nonzero transcript to exactly $`t-1`$ distinct queries in any fashion, at least $`t-2`$ different choices of the single omitted row must occur. This does not require many vertices if the query schedules themselves adapt.

The fixed-row criterion and the triple restriction leave open a fully adaptive budget of $`t-1`$ for $t\ge3$. The argument with three checks needs only that distinct eligible words can never differ solely at a missed free site. It makes no assertion that three is the minimum possible number of checks.
