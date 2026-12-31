# Contact variation after deleting witnesses

**Supervisor candidate · faces.** At polynomial width, for almost every disjoint probe the normalized payments on actual crossing edges require many independent directions even after exponentially many contact prices are discarded. This tests a different quantifier from choosing one crossing per label. A common addition costing quadratically many rows can itself force an exponentially expensive hull of these payments for every selection, robust to the same deletions. The two added contributions cancel exactly. Neither result sums dimensions across probes.

## What survives deletions

Use the complete cone condition [(2)](../tickets/uw-cones-boundary/boundary.md) and its transfer (3) for the correlation pyramid with $`d=n-2\lfloor\log_2 n\rfloor-1`$ sufficiently large. Let $H$ have a lift with $b$ physical slacks $`s_i`$. For each nonempty $`A\subseteq[d]`$ put $`z_A=(-1,w_A)`$ with singles one on $A$, pairs $-2$ within $A$, zero otherwise. For $`b_X=(1,c_d(X))`$,

```math
 -z_A\cdot b_X=(1-|A\cap X|)^2.
```

Fix any optimal nonnegative dual weights $`\lambda(A)`$ once per price with support $`I_A`$. The support certificate allows free equations and unbounded fibers. For each **disjoint** probe $`(A,X)`$ independently do the following.

* Delete fewer than $T$ nonempty rows $C$ satisfying $`|C\cap X|=1`$, for an integer $`T\ge1`$.
* For each remaining $C$ take any crossing in $`H^{z_C}`$ in direction $`b_X`$. Use any positive-rise subsegment and any two lifted endpoints. By (3) the choice exists. At rise $`\Delta`$ form the signed vector on $`I_A`$

```math
 v_i=\lambda_i(A)(s_i^{\rm upper}-s_i^{\rm lower})/\Delta.
```

Its sum is one by the dual identity. Both endpoints are optimal at $`z_C`$, so $`v_i=0`$ on $`I_C\cap I_A`$ for every choice. No incidence in a particular lift is required.

For any integer $`h\ge1`$, outside a fraction at most

```math
 \left(1+4T\sum_{j=0}^h\binom bj\right)(2/3)^d                       \qquad (A)
```

of all $`3^d`$ disjoint probes, the surviving vectors have affine dimension at least $h$ **for every such deletion and selection**. The exceptional set can depend on the fixed dual supports. Even the empty row is counted in the error.

Indeed fix a set $J$ of at most $h$ positions and put $`\mathcal F_J=\{A\ne\varnothing:J\subseteq I_A\}`$. Count disjoint probes with row in this family and fewer than $T$ singleton-hit rows from this family on $X$. Sample rows of the family independently with probability $`1/(2T)`$. Use the rectangle of sampled rows times all columns with no sampled singleton hit. Every counted pair appears with probability at least $`1/(4T)`$ by conditioning on its own row, which is disjoint, and applying a union bound. Each realized rectangle contains at most $`2^d`$ disjoint pairs by [Kaibel and Weltge, Lemma 1 and proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). Taking expectations gives the factor $`4T`$. Union over $J$ and add the empty row.

Consequently for a probe outside (A), every such $`J\subseteq I_A`$ still has a witness zero throughout $J$, even for the empty set. A linear span of dimension at most $h$ would have an injective projection onto at most $h$ coordinates by a full minor. The corresponding zero witness would then be zero everywhere, impossible. The affine dimension is one less than the linear dimension since all sums are one. The variation occurs in the kernel of the lifted output map, since every normalized lifted difference projects to the same $`b_X`$.

For $`b\le d^C`$, take $`T=2^{\lfloor d/8\rfloor}`$ and $`h=\lfloor d/(8(C+1)\log_2 d)\rfloor`$ for fixed $`C\ge0`$. The binomial sum is at most $`(b+1)^h\le2^{d/8}`$ for large $d$ by padding the ordered indices with zeros. Thus (A) decays exponentially. This only forces a polynomial dimension.

## A common addition forces a large hull even after the deletions

Apply the split intervals of [contacts (22)](../tickets/uw-cones-boundary/contacts.md) simultaneously to all $`m=d(d+1)/2`$ singles and pairs. Write $`e_i,e_{ij}`$ for tail axes and $`u=\sum_i e_i`$. Use the horizontal generators

