# Joint addresses, common supports and a singular limit

**BUILD · obstruction without any angle or magnitude hypotheses.** The [pair estimate](pairs.md) can overcharge repeated addresses. Here is a stronger option. Allow all the directions, multipliers and cancellations in the assignment, including a fixed output basis and common parity tags.

For $`j=u`$, $`n=O(u)`$ slots and $u$ symbols per slot, partition the slots into groups. Let $`\sigma_g`$ be the entire tuple of group $g$'s addresses on uniform words. Suppose each group has $`O(\sqrt u)`$ slots and any two different groups obey, for all their joint letters,

```math
 \Pr[\sigma_g=a,\sigma_h=b]
 \le R\Pr[\sigma_g=a]\Pr[\sigma_h=b],\qquad
 R=O(\sqrt u\log u).                                                \qquad (1)
```

Then full exact sign recovery forces $`m=O(\sqrt u\log u)`$. The same holds on any word law of entropy deficit $`O(\sqrt u\log u)`$, evaluating (1) under that law. There need be no independence inside a group. The group size hypothesis can be replaced by the bound $`O(\sqrt u\log u)`$ on the slot-weighted mean entropy of the group tuples. An entire set of slots using one common partition can form one group, regardless of its size. Even zero patterns need not be recorded in the addresses.

## A bound for any regrouping

Use a word law $p$ with relative entropy $H$ from uniform. Write $`H(p\mid S)`$ for the relative entropy from the same uniform law after restricting to an event $S$. Work in tagged coordinates. Represent the slot response span or a space containing the targets by a sum of spaces of vector functions of dimensions $`d_i`$ supported on events $`S_i`$ of positive mass $`p_i`$, and at most $e$ additional vector functions. One may split functions by support, merge cells or enlarge spaces. Charge the resulting dimensions. Put

```math
 s=\sum_i d_i p_i,\qquad
 B=\sum_i d_i p_i(H(p\mid S_i)+1),\qquad
 C=\sum_i d_i c_i ,
```

where $`c_i\ge0`$ and $`p(S_i\cap S_l)\le c_i p_l+c_l p_i`$ for $`i\ne l`$. Here $s$ measures the chosen regrouping. The number of distinct readings remains a separate resource. Then

```math
                    mj/2\le 8B+4jH+4e+64(s/j)C .                  \qquad (2)
```

Apply this with one event per group letter in (1). On that event the response functions of group $g$ span at most $`k_g`$ dimensions where $`k_g`$ is the number of slots in the group, since the letter fixes every slot address in the group. Their restrictions extended by zero suffice. Thus $`s\le n`$. We can take $`c_i=Rp_i/2`$, giving $`C\le Rn/2`$. With $`\mathcal H`$ denoting ordinary entropy of a discrete law,

```math
 B\le n(H+1)+\sum_g k_g\mathcal H(\sigma_g)
 \le n(H+1+\max_g k_g\log u).
```

This proves the opening result with $`e=0`$. It permits superpolynomially many joint letters because the estimate charges their mean log probability. This grouping is only a way of proving a necessary inequality for the original slots.

## 1. A regularized common weight

Suppose $`s\gt0`$ and set $`K=2s/j`$. On a zero space the formula follows immediately from the arbitrary-space energy bound below. For each space let $`B_i(x)`$ have basis functions as columns, taking values in $`\mathbb R^j`$. For $`\varepsilon\gt0`$ minimize over positive definite weights $`W(x)\preceq I`$ on the support of $p$

```math
 \sum_i p_i \log\det(M_i+\varepsilon I)
     +K\mathbb E_p[\mathrm{tr}(W-I)-\log\det W],
 \qquad M_i=\mathbb E_p B_i^\top W B_i .
```

The first sum has a finite lower bound for each positive $`\varepsilon`$. The second term diverges as any weight approaches singularity. Compactness away from that boundary gives a minimum. Define $`A_i=W^{1/2}B_i(M_i+\varepsilon I)^{-1/2}`$. Differentiating at each word gives

