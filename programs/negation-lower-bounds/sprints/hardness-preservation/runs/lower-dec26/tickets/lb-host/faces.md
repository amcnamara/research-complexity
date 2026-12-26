# Cost of preventing every restriction to a whole child

**Scope.** Keep the [family, gate charges and padding](family.md) fixed. Write $`T=T_{j-1}`$ and let $R$ be the independent monotone root input. A restriction under study fixes *all* bits except one entire, unchanged $T$ branch. It must leave exactly $T$ on that branch and make the input $g$ of the first NOT constant. Call such a restriction successful. The circuit may choose any monotone $g$ before this choice of restriction.

We compute the minimum number of child coordinates that a signal must read to defeat **every** such restriction, and estimate its monotone circuit size. For a projection root at the K3 parameters, polylogarithmically many gates suffice. For HC, even the signal alone has superpolynomial cost. The [OR or AND argument](family.md#why-the-original-depth-survives-any-independent-root) survives either way because it allows a gate to repair the answer. This result prices the signal only. It supplies no bound on completing it to a small circuit for the target.

## An exact condition on the two sets of coordinates

Write $`e_a`$ for a whole block filled with bit $a$. A set $A$ **certifies** $a$ for $T$ if fixing just the coordinates in $A$ to $a$ forces $`T=a`$. The two certificates may use the same coordinates. We require $`T(e_a)=a`$. Write $M$ for zero-NOT size.

**Claim.** Suppose a monotone signal may read any root bits, only $A$ in the first child and only $B$ in the second. A signal preventing every successful restriction exists if and only if **each** of $`A,B`$ certifies **each** bit attained by $R$. Moreover every such signal obeys

```math
g(e_1,e_0,z)=g(e_0,e_1,z)=R(z).
```

Padding can be fixed to zero in the necessity argument. The construction ignores it. Allowing arbitrary fixed values of the other child is essential.

**Proof.** If the fixed child is $x$, the surviving child gives exactly the desired output when $`T(x)\ne R(z)`$. For a monotone signal, being nonconstant there is equivalent to taking values zero and one at the two endpoints. Thus the condition on all faces is

```math
T(x)\ne R(z)\quad\Longrightarrow\quad
g(e_a,x,z)=g(x,e_a,z)=a\quad (a=0,1).
```

Taking $`x=e_{1-R(z)}`$ gives the corner identity. This also explains the first step of [Kardeş, Lemmas 2.1 and 3.1](https://arxiv.org/pdf/2612.00464v1#page=4). If $`g(e_1,e_0,z)=1`$ but $`R(z)=0`$, fix $`X=e_1`$ and keep $Y$. If $`g(e_1,e_0,z)=0`$ but $`R(z)=1`$, fix $`Y=e_0`$ and keep $X$. In each case the bit fixed on every outgoing NOT wire is the complement of the displayed value. With an easy $R$, simply taking $`g=R`$ avoids the corner mismatch, yet fixing $z$ still makes $g$ constant. This is why testing only the corner is insufficient.

Set $`r=R(z)`$. If $x$ agrees with $`e_r`$ on $A$ but $`T(x)=1-r`$, then

```math
1-r=g(x,e_{1-r},z)=g(e_r,e_{1-r},z)=r.
```

The middle equality uses the support limit. Interchanging children proves the condition on $B$.

Conversely let $`P_A`$ be AND on $A$, $`D_A`$ be OR on $A$, with analogous functions on $B$. Use

```math
g(x,y,z)=
(P_A(x)\lor P_B(y))\land
\bigl(R(z)\lor(D_A(x)\land D_B(y))\bigr).
```

Both masks are nonempty. For $`r=1`$ the fixed child rejects, so its AND vanishes and the surviving AND varies. For $`r=0`$ the fixed child accepts, so its OR is one. The surviving all-zero input makes the second factor zero, and the all-one input makes both factors one. Both orders work simultaneously. This proves the claim.

## Recursion and the minimum support

Let $`c_a(f)`$ be the least size of a set certifying $a$, and $`u(f)`$ the least size of **one set** certifying both endpoints, under the two different assignments. These are minima at the constant inputs. Write $`c_a=c_a(h)`$ and $`u=u(h)`$. Always $`\max(c_0,c_1)\le u\le c_0+c_1`$. At depth $`j-1`$,

```math
c_a(T)=j c_a,\qquad u(T)=ju.
```

Indeed, a mask certifies a bit at majority precisely when at least two child masks certify it. If two children can still take the opposite bit, their disjoint variables allow doing so simultaneously. To achieve the claimed minima, recurse down the left child and take the same optimal seed mask at every auxiliary test and the last leaf. Leave the right children empty.

For the lower bound assign nonnegative weights $`v,w`$ to forcing zero and forcing one. Charge each mask the sum of the weights of the bits it certifies. At the seed the charge is at most the mask size for each of the weight pairs

```math
(c_0,0),\qquad(0,c_1),\qquad(c_0,u-c_0).
```

The last works because $`u-c_0\le c_1`$. Inductively the two recursive children at a node of depth $`i\ge1`$ pay at least $i$ times their charges and the auxiliary seed pays its charge. Each bit forced at the node contributes at least the sum of the two smallest multipliers among $`i,i,1`$, namely $`i+1`$. Add the two contributions. This proves all three formulas and yields exact total child support $2ju$ for a nonconstant root or $`2jc_r`$ for $`R\equiv r`$.

## Cost in actual gates

Let $`B(T,R)`$ be the minimum monotone size of a signal preventing all successes. For a nonconstant root,

```math
M(R)+2ju\ \le\ B(T,R)\ \le\ M(R)+2j(c_0+c_1).
```

For the upper bound, use a minimum one-certificate for each AND in the construction and a minimum zero-certificate for each OR, allowing different sets within the same child. The same proof applies. These four reductions cost $`2j(c_0+c_1)-4`$ gates. Combine them and $R$ with four more binary gates.

For the lower bound, trim gates outside the output cone. Fix the children to the opposite corners. At least one binary gate disappears per distinct child input used, *even with sharing*. Here are details. Mark the used child inputs and every gate with only marked parents. With the children fixed, all marked wires are constant. Let $p$ count the marked inputs, $s$ the marked gates and $t$ the unmarked gates directly reading a marked wire. The output is unmarked since the corner gives nonconstant $R$. Each of the $`p+s`$ marked wires therefore has an outgoing edge in the cone. At most $`2s+t`$ such edges are possible, since an unmarked binary gate has at most one marked parent. Thus $`p\le s+t`$. Delete the $s$ constant gates and bypass or constant-fold the $t$ gates. The remaining circuit computes $R$. The support theorem gives $`p\ge2ju`$, proving the bound.

For $`R\equiv r`$, the **exact** cost is $`2jc_r-1`$. A connected binary output cone on at least $`2jc_r`$ inputs needs at least that many gates minus one. For $`r=0`$ AND the two ORs of minimum zero-certificates. For $`r=1`$ OR the two ANDs of minimum one-certificates. Each works on all required faces.

The signal can occur as a first NOT input on a circuit actually computing $`F_R`$. For example, compute $g$ first, set $`v=\neg g`$, and return $`\mathrm{Maj}_3(F_R,g,v)`$ with any realization of $`F_R`$. This adds at most $`B(T,R)+5`$ gates, including one NOT, using a four-binary-gate majority. For a variable root the explicit certificate construction above may instead use its displayed upper cost. This example is deliberately redundant. A redesign can discard the extra gates. The obstruction is to an argument quantifying over **every first signal** and insisting on constancy on an unchanged child. It gives no lower bound on the number of NOTs in a minimum circuit.

## Why the two bounds nearly coincide for Harnik–Raz

For the [fixed seed](family.md#the-fixed-output) as $m$ grows,

```math
c_1=\lceil k/2\rceil,\qquad
c_0\gt cm/(32k)=\Omega(m/\log m).
```

A positive certificate must contain the entire image of an eligible polynomial. The bound is met by $`P(i)=(2i-k-1)^2`$ over the odd prime field. Two arguments among the first $k$ collide exactly when equal or summing to $`k+1`$. The degree is allowed eventually.

For the zero side, it suffices to show that every set of at most $`cm/(32k)`$ field elements misses some eligible image. Choose a polynomial of degree below $c$ uniformly. Its $k$ evaluations are $c$-wise independent and uniform by interpolation. Write $p$ for the fraction of field elements in the proposed hitting set. Let $d$ be the largest even integer at most $c$. Inclusion-exclusion through the odd order $`d-1`$ gives

```math
\Pr[\text{no hit}]\ \ge\space
\sum_{i=0}^{d-1}(-1)^i\binom ki p^i
\ \ge\ (1-p)^k-\binom kd p^d
\ \ge\ \exp(-c/16)-(e/16)^d .
```

The second inequality applies the even truncation to independent trials. The last uses $`p\le1/2`$, $`kp\le c/32`$ and $`d\ge c/2`$. Here $e$ is Euler's number.

If the image has fewer than $`k/2`$ elements, pairing equal evaluations within each fiber gives more than $`k/4`$ disjoint pairs since each fiber leaves at most one unpaired index. Put $`t=\lfloor c/2\rfloor`$, eventually at most $`k/4`$. Any specified $t$ disjoint pairs have equal values within pairs with probability $`m^{-t}`$. A union bound gives

```math
\Pr[\text{image too small}]
\le \frac{k^{2t}}{2^t t!m^t}
\le \left(\frac{e k^2}{2tm}\right)^t
=\exp(-\Omega(c\log c)).
```

This is eventually smaller than the no-hit lower bound since $`k^2/m=O(1)`$ and $c$ grows. Hence an eligible image avoiding the set exists. This proves the certificate estimate, independent of the seed's monotone circuit lower bound.

Combining the estimates, for every nonconstant $R$ the signal cost beyond the root cost is

```math
B(T,R)-M(R)=2jc_0\bigl(1+O(\log m/\sqrt m)\bigr).
```

In particular the projection root admits a signal of size $`O(jm)`$, polylogarithmic in $n$. For HC the corner forces at least $`M(H_w)`$, already superpolynomial by the [root bound](family.md#the-contribution-of-the-root) even at zero NOTs. This sharp distinction belongs to the constancy method. Eliminating a NOT with a positive correction recovers depth $j$ for both targets.

## Checks and scope

Run from the repository root with the repository's Lean 4.19.0 toolchain.

```sh
ticket=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host
python3 "$ticket/check.py"
(cd lean && lean --trust=0 "../$`ticket/Faces.lean" && lean --trust=0 "../`$ticket/Weights.lean")
```

* [Faces.lean](Faces.lean) proves the corner implication and the joint equivalence for the endpoint equations, including construction, monotonicity and both support limits. `Host.corner` reports `propext`. `Host.exists_iff` reports `propext`, `Classical.choice` and `Quot.sound`.
* [Weights.lean](Weights.lean) checks lower and upper bounds for the disjoint majority recurrence given the seed profiles, including the exact minimum for simultaneous certification. `Host.lower` and `Host.joint` report `propext` and `Quot.sound`. `Host.upper` has no axioms. Both files passed with trust zero. Identifying the recurrence with masks on the actual inputs, charging gates, proving the polynomial image estimates and the family comparisons are hand arguments.
* [check.py](check.py) enumerates all 7,581 increasing signals on five bits. It finds the faces directly from output truth tables for each nonconstant monotone two-bit child and each one-bit monotone root, including constants. All 192 pairs of support limits across these cases agreed with the certificate condition. It checked 65,808 masks directly at branch depths zero through two and five exact nested-power length examples with both vertex parities. These finite scores illustrate arithmetic only.

**Prior comparison.** Kardeş v1 gives the corner argument and Cruz gives the disjoint OR repair. Neither step is claimed here as new. The question tested here is the price of evading *all* unchanged-child restrictions, including interior fixed inputs, with one signal. The [opening comparison](../../reports/2026-12-26-095217-startup.md) at `c38d91549e678574373b0ba6d9a93d47dd9224eb` also identified the stronger external HC bound. The [native panel calculation](../lb-native/panels.md) at `93befbf9a8b9a266f076c9021e3482284191a891` provides a separate transfer with explicit constants under its seed premise. The root restriction needs no additional panels. The [supervisor's prefix argument](../../reports/prefix.md) concerns a different quantifier over joint replacements. Priority and independent review of the certificate and cost arguments remain open.
