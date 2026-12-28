# Even routing through a new adjustment does not suffice

The [degree test](degree.md) leaves an apparent escape. Apply an affine map to a **whole** guarded table and let the adjustment compute the high-degree changes in the field. The following result excludes that recoding on typical seeds, including noninvertible affine maps. It applies to a **single** proposed negative, without a counting hypothesis on circuits or any restriction on where in the prefix the edits occur.

## Statement

Use [the intact family](restriction.md#model-and-source), write $Z_1$ for the leading bit of $Z$, let $h=d-7$, and fix any nonnegative constant integer $C_0$. Use $d_0,d_1$ from [the field degree bound](degree.md#the-forced-degree). Allow the following representations of a **whole** nearby word on its specified suffix.

* Branch on an arbitrary affine bit $b_0$ of the original address. Constant bits are allowed.
* Where $b_0=0$ the output agrees with any Boolean polynomial of degree at most $6d_0$.
* Where $b_0=1$ the output is an arbitrary function of at most $`d-C_0-3`$ affine bits and at most $C_0$ extra predicates. Each extra predicate is a conjunction of arbitrarily many affine bits. The affine forms inside the predicates are additional to the indicated bit budget. No size bound is put on the final function.

Outside seed mass $`2^{-\Omega(B)}`$, uniformly in payload, mask, experiment, choice of word and representation, the branch must be $`b_0=Z_1`$ and the word agrees with the original throughout the field. In particular on a common all-negative, **all** matching positive references admitting such representations can serve at most $K/J$ columns in total. They have to give the same prefix, since their entire nonfield prefix is determined by the observations. On at least $K-K/J$ columns every supplier must escape this representation class.

This includes any affine substitution of the raw input into another whole guarded word of these dimensions, with arbitrary seed, mask, request, payload and permitted adjustment data. Branch on its substituted leading bit. In its field apply the degree upper bound, allowing also the terminal guard factor involving $y$. Its nonfield value depends on the $a$ low bits, $r_1,r_2$, the low five $Z$ bits, $y$, a constant number of tag bits and $z$. Selection, request, terminal address, marker, reserved-row membership and the initial segment rule require constantly many conjunctions of affine forms. One can simply include all $4k$ item bits among the ordinary affine inputs as well. The total is $`a+4k+O(1)\lt d-C_0-3`$ eventually for any fixed sufficiently large $C_0$. All these choices can depend on the actual original pair. Reusing six affine field lookups on the first branch is also permitted by its degree budget.

## An unmasked field patch cannot have a spare direction

Fix any fresh inputs $z,X,D_1,D_2$ giving the live original field, including **every** choice with $z=0$. Set $Z_1=y=0$. On the remaining coordinates $`(Z_{2:d},r_1,r_2,p)`$ the original output is the same field function for every such setting. Put $H=C_0+1$. Except on seed mass $`2^{-\Omega(B)}`$, the following holds simultaneously.

On **any** nonempty affine subspace $L'$ of these remaining coordinates of codimension at most $H$, for **every** nonzero direction $\eta$ supported only on $`Z_{2:d}`$ that preserves $L'$, the field answers differ on more than $bRB$ disjoint pairs $`\{v',v'+\eta\}`$ inside $L'$.

To prove it, write $p$ with low argument $x$ and next coordinate $s$, each of width $`\log q`$. The possible $x$ in $L'$ number at least $`q/2^H`$ by projection. Translation by $\eta$ adds to the seed index's second coordinate a nonzero formal polynomial in $x$ of degree at most $`\lceil4/\mu\rceil`$. This uses the injective coefficient order of [the original guard](../tape2-prefix-guards/guards.md#parameters-and-exact-core). Discard at most that many roots. At each remaining $x$, take one possible assignment and vary just $s$ subject to membership in $L'$. At least $`q/2^H`$ different $s$ values are possible, and they give different seed indices at that $x$. The index translation is a fixed nonzero additive shift. This gives at least $`q/2^{H+1}`$ disjoint unordered pairs of seed entries there.

Thus failure to find even one unequal seed pair for this $L',\eta$ costs probability $`2^{-\Omega_{C_0}(q^2)}`$. There are only $`2^{O_{C_0}(n)}`$ choices of affine equations and directions. One unequal seed pair gives enough unequal **address** pairs. Keep $x,p,r_1,r_2$ fixed there and vary $`Z_{2:d}`$ preserving those affine equations and the second seed index. At fixed $x$ the latter imposes at most $`\log q`$ further linear equations. Their common kernel gives at least

```math
 2^{d-1-H-\log q}\gg bRB
```

choices. No two starting addresses are paired with each other, since the shift changes the index. This proves the assertion. It uses only the stated uniform distribution on $U$.

In fact a constant fraction of the address pairs differ. For $l$ disjoint seed pairs chosen as above, the count $W'$ of unequal ones is a sum of $l$ independent fair bits. Since $`\mathbb{E}[2^{-W'}]=(3/4)^l`$, the probability of fewer than $l/4$ successes is at most $`(2^{1/4}3/4)^l`$. We have $`l=\Omega_{C_0}(q^2)`$. For one such pair the number of addresses in $L'$ giving its **first** seed index is at least $`|L'|/q^2`$. Fixing $x$ and then its second index costs at most $`2\log q`$ affine equations, with a known solution. Each such address starts a different unequal pair, and these collections are disjoint for the selected seed pairs. The same union bound works. This only tests directions in the high address coordinates. There are other directions, for instance a change of $r_1$ in the field, along which the value never changes.

