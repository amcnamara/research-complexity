# An exact integer price slice on the common marked host

ROBUST · [Scale](../../../../../../OBLIGATIONS.md) · Author deduction, starting revision `d4db31edbfa303d83a1a78e3e0998a5a488641fb`

**Finding.** For the ordered-prefix test, the full host takes the same integer price radius $R$ as the correlation test, with the target value multiplied by two. The entire set of winning assignments on the specified face survives. For at least two selectors the radius is optimal for agreement on **every face generator at this scale**. This last restriction matters for a scalar value problem.

## Inputs and scope

* Use the [reviewed host](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-host/review.md) at `bd8ae21306fee3b65393bfeaf35a3c0badacad3c`. For even $`n\ge4`$ one fixed marked three-manifold realizes the following simultaneous reading vectors. Each of the $`M=13\binom n2`$ marks gives its moved-sheet count divided by four. The singles are arbitrary bits. A pair mark gives the XOR of its two bits. All assignments occur. No uniqueness of a realizing cover is used.
* In row $i$ the directed bits $`a_{ij}`$, one for each $`j\ne i`$ in increasing order, have marks for consecutive XORs. There are prefix bits and further marks. Each unordered pair of rows has one reciprocal XOR on $`a_{ij},a_{ji}`$, the only cross-row mark for that pair. Write $X$ for the full reading hull. Use the all-bit face of the [earlier dictionary](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/one-host/faces.md) at `8e1ef549228e75845525898c0b52a5d73d57f770`. Prefix bits are zero and directed bits in row $i$ all equal $`x_i`$. This description follows directly by minimizing the sum of prefix singles and consecutive XORs.
* Use the [ordered prefixes](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2` and the [finite argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces/grid.md) at `8163734e150b85e3a620123b31adbd2aab445f31`. The latter is a separate candidate. The price identity and radius below need neither counting theorem.

Let $`n=t+m`$ with $`t\ge1`$ selector rows and $`m\ge2`$ payload rows. For any positive integer $K$ set

```math
P=m^2+1,\qquad R=2PK,\qquad W=2mK .
```

On the correlation hull $`C_n`$ of singles and unordered binary products, write the singles prices $`r_i`$ as $PK$ on selectors and $K$ on payload. Write the pair prices $`v_{ij}`$ as $-R$ between selectors, $2K$ between payloads, and $`-z_{ij}`$ across the split, with one independent $`z_{ij}\in[0,W]`$ per cross pair (selector first). These are exactly the prices $w(z)$ of that slice. Write $`S_z(x)`$ for their score.

## One affine price map for the entire slice

The following assignment $F(z)$ to the marks uses the same linear part and the same offset at every price, including ties.

1. Give each reciprocal XOR price $`-v_{ij}`$. Add $`v_{ij}`$ to **each** of its directed singles. This contributes $`2v_{ij}a_{ij}a_{ji}`$ on every assignment.
2. Add $`r_i`$ to each of the two endpoint directed singles of row $i$. Give each consecutive XOR price $-R$.
3. Give every prefix single price $-R$. Leave all unused marks at zero.

The maximum absolute price is at most $R$. A selector endpoint gets $PK$ plus a nonpositive number of magnitude at most $R$. A payload endpoint gets between $K-W$ and $3K$. The other entries satisfy the bound separately. Integral $z$ gives integral prices. On the face the score is $`2S_z(x)`$.

To exclude off-face ties, first erase any nonzero prefixes for a strict gain. Consider a nonconstant directed row with $`b\ge1`$ breaks and $e$ ones at its two endpoints. Replace it by zeros. This removes a penalty $bR$. Only positive terms incident to the row can be lost.

* A selector can lose at most $ePK$. If $b=1$ the endpoints differ, so $e=1$. If $`b\ge2`$ then $`e\le2`$. In both cases the gain is at least $PK$.
* A payload row can lose at most $`2K+4K(m-1)=(4m-2)K`$. The gain is at least $`R-(4m-2)K=2K((m-1)^2+1)`$.

This argument fixes all other rows arbitrarily. In particular each off-face assignment has an improving competitor, including at boundary prices. The exact identity and a lower bound on its off-face gap are

```math
h_X(F(z))=2h_{C_n}(w(z)),\qquad
\Delta\ge K\min\{P,2((m-1)^2+1)\}.
```

Every maximizing bit word gives its full face reading and all covers in that fiber. The maximizing hull is their convex hull. An approximate graph need only give a value. No witness is inferred from it.

**Inverse on the face.** For arbitrary mark prices $q$, let $`q^*_{ij}`$ be the reciprocal XOR price. Write $`A_i(q)`$ for the sum of prices of the within-row marks evaluating to $`x_i`$. These are the directed singles and the two directed-to-prefix XORs at each directed bit. The other within-row readings vanish. The induced singles and pair prices are

```math
r'_i=A_i(q)+\sum_{j\ne i} q^*_{ij},\qquad
v'_{ij}=-2q^*_{ij}.
```

This integral map takes radius $B$ to at most $4(n-1)B$ and recovers $2w(z)$ from $F(z)$. It prices the face alone. General $q$ need not expose it. To see necessity when $`t\ge2`$, the alternating difference of the four scores with only two selector bits varied is $`-2q^*_{ij}`$. At twice the prescribed score this must equal $-2R$, even allowing an additive constant. Thus $`q^*_{ij}=R`$. This does not force an arbitrary graph, different face or different score scale to use these prices.

## Finite scalar consequence

Set $`d=tm`$, $`H=2048d^4m^2`$ and $`K=16dmH`$, so $`R=65536d^5m^3(m^2+1)`$. The finite argument uses only the integral points of the above slice. In its proof any uniform absolute error $`\eta`$ with $`4\eta\lt H`$ suffices. Indeed the midpoint inequality gives excess at most $`4\eta`$. After passing to the real section the lower bound on each prefix slack is $`-4\eta-mH\ge-2mH`$. All remaining estimates, including the section capacities, use the same $H$.

Consequently, **conditional on that finite proof**, let a deterministic finite acyclic graph of signed real affine gates and $G$ physical binary maxima approximate $`h_X`$ plus any fixed finite convex function on all integer prices of radius $R$, to uniform absolute error $`\epsilon\lt H/2`$. Substituting $F$ and dividing by two gives error $`\epsilon/2`$ and preserves convexity of the addition. It suffices to have the guarantee on the image alone. Then

```math
(m!)^t\le 2^G\binom{G}{\min(d,\lfloor G/2\rfloor)} .
```

Balanced rows give $`G\ge(1/4-o(1))n^2\log_2 n`$. This concerns one scalar output with arbitrary biases, depth, reconvergence and sharing. For an approximation to a difference, take the final difference as the graph output. Common additions cancel there. The bound applies to any redesign meeting the same criterion. Substitution adds $O(M)$ affine entries and wires, no maxima and no maximum depth. The integer data need $`O(\log n)`$ bits each including indices at this choice of $K$. There is no bound here on arbitrary pairs of lifts or on solving a problem in bit time.

## Comparison

[Aboulker et al., v2, Observation 5](https://arxiv.org/pdf/1806.00541v2#page=3) already use contraction by a face and deletion by projection for ordinary extension complexity. [Choi, Theorem 4.2](https://arxiv.org/pdf/0804.4884v1#page=9) distributes fields over a tree and bounds internal coupling in terms of the incident strengths and the leaves. [Fang and Warburton, Theorem 2.7](https://doi.org/10.1007/s11128-020-02681-x) use subset boundaries and local fields for the same ground-state issue. The chain argument here is in that tradition. The comparison concerns a single integral affine family on a specified sign pattern, the maximum absolute **mark** price, and its use with a finite scalar error bound. The earlier dictionary used a priority exceeding the full sum of absolute weights. Its pointwise choice need not be taken as a single affine substitution. The sign and endpoint calculation gives the exact radius in these units. No priority claim.

## Adverse test and coverage

At $`n=6`$ put the three selectors first, $`K=1`$ and all cross rows $`(1,3,5)`$ in $z$. Keep both $K$ rewards in each payload row, but move both $PK$ rewards in each selector row to its first directed bit. This change still fits radius $`R=20`$ since the first reciprocal is between selectors. A broken selector can now be erased for a weak gain, so the face still attains the optimum. On the face one active selector and empty payload give 20. No payload can improve this since the first $j$ odd weights sum to $`j^2`$, and zero or multiple selectors give a smaller score by the selector penalty. Take row three constant one, row one equal to $`(1,0,0,0,0)`$, and all other bits zero. Row one collects 20 and pays 20, with no pair loss. This false tie scores 10 with the split rule.

[Exact checks](rows.py) cover 5,328 broken-row cases at $`n=4,6,8`$ and this false tie. [Lean](Price.lean) verifies the two local gain inequalities and the alternating difference, assuming the loss bounds and score decomposition. Each `#print axioms` reports `propext`, `Classical.choice` and `Quot.sound`. Neither check verifies topology, the decomposition for arbitrary rows or the finite counting premise. Replay at repository root with Lean 4.19.0 and sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
t=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/price-distortion
python3 -B "$t/rows.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Price.lean"
)
```
