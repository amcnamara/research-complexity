# One sorted block per potential selector

Here is the part of the [binary panel control](panels.md) that uses whole affine functions on overlapping coordinates. The defining inequalities in this note are for a tractable **relaxation**. Every binary product is retained in its visible coordinate. The relaxation also has fractional points.

Let $`N\ge3`$ be the number of logical data labels. For each of $p$ positions provide one set of counter labels from (38), and one switch vector $`\theta\in[0,1]^N`$. Different positions can have different role assignments. All positions use the **same** data bits $`z_i`$ and products $`Z_{ij}=Z_{ji}`$, with values in $[0,1]$. For each position the counter bits and all their products with the data are also actual ambient readings. The weak bounds in this note are imposed in addition to the physical constraints in the application.

## 1. The identical blocks

Use one block per position and data label $i$. Its inputs are the switches with $i$ listed first, the bit $`z_i`$, its $N-1$ incident data products and its products with all the counter labels of this position. Put these in the same order of **local indices** in every block, using any fixed enumeration of neighbors. No label action is required within a block. Define the following local expressions, with hats denoting the reported values.

```math
 \begin{aligned} \widehat u_i&=\theta_i z_i,& \widehat v_i&=\theta_i z_i+\sum_{j\ne i}\theta_i\theta_j Z_{ij},\\[0pt]
 \widehat w_i&=(1-\theta_i)z_i+\sum_{j\ne i}(1-\theta_i)(1-\theta_j) Z_{ij},& \widehat a_i&=(1-\theta_i)\sum_d 2^d Z_{i,h_d},\\[0pt]
 \widehat b_i&=\theta_i\left(\sum_d4^d Z_{i,h_d} +2\sum_{d\lt f}2^{d+f}Z_{i,g_{df}}\right),& X_{ij}^{*}&=\theta_i(1-\theta_j)Z_{ij}. \end{aligned}                                                       \qquad (51)
```

These formulas specify linear relaxations. For every multiplication by a switch or its complement $b$ on an individual unit-interval entry $x$, use the four ordinary bounds $`\max(0,x+b-1)\le y\le\min(x,b)`$. Use successive operations for two switches. Scale and add **after** gating the individual entries. The operations are exact for integral switches, including on fractional inputs. This is the standard binary-product linearization used in [the earlier switching control](../expanded-probes/switches.md) at `578aa0872bdc7be8192688ebf1387a80a2811c2f`.

Finally require

```math
     ((X_{ij}^{*})_{j\ne i},T_i)\ \in\ \mathrm{conv}\{(\mathbf1_S,|S|^2): S\subseteq[N-1]\}.           \qquad (52)
```

