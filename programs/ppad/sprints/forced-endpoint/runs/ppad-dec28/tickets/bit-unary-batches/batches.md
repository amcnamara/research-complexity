# The last predecessor test requires another batch at linear cost

Consider deterministic exact colour on the [full unary promise](../../../../../../CONTROL.md). One probe names one map, any vertex, and one output coordinate. Charge the worst **total** number of probes on a promised path. Each batch list may depend on all earlier batches, with no within-batch feedback. Computation is free. There is no access to the printed records, except that in the public version all arities and truth tables are given before the first list. Names remain hidden.

| Information given | One batch | Two batches | Three batches | Four or more, including unlimited adaptation |
|---|---|---|---|---|
| No tables | $`\Theta(m\log m)`$ | $`\Theta(m\log m)`$ | $`\Theta(m\log m)`$ | $`\Theta(m)`$ |
| Public tables | $`\Theta(m\log m)`$ | $`\Theta(m\log m)`$ | $`\Theta(m)`$ | $`\Theta(m)`$ |

## Three batches with hidden tables

Use the [two kinds of cycles](layers.md). The argument works even with arbitrary Boolean predicates of a single parameter value as probes. Fix any deterministic three-batch tree with budget $`Q=\lfloor n\log_2(n)/64\rfloor`$ on promised inputs. Extend it to a tree with this cap on **all** reply paths, adding empty batches after stopping. At a prefix with no promised continuation one may stop immediately. This preserves the tree on every promised input and does not prescribe a correct label on any other input.

Use $`|B|=Ln`$ and $`|A|=Mn`$. Choose fixed integers in this order, using the [row estimate](cells.md).

1. Take $`L\ge2`$ large enough for $`(r,d,T,s)=(1,2,3,L)`$.
2. Take $`M\ge2L`$ large enough for $`(r,d,T,s)=(L,L+1,2,M)`$.

The lower-bound constant can consequently be small. The following construction works for all sufficiently large $n$.

### First list and reference tables

Before answering anything, partition the $2n$ labels of $Z$ in each $`\alpha`$ row by its first-list answers. Choose the signs $`\sigma`$ so that every class of size at least $`\sqrt n`$ has a dead label. To see existence, choose independent fair signs. A class containing both labels of any pair cannot be all live. Otherwise its all-live probability is at most $`2^{-\sqrt n}`$ for a large class. There are at most $`2Mn^{3/2}`$ large classes across all rows. Fix a successful choice. No first-list test depends on replies to a sign probe in that list.

Now draw all rows of the three maps independently. The values of $`\alpha`$ are uniform over the $n$ **live** labels, those of $`\beta`$ are uniform over $A$, and those of $`\gamma`$ are uniform over $B$. Call this the reference input. It need not be promised in the probability calculation.

We will require the event $E$ that $`h=\delta\alpha\beta\gamma`$ is one cycle through $C$. With probability at least $`2^{-n}`$, the $n$ images under $`\gamma`$ are distinct, by exposing them in order. Conditional on this, the next $n$ images under $`\beta`$ are distinct with probability at least $`2^{-n}`$. On these distinct inputs the last live targets give independent uniform indices of $C$. Consequently

```math
\Pr(E)\ \ge\ 4^{-n}(n-1)!/n^n\ \ge\ e^{-3n}
```

for sufficiently large $n$, using $`n!\ge(n/e)^n`$.

### Changing the replies in the right order

**After list one.** Call $a$ exceptional if the first-list cell of $`\alpha(a)`$ intersected with the live alphabet has fewer than $`\sqrt n`$ labels. With failure probability at most $`e^{-5n}`$, there are fewer than $n/4$ exceptions by the thin-cell estimate. Set

```math
D_A=\beta(B)\ \cup\ \{a:a\text{ is exceptional}\}.
```

On every row outside $`D_A`$, replace $`\alpha(a)`$ by a dead label in its full first-list cell, choosing the first in a fixed order. Leave all other rows unchanged. Call the result $`\alpha'`$. The choice is possible by the signs. This changes no first reply and no composed target since $`\beta(B)\subseteq D_A`$. In particular it leaves the second list unchanged. The rule defining $`\alpha'`$ uses only $`\alpha,\beta`$ and the fixed signs and first list.

**After list two.** Consider $`\beta`$ cells through two lists on the **reference** input. Conditional on fixed $`\alpha,\gamma`$, the probes of $`\beta`$ constitute a two-batch tree as in the row estimate. Other replies depend only on the lists and fixed data. The same $`\beta`$ tests and replies occur with $`\alpha'`$, since that change first affects answers in list two. With failure probability at most $`e^{-5n}`$, fewer than $n/2$ rows $b$ have their two-list cell contained in $`D_A`$ whenever $`|D_A|\le (L+1)n`$. The size condition holds outside the first exception event. This use of the estimate is simultaneous over all such sets, including the one defined from $`\beta`$ itself.

