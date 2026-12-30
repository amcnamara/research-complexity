# A cubic bound for products with sparse changes of basis

**Author result continuing [the local nullity test](product.md)** at `fc6a7e9680a3b7717bbcb89d72cb18fce681d139`. This gives a second obstruction that charges how the factors on each bank are represented. It allows an unbounded number of different signals, even linearly many in the number of slots.

## 1. Quantitative statement

Use the exact one-product model (1) in the preceding note, $`p=m\ge16`$, $`d=m^2`$, $`T=m^{3/2}`$. At a test and label with available support cost $`s\lt d/32`$, set

```math
                  a=16s/d,\qquad \phi(t)=t\log_2(2e/t).
```

Use the retained pure products $`f_i(x)g_i(y)`$ of [the first three sections of the nullity test](product.md#3-deleting-sets-using-the-actual-factors), with support densities $`\alpha_i,\beta_i\le a`$ and $`h_i=\alpha_i+\beta_i`$. One can use the entire retained list **before** reducing to a product basis, or any of the lists $J$ obtained there. In either case in the output modulo a space $H$ of dimension at most $d/8$ we have

```math
      \pi\big(p(x)\otimes q(y)\big)=\sum_{i\in J} f_i(x)g_i(y)w_i .       \qquad (13)
```

Here $`\pi`$ is the quotient map. The bank maps $`p(x),q(y)`$ are the two word vectors with the prescribed word subtracted on just the fixed side. Both have identity linear part.

Choose a basis of the left factors **from the factors** minimizing the sum of support densities. For each $i$, let $`D_i`$ index its nonzero coordinates in this basis, and $`l_i=|D_i|`$. Define the weighted mean

```math
                  L_X=\frac{\sum_{i\in J}h_i l_i}{\sum_{i\in J}h_i}.
```

Define $`L_Y`$ separately, using a minimum-density basis of the right factors. For **each** of $`L=L_X,L_Y`$,

```math
                     L\ \ge\ \frac{3(d/s)^2}{64\log_2^2(2e/a)} .        \qquad (14)
```

At $`b\le CpT`$ with $C$ fixed and $m$ sufficiently large, more than half the test-label pairs have $`s\le2CT`$. On each such pair both means in (14) are $`\Omega_C(m/\log^2 m)`$. The same order persists after deleting **any** further $d/8$ slots and using the original basis, as quantified below. Thus a few unusually long expansions cannot carry the cost.

Conversely, suppose on a fixed positive fraction of pairs either $`s\ge d/32`$ or **one** of the means can be bounded by $`L_0\ge1`$ on some permitted list. Then

```math
                         b=\Omega\left(
                 \frac{pm^2}{\sqrt{L_0}\log(2L_0)}\right).              \qquad (15)
```

In particular the width is cubic at balance for bounded mean. It exceeds the sampling order by a diverging factor whenever $`L_0=o(m/\log^2 m)`$. This includes the case where the distinct directions of first factors are linearly independent, with arbitrarily many proportional copies and unrestricted partners. It also allows the simpler bank to change from one pair to the next. No conclusion about independence follows from having just one product per slot.

## 2. Why each basis is expensive

The useful estimate holds for **any** expansion of the left factors in a common linearly independent list of functions $`F_l`$ of densities $`0\lt\gamma_l\le 1/2`$. Keep the notation $`D_i`$ for the nonzero coordinates of $`f_i`$ in the list. We prove

```math
                  \sum_{i\in J}\sum_{l\in D_i}
                   \phi(\gamma_l)\phi(\beta_i)\ \ge\ 3d/8 .             \qquad (16)
```

We will use the following unequal-density form of the [cube image count](../mf-relations/fibers.md) at `312c26196cfc328a4e949d5b01f1c120347a36c2`. If an affine function of a uniform binary word of length $m$ with linear rank $k$ is in the vector-valued span of functions of densities $`t_i`$, then

```math
                          k\le\sum_i\phi(t_i).                         \qquad (17)
```

Indeed the support pattern of the functions has entropy at most $`\sum_i H_2(t_i)`$ bits. On pattern $S$ the image lies in a subspace of dimension at most $`|S|`$. At most $`2^{m-k+|S|}`$ words can have that pattern, by pivot coordinates in an affine preimage. Add the conditional entropy and use $`H_2(t)+t\le\phi(t)`$. No independence of the functions is needed here.

Let $`\lambda_l`$ be the dual coordinate functionals on the span of the $`F_l`$, extended linearly to the whole left word space of functions. Write $`z_l=\lambda_l(p)`$ coordinatewise. Applying $`\lambda_l`$ to (13) yields

```math
              \pi(z_l\otimes q(y))=
            \sum_{i:l\in D_i} \lambda_l(f_i)g_i(y)w_i .                 \qquad (18)
```

Call a vector $z$ bad if the map $`v\mapsto\pi(z\otimes v)`$ has rank less than $m/2$. The span $B$ of **all** bad vectors has dimension at most $m/4$, since independent nonzero bad vectors charge disjoint subspaces of dimension greater than $m/2$ in $H$. More explicitly, their tensor subspaces form a direct sum before applying $`\pi`$. For each good $`z_l`$, (18) and (17) give

```math
                     \sum_{i:l\in D_i}\phi(\beta_i)\ge m/2.             \qquad (19)
```

For every $x$, the difference $`p(x)-\sum_l F_l(x)z_l`$ tensors with every vector into $H$. Indeed subtract the expansion in the $`F_l`$ from (13) using (18), and use that the $`q(y)`$ span the entire bank. This difference therefore belongs to $B$. In the quotient by $B$, the affine map $`p(x)`$ of rank at least $3m/4$ is generated by the $`F_l`$ with good $`z_l`$ only. Applying (17) again gives

```math
                      \sum_{l:z_l\ {\rm good}}\phi(\gamma_l)
                               \ge 3m/4.                              \qquad (20)
```

Multiply (19) by the corresponding weights and sum using (20). This proves (16). In particular if all densities on both sides are at most $a$, at least $`3m/(4\phi(a))`$ basis coordinates must each occur in at least $`m/(2\phi(a))`$ expansions.

For a minimum-density basis from the factors, $`\gamma_l\le\alpha_i`$ whenever $`l\in D_i`$. Otherwise replacing that basis element by $`f_i`$ lowers the sum. The function $`\phi(t)/\sqrt t`$ increases on $`0\lt t\le1/2`$ by differentiation. Thus every summand of (16) is bounded by

```math
        \sqrt{\alpha_i\beta_i}\,a\log_2^2(2e/a)
                      \le (h_i/2)a\log_2^2(2e/a) .                     \qquad (21)
```

Now $`\sum_{i\in J}h_i\le s`$, so (16) gives (14). If we discard up to $d/8$ more slots, quotient by their output span as well. The dimension lost is now at most $d/4$. This changes $3m/4$ to $m/2$ in (20), giving $d/4$ in (16). Bound (21) still holds on all surviving incidences for the original basis. It also holds for a new minimum-density basis of the remaining factors. Hence (14) holds with $2$ in place of $3$ after any such discards.

To deduce (15) write $`z=d/s\gt32`$. Inequality (14) implies $`z=O(\sqrt{L_0}\log z)`$. Since $`\log z=O(\sqrt z)`$, first $`z=O(L_0)`$, then $`z=O(\sqrt{L_0}\log(2L_0))`$. Sum the resulting lower bound on $s$ using [the width average (4)](product.md#consequences-for-width). At the sampled scale the lower bound for both means follows since $`z/\log_2(ez/8)`$ increases for $`z\gt32`$.

### Choosing bases before the test

At a label one may even take the minimum-density basis on the left of **all** nonzero products with $`h_i\lt1/2`$ before checking availability. Use that same basis for every list in (13), including after discards. Every retained $`f_i`$ still uses only basis elements of density at most $`\alpha_i`$ by the exchange argument. Coordinates never used contribute nothing in (18)–(20). This proves (14) also for expansion lengths measured in that preassigned basis, and the same holds on the right. Thus bounded preassigned expansion suffices in (15). The number of possible tests entails no union loss.

## 3. Specific remaining test

If a proposed construction at the sampled order has no large common signal space restriction, take its actual retained factors at one cheap test and label. Order each bank's factors by density and greedily extract a basis. A single bank with bounded mean expansion already contradicts (14) for large $m$. If each mean is large, use the individual coordinate charges (19) and the signed deletions of [the previous note](product.md). These two tests use values fixed once and for all. They allow different supports and different factors at every slot.

The common-signal bound in [the preceding ticket, §3](../mf-shared-digits/sharing.md) at `7dea004bd238359770962210aa54e295094fad47` assumes a small dimension on a product of word sets. Here the independent list can be arbitrarily large and the constraint is on expansion lengths. Nothing in the current proof prevents a very large list with dense changes of basis on both banks. This is the first missing step toward the unrestricted one-product decision.
