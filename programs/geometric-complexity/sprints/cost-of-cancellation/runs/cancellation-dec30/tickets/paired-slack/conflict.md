# The conflict blocks on the same factors

**Author result.** Add all the simultaneous gadget menus below, for one fixed conflict layout, to [all ordered-prefix centers](prefix.md). The exact ambient paired table on all words, with even **all** points of one negative zonotope $Q$ allowed at every word, still has width $O(D\log D)$ for $D=n(n+1)/2$. The conflict part by itself costs $O(D)$. The extra negative lift uses $O(D)$ inequalities. The same construction works on the secondary tests on the exposed face. There is no upper bound here for the full positive identity.

The menus include the actual parity gadget rows used for the published-input lower bound in [the negative face argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/rows.md) at `9a550da6335079bf0dbbb65a1c3cb521de8a31de`, equation (6). One may take arbitrary subfamilies in each slot, including the rank-selected ones when chosen from those rows. The distinction between that smaller source family and arbitrary valid inequalities matters.

## A binary row test

Suppose there are $d$ distinguished price coordinates $w'$ and all tested masks have $w'=\lambda W$ with $W$ binary and $\lambda\ge0$ a linear reading of the prices. Include linear constraints fixing the rest of the price and bound at that scale, or more generally a homogeneous polyhedral relaxation with auxiliary variables. It must include every test and certify the bound on every feasible point with a scaled binary mask, including scale zero.

Apply [the cone criterion](cone.md) with the $d$ readings and constraints

```math
 a_j=2w'_j-\lambda,\qquad z_j=\lambda,\qquad
 z_j\ge\pm a_j,\qquad z=\sum_j z_j .
```

At exact height all absolute values equal $\lambda$, so each $w'_j$ is zero or $\lambda$. These extra constraints cost $2d$ inequalities. If the linear relaxation has $b$ inequalities, the entire table costs at most $b+2d$ factors. No integrality of that relaxation is needed. At mask $W$ of unit scale and cube sign column $2Z-\mathbf1$, the added defect is exactly $2M$ times the Hamming distance between $W$ and $Z$. The equality case retains every original zero for $Z=W$. Other points of the zonotope are included by the same proof.

## Which masks are used

Start with a connected loopless graph $G$ of bounded degree with $k\ge2$ vertices, no isolates, and variables on the edges, each taking values in $`\{0,1\}^3`$. At vertex $v$ use a clique of all assignments $\alpha$ to incident edges. Join inconsistent assignments across cliques. Call the resulting conflict graph $K$ and its order $r$. Each independent set is part of a global assignment, since all its specified edge values agree.

For each incidence choose a two-bit coefficient $\gamma_{ve}$, equal at the ends of the same edge. Let $b_v$ be bits of odd total parity. A row accepts the local entries given by

```math
 W_{v,\alpha}=1
 \quad\Longleftrightarrow\quad
 \sum_{e\ni v} \big(\alpha_{e1}+\gamma_{ve,1}\alpha_{e2}
                       +\gamma_{ve,2}\alpha_{e3}\big)=b_v
 \pmod 2 .                                                       \qquad (4)
```

