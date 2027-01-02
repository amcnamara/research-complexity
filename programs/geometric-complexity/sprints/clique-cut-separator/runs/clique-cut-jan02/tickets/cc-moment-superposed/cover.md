# Restricting where a slot needs a support floor

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · candidate general coverage test.** The [paired lift](paired.md) at `0a084f708113aa8f371eb5cfcfaa7ab7f0241dab` recognizes each support exactly. Here a proposed component can leave an entire union of observed neighborhoods unspecified. A different component can leave a different union unspecified. We pay for the choices and use one common sum of the pair arrays. This will handle unknown background laws at arbitrary relative weights.

## A reduction that works on the total array

Use the [signed convention](../../../../MODEL.md#the-registered-test) with mask size $R$, $`k=3R`$, field width $w$ and nonnegative entries after the sign test. Write $`m,h,z`$ for unnormalized mass, singleton and pair values, including $`z_{ii}=h_i`$. Abbreviate $`H(X)=\sum_{x\in X}h_x`$ and $`Z(X)=\sum_{x\lt y\in X}z_{xy}`$. For a word identified with its selected set $S$ the loss is $`m-H(S)+Z(S)`$.

Fix a positive integer $A$. For every label $v$ generate

```math
 D_v=\{x:h_v,h_x\gt0,\quad A z_{vx}\ge\max(h_v,h_x)\},
             \qquad T=A(2A+1).
```

Require $`Z(X)\ge H(X)`$ on every $T$-subset of every $`D_v`$. This is a test of the **total** input, including all residuals.

Every genuine law passes. On the sublaw of masks containing $v$ let $J$ be the number of hits in $X$. Its mass is $`h_v`$, its first moment is $`Y=\sum_{x\in X}z_{vx}`$ and its second factorial moment is at most $`2Z(X)`$. By Cauchy,

```math
      Y^2\le h_v(Y+2Z(X)),\qquad
      Y\ge(2A+1)h_v,\qquad H(X)\le A Y .
```

Taking $`h_v\gt0`$ yields $`Z(X)\ge AY\ge H(X)`$. No conditional pairs are read by this test.

On any array passing the tests, if $`X\subseteq S`$ has this payment then removing $X$ cannot increase the loss. Indeed

```math
    F_m(S)=F_m(S\setminus X)+Z(X)-H(X)+z(X,S\setminus X),               \qquad (1)
```

where $`F_m`$ denotes the unnormalized loss and the last term counts only cross pairs. Thus **every** negative word has a negative continuation containing fewer than $T$ labels from each $`D_v`$. The deletions stop since size decreases. No continuation tree needs to be generated. We prove all signs by implications of inequalities imposed simultaneously.

## A lift with exceptions and intervals

Choose positive integers $`d_0,q,t`$. Each proposal specifies an exception set $E$ that is a union of at most $`d_0`$ of the $`D_v`$, and at most $q$ disjoint sets $`U_j`$ outside $E$. Allow empty sets and no exceptions. Give the slot a mass, singletons and pairs with the same nonnegativity, mass, row equations and upper bounds as in [the paired construction](paired.md#one-lift-for-the-whole-table). Use a common sum equality on every pair. In place of a positive singleton floor require these tests on the slot's own entries.

1. Singletons vanish outside $`E\cup\bigcup_j U_j`$. They are unrestricted within it except for their ordinary bounds.
2. On every $t$-subset $X$ of a single $`U_j`$ require $`Z(X)\ge H(X)`$ using only this slot.
3. Require nonnegative slot loss on all words of size at most
   $`L=d_0(T-1)+q(t-1)`$.

To prove soundness take a globally reduced word as above. It uses at most $`d_0(T-1)`$ labels of this slot's exception set. Within the slot remove inactive labels, then remove $t$-subsets of the $`U_j`$ by (1) until the size is at most $L$. All removals are nonincreasing for this slot. The third test now proves its nonnegativity at the **same original reduced word**. Only this conclusion is summed across slots. The internal deletions need not match. This order is essential because a slot payment need not hold on the whole array.

This construction preserves zero and arbitrary cancellations. A negative coordinate fails outright, and a strict cut violation forces failure either of a total test or of the joint lift. All comparisons include exact equality, and every feasible decomposition is sound even at fractional slot weights. The other modes, common winner and free region have the same treatment as [in the grid model](../../../../MODEL.md#the-registered-test).

**Sufficient coverage condition on arbitrary genuine arrays.** Suppose one realizing law can be split as a sum of nonnegative sublaws. Each must have a proposed slot with its positive singletons contained in the proposed union. For every $t$-subset $X$ of one of its proposed $`U_j`$, let $`M_X`$ be the mass of any part of the sublaw that includes every mask touching $X$. It suffices that $`H(X)\ge3M_X`$. Indeed $`H(X)^2\le M_X(H(X)+2Z(X))`$ by the same count argument. This gives the required payment, including the zero case by nonnegativity. Each sublaw automatically satisfies the small tests. Multiple assignments to the same slot can be added by linearity of the actual tests. This sufficient condition concerns a witness only. The lift makes no request for higher moments or for the description of the split.

In particular, in a genuine slot any set of labels with normalized singleton floor $`1/b`$ works as one $`U_j`$ for $`t\ge3b`$. No lower bound is imposed on the probabilities in $E$, and their number can be large.

## Generating the tests

Suppose $P$ proposals including all the exception choices are generated by a Boolean circuit of size $`B_0`$ on the actual fields. Use the cube, AND inequalities, NOT equations and wire bounds. Membership of a subset in one set is a Boolean conjunction. For a test controlled by a membership bit $u$ write

```math
     Z(X)-H(X)\ge -k M(1-u),\qquad M=\binom k2 2^w .
```

For total tests include $`h_i\le m`$ and $`z_{ij}\le m`$, valid on genuine inputs and on every sum of permissible slots. The displayed cap is harmless in total tests and slot tests. Enforce the singleton zeros with $`s_i\le M u_i`$ for the union bit. All products in the inequalities are by known constants. With $`\mathcal B(k,j)=\sum_{i=0}^{\min(k,j)}\binom ki`$, a generous total bound is

```math
 O\left(N+B_0+k^2(w+\log(kA+2))^2+k^2\mathcal B(k,T)
    +P\left(k^2+qk\mathcal B(k,t)+\mathcal B(k,L)\right)\right).         \qquad (2)
```

The extra factor $k$ per membership conjunction allows an ordinary scan. The coefficient bound is $`O(w+\log(kA+2))`$ bits. Subsets larger than the ground set require no tests of that exact size. Enumerating subsets and writing even dense rows takes polynomial time in (2), the field width and the circuit generation cost. With constant parameters and polynomial proposals this is polynomial, and with polylogarithmic parameters and quasipolynomial proposals it is quasipolynomial.

## Verification

[Cover.lean](Cover.lean) checks the finite second-moment inequality including zero mass, the payment calculation, the size bound for a low-intersection family used in the application, the deletion implication and a signed threshold comparison. Use [the same invocation](paired.md#checks-and-comparison) with `Cover.lean`. The five axiom reports use only `propext`, `Classical.choice` and `Quot.sound` or subsets. The reduction of all words, lift accounting and general coverage argument are hand proofs.

The [registered covariance test](../../../../MODEL.md#the-registered-test) bounds the singleton mass of a possible violation. Here the pair readings also give many different bounds on **counts** of selected labels even inside a region of small singleton mass. The [support test](../cc-rational/support.md#a-local-certificate-from-small-cuts) at `fad60265b5a497a5d36efbf3e7bdbb9b8c4219bd` gives the small-cut comparison for positive singletons in one component. The present lift permits unrestricted exceptions after the total reduction. These basic moment estimates are elementary. No priority or independent verdict is claimed.