```math
       g_i=2d e_i-u,\qquad g_{ij}=-d e_{ij}-u .
```

Add the sum of their unit segments to $H$. This preserves (2), since a winning sum at an interior price has a marked old component and every price exposing that sum must expose that component. At old height $y$ give each generator two variables in $`[0,1/2+ay]`$ and $`[0,1/2-ay]`$ respectively. Their sum multiplies that generator. Choose $`a\gt0`$ keeping all lengths positive on the bounded height range. The interval sum is exactly $`[0,1]`$. This costs $4m$ positive inequalities. For a tagged pair use the [right inverse into the first price kernel](../tickets/uw-cones-boundary/boundary.md#3-which-costs-survive), bound the old heights over the whole positive body, and use $2m$ ordinary interval bounds on the negative side. This preserves the required faces and also a full sum if given.

For coordinate $j$ indexing a singleton or pair, write $`c_j(C)`$ for its incidence. Its generator has price $`p_j(C)=2d c_j(C)-|C|`$, strictly positive exactly at incidence one for nonempty $C$. Thus at every chosen contact **all** preimages use fraction $`c_j(C)`$ of both lengths. At measurement $A$, each lower and upper multiplier must be $`[-p_j(A)]_+`$ and $`[p_j(A)]_+`$, respectively. Stationarity in that variable gives their difference, and complementary slackness at an optimum kills the inactive multiplier. This holds even with a fresh certificate each time. The first coordinate is unchanged by the horizontal addition, so the sum of the two weighted normalized slack differences on the rising interval is

```math
         a |p_j(A)|\, [c_j(C)\ne c_j(A)] .                            \qquad (B)
```

Only one term can be nonzero, and it is nonnegative. The falling interval gives exactly its negative. Hence (B) can be read from the signed vector or its coordinatewise positive part. Subtracting the known bit or complementing the rescaled value as appropriate recovers each $`c_j(C)`$ by an affine map.

Fix nonempty disjoint $A,X$ with $`|X|\le d/2`$. Keep $`f=\lfloor d/4\rfloor`$ labels outside $X$. Every assignment there occurs at exactly $`|X|2^{d-|X|-f}`$ singleton-hit contacts before deletion, at least $T$ for the stated choice. Even after the allowed deletions, the hull of one selected vector per surviving contact maps **onto** $`C_f`$ by reading just those labels and their pairs. Each image is a word and all words occur. Hence this hull has affine dimension at least $`f(f+1)/2`$ by the zero, singleton and doubleton words, and extension complexity at least $`(3/2)^f`$ by the same ordinary correlation bound.

This works from any supplied body. Combining the matching interval payments before taking positive parts gives zero on the added coordinates. Independent intervals of constant length also erase this signal on the same projection. The result explains why the dimension in (A) cannot simply be charged once per probe. It supplies neither a cheap initial body nor a superpolynomial separation from the cost of every supplied body. It does not refute the possibility of a favorable redesign.

## Provenance and checks

The [earlier variation proof](../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-095327-winner-variation.md) already gives the small-coordinate certificate and the rectangle argument, even for an approximation envelope. The [nonlinear variation test](../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-dual/defect.md) already isolates kernel motion for translation policies. Here the witnesses are actual normalized crossings. The additional tests thin the rival rows to tolerate adversarial deletion and force a correlation image for **every** surviving selection using strict signs at the contact prices. In (22) the disjoint edge choices could erase the example. The [single-price obstruction](../tickets/uw-cones-boundary/payments.md) has a stronger size separation for a different family of crossings. Priority open. No independent review of this argument.

[Exact replay](contact_variation.py) checked 846 disjoint probes, 20,456 contacts, 408,152 signed coordinates, 76,902 projection fiber counts and 2,080 thinning comparisons. [Lean](ContactVariation.lean) covers the scalar thinning comparison, injective-coordinate contradiction, rising sign and cancellation. The four declarations use only standard axioms. Sampling, the external rectangle bound, the geometric transfer and the asymptotics are hand arguments.

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/reports
python3 -B "$d/contact_variation.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/ContactVariation.lean"
)
```
