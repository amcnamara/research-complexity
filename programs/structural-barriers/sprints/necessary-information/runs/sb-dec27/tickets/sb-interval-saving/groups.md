# Linear bound for independent strip groups

**Candidate restricted theorem.** Splitting into many groups does not give a superlinear gain in the following extension of the [two-group design](https://github.com/amcnamara/research-complexity/blob/12cba4cede99d89b6d7ae42f541eddfa5848a0ac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-third-interval/proof.md). It permits unbalanced permission probabilities, arbitrary independent common fields, and a choice in each group between packing the last permission with its common field and omitting that permission on triples. The proof also charges interactions between different groups. It bounds this design class, leaving the unrestricted [interval question](proof.md) open.

## Exact hypotheses

Use $`h=D^3`$ rows and the public choice A that serves all horizontals and all verticals in the union of selected strips. Write $a$ for the union fraction and $c$ for the fraction in all three directions. All triples use the third read. Use the same three offsets as in the [geometry](https://github.com/amcnamara/research-complexity/blob/12cba4cede99d89b6d7ae42f541eddfa5848a0ac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-third-interval/proof.md#separate-the-two-types-of-triples), so every pair is independent uniform at a uniform base point.

Set $`0.551\le d\le0.552`$, $`L=\log_2(1/d)`$. Consider independent public dictionaries with the following properties at fixed public geometry. The hypotheses describe the **fresh law**, obtained by fixing a supplier message before generating the dictionaries. They apply to every name and are independent of the name.

* Test any word with pairwise distinct letters. Take the variables for the actual letter at each row. Their vectors are independent across rows under the fresh law. Tests on one letter in its incident lines may be highly dependent. A successful supplier name must hit every such letter in every served list simultaneously. Assume such success has probability at least a fixed constant over the dictionaries. This is an explicit requirement on the construction. The original per-request success condition alone does not imply this requirement.
* Selected strips in each direction are partitioned into disjoint groups. All triples are internal to a single group. At a row there is an independent layer bit $A_0$ of mean $d$ and independent incident permission bits $`P_i`$ with means $`s_{i,g}`$ for direction $i$ and group $g$. These bits are independent of the other random seeds at that row. Unselected horizontals use $`A_0`$. On a nontriple served vertical its membership requires all incident permissions, is independent of $`A_0`$, and has probability at most $d$.
* At each triple there is a common variable $U$ read from its group's common index and the dictionaries. For a group the entire vector of these variables is determined by at most $`\epsilon h`$ publicly located bits of the message and the public dictionaries. At a fixed test letter each horizontal membership $`H_i`$ may use $U$, its own $`P_i`$, $`A_0`$ and horizontal auxiliary randomness shared across directions. It must accept whenever $`A_0P_i=1`$. The vertical membership $V$ can use $U$, the available permissions and separate auxiliary randomness. Each of these four events has fresh probability at most $d$. Given $U$ the horizontal and vertical auxiliary seeds are independent of each other and of the layer and permission bits.
* For each group designate one direction as third, relabelling locally. In an **omission** group the vertical has only the two other permissions on triples, plus $U$. In a **packed** group it can use all three, but the block containing the common index and all relevant third fields has length at most $`\epsilon h`$. Write $`w_{i,g}`$ for the fraction of offsets in direction $i$ in this group, $`\tau_g`$ for its triple fraction. We require the explicit field reservation

```math
\tfrac12 w_{3,g}\log_2(1/s_{3,g})\le\epsilon
\qquad (1)
```

for packed groups, using zero for an empty direction. This follows, for example, if all the group's third strips are packed and each reserves at least the fresh permission price on half its rows, as in the earlier construction. One can instead use just the width of packed participating third strips in (1) and the bounds below. An ordinary group with no common variable can be handled separately whenever its fresh triple hit probability is at most $`d^{5/3}`$, as for the ordinary strips in the cited design.

We show that the required supplier bits divided by $h$ in A are at least

```math
(1+a-c/3)L-C\epsilon-o(1)
\qquad (2)
```

for an absolute $C$ independent of the number of groups. Strip fields and common indices need not be independently chosen by the supplier. It can search jointly over the entire dictionary.

## Charging a group without counting its field twice

Condition the dictionary on success and select a successful message. Relative to the original dictionary together with an independent uniform message of length $p$, this law has divergence at most $`p+\log_2(1/\Pr(\text{success}))=p+O(1)`$. Indeed conditioning costs the second term and choosing a name costs at most $p$. All divergences are in bits. The same argument for any fixed substring uses only its length plus the conditioning term. By data processing to the row vectors and subadditivity against the product fresh law, the sum of their individual divergences $`D_r`$ is at most $`p+O(1)`$. On the common variables of a single group it gives

```math
\sum_{r\text{ triple in }g}D_r(U)\le\epsilon h+O(1).
\qquad (3)
```

Each $`D_r`$ is at least the negative logarithm of the fresh probability of a joint hit. A nontriple row costs at least $L$ from an unselected horizontal and another $L$ if the vertical is served. For a double intersection of permissions of means $s,t$ this last term increases by at least $`[\log_2(d/(st))]_+`$, since the vertical requires both. Zero-probability required hits are impossible under the success hypothesis. A triple at the reference price costs $`5L/3`$. These reference terms sum to the first term of (2) per row.

On an omission triple the vertical and the third horizontal are independent given $U$ under the fresh law. They must both hit after selection. By the divergence chain rule and conditional subadditivity against that product,

```math
D_r + D_r(U)\ge D_r(U,V)+D_r(U,H_3)\ge 2L .
\qquad (4)
```

Here $`D_r(U,V)`$ means divergence of that joint marginal from its fresh law. Thus the positive normalized saving $`G_g=[(5L/3)\tau_g-h^{-1}\sum_{r\text{ triple in }g}D_r]_+`$ satisfies

```math
G_g\le\min\{2\tau_g,\epsilon+O(1/h)\}
\qquad (5)
```

in every omission group. Simply summing the second bound over groups would lose uniformity.

## Why omission requires a bad permission pair

Suppress the group index. Put $`\lambda=0.736`$, $`u=0.225`$, $`z=0.55`$. Suppose every pair of permission means has product at least $0.548$. Then

```math
\Pr(V H_1 H_2 H_3=1)
\le u(\mathbb E H_1+\mathbb E H_2)+z\mathbb E H_3
    -\lambda d(1-\mathbb E V)\lt d^{5/3}.
\qquad (6)
```

To prove it, condition on the common variable and all auxiliary seeds, and first take $`A_0=1`$. Each horizontal is either identically one or just its own permission bit, since success on permission one is required. Write their conditional means $s,t,r$ respectively. Replacing a mean by one preserves the pair lower bounds. Given the two available bits, $V$ is now deterministic while the missing bit remains independent. Hence

```math
\mathbb E[V H_1 H_2 H_3+\lambda(1-V)\mid U,\text{seeds},A_0=1]
\le \lambda+(r-\lambda)_+ st
\le u(s+t)+zr .
\qquad (7)
```

For the first inequality, the best vertical choice can take the larger of $\lambda$ and $`r H_1H_2`$. For the second there are two cases.

* If $`r\le\lambda`$, then $`(s+t)r\ge2\cdot0.548`$. The square of the nonnegative right side is at least $`4uz\cdot2\cdot0.548=0.54252\gt\lambda^2`$.
* For $`\lambda\le r\le1`$ it suffices by affinity to check the endpoints, using only $`st\ge0.548`$. Write $`y=\sqrt{st}\ge0.74`$. At $`r=\lambda`$ use $`s+t\ge2y\ge2\lambda`$ and $`2u+z=1`$. At $r=1$ the difference is at least $`(1-y)((1-\lambda)(1+y)-2u)\ge0`$.

When $`A_0=0`$ just bound the joint hit by the weighted average of the three horizontals. The vertical does not see the layer bit, so averaging proves the first part of (6). For the strict inequality use $`d-\lambda d(1-d)\le0.552-\lambda\cdot0.552\cdot0.448\lt0.37`$ and $`0.37^3\lt0.551^5`$. Thus this group has no saving. In particular choosing equal permissions of mean $`\sqrt d`$ and just replacing the third field by a shared exception cannot work in this class.

## The crossing costs bound the total saving

Assign each omission group with positive saving to one violating pair of **original** directions $`i\lt j`$, and then to the bin $`\lfloor1000s_{i,g}\rfloor`$. There are at most $`3\cdot1001`$ bins. For groups $g,f$ in a bin, both cross products of means are at most $0.549$, by changing the first factor of a violating product by at most $0.001$. Each such crossing is a double since mixed triples are excluded. Its surplus cost is at least $`\log_2(0.551/0.549)\gt1/500`$. The crossings for different group pairs are disjoint. For an unordered pair the normalized surplus is therefore at least

```math
\frac{w_{i,g}w_{j,f}+w_{i,f}w_{j,g}}{500}
\ge \frac{2\sqrt{\tau_g\tau_f}}{500}
\ge \frac{\sqrt{G_gG_f}}{500}.
\qquad (8)
```

Here $`\tau_g\le w_{i,g}w_{j,g}`$ by the offset bijection. Let $`e=\epsilon+O(1/h)`$ be the common upper bound in (5) and $`x=\sum_g G_g`$ in one bin. Since $`\sqrt{G_gG_f}\ge G_gG_f/e`$ and $`\sum G_g^2\le ex`$, the net saving there is at most

```math
x-\frac{x^2-ex}{1000e}\le251e .
\qquad (9)
```

This controls arbitrarily many small fields even if their total length is large.

## Packed groups

Let $J$ be the fresh joint hit probability on a triple. The event $`A_0P_3=1`$ requires acceptance by the third horizontal even when the vertical fails. Since $V$ cannot see $`A_0`$,

```math
J\le d-d\Pr(P_3=1,V=0)
\le d^2+d(1-s_{3,g}).
```

Thus $`[\log_2(J/d^{5/3})]_+\le3(1-s_{3,g})`$ by $`\ln(1+x)\le x`$ and $`d^{2/3}\ln2\gt1/3`$. With $`\tau_g\le w_{1,g}w_{3,g}`$ and $`1-s\le\log_2(1/s)`$, (1) bounds the group saving by $`6\epsilon w_{1,g}`$. Summing by the original direction used as first costs at most $`18\epsilon`$. Together with (9) this proves (2).

## Consequence and first missing hypothesis

Keep the earlier public lottery, with A of probability $x$ and choice B serving all verticals, one uniform direction and fraction $b$ of layers at normalized cost at least $`(1+b)L-o(1)`$. Assume the coverage, name lengths and frequency are certified by this lottery, with

```math
x(1-a)\le1/3+o(1),\qquad
(1-x)(1-b)\,2/3\le1/3+o(1),\qquad xc\le1/1000+o(1).
```

Then the weighted reference coefficient of $L$ is $`1+xa+(1-x)b-xc/3\ge3499/3000-o(1)`$. With $h$ supplier bits, (2) therefore implies $`d\ge 2^{-(3000/3499)(1+O(\epsilon))}`$ in the limit. In the common table scheme with $`q/h=d+o(1)`$ this is the desired linear lower control within the class.

The [general trace](https://github.com/amcnamara/research-complexity/blob/ec5eaa6855729f22655344901b31874e8603c7e8/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-interval-saving/proof.md#trace-and-short-observations) gives locality and marginal list sizes. It does **not** produce independent permission bits or the implication $`A_0P_i\le H_i`$ for an arbitrary encoding. In particular the conditional reduction to two Boolean choices in (7) cannot be inferred from a read count. Also, arbitrary long addresses need not determine disjoint groups of strips. The proof gives no general restriction on adaptive encodings beyond the separate uniform modulus.
