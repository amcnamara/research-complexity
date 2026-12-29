# A threshold for dependence on printed rows

All logarithms below are base two. Use the [locality-three print count](mass.md) and let $`F_k=W_k/2`$ be the number of distinct rows taking value zero at zero, including all permissible ordered names. Let $`B_m=B_m^0+B_m^1`$. Then for absolute constants in the exponent,

```math
B_m=F_m^{2m}2^{\gamma m+O(\log m)}. \qquad (1)
```

Fix $`0\lt\epsilon\lt1`$, $`1\le n\le m/2`$ and $`k=m-n`$. Write $`\mathcal L_k`$ for all background prints on $k$ coordinates with $S(0)=P(0)=0$ whose **only mutual edge** is the loop at zero. In particular every list of zero functions is in $`\mathcal L_k`$. A core $X$ is any promised print on $n$ coordinates.

In the product $`X\otimes L`$ put the core first, with names widened in place. Offset used background names by $n$, leaving padding fields zero. Each map acts on its own blocks independently. Mutual edges are pairs of mutual edges, so every core edge extends with both background words zero. This preserves the source, all endpoints, both colours and the promise, including on disconnected components. Different pairs of prints have distinct images by reading back the rows. This is the [earlier product](../bit-free-names/copies.md#disjoint-copies-of-every-smaller-instance) at `88a47fda3ae5ff96bc0cbdfdeb6c65e1e5aced39`.

Let $E$ be an arbitrary set of erroneous or discarded promised prints at dimension $m$ with

```math
|E|/B_m\le 2^{-\gamma m-m^\epsilon},\qquad
E_X=\{ L\in\mathcal L_k:X\otimes L\in E\}.
```

For $`L\in E_X`$, a **positive certificate** of size at most $s$ specifies the values in $L$ of at most $s$ of the $2k$ background output rows. Every member of $`\mathcal L_k`$ agreeing on those records must belong to $`E_X`$. One record includes arity, ordered names and truth table, counting the successor and predecessor at the same coordinate separately. No other core is constrained. The certificate and positions may depend on the whole pair. There is no condition on errors outside products.

For example, membership in $`E_X`$ depending only on a set of at most $s$ rows for each $X$ suffices. So do adaptive tests whose accepting paths read at most $s$ rows, or a disjunction of terms with each term inspecting at most $s$ rows. The bound is checkable syntactically on such representations. For explicitly specified finite sets one can also check the definition by enumerating the agreeing backgrounds. We assume no efficient recognition of this property from a general error set.

## Bounds

Price $s$ fixed rows by

```math
H_m(n,s)=2m\log F_m-(2k-s)\log F_k
        =(6n+3s)\log m+O(n+s). \qquad (2)
```

Indeed $`\log F_j=3\log j+7+O(1/j)`$ and $`k\log(m/k)=O(n)`$. For $`0\le s\le k/5`$ the following hold for all sufficiently large dimensions.

1. **Uniform clean copies.** If any product with an all-zero-function background is bad and has such a certificate, the error fraction is at least $`2^{-\gamma m-H_m(n,s)-O(\log m)}`$. Hence for $`H_m(n,s)\le m^\epsilon-C\log m`$ with sufficiently large absolute $C$, every all-zero-function background is clean for every core whenever every bad pair has such a certificate. One predetermined print suffices. Only certificates at bad members of this family are needed.
2. **Adversarial lists.** Given any $J$ specified backgrounds in $`\mathcal L_k`$ for even a single core, an error set depending on just the same $s$ background rows throughout that core can hit **all** $J$. Its error fraction is at most $`J 2^{-\gamma m-H_m(n,s)+O(\log m)}`$. It meets the budget if $`H_m(n,s)\ge m^\epsilon+\log J+C\log m`$ with a sufficiently large absolute $C$. Thus even arbitrary polynomial lists have a matching adverse test up to $`O(\log m)`$ in this price.
3. **Existence without certificates.** For arbitrary errors the fraction of $`\mathcal L_k`$ spoilt by **any** core is at most $`2^{-m^\epsilon+H_m(n,0)+O(\log m)}`$. Still, every predetermined polynomial list can be entirely spoilt by unrestricted errors even far below this threshold.

For a simple scale take nonnegative constants $a,b$ with $`6a+3b\lt1`$ and $`a\gt0`$, and round down $`n=a m^\epsilon/\log m`$ and $`s=b m^\epsilon/\log m`$. The first conclusion applies. For $`6a+3b\gt1`$ the second applies to every polynomial list. The price formulation resolves finer margins without suppressing a linear loss in $s$ or $n$. There is no claim about the window left between the two inequalities.

## Completions with asymmetric fixed rows

Suppose $t$ particular complete records are prescribed, all computing zero, with $`t=t_S+t_P\le k/5`$ split between the maps. Their positions, arities and legal names are arbitrary. The number of agreeing backgrounds in $`\mathcal L_k`$ satisfies

```math
F_k^{2k-t} k^{-O(1)}\ \le\ \#\{\text{agreeing backgrounds}\}\ \le F_k^{2k-t}. \qquad (3)
```

The upper bound counts all completions with the two maps zero at zero. The lower bound needs **uniform** constants, even when many more rows of one map have been fixed.

First consider dimension $K$ with the fixed outputs set identically to zero and every other row independently uniform among the $`F_K`$ choices. Put $`A=K-t_S`$, $`B=K-t_P`$, $`u=A/K`$, $`v=B/K`$. We will only need $`3/4\le u,v\le1`$. Set $`p_i=(1-W_{K-i}/W_K)/2`$. Only tails vanishing at the prescribed predecessor positions can be mutual. There are $`{B\choose i}`$ candidates of weight $i$. The successor weight $Y$ on each is binomial with parameters $`A,p_i`$. For fixed successor of weight $Y$ the free predecessor outputs are independent with bias $`p_Y`$. Thus the expected number of tails is

```math
\sum_{i=0}^B \mathbb E_Y\left[{B\choose i}p_Y^i(1-p_Y)^{B-i}\right]. \qquad (4)
```

For $`x=i/B`$ and $`b(x)=(1-(1-x)^3)/2`$, the bias $`p_Y`$ concentrates near $`f(x)=b(u b(vx))`$. In detail $`p_i=b(vx)+O(1/K)`$, $`\mathbb E Y=A p_i\le3i/2`$ and $`p_Y=b(Y/K)+O(1/K)`$. Since $b$ is Lipschitz, the [binomial deviation calculation](mass.md#how-far-the-bias-moves) gives

```math
\Pr[|p_Y-f(x)|\gt C/B+z]\le 2\exp(-c B z^2/(x+z)),\quad z\gt0,
```

with absolute positive constants. To see the required drift, put $`\lambda(x)=(3-3x+x^2)/2`$. Then

```math
f(x)=x g(x),\qquad g(x)=uv\lambda(vx)\lambda(u b(vx)).
```

On $[0,1]$ each slope factor is nonincreasing and at least $1/2$. The first drops by at least $`v(y-x)/2`$ for $`y\ge x`$. Hence $`g(x)-g(y)\ge(y-x)/10`$. Moreover $`g(0)\ge81/64`$ and $`g(1)=f(1)\le1/2`$. [Completion.lean](Completion.lean) verifies these estimates. There is a unique crossing $`g(\alpha)=1`$. It stays uniformly away from zero by uniform continuity of the polynomial $g$ over the compact parameter box and the fixed gap at zero.

It follows that $`|f(x)-x|\ge x|x-\alpha|/10`$ and $`f(x)\ge(1+\alpha/20)x`$ for $`x\le\alpha/2`$. Apply the [three ranges of the diagonal estimate](mass.md#bounded-expectation) with $B$ trials. For positive $i$ up to $`\alpha B/2`$ use deviations $`z=\alpha x/80`$ past a bounded initial range, giving $`O(e^{-\Omega(i)})`$. Until $`3B/4`$ use $`z=\alpha|x-\alpha|/80`$ outside distance $`O(1/B)`$ in $x$, giving $`O(B^{-1/2})\exp(-\Omega(B(x-\alpha)^2))`$ with the usual point bound inside. Above that use $`p_Y\le1/2`$. The total in (4) is uniformly bounded.

Now reserve an absolute constant $h$ of coordinate positions in the original $k$ touching **no** prescribed output. This is possible since $`t\le k/5`$. Choose $h$ using the preceding bound so at least half the bases have at most $h$ stray tails. For $K=k-h$ and large $k$ the required $`u,v\ge3/4`$ hold. On the other positions reindex the free rows of those bases into the $k$ coordinates, avoiding guard inputs. Restore the prescribed zero functions **verbatim**, even if their names refer to guard coordinates. Their outputs are unchanged. Use one [guard](mass.md#removing-all-other-edges) per nonzero mutual tail and arbitrary coordinate tests in unused slots. Only the loop at zero survives. Reading back the free rows recovers the chosen base. We obtain at least

```math
\tfrac12 F_{k-h}^{2(k-h)-t}
=F_k^{2k-t} k^{-O(1)}
```

completions, since $`\log(F_k/F_{k-h})=O(1/k)`$. This establishes (3) without a separate constant-factor loss at every fixed row.

## Applying the bounds

A bad zero-function member with a certificate on $`t\le s`$ rows includes every completion counted in (3) in its error fibre. Distinct completions give different errors. Divide by (1) to prove the first assertion.

For the second choose one core $X$ and one fixed set of $s$ row indices. For $X$ take all valid backgrounds whose records at those indices coincide as a tuple with those of **some** listed member. Put no other prints in $E$. A promised core is available even by taking constant nonzero successor and zero predecessor. Every listed copy at this core is hit. Counting by syntax gives at most $`J F_k^{2k-s}`$ errors, proving the assertion by (1). This works for lists chosen with knowledge of the core. As a barrier to a universal guarantee the list is fixed before the adverse set.

Finally (3) with $t=0$ bounds the number of backgrounds from below. At most $`|E|`$ backgrounds are spoilt across all cores together, by disjointness. Divide and use the budget to obtain the third bound. In the other direction take just one error per listed product. Indeed one may do this on **every** promised core with at most $`J A_n`$ errors, even if the lists vary by core. For $`n\le m/2`$ and polynomial $J$ this fits since $`\log(J A_n)\le 3m\log m+O(m)`$ while $`\log(B_m 2^{-\gamma m-m^\epsilon})=6m\log m+O(m)`$. Thus even error membership independent of the core on products can defeat an entire common list. A bound on how many **core** rows matter would miss this example.