## Fixing the branch

Suppose $b_0=1$ somewhere in one such live original field setting. This gives a nonempty affine patch of codimension at most one there. Process the $C_0$ predicates in turn on that patch. If a conjunction already has constant value, do nothing. Otherwise set one nonconstant factor to zero. This preserves nonemptiness, fixes that predicate, and adds at most one equation. At the end the word on this new $L'$ depends only on at most $`d-C_0-3`$ affine bits.

Some nonzero direction supported on the remaining $d-1$ high address bits preserves both the patch and these forms, because $`H+(d-C_0-3)=d-2`$. The represented word is constant on every such pair. The preceding result forces more than the entire edit allowance of errors. All these positions are in the prefix. This rules out $b_0=1$ there.

In particular $b_0$ vanishes throughout $Z_1=y=z=0$ with all other bits free and also when $Z_1=y=0,z=1$ with all selected bits high. By affinity it has the form $`b_0=\lambda Z_1+\rho y`$.

**The intact adjustment forces $`\lambda=1`$.** On the original unmasked leading-10 region at $y=0$, the adjustment has degree $h$ in the $h$ free middle bits of $Z$ for at least one setting of the other bits. To see this use the [initial segment description](../tape2-prefix-guards/control.md#which-words-are-positive). Away from the all-ones middle word the pattern is $r_1$ or $`r_1\lor(r_2\land F)`$ with $F$ a conjunction of an initial segment. If the conjunction uses all $h$ bits, take just $r_1$ as the baseline. Otherwise extend the same pattern to the last 32 rows. The baseline has degree strictly below $h$ in the middle bits.

The last rows cannot agree everywhere with this baseline. If they did, the packed payload and seed and the simple adjustment would give $`C(G)\le (m+q^2)/L+o(S)\lt c`$, contrary to saturation. At a fixed disagreement, varying just the middle bits now adds the product of all $h$ of them to the baseline. This proves the degree assertion. Since $`h\gt6d_0`$ eventually by $`\mu\lt1/8`$, the zero branch cannot give this adjustment. Hence $`\lambda=1`$.

**The suffix forces $`\rho=0`$.** Otherwise $b_0=0$ throughout $Z_1=y=1$. The original matching word is zero there except possibly at final $Z$, a set of size $`2^{n-d-1}=O(RB)`$. Therefore the represented word has weight $O(RB)$ on this subcube of dimension $n-2$. It is nonzero by the actual unchanged terminal suffix with all selected bits high and $p$ nonfinal. By [binary polynomial distance](degree.md#the-forced-degree) its degree there must exceed $6d_0$, a contradiction.

This gives $b_0=Z_1$. The field is now computed by the low-degree branch, so (19) forces exact agreement there. Nothing in this argument requires the fixed representation to use only $S$ gates. Conversely, an arbitrary size-$S$ circuit need not admit this representation. In particular an unrestricted selector for a sparse exception can violate the degree bound on the field branch.
