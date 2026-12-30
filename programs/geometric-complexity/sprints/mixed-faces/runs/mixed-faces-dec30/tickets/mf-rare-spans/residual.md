# Allowing an error in the signed grouping

**Author result for [faces](../../../../../../OBLIGATIONS.md).** A list can have arbitrarily many relations among its overlapping factor spaces. It still fails at the sampled order if most activations can be separated by signed combinations. In the quantitative case below, even one bank with suitably sparse interactions forces support cost of order at least $`m^{5/3}`$ at bounded interaction degree.

## 1. A bound with no restriction on the total number of relations

Use [the exact local identity (1)](projection.md) at `34fd785db83bce02e5008f3dd79dd7ec5a45d19c`. Keep $`h=\dim H\le d/8`$ and $`d=m^2`$. Project away slots with $`h_i=\alpha_i+\beta_i\gt a=16s/d`$ at additional dimension loss at most $d/16$. The hypotheses below concern **a decomposition on the retained slots**. Equivalently one may start with a list already meeting this density cutoff. Use the decomposition of left factors in [the grouping construction (17)](grouping.md) at `64f7d86e8c549c8a42333285ed839d759d1efa3b`. For clarity, each left group is a space $`E_g`$ of functions. Slot $i$ uses a sum of specified members of its incident groups. The set of slots using $g$ is $`I_g`$ and $`n_g=|I_g|`$. Let $`A_g`$ be the words where evaluation on $`E_g`$ is nonzero, of density $`\rho_g`$.

Assume each slot uses at most $L$ groups, with $`\rho_g\le K\alpha_i`$ on every incidence. Choose **any** generating list of the relations $`R=\ker(\bigoplus_g E_g\to\sum_g E_g)`$. Join groups when both have a nonzero component of the same generator. Suppose this graph has maximum degree at most $`\Delta`$ and

```math
                   \Pr[A_g\cap A_j]\le B\rho_g\rho_j
                            \quad\text{on every edge}.                 \qquad (27)
```

Then for fixed $`K,L,B\ge1`$,

```math
                  s=\Omega_{K,L,B}\left(
              \frac{m^{5/3}}{(1+\Delta)^{1/3}}\right).                  \qquad (28)
```

In particular $`\Delta=o(\sqrt m)`$ excludes $`s=O(m^{3/2})`$. There is no hypothesis on the opposite factors, apart from their participation in the identity and the support accounting. There is no independence hypothesis on the groups. They can have dense internal expansions and share arbitrary subspaces. The graph uses actual **relations**, which can involve more than two groups even when all pairwise intersections of spans are zero.

## 2. A sampling inequality for partial groupings

We first give a more general estimate, with $`h\le3d/16`$ allowed to accommodate a further common projection. For each $x$ suppose we have a finite list of real linear functionals on left-word functions, indexed by groups $g$ and taken to be zero outside events of probabilities $`p_g`$. Write them $`\xi_{g,x}`$. Each can touch only a fixed set $`J_g`$ of slots. Set

```math
        e_i(x)= f_i(x)-\sum_g\xi_{g,x}(f_i),\qquad
        \eta_i=\Pr[e_i(x)\ne0],\qquad z_i=\eta_i\beta_i .
```

No sign, size or approximation condition is imposed on the errors. With $`\phi(t)=t\log_2(2e/t)`$ extended by zero and $`H_2`$ binary entropy in bits, we claim

```math
 \left(\frac m2-1-\frac hm\right)\ln 2
 \ \le\ \frac{\ln 2}{2m}\sum_g p_g |J_g|
   +\frac{2\ln 2}{m}\sum_g H_2(p_g)\sum_{i\in J_g}\phi(\beta_i)
   +\frac{2}{\sqrt m}\sum_i\sqrt{z_i}.                                  \qquad (29)
```

