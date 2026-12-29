# Changing coordinates between polynomials

The [basic bound](affine.md) used one invertible binary affine coordinate system per request. Here are a strengthening and two precise limits. In particular, permitting changes that mix an unrelated **correct** query into a failed one can destroy the bound with just one global layout.

## Any prescribed polynomial number of layouts

Fix an integer $`\beta\ge0`$ first. There is a version of the [ordinary marked family](orientation.md#an-ordinary-graph-with-many-actual-answers) for which (3) there continues to hold with a polynomially enlarged exceptional set, allowing **up to** $`n^{\beta}`$ different affine layouts for a query of slot width $n$. Distinct certificate entries can use different layouts. The size bound already applies to the largest individual polynomial in its own layout. The order of quantifiers is important. The exponent is fixed in the construction, and the program clocks and the number of tests can have arbitrarily large polynomial exponents afterward.

There is an additional extension for the **failed** requests. Partition them into groups. Within a group write $h$ for the minimum slot width. Allow at most $`\lfloor\log_2 h\rfloor`$ requests in that group, and at most $`h^{\beta}`$ different invertible affine layouts on their concatenated bits. Each such layout can mix the requests in the group freely. Different groups can select layouts independently. Polynomials may combine all groups by arbitrary products and sums. Variables belonging to attained answers must stay outside the failed groups. As before they can all be fixed at actual answers. The grouping must be common to the list.

**Construction.** Use the field sampler of [Section 2](affine.md#2-explicit-samples-and-the-proposed-bit). Define

```math
d(n,t)=8\lceil\log_2(8t n^{\beta+2})\rceil .
```

Use bias $`2^{-d(n,1)}`$ for the first slot and $`2^{-d(n,t)}`$ for the remaining slots together. Use the first list, with the odd-size adjustment as before, to define $`Z_n`$. This list still depends on $n$ alone. Both lists have polynomial size for fixed $`\beta`$. For instance

```math
|Z_n|\le (2n\,2^{d(n,1)})^2+1 .
```

In addition to (2) of [the application](orientation.md), require $`n\ge8d(n,m)`$ at printed length $m$. The extra test still permits every fixed polynomial enlargement of the basic examples for all sufficiently large $n$. Update the graph generator, bit procedures and exceptional-set predicate to the new lists. This gives the same conditional application to full menus and does not posit a separator.

**Simultaneous choice.** Draw independent samples for the failed requests in a group of size $r$. The probability they all lie in their respective predicted fibres is at least $`2^{-r}\ge1/h`$. Fix one layout. For each slot choose its simultaneous forward and inverse minor as in [Section 3](affine.md#3-a-subcube-after-arbitrary-affine-mixing), now for the matrix of the whole group. Condition on the other requests and on the independent list not containing this slot. The chosen transformed bits inherit the stated bias since a nonempty combination acts nontrivially on this slot.

Apply the same all-ones subset estimate to every slot, including the first. The probability of fewer than a quarter zeros on a chosen minor is at most

```math
2(4/5)^{d(n,t')}\le \frac{1}{32(t')^2 n^{2\beta+4}},
```

where $`t'=1`$ for the first slot and $`t'=t`$ otherwise. The bound sums to at most $`1/(16n^{2\beta+4})`$ for one request. By the union bound over all requests of the group and all allowed layouts, the total exception probability is at most

```math
\frac{r}{16 h^{\beta+4}}\lt 1/h .
```

So a single point hits the entire predicted fibre of the group and has sufficiently many zeros in **every** specified layout. Take such points group by group. Select a certificate polynomial nonzero on their combined point with the attained answers fixed. Use the layouts of just that polynomial to freeze ones. All projection ranks still suffice, and the [joint density calculation](orientation.md#a-single-certificate-can-cover-a-whole-transcript) is unchanged with the new $`|Z_n|`$. This proves the assertion.

## Allowing one layout per exceptional point

Return to the one-slot target $`C_*(x)=[x\in Z_n]`$ with the wrong prediction one. In a separate layout for each $`z\in Z_n`$, change the coordinates so $z$ becomes the all-ones vector by complementing selected bits. The product of the new coordinates is exactly its point indicator. These $`|Z_n|`$ monomials cover the whole wrong fibre and vanish on every genuine vertex. The layouts, exponents and coefficients all have polynomial total bit cost. Thus taking the layout budget after the family is known can change the result.

## A single layout mixing a correct query

Add one ordinary instance on $n$ bits with the sole edge $`0^n\to1^n`$, self proposals on missing sides and loops on all other names. Use the predicate $`[y=1^n]`$. Its unique witness is the all-ones word. Choose an unmarked framing. Both tests in the full-menu patch answer one. Padding can give it the target's length by taking a common sufficiently large polynomial length. On both $V$ and $D$ in [the joint test](orientation.md#exact-proposed-use-of-the-gates) this fixes $`y=1^n`$.

Now take the single invertible linear layout $`(x,u)=(x,x\oplus y)`$. On **both** sets the new variables supply the complements of all the old bits of $x$. For each $`z\in Z_n`$ use the monomial

```math
\prod_{i:z_i=1}x_i\ \prod_{i:z_i=0} u_i .
```

On those two sets this is exactly the point indicator of $z$. The same polynomial-size list now works in one layout. Even one polynomial summing the list works since the indicators have disjoint supports on the relevant slice. This demonstrates an actual cheap escape when arbitrary mixing with correct queries is allowed. It also explains why introducing fresh fixed auxiliary bits into the coordinate layout without first substituting them would invalidate the original bound. No mixed questions were constrained in the escape.