These are precisely the relevant forms from [Göös, Jain and Watson, §§4.2–4.4 and §5](https://arxiv.org/pdf/1604.07062#page=9). Their fixed charge bit at $v$ is changed by the sum of Bob's first bits on incident edges. Their remaining two bits supply $\gamma$. The first bits can realize every even change of charges by paths between paired vertices. This also explains why one can take a connected graph for this comparison. In the routing construction one can keep the component containing the terminals.

Each table accepts half its entries by flipping one first bit. No assignment satisfies every vertex, by summing (4). Conversely one can satisfy all except a designated vertex. Toggle that charge to make even parity, put second and third input bits zero, and take first bits given by paths pairing the remaining odd charges, adding modulo two. Thus the independent-set support is exactly $B=k-1$. This uses only the elementary parity identity. The communication lower bound for selecting hard subfamilies is separate and is not needed to prove this ceiling.

### A linear relaxation exact on binary tables

Allow at every vertex a distribution on all local choices of $(b_v,(\gamma_{ve})_{e\ni v})$, with nonnegative masses summing to $\lambda$. Require the vector of local weights to equal the corresponding sum of truth tables in (4). Equate the two one-bit marginals of the coefficient at each end of an edge, component by component. Require the charge marginals to arise from flow of amount $\lambda$ on a layered two-state graph. Start in state zero, process one vertex per layer, and end in state one. Each edge of the layered graph records whether parity flips. Equate the flip flow at layer $v$ to the mass of choices with $b_v=1$. All of these are linear constraints. A deterministic valid row supplies a path.

With positive scale and a scaled binary mask, every table in the support at a vertex coincides coordinatewise with the specified table after normalization. The local choices are unique, since the zero assignment and tests with one input bit set determine the affine form. Hence the endpoint coefficients agree and the flow enforces odd parity. At scale zero the mask is zero. The total number of inequalities, variables and nonzeros is $O(r)$ with constants depending on the maximum degree. This proves the exactness required in the binary test on the entire family, without enumerating menus.

## One or many slots

Use $g$ payload blocks on copies of $K$ and $t$ selectors, $gr+t\le n$. Price at $-1$ every within-block conflict, every pair from distinct blocks and every pair of distinct selectors. Write $u$ for this price, with zero elsewhere, and $\pi$ for projection to the $d=grt$ payload-selector pairs. Then $\pi F_{C_n}(u)$ is the hull of all independent-set vectors placed in one slot, with common zero. This follows by considering which payload bits and selectors can be on together. On these coordinates take one table (4) independently per slot. All masks have weight $d/2$. Use

```math
 \lambda=2\sum_{j=1}^d w'_j/d,\qquad
 w=(n^2+1)\lambda u+\pi^\top w',\qquad
 \text{bound}=B\lambda .
```

A conflicting word scores strictly below zero at positive scale, since the total available reward is at most $n^2\lambda$. A surviving word uses at most one slot, and the bound is attained in every slot. The same linear argument works for the secondary table with just $w'$ on the projected face. Use the relaxation in each slot with the common $\lambda$. The inequalities and variables cost $O(d)$, including the sign constraints, and the ambient price equations use $O(D)$ nonzeros. Thus one zonotope with $2d$ inequalities suffices on the negative side. Its readings vanish on $u$, so the full zonotope survives the face operation.

Combine with the $n$ prefix readings on singles. They vanish on $u$ and on the secondary directions. The conflict readings vanish on $u$ and ignore the singles. Use one sufficiently large scale for both cones. The [sum rule](cone.md#using-several-absolute-values) gives one ambient factorization with $O(D\log D)$ factors and $2(d+n)$ negative inequalities, including the two families on the **same** points. In fact for a surviving word the column projects directly to the corresponding secondary column. The primary slack is zero, so the ambient row values restrict to the secondary ones with the same factors. This projection allows tied completions and the zero column. At positive scale the ambient maximizing face of the negative term is exactly the secondary one before projection, because the entire negative term ties at $u$. This statement concerns the chosen summand only.

Any bounded number of fixed layouts can be stacked with the same asymptotic ambient bound, or $a$ layouts at $O(D\log D+aD)$ with their added summands. Secondary tests for a layout may then have to use the surviving face of the other additions. An affine map of a whole maximizing face costs no extra inequalities. There is no assertion that unrelated layouts give the same surviving face.

## Adjacent surplus, loose rows and redesign

A change of Bob's first bit on an edge toggles the two local tables at its ends. For $k\ge3$ take a full assignment with its unique violation elsewhere. The target slack on the corresponding column in one slot changes from zero to two. Let $L$ be the total number of entries in the two toggled tables. Keep the column fixed with the negative sign choice optimal for the **second** mask and any point in the prefix term. The paired change is $2-2ML$, since the singles are zero. Choosing the first optimizer gives $2+2ML$ instead. In neither case can one reuse the unmodified surplus. The common-factor bound holds even if the column is chosen after seeing all masks.

The negative list bound (6) can coexist with this small outer lift. It prices the number of optimizing points. It does not require those points to have unrelated lift descriptions. Every menu has a maximizing cube sign pattern, even if no point works for two distinct menus. Conversely the present positive outer set can have **extra** winners and need not pass tests away from these rows. For example every pair within the selector set has zero negative variation, so a growing selector set permits pinned tests on that clique outside the present family.

Increasing any right side by a nonnegative amount adds at most one row-only factor. To include genuinely loose masks as well, one may fix a slot at a valid full row and allow other slots to be zero or full. Use $\lambda$ from the fixed slot and constrain each other slot's local scale to be between zero and $\lambda$. At exact height, half-density of a scaled full table and binary entries force that local scale to be zero or $\lambda$ (each nonzero entry is at most the local scale). The full slot keeps the same exact support. A menu of all zero slots can be treated separately. For a general loose upper bound known only on an arbitrary family, a factorization of the padded table does **not** imply a factorization after subtracting the padding.

No claim here covers every unsatisfiable table in the source's equation (2), the arbitrary hard level of the separate S1 preprint, or all graphs and layouts simultaneously at linear cost. For such a transfer one needs a comparably small relaxation that excludes **all invalid binary masks** at the claimed bound, and tightness if the unpadded support is being tested. The parity rows supply both properties.