To prove this, let $`S_g`$ span the images $`\xi_{g,x}(p)`$ on the left word map. Call $g$ good if for some $`u\in S_g`$, the projected tensor space $`\pi(u\otimes\mathbb R^m)`$ has dimension at least $m/2$. Each such group has $`\sum_{i\in J_g}\phi(\beta_i)\ge m/2`$, by taking a linear combination of its functionals and applying the [cube entropy count](../mf-one-product/basis.md#2-why-each-basis-is-expensive) at `1f1a29160dd6f9fb59dd035f0c892c8b06ea1cc0`. The sum of all projected tensor spaces from the other groups has dimension at most $h$. Indeed take a basis of the sum of their left spaces from the union. Each vector loses at least half its tensor directions in $H$. The lost dimensions add by independence and dominate the surviving ones.

Let $P$ record the pattern of active good groups, with probability $`q_P`$ for each realized pattern. The outputs contributed by all the functionals are contained in a space of dimension at most

```math
                         h+\sum_{g\in P}|J_g|
```

in the quotient. This uses only the slot sets for good groups, regardless of the numerical value of the functional at the given word. The contribution of the errors is exactly $`\sum_i e_i(x)g_i(y)w_i`$.

Independently sample each slot with $`z_i\gt0`$ with probability $`\lambda_i=\min(1,m z_i)`$. Let $T$ be the resulting list. Success means that every active error product is in $T$. Conditional on a pattern with positive probability, Jensen's inequality gives

```math
           \sum_i\Pr[e_i(x)g_i(y)\ne0\mid P]\ln\lambda_i
                        \le\ln\Pr[\mathrm{success}\mid P] .            \qquad (30)
```

Here and below omit zero-frequency indices from the sampling sums. Conditional on $T$, success with this pattern places the **unprojected** word product in a fixed space of dimension at most $`2h+\sum_{g\in P}|J_g|+|T|`$. One $h$ restores the quotient and one allows the nongood groups. The [sampling estimate](../mf-one-product/product.md#4-from-local-nullity-to-support-cost) at the same earlier revision bounds the unconditional probability of membership in a space of dimension $r$ by $`2^{1-m/2+r/(2m)}`$. It applies to the exact word maps by flipping the prescribed bits and signs. To condition on the pattern we divide that bound by $`q_P`$. No conditional uniformity is required. Average over $T$ and use $`\mathbb E\,2^{|T|/(2m)}\le\exp(\sum_i\lambda_i/m)`$ to obtain

```math
 \ln\Pr[\mathrm{success}\mid P]\le
 \left(1-\frac m2+\frac hm+\frac{\sum_{g\in P}|J_g|}{2m}\right)\ln2
                    -\ln q_P+\sum_i\lambda_i/m .                       \qquad (31)
```

Average (30) and (31) with the actual pattern probabilities. The conditional frequencies return exactly $`z_i`$ because $x,y$ were independent before conditioning. The average of $`-\ln q_P`$ is bounded by $`(\ln 2)\sum_{g\ {\rm good}}H_2(p_g)`$. Apply the good group estimate. Finally $`\lambda_i/m-z_i\ln\lambda_i\le 2\sqrt{z_i/m}`$ by the two cases of the sampling probability. This proves (29).

For $`m\ge16`$ the left side is at least $`m\ln(2)/4`$. Since $`H_2(u)\phi(v)\le9(u+v)/2`$ by $`\phi(t)\le3\sqrt t`$, any signed grouping of cost $`\sum_g\sum_{i\in J_g}(p_g+\beta_i)=o(d)`$ must leave

```math
                  \sum_i\sqrt{\eta_i\beta_i}=\Omega(m^{3/2}).           \qquad (32)
```

In particular at the sampled cost, a grouping with $`\sum_i\eta_i=o(m^{3/2})`$ suffices for a contradiction by Cauchy–Schwarz. This test only needs an incomplete grouping. It does not need (24) of the original grouping proof on every word.

## 3. Separating the activations

Use §2 on the retained list. Each group is used by at least one retained slot. In particular every neighbor density is at most $`K a`$ in this presentation. This is why (27) is stated after the common projection. Eliminating a group from a system of linear relations can introduce new relations among its former neighbors.

Let $`v_g(x)`$ be evaluation in component $g$ of the external dual, as in the grouping construction. Whenever it annihilates $R$, it induces a genuine signed word functional by extension, touching only $`I_g`$. Use that functional and otherwise use zero. Take the activation event to be $`A_g`$. If $x$ is in $`A_g`$ but in none of its neighbors' events, then $`v_g(x)`$ necessarily annihilates $R$. Indeed evaluate each generating relation involving $g$ at $x$. All its other terms vanish, so its term at $g$ must vanish too.

The signed group cost is at most $`KLs`$. A nonzero error at $i$ requires a participating group and one of its neighbors to be simultaneously active. Hence

```math
 \sum_i\eta_i\le
    \sum_g n_g\Pr\!\left[A_g\cap\bigcup_{j\sim g} A_j\right]
       \le B\Delta K a\sum_g n_g\rho_g
       \le B\Delta K^2 L a s .                                         \qquad (33)
```

The first inequality alone applies to **any original decomposition**, even before dropping slots, provided one uses (29) directly on the original list. It gives a contradiction at sampled cost whenever that middle activation sum is $`o(m^{3/2})`$ and the signed group cost is $`o(d)`$. No graph degree restriction or uniform marginal cap is needed for this version.

With (27), Cauchy–Schwarz gives $`\sum_i\sqrt{\eta_i\beta_i}\le K s\sqrt{B\Delta L a}`$. Thus for $`m\ge16`$, (29) implies

```math
             m=O_{K,L,B}\left(\frac{s}{m}
                      +\frac{s}{\sqrt m}\sqrt{\Delta s/d}\right).
```

The first term gives quadratic cost if it accounts for a constant fraction. The second requires $`\Delta s^3=\Omega_{K,L,B}(m^5)`$ if it does. This proves (28).

## 4. Scope of the interaction condition

For an example of the presentation, take two groups with spaces supported on rare events $`A_1,A_2`$. They may share **all** functions supported on the intersection. The kernel is then generated by differences of those shared functions between the two groups. Its dimension can be exponential in $m$ even for independent events. Many such pairs, or larger components with relations generated along a sparse graph, are allowed. The bound does not assume that small intersections of the supports alone produce such generators. If each group consists of a single factor, a nonzero relation must cover its entire support by neighboring supports. Under (27) and the marginal cap this alone needs many neighbors. The content for groups is that individual directions inside a large space can have much smaller supports than the space or its original members.

At the sampled order a surviving presentation with comparable group supports and bounded multiplicity must have substantial activation mass on groups where single-component evaluation does not annihilate $R$. Inequality (33) can also be used with the smaller event $`Dv_g(x)\ne0`$ in place of the simultaneous activation event in its first upper bound. Determining whether these frequent conflicts admit joint corrections of small cost, or permit the full local identity, is open.
