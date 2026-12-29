# An obstruction with arbitrary fixed linear feedback

**WIDTH · sharing · conditional on the [Euclidean prices preprint](exchange.md#external-premise).** The answer for linear witnesses is **no** under that premise. Even allowing all fixed linear operations for free, the number of adjustable blocks times their width must satisfy

```math
 \boxed{\ t q\log_2(q+1)=\Omega(k\sqrt{\log_2 k})\ } .
 \qquad (1)
```

In particular, for $`q=O(\log k)`$ this requires $`t=\Omega(k/(\sqrt{\log k}\log\log k))`$, exceeding $`O(k/\log k)`$. This is a statement about the linear model. It does not rule out nonlinear libraries or give a lower bound against arbitrary separators.

## Model and elementary bounds

For each size $`k\ge2`$ use one fixed binary subspace $H$ of tuples $`(x,y,w_1,\ldots,w_t)`$ with $`x,y\in\mathbb F_2^k`$ and $`w_j\in\mathbb F_2^q`$. Write $y$ for the output called $z$ in the assignment. For **every** permutation $g$ of the $k$ coordinates allow arbitrary subspaces $`W_j(g)`$ of the word spaces, depending jointly on the entire permutation. Require for all $`x,y`$ that

```math
 y=P_g x\quad\Longleftrightarrow\quad
 \exists w:\ (x,y,w)\in H,\qquad \forall j,\ w_j\in W_j(g).
 \qquad (2)
```

Only the choice of spaces is common across the inputs at $g$. Witnesses can be chosen separately and need not be unique or given by a prescribed procedure. Extra fixed linear constraints and hidden coordinates are covered by projecting their joint solution space to the displayed coordinates. There is no causal order or support bound on the fixed relation.

Two useful checks on the scales are

```math
 tq\ge2k-2,\qquad t q^2\ge\log_2(k!).
 \qquad (3)
```

The projection of $H$ onto the two data words contains both the identity graph and the graph of a $k$-cycle. Their intersection has dimension one, so $`\dim H\ge2k-1`$. The part with all $`w_j=0`$ lies in both graphs since all the $`W_j(g)`$ contain zero, giving $`\dim H\le tq+1`$. For the second inequality each subspace is the kernel of a $q$ by $q$ matrix over the binary field. Equal settings of all such matrices would give identical graphs. This proves (3). At logarithmic width these counts alone permit the proposed order.

## A small system with the same parameters at every copy

Set $`r=2k+tq`$ and $`m=tq^2`$. Choose a fixed basis for $H$ and use the coefficients as unknowns. Require the prescribed input $x$ and the membership equations on the $`w_j`$. The coefficient matrix has at most $r$ rows and columns and is affine in the $m$ entries of the membership matrices. Its right hand side is $`(x,0)`$ and a fixed linear readout gives $y$. For each permutation fix one successful setting of all parameters. By (2) the system is consistent for every input and all solutions give the same output.

For each setting choose any square nonsingular minor of order equal to the rank $l$ of the coefficient matrix. Fix the selected row and column sets for the moment. The selected columns span the image. Setting the remaining coefficients to zero and solving on the selected rows solves the full system because the projection onto these rows is injective on that image. Hence on this group of settings

```math
 P_g=R(I_l-C)^{-1} E ,
 \qquad (4)
```

where $`I_l-C`$ is the chosen minor, $E$ inserts the input into the chosen equations and $R$ is the fixed output readout on the chosen coordinates. The dependence of $C$ on the parameters is affine. There are at most $`2^{2r}`$ choices of row and column sets. We will include their cost once for a product of entries, even if different permutations use different sets.

## A triangular matrix and a polynomial matrix

This is the [two-shift construction](https://github.com/amcnamara/research-complexity/blob/23493536070715d0beb0037c4f36c840e972812e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-permutation-library/feedback.md#many-copies-with-one-correction) based on [Wang and Wu, Lemma 3.2, Section 3.3](https://hexagonmath.org/pdf/2612.02768v1#page=12). The identities are given here to specify the error and the simultaneous dependence on the parameters.

Write $`L=\log_2 k`$. We may assume $`tq\le k\sqrt L`$ since otherwise (1) follows immediately. Set

```math
 b=2^{1024}\lceil r/k\rceil,\qquad n=bk .
```

In particular $`2^{1024}r\le n\le 2^{1025}r`$, and for all sufficiently large $k$ we have $`\log_2 n\le 2L`$. The large numerical factor is fixed, independent of the system and $k$.

On $b$ time coordinates let $J$ be the identity plus the lower shift. The vectors $`e_1,Je_1,\ldots,J^{b-1}e_1`$ are a basis, since the last nonzero coordinate in the $i$-th listed vector is $i$ and equals one. Replace the last column of $J$ **in this basis** by zero to get $`J_0`$. Thus $`J_0^b=0`$ and $`\mathop{\mathrm{rank}}(J-J_0)=1`$. For $`S=J,J_0`$ put

```math
 V_S=(I-S\otimes C)^{-1}(S\otimes E),\qquad
 D_S=(I_b\otimes R)V_S .
```

For $J$, the system in the original time coordinates is block lower triangular with invertible diagonal $`I_l-C`$. Therefore $`T_g=D_J`$ is block lower triangular with all diagonal blocks equal to $`P_g`$. For $`J_0`$, the inverse exists by nilpotence and

```math
 V_{J_0}=\sum_{i=0}^{b-1} J_0^{i+1}\otimes C^i E .
```

In particular $`N_g=D_{J_0}`$ has entries of degree at most $b$ in the same $m$ parameters for the entire group. Subtracting the two defining equations gives

```math
 (I-J\otimes C)(V_J-V_{J_0})
 =((J-J_0)\otimes I_l)\big((I_b\otimes C)V_{J_0}+I_b\otimes E\big).
```

The right side has rank at most $l$. Hence $`F_g=T_g-N_g`$ has rank at most $`l\le r`$ with **no** restriction on how its spaces vary with the setting. The two shifted matrices are just a proof device. The widths of physical witness blocks have not changed.

## Comparing the two dimensions

Let $M$ count the dimension of the space spanned by the products of at most $k$ entries of $`N_g`$ as scalar functions of $g$, including the empty product. On one group each such function is a polynomial of degree at most $`bk=n`$ in $m$ variables, evaluated at the chosen settings. Extending monomial functions by zero off their group and summing the bounds over groups gives

```math
 \log_2 M
 \le 2r+\log_2\binom{m+n}{n}
 \le 2r+n\log_2(e(1+m/n))
 \le O(r\log_2(q+1)).
 \qquad (5)
```

This uses $`m/n\le q`$, $`n=O(r)`$ and $`q\ge1`$. The bound counts no parameters for the $`F_g`$. Applying [the exchange estimate](exchange.md#statement-for-a-family-of-matrices) to **all** $`k!`$ permutations at once gives $`\log_2 M\ge k\sqrt L/12`$. By (3), $`r=O(tq)`$, proving (1).

The argument also works over any common field for the first bound of (3), the reduction and (1). The second count in (3) is specific to binary words as written. More generally, the calculation from (4) onwards only needs an affine family of square systems of order at most $r$, with at most $m$ parameters and at most $`2^{O(r)}`$ choices of fixed input and output maps and affine families. For $`k\le r\le k\sqrt L`$ it gives $`r\log_2(2+m/r)=\Omega(k\sqrt L)`$.