This uses $`O(N\log N)`$ inequalities. Start with the simplex of sorted binary words, carrying their squared counts. Reverse a sorting network, preserving each compared sum and bounding each previous pair between its ordered outputs at two inequalities per comparator. Each reverse step is a convex combination of the two possible placements, and every original word is attainable. See [Kaibel and Pashkovich, Proposition 5 and the following sorting bound](https://arxiv.org/pdf/1011.3597v1#page=8) and [the parent block (31)](../row-cone/control.md) at `2da38e12f8b1fa59c4adc2679d29a33748f60474`. The additional inequalities in (51) cost only $`O(N+\log^2 N)`$ per block.

Let $U$ in [the transport lemma](guards.md) be the projection to the inputs and the **six** reports $`\widehat u_i,\widehat v_i,\widehat w_i,\widehat a_i,\widehat b_i,T_i`$. All masked pairs and sorting variables are internal. In particular the ordinary domain $`K_0`$ needs just six new scalar variables per row and position, with simple bounds $`[0,4N^2]`$. Its affine maps into the identical blocks copy the inputs and the reports. The equations identifying a shared input across every use are free.

## 2. Ordinary constraints

Work at one position. Let $`\widehat u,\widehat v,\widehat w,\widehat a,\widehat b,T`$ be the sums of the respective reports. At integral switches $`\theta=\mathbf1_A`$ on a genuine paired binary word these are respectively $`u,u^2,s^2,hs,uG,us^2`$. Indeed row $i$ has the very same active payload in (52) if $i$ is an active selector, and otherwise has all zero entries.

Let $`E_0`$ be the linearization of $`h^2`$ plus the product penalties in (38), so $`E_B=E_0+s^2-2hs`$. Impose just these three nonnegativities per position in $`K_0`$, with $`C=100N^3`$ as before,

```math
 \begin{aligned} H^{*}&= C(E_0+\widehat w-2\widehat a)+\widehat v-3\widehat u+2+T-\widehat b\ge0,\\[0pt]
 H^{k}&= C(\widehat v-2k\widehat u+k^2)+T-k\widehat w\ge0 \qquad(k=1,2). \end{aligned}                                                        \qquad (53)
```

For binary inputs and integral switches the first is $`C E_B+(u-1)(u-2)+u(s^2-G)`$. At zero error the last term disappears. Otherwise it is at least $`-4N^3`$ and $`C E_B`$ more than covers it. The other payments become $`C(u-k)^2+(u-k)s^2\ge0`$. This works even at empty and full switch sets. Thus **every physical paired word and every simultaneous choice of integral switches** lifts, with no requirement of consistency of the counter bits. Convexity gives every fractional switch choice for each word.

## 3. Exact row payments for any split

At one position choose any target split $A,B$ and any orders $`\pi`$. Define $`d_A(\theta)=\sum_i|\theta_i-\mathbf1_A(i)|`$, affine on the switch cube. The relevant loss will be $`F+K_s d_A(\theta)`$, with $F$ from (39) or (41), and $`K_s=NJ`$, $J=20CN$. All formulas refer to affine readings after linearization.

Let $H$ denote the matching expression from (53) for that position. Write $`D_i`$ for the affine combination of the five **hatted** reports of row $i$ occurring in $H$, excluding $`T_i`$. Write $`D_i^A`$ for that same combination with each switch in (51) replaced by its target bit. This is now an affine function of the row inputs alone. Set $`O_i^\pi=\sum_{j\in B}(2\pi_i(j)-1)Z_{ij}`$ for $`i\in A`$, and zero otherwise. Then identically

```math
 F+K_s d_A(\theta)=H+\sum_i f_i,\qquad f_i=O_i^\pi-T_i+D_i^A-D_i+Jd_A(\theta).                              \qquad (54)
```

In fact replacing all the hatted reports by their target-switch expressions linearizes exactly the count, square and product terms of the loss. Symmetric data pairs are read in both incident rows to supply the coefficient two in a square. Nothing here substitutes a product of fractional gates in an equation of the lift.

**Each $`f_i`$ is nonnegative on its own $U$.** To check this, extend $`\pi_i`$ to all $N-1$ neighbors of a selector, placing $B$ first, and use any order for a nonselector. Its odd costs dotted with $`X_i^*`$ dominate $`T_i`$ by (52). A product gated at $b$ differs from its result at a target bit by at most the mismatch $`|b-b_{\rm target}|`$, from the four bounds. Successive gates therefore give error at most $`d_A`$ on each entry. The odd cost sum differs from $`O_i^\pi`$ by at most $`N^2 d_A`$.

The five report errors are bounded, in order, by $`1,N,N,2N,4N^2`$ times $`d_A`$. In the mixed test the discrepancy of $`D_i`$ is at most $`(5CN+N+3+4N^2)d_A`$. In the bare tests it is at most $`(C(N+4)+2N)d_A`$. Both estimates leave room for the odd cost error under $`Jd_A`$. This proves the claim and shows why no product with a switch needs its own exceptional slot.

In (54) the ordinary payment $H$ depends only on the position and on which of the three tests is used. In particular it does **not** depend on the selector set or any of the orders. Inactive positions require no payments from their blocks. Hence the same exceptional support is available across **every split** for a given position and test. See `mask` and `blockPayment` in [Shared.lean](Shared.lean). [Exact tests](blocks.py) exercise two successive fractional gates and (54) including incorrect counters and inactive slots.

The number of repeated blocks is $pN$, the block lift size is $`O(N\log N)`$ and the additional ordinary constraints cost $O(pN)$.