```math
 \sum_i p_i A_i(x) A_i(x)^\top=K(I-W(x)),\qquad
 A_i^* A_i=(M_i+\varepsilon I)^{-1/2}M_i(M_i+\varepsilon I)^{-1/2}
 \preceq I .                                                       \qquad (3)
```

Here $`A_i^* A_i`$ uses the inner product under $p$. For the first identity the derivative before multiplying on both sides by $`W^{1/2}`$ is $`\sum_i p_i B_i(M_i+\varepsilon I)^{-1}B_i^\top+K(I-W^{-1})`$, after dividing by the word probability. It is negative semidefinite by negative rank-one variations. Its compression to the top boundary eigenspace of $W$ for eigenvalue one is positive semidefinite, so it annihilates that space. Both signs of variations are feasible on the complement, giving zero there too. Taking expectation and traces in (3) gives $`\mathbb E_p\mathrm{tr} W\ge j-s/K=j/2`$.

## 2. Pass to the surviving ranges

Take a convergent subsequence of the weights as $`\varepsilon\downarrow0`$, writing the limiting positive semidefinite weights as $`W_0`$. There are only finitely many words and spaces at fixed size. The limiting matrices $`F_i=W_0^{1/2} B_i`$ have Gram matrices $`M_i^0`$. Restrict the coefficient space to an orthonormal basis $`U_i`$ of the positive eigenspace of $`M_i^0`$ and form

```math
             Q_i=F_i U_i (U_i^\top M_i^0 U_i)^{-1/2}.
```

Omit zero ranges. These are orthonormal columns spanning exactly the **limiting** weighted spaces. They satisfy

```math
             \sum_i p_i Q_i(x)Q_i(x)^\top\preceq K I                \qquad (4)
```

at every retained word. In fact, for any positive definite $N$,

```math
        U_i(U_i^\top N U_i)^{-1}U_i^\top\preceq N^{-1},
```

since conjugation by $`N^{1/2}`$ on the left gives an orthogonal projection. Apply this with $`N=M_i+\varepsilon I`$ to compress each summand of (3) **before** taking the limit. The compressed inverses converge since their limits are positive definite. This proves (4). No claim of continuity of rank or of the inverse at a singular matrix is required.

Multiply the original inclusion by $`W_0^{1/2}`$ pointwise. The resulting target lies in the sum of the ranges of the $`Q_i`$ and the weighted extra space, since each original function has a fixed expression before this multiplication. Allowing rank loss here avoids all lower bounds on cell masses and on nonzero coefficients.

## 3. Overlap and energy

Concatenate the $`Q_i`$ into $Q$. For $`i\ne l`$ set $`z_{il}=\mathbb E_p\|Q_i(x)^\top Q_l(x)\|_{\mathrm F}^2`$ with zero diagonal. Then $`\sum_l p_l z_{il}\le K d_i`$ by (4) and orthonormality. Cauchy–Schwarz entrywise on the intersections gives

```math
 \|Q^* Q-I\|_{\mathrm F}^2
 \le \sum_{i,l} p(S_i\cap S_l)z_{il}
 \le 2K\sum_i d_i c_i=2KC .                                        \qquad (5)
```

Within each space the diagonal block is identity. Apply [the target estimates](pairs.md#3-actual-intersections-and-the-target) with the contraction $`W_0^{1/2}`$. The weighted target $T$ has squared norm at least $`mj/2`$, and $`2\|Q^*T\|_{\mathrm F}^2\le 8B`$ by support of the individual columns. On any $r$ dimensions the energy is at most $`4r+4jH`$. At most $`8KC`$ eigenvalues of $`Q^*Q`$ are below one half by (5). Charge the other left singular directions by $`2QQ^*`$ and add at most $`8KC+e`$ orthogonal dimensions. This proves (2).

## Limits

Identical nominal addresses cost their entropy once per slot through $B$ and have zero cross charge when placed in a single group. Separate groups with disjoint input coordinates have $R=1$ on independent signs. The hypothesis also allows dependent joint addresses whenever their likelihood ratios satisfy (1). Very low probability coincidences can make those ratios large. Equation (2) permits charging such events separately. It does not prove that every possible family of symbols admits an inexpensive regrouping.