Write $F$ for those confined rows and set $`D_B=\gamma(C)\cup F`$. Then $`|D_B|\le 2n`$ on the good events so far. A row outside $`D_B`$ can be sent to some $`a\notin D_A`$ while preserving its first two lists of replies. It is also unused by $`\gamma`$.

**Once list three is fixed.** Use the tree on $`(\alpha',\beta,\gamma)`$ to define all three lists of tests of $`\gamma`$. Conditional on the original $`\alpha,\beta`$, this is a legitimate three-batch tree in the independent uniform rows of $`\gamma`$, because $`\alpha'`$ does not depend on them. With failure probability at most $`e^{-5n}`$, fewer than $n/2$ of its rows have their three-list cell contained in $`D_B`$ whenever $`|D_B|\le 2n`$.

All three failure estimates are unconditional after averaging the indicated fixed side data. We never assert row independence after conditioning on a cycle. Since $`3e^{-5n}\lt\Pr(E)`$, fix a reference input satisfying $E$ and all the estimates. Choose

* a row $i$ and an address $`b\notin D_B`$ in the three-list cell of $`\gamma(i)`$,
* an address $`a\notin D_A`$ in the two-list cell of $`\beta(b)`$.

Change $`\beta(b)`$ to $a$, obtaining $`\beta'`$. This preserves the first two batches with $`\alpha'`$ and hence the entire third list. Though some **third** replies to $`\beta`$ tests may now differ from the reference calculation with $`\alpha'`$, both final inputs use $`\beta'`$. There is no later list to adapt. The composition with $`\gamma`$ is still intact since $`b\notin\gamma(C)`$.

Finally compare this intact input with the one changing just $`\gamma(i)`$ to $b$. Every test of this row in all three lists has the same reply. The new target at $i$ is $`\delta(\alpha'(a))=\bot`$, with all other targets unchanged. By the full tail calculation the first input is blue and the second red. The same transcript cannot answer both. This proves the three-batch lower bound and covers fewer batches by padding.

## Public tables and all lengths

Any two-batch public-table strategy on the whole unary problem could be used on this family after a first list of $n$ sign probes. The lower bound therefore gives more than $`Q-n`$ probes in the public model. Equivalently there are hard fixed public data for each sufficiently large size, since strategies for every possible public value could otherwise be joined at no cost. The two final inputs above even agree on their tables.

The width is $`(5+L+M)n+2`$. For a requested $m$ take $`n=\lfloor(m-2)/(5+L+M)\rfloor`$ and set both maps to zero on the extra outputs, ignoring extra inputs. Both ends of every mutual edge have zero padding. Padded probes return fixed bits or old bits, even on strings with nonzero padding. This gives $`\Omega(m\log m)`$ where asserted, and the [adaptive test on the same family](layers.md#an-adaptive-lower-bound-on-the-same-family) gives $`\Omega(m)`$ for every batch count.

## Upper bounds and what the last list buys

One fixed list can evaluate every unary output at zero, at the all-ones string, and at the $`\lceil\log_2 m\rceil`$ masks encoding the coordinate numbers from zero. The first two distinguish constants, copies and complements. For nonconstants the remaining replies, corrected for complementation, determine the input name. Equal transcripts thus give equal maps. This costs at most $`2m(2+\lceil\log_2 m\rceil)`$ probes.

For a linear cost use the [affine calculation](../bit-partition/wires.md#why-three-successor-values-suffice-for-affine-maps) at `6579feed7ae7e5db0e347673b9cee6129c5e1043`. The lists evaluate in sequence

```math
u=S(0),\qquad v=S(u),\qquad \bigl(w=S(v),\ P(v)\bigr),\qquad P(w).
```

This uses at most $5m$ bits. If $`P(v)\ne u`$, then $u$ is a sink. Otherwise $v$ is a nonzero head. If $`P(w)\ne v`$, it is a sink. If both checks succeed, $`u\oplus v`$ is a nonzero source. Indeed the tail and head sets are closed under ternary XOR by affinity. The tails include $`0,u,v`$, the heads include $`u,v`$ but exclude zero, and $`u\ne v`$ since $`P(u)=0\ne P(v)`$. Each branch gives the colour by the promise. Public tables determine $u$ before any test, leaving three lists and at most $4m$ bits.

On the constructed inputs $`u=U`$ always continues. The decisive check is whether $`v=U+R`$ continues. The masks determining $R$ depend on the live signs, then those determining $W$ depend on $R$, then the predecessor test uses $W$. The lower bound excludes **every** way to fit the decision into one fewer linear-cost list, including strategies that never explicitly evaluate these vectors.
