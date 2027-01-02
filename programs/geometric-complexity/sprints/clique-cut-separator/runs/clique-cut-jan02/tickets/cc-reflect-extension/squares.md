# A common quadratic list at the largest decrease

**REFLECT · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** On the odd versus even binary cube, common real left readings of degree two suffice for **every** admissible decrease in the Hamming table, including the endpoint. On the [paired switch lists](../cc-reflect-features/twins.md) with any *one* prescribed literal printing, degree two in the completed segments suffices together with local gate readings. The left readings can be negative at the columns. This is precisely the freedom that a nonnegative extension test omits.

## What must fail simultaneously

Use the [signed criterion at the assigned revision](https://github.com/amcnamara/research-complexity/blob/3b39d10be21ed8f3940d6f9fa442eee835282831/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-adversary-canonical/criterion.md#exact-criterion). Write $`X,Y`$ for whichever two lists are being tested, and $H$ for physical Hamming distance. For any exact payment

```math
 H(x,y)-a=\sum_{j=1}^s f_j(x)c_j(y),\qquad
 a\gt0,\quad f_j|_X\ge0,\quad c_j|_Y\ge0,                    \qquad (1)
```

take *one* list of all its left factors. For signed weights on actual rows with sum one put $`v=\sum_x\lambda_x x`$. If $v$ lies in the cube and every $`\sum_x\lambda_x f_j(x)\ge0`$, then for each fixed $`y\in Y`$,

```math
 H(v,y)-a=\sum_j c_j(y)\sum_x\lambda_x f_j(x)\ge0 .
```

Here $`H(v,y)`$ is affine in $v$ because $y$ is binary. Hence no failure in (32) is possible, even on all rows with no norm restriction. No values assigned to $`f_j`$ at the columns are needed for the implication. Changing the finite list of factors with the column would lose it.

## Opposite parity

Take $X$ all odd words and $Y$ all even words on $`m\ge1`$ bits. Choose $t$ the next power of two at least $m$. Take $m$ distinct columns of the $t$ by $t$ Walsh sign matrix, with rows denoted by $b$. The entries are signs of binary dot products on the index bits. Each pair of distinct columns cancels upon flipping a bit where their indices differ. Thus the columns have Gram matrix $`tI`$. For each row $b$ and every even integer $c$ between $`-m`$ and $m$ take

```math
 f_{b,c}(x)=(b^\top x-c)^2-1,\qquad
 c_{b,c}(y)=t^{-1}[b^\top y=c].
```

The first dot product is odd, so every required entry is nonnegative. The second dot product is even. Selecting the indicated center in each row gives

```math
 \frac1t\sum_b\big((b^\top (x-y))^2-1\big)
          =\sum_i(x_i-y_i)^2-1=H(x,y)-1 .                    \qquad (2)
```

There are at most $`t(m+1)`$ products. Append the constant product $`1-a`$ for any $`0\lt a\le1`$. Adjacent pairs exclude any larger decrease. The same left list works for every $a$. The all-positive sign row alone explains the sign obstruction at every column weight. The other rows pay the entire table at the endpoint.

Each left factor expands as a signed linear combination of characters on at most two bits. The uniform parity halves agree on any fewer than $m$ bits by toggling an unused bit. Thus any product of fewer than $`m/2`$ of these readings has equal expectation on the halves. Even equality of the two mean vectors leaves no single column passing (1). The chosen center has value $`-1`$ on its own column. More generally if all characters up to size $d$ agree jointly in sublists of length $l$, then linear combinations preserve mixed moments through order $l$, by expansion. Joint laws of the **sums** need not agree.

## One literal printing

For $m$ disjoint groups of $h$ raw controls $`z_{ij}`$ put $`u_i(z)=\prod_{j=1}^h z_{ij}`$. Keep every pair with opposite parity of $`\sum_i u_i`$. Suppose every printed physical bit is a constant or a literal and each control occurs $`\rho_{ij}\ge1`$ times, counting complements. Put $`\rho=\min_{ij}\rho_{ij}`$. This includes the signed printing with both copies, inactive reinforcements, positive low background and any fixed choice of labels and slots in the [collision](../cc-reflect-features/collision.md#choose-labels-and-slots-simultaneously-for-all-products). Each switch interchanges its two distinguished entries with the other two within a digit, so the total printed weight is unchanged. In particular raw weight parity need not distinguish the lists.

Write $`d_{ij}`$ for control mismatch and $`H_u`$ for distance on the $m$ final conjunctions. Use disjoint binary AND trees. Give each wire $w$ its mismatch $`d_w`$. For the two input wires $`p,q`$ and output $w$ of each gate the quantity $`d_p+d_q-d_w`$ is nonnegative since agreement of both inputs forces agreement of outputs. It costs four products grouped by the row's input pair. Telescoping gives

```math
 H-a=\sum_{ij}(\rho_{ij}-\rho)d_{ij}
     +\rho\sum_{\rm gates}(d_p+d_q-d_w)+\rho(H_u-1)+(\rho-a).   \qquad (3)
```

Use both orientations of each control mismatch and apply (2) to $u$. This uses at most $`2mh+4m(h-1)+t(m+1)+1`$ products. It works through $`a=\rho`$. Flipping a least repeated control with its group otherwise all ones and all other groups incomplete attains that distance on the whole section. On sublists the same range remains valid. Every left reading is a real polynomial of degree at most $`2h`$ on controls. Its terms use at most two groups and expand on at most $`2^{2h}`$ characters per pair of groups. Each control reads a single physical bit, hence the characters are products of star signs. These readings include no parity of completed segments. The [alternating walk payment](../cc-reflect/cycles.md#a-common-unrestricted-payment-on-these-same-strings) can instead use the parity of earlier completed segments.

Formulas (2) and (3) have exact integer readings with rational multipliers of $`O(\log(2N))`$ bits at the endpoint on the physical lists. Generation is polynomial in $N$ by the displayed signs and trees, or polynomial also in the explicit expansion size if characters are requested. A smaller supplied real decrease only changes the constant coefficient and carries its own precision. Here the fixed printing is essential in (3). Arbitrary cancellations that depend on the controls can destroy the literal property.

## Verification

[Squares.lean](Squares.lean) proves the finite orthogonal-column identity, nonnegativity from the unit gap and the signed-weight implication given the affine distance identity and a payment. Under trust zero all three use only `propext`, `Classical.choice` and `Quot.sound`. [squares.py](squares.py) checks all 87,381 pairs for widths one through nine, the first moments from width three, and 54,880 pairs for three groups at heights two and three with unequal even multiplicities. It finds 16 and 128 endpoint ties in the last tests. The printing, orthogonality construction, parity and counting arguments are by hand. These are author checks.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-extension
python3 -B "$d/squares.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Squares.lean")
```
